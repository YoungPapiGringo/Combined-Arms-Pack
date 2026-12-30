"""Draws preview pictures of the pack's models and materials, straight from the files in pack/.

Run from the repository root:  python3 tools/preview.py
Writes, in previews/:
  models.png        every model on its own
  weapons.png       the guns assembled (mount plus barrel), as the plugin will put them together
  materials.png     every retextured block with its naval name
  deck_scene.png    a small ship section built from the materials, with both guns on it
  models/<id>.png   each model large
It's a simple renderer (orthographic camera, one light, depth buffer), meant to check shapes,
proportions and textures before testing in Minecraft.
"""
import json
import math
import os

import numpy as np
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACK = os.path.join(ROOT, 'pack')
OUT = os.path.join(ROOT, 'previews')
BG = (226, 230, 233, 255)

_tex_cache = {}


def texture(ref):
    ns, path = ref.split(':', 1) if ':' in ref else ('minecraft', ref)
    file = os.path.join(PACK, 'assets', ns, 'textures', path + '.png')
    if file not in _tex_cache:
        _tex_cache[file] = Image.open(file).convert('RGBA')
    return _tex_cache[file]


def load_model(mid):
    ns, path = mid.split(':', 1)
    return json.load(open(os.path.join(PACK, 'assets', ns, 'models', 'item', path + '.json')))


def rot_matrix(axis, angle):
    a = math.radians(angle)
    c, s = math.cos(a), math.sin(a)
    if axis == 'x':
        return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
    if axis == 'y':
        return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def face_corners(face, f, t):
    """Corners in texture order: top-left, top-right, bottom-right, bottom-left."""
    x0, y0, z0 = f
    x1, y1, z1 = t
    return np.array({
        'north': [(x1, y1, z0), (x0, y1, z0), (x0, y0, z0), (x1, y0, z0)],
        'south': [(x0, y1, z1), (x1, y1, z1), (x1, y0, z1), (x0, y0, z1)],
        'west': [(x0, y1, z0), (x0, y1, z1), (x0, y0, z1), (x0, y0, z0)],
        'east': [(x1, y1, z1), (x1, y1, z0), (x1, y0, z0), (x1, y0, z1)],
        'up': [(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)],
        'down': [(x0, y0, z1), (x1, y0, z1), (x1, y0, z0), (x0, y0, z0)],
    }[face], dtype=float)


def model_faces(model, pivot=(8, 8, 8), scale=(1, 1, 1), position=(0, 0, 0), yaw=0.0, pitch=0.0):
    """World-space faces of a model: units become blocks (/16), scaled about the pivot, then
    pitched (about X) and turned (about Y) at the pivot, then moved to position."""
    tex = model['textures']

    def resolve(var):
        while var.startswith('#'):
            var = tex[var[1:]]
        return var

    pv = np.array(pivot, dtype=float)
    sc = np.array(scale, dtype=float)
    turn = rot_matrix('y', yaw) @ rot_matrix('x', pitch)
    out = []
    for e in model['elements']:
        r = e.get('rotation')
        for face, spec in e.get('faces', {}).items():
            p = face_corners(face, e['from'], e['to'])
            if r:
                o = np.array(r['origin'], dtype=float)
                p = (p - o) @ rot_matrix(r['axis'], r['angle']).T + o
            p = ((p - pv) * sc / 16.0) @ turn.T + np.array(position, dtype=float)
            out.append((p, resolve(spec['texture']), spec.get('uv', [0, 0, 16, 16])))
    return out


def cube_faces(block_texture, pos, sides=None):
    """A full block at integer position pos, textured like a vanilla cube (optional per-face textures)."""
    x, y, z = pos
    out = []
    for face in ('north', 'south', 'west', 'east', 'up', 'down'):
        t = (sides or {}).get(face, block_texture)
        if t is None:
            continue
        p = face_corners(face, (0, 0, 0), (16, 16, 16)) / 16.0 + np.array([x, y, z], dtype=float)
        out.append((p, t, [0, 0, 16, 16]))
    return out


def homography(src, dst):
    """Coefficients for PIL's PERSPECTIVE transform mapping dst (output) points to src (input) points."""
    a, b = [], []
    for (x, y), (u, v) in zip(dst, src):
        a.append([x, y, 1, 0, 0, 0, -u * x, -u * y])
        a.append([0, 0, 0, x, y, 1, -v * x, -v * y])
        b += [u, v]
    return np.linalg.solve(np.array(a, dtype=float), np.array(b, dtype=float))


