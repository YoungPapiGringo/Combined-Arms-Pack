"""Draws the world with the pack's (or vanilla's) real block states and models, to check it before it's played.

Needs a copy of the vanilla assets/minecraft folder: set VANILLA to its path.
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import preview as pv  # noqa: E402
from PIL import Image  # noqa: E402
from world import DIRS, parse  # noqa: E402

VANILLA = os.environ.get('VANILLA', '/home/claude/vanilla/mc/assets/minecraft')
PACK = os.path.join(ROOT, 'pack', 'assets')
TINT = {'grass_block': (124, 189, 107), 'oak_leaves': (72, 181, 24)}


def find(ns, *path):
    p = os.path.join(PACK, ns, *path)
    return p if os.path.exists(p) else os.path.join(VANILLA, *path)


def texture(ref):
    if ref in pv._tex_cache:
        return pv._tex_cache[ref]
    if ref.startswith('cache:'):
        return pv._tex_cache[ref[6:]]
    ns, path = ref.split(':', 1) if ':' in ref else ('minecraft', ref)
    file = find(ns, 'textures', path + '.png')
    im = Image.open(file).convert('RGBA')
    if im.height > im.width:
        im = im.crop((0, 0, im.width, im.width))
    if path.endswith('grass_block_top'):
        a = np.asarray(im).astype(float)
        a[:, :, :3] *= np.array(TINT['grass_block']) / 255
        im = Image.fromarray(a.astype(np.uint8), 'RGBA')
    elif path.endswith('oak_leaves'):
        a = np.asarray(im).astype(float)
        a[:, :, :3] *= np.array(TINT['oak_leaves']) / 255
        im = Image.fromarray(a.astype(np.uint8), 'RGBA')
    pv._tex_cache[ref] = im
    return im


pv.texture = texture
_models, _states, _faces = {}, {}, {}


def model(ref):
    """A model with its parents merged in."""
    if ref in _models:
        return _models[ref]
    ns, path = ref.split(':', 1) if ':' in ref else ('minecraft', ref)
    data = json.load(open(find(ns, 'models', path + '.json')))
    out = dict(model(data['parent'])) if 'parent' in data and not data['parent'].startswith('builtin') else {}
    out['textures'] = {**out.get('textures', {}), **{k: v['sprite'] if isinstance(v, dict) else v for k, v in data.get('textures', {}).items()}}
    if 'elements' in data:
        out['elements'] = data['elements']
    _models[ref] = out
    return out


def states(name):
    if name not in _states:
        _states[name] = json.load(open(find('minecraft', 'blockstates', name + '.json')))
    return _states[name]


def _match(when, props):
    if 'OR' in when:
        return any(_match(w, props) for w in when['OR'])
    if 'AND' in when:
        return all(_match(w, props) for w in when['AND'])
    return all(props.get(k) in str(v).split('|') for k, v in when.items())


def parts(name, props):
    """The models a block state is drawn with: [(model, x turn, y turn)]."""
    data = states(name)
    if 'variants' in data:
        for key, v in data['variants'].items():
            if key == '' or all(props.get(a) == b for a, b in (p.split('=') for p in key.split(','))):
                v = v[0] if isinstance(v, list) else v
                return [(v['model'], v.get('x', 0), v.get('y', 0))]
        return []
    out = []
    for part in data['multipart']:
        if 'when' not in part or _match(part['when'], props):
            v = part['apply'][0] if isinstance(part['apply'], list) else part['apply']
            out.append((v['model'], v.get('x', 0), v.get('y', 0)))
    return out


def turn(x, y):
    """Blockstate rotation: x first, then y, both clockwise as Minecraft counts them."""
    return pv.rot_matrix('y', -y) @ pv.rot_matrix('x', -x)


def faces(state, registry):
    """[(corners in the block, texture, uv, side it's hidden by or None)]"""
    if state in _faces:
        return _faces[state]
    name, props = parse(state)
    full = {**registry[name][1], **props}
    out = []
    for ref, x, y in parts(name, full):
        m = model(ref)
        tex = m.get('textures', {})
        r = turn(x, y)
        for e in m.get('elements', ()):
            er = e.get('rotation')
            for side, spec in e['faces'].items():
                p = pv.face_corners(side, e['from'], e['to'])
                if er and 'axis' in er:
                    o = np.array(er['origin'], dtype=float)
                    p = (p - o) @ pv.rot_matrix(er['axis'], er['angle']).T + o
                p = ((p - 8) @ r.T + 8) / 16.0
                t = spec['texture']
                while t.startswith('#') or (':' not in t and '/' not in t):
                    t = tex.get(t.lstrip('#'))
                    if t is None:
                        break
                if t is None:
                    continue
                hide = None
                if 'cullface' in spec:
                    v = np.array(DIRS[spec['cullface'].replace('bottom', 'down')], dtype=float) @ r.T
                    hide = tuple(int(round(k)) for k in v)
                uv = spec.get('uv') or _uv(side, e['from'], e['to'])
                out.append((p, t, list(uv) + [spec.get('rotation', 0)], hide))
    _faces[state] = out
    return out


def _uv(side, f, t):
    if side in ('up', 'down'):
        return [f[0], f[2], t[0], t[2]] if side == 'up' else [f[0], 16 - t[2], t[0], 16 - f[2]]
    v = [16 - t[1], 16 - f[1]]
    u = {'north': [16 - t[0], 16 - f[0]], 'south': [f[0], t[0]], 'west': [f[2], t[2]], 'east': [16 - t[2], 16 - f[2]]}[side]
    return [u[0], v[0], u[1], v[1]]


_cube = {}


def is_cube(state, registry, vanilla_shape=False):
    """Does this state fill its whole block with something opaque?"""
    key = (state, vanilla_shape)
    if key in _cube:
        return _cube[key]
    name = parse(state)[0]
    ok = False
    if name not in ('air', 'water', 'lava') and name in registry and not any(k in name for k in ('glass', 'grate', 'ice', 'leaves', 'spawner', 'beacon')):
        for p, t, uv, hide in faces(state, registry):
            pass
        for ref, _, _ in parts(name, {**registry[name][1], **parse(state)[1]}):
            for e in model(ref).get('elements', ()):
                if e['from'] == [0, 0, 0] and e['to'] == [16, 16, 16] and 'rotation' not in e and len(e['faces']) == 6:
                    ok = True
        if name == 'dirt_path':
            ok = False
    _cube[key] = ok
    return ok


def block_faces(world, box, skip=(), cut=False):
    """Every visible face in a box (x0, y0, z0, x1, y1, z1). cut: the box slices through a build, so show the cut."""
    x0, y0, z0, x1, y1, z1 = box
    out = []
    cells = {p: s for p, s in world.blocks.items() if x0 <= p[0] <= x1 and y0 <= p[1] <= y1 and z0 <= p[2] <= z1}
    for (x, y, z), s in cells.items():
        name = parse(s)[0]
        if name == 'air' or name in skip:
            continue
        if name == 'water':
            if parse(world.get(x, y + 1, z))[0] == 'air':
                p = pv.face_corners('up', (0, 0, 0), (16, 14, 16)) / 16.0 + np.array([x, y, z], dtype=float)
                out.append((p, 'cache:water', [0, 0, 16, 16]))
            continue
        for p, t, uv, hide in faces(s, world.registry):
            if hide:
                q = (x + hide[0], y + hide[1], z + hide[2])
                o = world.get(*q)
                if q in cells or not cut and world.solid(o):
                    if is_cube(o, world.registry) or (parse(o)[0] == name and ('glass' in name or 'grate' in name)):
                        continue
            out.append((p + np.array([x, y, z], dtype=float), t, uv))
    return out


pv._tex_cache['water'] = Image.new('RGBA', (16, 16), (52, 96, 150, 190))


def display_faces(world, box):
    """Faces of the item displays and crew in a box."""
    x0, y0, z0, x1, y1, z1 = box
    out = []
    for e in world.entities:
        pos = np.array([v.value for v in e['Pos']])
        if not (x0 <= pos[0] <= x1 + 1 and y0 - 1 <= pos[1] <= y1 + 1 and z0 <= pos[2] <= z1 + 1):
            continue
        yaw = e['Rotation'][0].value
        r = pv.rot_matrix('y', -yaw)
        if e['id'] == 'minecraft:item_display':
            m = pv.load_model(e['item']['components']['minecraft:item_model'])
            t = e['transformation']
            move = np.array([v.value for v in t['translation']])
            scale = np.array([v.value for v in t['scale']])
            left = quat([v.value for v in t['left_rotation']])
            # Minecraft turns an item display's item half round, so its front (-Z) looks the way the entity faces.
            for p, tex, uv in pv.model_faces(m, (8, 8, 8)):
                q = (p * np.array([-1, 1, -1])) * scale @ left.T + move
                out.append((q @ r.T + pos, tex, uv))
        elif e['id'] == 'minecraft:mannequin':
            who = e['profile']['texture'].split('/')[-1]
            for p, tex, uv in pv.person_faces(who):
                q = (p - np.array([0.5, 0, 0.5])) * np.array([-1, 1, -1]) * 0.9375
                out.append((q @ r.T + pos, tex, uv))
    return out


def quat(q):
    x, y, z, w = q
    return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                     [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])


def picture(world, box, file, yaw=-45, pitch=28, size=1700, skip=(), crop=True, entities=True, cut=False):
    f = block_faces(world, box, skip, cut) + (display_faces(world, box) if entities else [])
    img = pv.on_background(pv.render(f, size, yaw=yaw, pitch=pitch)).convert('RGB')
    if crop:
        from PIL import ImageChops
        b = ImageChops.difference(img, Image.new('RGB', img.size, pv.BG[:3])).getbbox()
        img = img.crop((max(0, b[0] - 16), max(0, b[1] - 16), b[2] + 16, b[3] + 16))
    img.save(file)
    return len(f), img.size


def registry():
    """Block states of the target version: {name: [allowed, defaults]}. File from misode/mcmeta, tag 26.3-summary."""
    return json.load(open(os.environ.get('BLOCKS', '/home/claude/vanilla/reg/blocks.json')))