def render(faces, size=360, yaw=-45, pitch=30, frame=None, background=None):
    """faces: list of (corners 4x3 in blocks, texture id, uv). Returns an RGBA image."""
    allp = np.vstack([f[0] for f in faces])
    lo, hi = allp.min(0), allp.max(0)
    centre = (lo + hi) / 2
    yr, pr = math.radians(yaw), math.radians(pitch)
    fwd = np.array([math.sin(-yr) * math.cos(pr), -math.sin(pr), math.cos(-yr) * math.cos(pr)])
    fwd /= np.linalg.norm(fwd)
    right = np.cross(fwd, [0, 1, 0])
    right /= np.linalg.norm(right)
    up = np.cross(right, fwd)
    extent = frame or (np.linalg.norm(hi - lo) * 1.05)
    k = 2
    W = size * k
    px = W / extent
    light = np.array([-0.4, 0.9, -0.6])
    light /= np.linalg.norm(light)
    colour = np.zeros((W, W, 4), dtype=float)
    if background:
        colour[:, :] = background
    zbuf = np.full((W, W), np.inf)
    for corners, tex_id, uv in faces:
        normal = np.cross(corners[1] - corners[0], corners[3] - corners[0])
        n = np.linalg.norm(normal)
        if n < 1e-12:
            continue
        normal = -normal / n          # texture corner order runs clockwise seen from outside
        if np.dot(normal, -fwd) <= 1e-6:
            continue
        rel = corners - centre
        sx = rel @ right * px + W / 2
        sy = -(rel @ up) * px + W / 2
        pd = rel @ fwd
        quad = list(zip(sx, sy))
        img = texture(tex_id)
        w, h = img.size
        u0, v0, u1, v1 = uv
        src = [(u0 * w / 16, v0 * h / 16), (u1 * w / 16, v0 * h / 16), (u1 * w / 16, v1 * h / 16), (u0 * w / 16, v1 * h / 16)]
        if sx.max() - sx.min() < 0.5 or sy.max() - sy.min() < 0.5:
            continue
        bx0, by0 = max(0, int(math.floor(sx.min()))), max(0, int(math.floor(sy.min())))
        bx1, by1 = min(W, int(math.ceil(sx.max())) + 1), min(W, int(math.ceil(sy.max())) + 1)
        if bx1 <= bx0 or by1 <= by0:
            continue
        local = [(qx - bx0, qy - by0) for qx, qy in quad]
        try:
            coeffs = homography(src, local)
            a, b, c = np.linalg.solve(np.array([[sx[0], sy[0], 1], [sx[1], sy[1], 1], [sx[2], sy[2], 1]]), pd[:3])
        except np.linalg.LinAlgError:
            continue
        box = (bx1 - bx0, by1 - by0)
        warped = np.asarray(img.transform(box, Image.PERSPECTIVE, tuple(coeffs), Image.NEAREST)).astype(float)
        mask = Image.new('L', box, 0)
        ImageDraw.Draw(mask).polygon(local, fill=255)
        alpha = warped[:, :, 3] / 255.0
        inside = (np.asarray(mask) > 0) & (alpha > 0.03)
        gy, gx = np.mgrid[by0:by1, bx0:bx1]
        dz = a * (gx + 0.5) + b * (gy + 0.5) + c
        region = zbuf[by0:by1, bx0:bx1]
        write = inside & (dz < region - 1e-4)
        shade = 0.55 + 0.45 * max(0.0, float(np.dot(normal, light)))
        col = colour[by0:by1, bx0:bx1]
        rgb = warped[:, :, :3] * shade
        al = alpha[..., None]
        blended = rgb * al + col[:, :, :3] * (1 - al)      # see-through textures (glass, grating)
        col[write, :3] = blended[write]
        col[write, 3] = np.maximum(col[write, 3], 255 * alpha[write])
        opaque = write & (alpha > 0.9)
        region[opaque] = dz[opaque]
    img = Image.fromarray(np.clip(colour, 0, 255).astype(np.uint8), 'RGBA')
    return img.resize((size, size), Image.LANCZOS)


def on_background(img):
    bg = Image.new('RGBA', img.size, BG)
    bg.alpha_composite(img)
    return bg


def label(img, text):
    d = ImageDraw.Draw(img)
    d.rectangle([0, img.height - 18, img.width, img.height], fill=(255, 255, 255, 230))
    d.text((6, img.height - 15), text, fill=(0, 0, 0, 255))
    return img


def sheet(tiles, cols, cell):
    rows = math.ceil(len(tiles) / cols)
    out = Image.new('RGB', (cols * (cell + 4) + 4, rows * (cell + 4) + 4), (255, 255, 255))
    for i, t in enumerate(tiles):
        out.paste(t.convert('RGB'), (4 + (i % cols) * (cell + 4), 4 + (i // cols) * (cell + 4)))
    return out


def assembled(manifest, mount, barrel, attach_key, elevation=10.0, yaw=0.0):
    """Mount and barrel put together the way the plugin will: barrel root at the mount's attach point.
    Positive elevation raises the muzzle."""
    mm, bm = manifest['models'][mount], manifest['models'][barrel]
    mscale, bscale = mm['scale'], bm['scale']
    faces = model_faces(load_model(mount), mm['pivot'], mscale, (0, 0, 0), yaw)
    ax = (np.array(mm['attach'][attach_key], dtype=float) - np.array(mm['pivot'])) * np.array(mscale) / 16.0
    ax = rot_matrix('y', yaw) @ ax
    faces += model_faces(load_model(barrel), bm['pivot'], bscale, ax, yaw, pitch=elevation)
    return faces


def voxel_faces(blocks):
    """Faces of a set of full blocks, leaving out faces hidden between two opaque blocks.
    blocks: {(x, y, z): texture or {face: texture}}; see-through blocks keep all faces."""
    see_through = ('tinted_glass', 'copper_grate')
    out = []
    offsets = {'north': (0, 0, -1), 'south': (0, 0, 1), 'west': (-1, 0, 0), 'east': (1, 0, 0),
               'up': (0, 1, 0), 'down': (0, -1, 0)}
    for pos, tex in blocks.items():
        sides = tex if isinstance(tex, dict) else {}
        base = tex if isinstance(tex, str) else sides.get('all')
        for face, (dx, dy, dz) in offsets.items():
            n = blocks.get((pos[0] + dx, pos[1] + dy, pos[2] + dz))
            nt = n if isinstance(n, str) else (n or {}).get('all', '')
            if n is not None and not any(k in nt for k in see_through):
                continue
            t = sides.get(face, base)
            if t:
                p = face_corners(face, (0, 0, 0), (16, 16, 16)) / 16.0 + np.array(pos, dtype=float)
                out.append((p, t, [0, 0, 16, 16]))
    return out


def deck_scene(manifest):
    """A small warship built from the naval materials, with both guns on it."""
    B = 'minecraft:block/'
    blocks = {}
    length = 34
    for z in range(length):
        w = 4 if z >= 9 else max(0, round(4 * z / 9))          # the bow narrows to a point
        for x in range(-w, w + 1):
            blocks[(x, -3, z)] = B + 'resin_bricks'             # hull red below the waterline
            blocks[(x, -2, z)] = B + 'nether_bricks'            # black boot-top
            blocks[(x, -1, z)] = B + 'polished_tuff'            # haze gray topsides
            deck = B + ('mangrove_planks' if z < 9 else 'tuff_bricks')
            blocks[(x, 0, z)] = {'all': B + 'polished_tuff', 'up': deck}
    for z in range(16, 26, 3):
        for x in (-4, 4):
            blocks[(x, -1, z)] = B + 'chiseled_polished_blackstone'   # portholes
    # superstructure
    for z in range(15, 25):
        for x in range(-3, 4):
            blocks[(x, 1, z)] = B + 'end_stone_bricks'
            if 16 <= z <= 23 and -2 <= x <= 2:
                blocks[(x, 2, z)] = {'all': B + 'polished_tuff', 'up': B + 'tuff_bricks'}
    for x in range(-2, 3):
        blocks[(x, 2, 16)] = B + 'tinted_glass'                       # bridge windows
    for y in range(3, 7):
        blocks[(0, y, 20)] = B + 'polished_tuff'                      # mast
    blocks[(0, 7, 20)] = B + 'sea_lantern'
    blocks[(1, 3, 22)] = {'all': B + 'chiseled_tuff_bricks', 'up': B + 'chiseled_tuff_bricks_top'}
    blocks[(-3, 1, 19)] = B + 'white_glazed_terracotta'               # insignia on the side
    blocks[(3, 1, 15)] = {'all': B + 'target_side', 'up': B + 'target_top'}
    blocks[(-3, 1, 15)] = {'all': B + 'dried_kelp_side', 'up': B + 'dried_kelp_top'}
    for x in range(-4, 5):
        blocks[(x, 0, 33)] = {'all': B + 'polished_tuff', 'up': B + 'honeycomb_block'}  # stern marking
    faces = voxel_faces(blocks)
    for p, t, uv in cube_faces(B + 'iron_trapdoor', (2, 1, 28)):                # a hatch lying on deck
        q = p.copy()
        q[:, 1] = 1 + (q[:, 1] - 1) * 0.1875
        faces.append((q, t, uv))
    for y, part in ((1, 'iron_door_bottom'), (2, 'iron_door_top')):            # watertight door, side
        for p, t, uv in cube_faces(B + part, (3, y, 20), {'up': None, 'down': None, 'north': None, 'south': None}):
            q = p.copy()
            q[:, 0] = 3 + (q[:, 0] - 3) * 0.1875 + 1 - 0.01
            faces.append((q, t, uv))
    gun = assembled(manifest, 'combinedarms:naval/gun_5in_mount', 'combinedarms:naval/gun_5in_barrel', 'barrel', 6)
    faces += [(p + np.array([0.5, 1.0, 6.0]), t, uv) for p, t, uv in gun]
    tur = assembled(manifest, 'combinedarms:naval/twin_turret_ww2', 'combinedarms:naval/twin_turret_ww2_barrels',
                    'barrels', 10)
    faces += [(p + np.array([0.5, 1.0, 11.5]), t, uv) for p, t, uv in tur]
    return faces


def main():
    os.makedirs(os.path.join(OUT, 'models'), exist_ok=True)
    manifest = json.load(open(os.path.join(ROOT, 'models.json')))
    tiles = []
    for mid, info in sorted(manifest['models'].items()):
        faces = model_faces(load_model(mid), info['pivot'])
        on_background(render(faces, 512)).convert('RGB').save(
            os.path.join(OUT, 'models', mid.split(':')[1].replace('/', '__') + '.png'))
        tiles.append(label(on_background(render(faces, 240)), mid.split(':')[1]))
    sheet(tiles, 5, 240).save(os.path.join(OUT, 'models.png'))

    guns = [('5-inch gun (modern)', 'combinedarms:naval/gun_5in_mount', 'combinedarms:naval/gun_5in_barrel', 'barrel'),
            ('WW2 twin turret', 'combinedarms:naval/twin_turret_ww2', 'combinedarms:naval/twin_turret_ww2_barrels', 'barrels'),
            ('Tank turret', 'combinedarms:tank/turret', 'combinedarms:tank/gun', 'barrel')]
    tiles = []
    for name, mount, barrel, key in guns:
        faces = assembled(manifest, mount, barrel, key)
        tiles.append(label(on_background(render(faces, 360, yaw=-40, pitch=25)), name + ', front'))
        tiles.append(label(on_background(render(faces, 360, yaw=140, pitch=25)), name + ', back'))
    sheet(tiles, 2, 360).save(os.path.join(OUT, 'weapons.png'))

    mats = list(manifest['materials'].items())
    cols, cell = 6, 148
    rows = math.ceil(len(mats) / cols)
    out = Image.new('RGB', (cols * cell, rows * (cell + 34)), (40, 42, 44))
    d = ImageDraw.Draw(out)
    for i, (block, name) in enumerate(mats):
        img = texture('minecraft:block/' + block.split(':')[1]).resize((128, 128), Image.NEAREST)
        x, y = (i % cols) * cell + 10, (i // cols) * (cell + 34) + 8
        bg = Image.new('RGBA', (128, 128), (90, 120, 140, 255))
        bg.alpha_composite(img)
        out.paste(bg.convert('RGB'), (x, y))
        d.text((x, y + 131), name[:24], fill=(235, 235, 235))
        d.text((x, y + 145), block.split(':')[1][:24], fill=(150, 150, 150))
    out.save(os.path.join(OUT, 'materials.png'))

    scene = deck_scene(manifest)
    on_background(render(scene, 1100, yaw=-38, pitch=26)).convert('RGB').save(os.path.join(OUT, 'deck_scene.png'))
    print('previews written:', len(manifest['models']), 'models,', len(mats), 'materials, weapons, deck scene')


if __name__ == '__main__':
    main()
