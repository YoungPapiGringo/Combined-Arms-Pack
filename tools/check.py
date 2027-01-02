"""Checks the pack for mistakes Minecraft would show as missing textures, holes or flicker.

Run from the repository root:  python3 tools/check.py [path to vanilla assets/minecraft]
With a copy of the vanilla assets it also checks that every name, block and blockstate really exists.
"""
import json
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blocks  # noqa: E402
import generate as gen  # noqa: E402

A = os.path.join(gen.PACK, 'assets')
# Vanilla blocks that fill their whole space and hide what's behind them: their models must fill the cube.
SOLID = ('lodestone', 'blast_furnace', 'smoker', 'dropper', 'dispenser', 'crafter', 'jack_o_lantern', 'beehive', 'bee_nest')
# Vanilla blocks with a full bottom that hides the floor under them.
FULL_BASE = ('stonecutter', 'daylight_detector', 'soul_campfire', 'lectern')
VANILLA_PARENTS = {f'minecraft:block/{p}' for p in (
    'block', 'cube', 'cube_all', 'cube_bottom_top', 'cube_column', 'cube_column_horizontal', 'stairs', 'inner_stairs', 'outer_stairs', 'slab', 'slab_top', 'template_chain',
    *(f'template_bars_{p}' for p in ('post_ends', 'post', 'cap', 'cap_alt', 'side', 'side_alt')),
    *(f'door_{p}_{h}{o}' for p in ('bottom', 'top') for h in ('left', 'right') for o in ('', '_open')),
    *(f'template_trapdoor_{p}' for p in ('bottom', 'top', 'open')))} | {'minecraft:item/generated'}
errors = []


def err(*what):
    errors.append(' '.join(str(w) for w in what))


def files(*under):
    for root, _, names in os.walk(os.path.join(A, *under)):
        for n in names:
            yield os.path.join(root, n)


def split(ref):
    return ref.split(':', 1) if ':' in ref else ('minecraft', ref)


def model_path(ref):
    ns, path = split(ref)
    return os.path.join(A, ns, 'models', path + '.json')


def check_model(path, folder):
    data = json.load(open(path))
    name = os.path.relpath(path, A)
    parent = data.get('parent')
    if parent and parent not in VANILLA_PARENTS and not os.path.exists(model_path(parent)):
        err(name, 'parent missing:', parent)
    textures = data.get('textures', {})
    for var, ref in textures.items():
        ns, tex = split(ref)
        if not os.path.exists(os.path.join(A, ns, 'textures', tex + '.png')):
            err(name, 'texture missing:', ref)
        if not tex.startswith(folder + '/'):
            err(name, 'texture', ref, 'is not in the', folder, 'atlas')
    planes = []
    for i, e in enumerate(data.get('elements', ())):
        if any(v < -16 or v > 32 for v in e['from'] + e['to']):
            err(name, 'element', i, 'outside -16..32')
        if any(f > t for f, t in zip(e['from'], e['to'])):
            err(name, 'element', i, 'is inside out')
        rot = e.get('rotation')
        if rot and not -90 <= rot['angle'] <= 90:
            err(name, 'element', i, 'angle', rot['angle'])
        for face, spec in e['faces'].items():
            if spec['texture'][1:] not in textures:
                err(name, 'element', i, 'unknown texture', spec['texture'])
            if any(v < 0 or v > 16 for v in spec.get('uv', ())):
                err(name, 'element', i, face, 'uv outside 0..16', spec['uv'])
            axis = {'west': 0, 'east': 0, 'down': 1, 'up': 1, 'north': 2, 'south': 2}[face]
            at = e['from'][axis] if face in ('west', 'down', 'north') else e['to'][axis]
            rest = [k for k in range(3) if k != axis]
            planes.append((face, json.dumps(rot, sort_keys=True), at, [(e['from'][k], e['to'][k]) for k in rest], spec['texture'], i))
    for n, a in enumerate(planes):               # two pictures in the same plane flicker
        for b in planes[n + 1:]:
            if a[0] == b[0] and a[1] == b[1] and abs(a[2] - b[2]) < 0.02 and a[4] != b[4]:
                w, h = (min(p[1], q[1]) - max(p[0], q[0]) for p, q in zip(a[3], b[3]))
                if w > 0.05 and h > 0.05:
                    err(name, 'elements', a[5], 'and', b[5], 'flicker on', a[0], a[4], b[4])
    return data


def check_opaque():
    """A block that hides its neighbours must not have holes in its picture, or players see through the world."""
    ours = {f[0] for f in gen.FAMILIES} | {c[1] for c in gen.extra_blocks.CAMO.values()} | {c[4] for c in gen.extra_blocks.CAMO.values()}
    ours |= {c[0] for c in gen.extra_blocks.CUBES + gen.extra_blocks.PILLARS} | {'chiseled_polished_blackstone'}
    for block in sorted(ours):
        path = os.path.join(A, 'minecraft', 'blockstates', block + '.json')
        if os.path.exists(path):
            refs = {t for v in json.load(open(path))['variants'].values() for t in json.load(open(model_path(v['model'])))['textures'].values()}
        else:
            refs = {'minecraft:block/' + block}
        for ref in refs:
            ns, tex = split(ref)
            picture = os.path.join(A, ns, 'textures', tex + '.png')
            if not os.path.exists(picture):
                err(block, 'texture missing:', ref)
            elif Image.open(picture).convert('RGBA').getextrema()[3][0] < 255:
                err(block, 'has holes in', ref, 'and would show through the world')


def fills(element, base_only):
    f, t = element['from'], element['to']
    faces = {'down'} if base_only else {'north', 'south', 'east', 'west', 'up', 'down'}
    whole = f[0] == f[2] == 0 and t[0] == t[2] == 16 and f[1] == 0 and (base_only or t[1] == 16)
    return whole and 'rotation' not in element and faces <= set(element['faces'])


def check_vanilla(root):
    def names(sub):
        return {f[:-5] for f in os.listdir(os.path.join(root, sub)) if f.endswith('.json')}
    states, models, items = names('blockstates'), names('models/block'), names('items')
    lang = json.load(open(os.path.join(root, 'lang', 'en_us.json')))
    for key in gen.names():
        if key not in lang:
            err('no such vanilla name:', key)
    for f in files('minecraft', 'textures'):
        rel = os.path.relpath(f, os.path.join(A, 'minecraft'))
        if not os.path.exists(os.path.join(root, rel)) and '/item/' not in f:
            err('no such vanilla texture:', rel)
    for f in files('minecraft'):
        rel = os.path.relpath(f, os.path.join(A, 'minecraft'))
        base = os.path.basename(f)[:-5]
        for sub, known in (('blockstates/', states), ('models/block/', models), ('items/', items)):
            if rel.startswith(sub) and base not in known:
                err('no such vanilla file:', rel)
        if rel.startswith('blockstates/'):       # every state must find a model, turned the way vanilla turns it
            ours, theirs = json.load(open(f)), json.load(open(os.path.join(root, rel)))
            if 'multipart' in ours:
                def shape(data):
                    return sorted(json.dumps({**p, 'apply': {k: v for k, v in p['apply'].items() if k != 'model'}}, sort_keys=True) for p in data['multipart'])
                if shape(ours) != shape(theirs):
                    err(rel, 'is not put together like vanilla')
                continue
            for state, v in theirs.get('variants', {}).items():
                have = set(state.split(','))
                match = next((ours['variants'][k] for k in ours['variants'] if k == '' or set(k.split(',')) <= have), None)
                if match is None and base != 'note_block':
                    err(rel, 'has no model for', state)
                elif match and base.startswith(('waxed_', 'amethyst', 'smooth_red', 'cut_red')) or base.endswith('_button'):
                    if [match.get(k, 0) for k in 'xy'] != [v.get(k, 0) for k in 'xy']:
                        err(rel, state, 'is turned differently from vanilla')


def check_fonts():
    """A font picture may not start higher than its height, and its picture has to exist."""
    for path in files('combinedarms', 'font'):
        rel, seen = os.path.relpath(path, A), set()
        for p in json.load(open(path))['providers']:
            if p['type'] == 'space':
                seen |= set(p['advances'])
                continue
            ns, tex = split(p['file'])
            if not os.path.exists(os.path.join(A, ns, 'textures', tex)) and not (rel.endswith('hull.json') and ns == 'minecraft'):
                err(rel, 'picture missing:', p['file'])
            if p['ascent'] > p['height']:
                err(rel, 'starts too high:', p['ascent'])
            for ch in ''.join(p['chars']):
                if ch == '\0':
                    continue                                             # a part of the picture that is no letter
                if ch in seen:
                    err(rel, 'has', hex(ord(ch)), 'twice')
                seen.add(ch)


def main():
    check_fonts()
    for path in files():
        if path.endswith('.json'):
            json.load(open(path))
        elif path.endswith('.png'):
            size, rel = Image.open(path).size, os.path.relpath(path, A)
            want = (64, 64) if 'crew' in rel else (128, 128) if 'entity' in rel else (32, 32)
            strip = os.path.exists(path + '.mcmeta') and size[0] == 32 and size[1] % 32 == 0
            radar = '/font/' in rel or 'item/radar_s' in rel                 # the live radar's screen and font
            if size != want and not strip and not radar:
                err(rel, 'is', size)
    for path in files('combinedarms', 'models', 'item'):
        check_model(path, 'item')
    for sub in (('combinedarms', 'models', 'block'), ('minecraft', 'models', 'block')):
        for path in files(*sub):
            check_model(path, 'block')
    for path in files('combinedarms', 'items'):
        if not os.path.exists(model_path(json.load(open(path))['model']['model'])):
            err(path, 'points to a missing model')
    for path in files('minecraft', 'items'):
        model = json.load(open(path))['model']
        for m in [model] + [c['model'] for c in model.get('cases', ())]:
            if 'model' in m and not os.path.exists(model_path(m['model'])):
                err(path, 'points to a missing model')
    for path in files('minecraft', 'blockstates'):
        data = json.load(open(path))
        for v in list(data.get('variants', {}).values()) + [part['apply'] for part in data.get('multipart', ())]:
            if not os.path.exists(model_path(v['model'])) and v['model'] != 'minecraft:block/weeping_vines':   # the game's own
                err(path, 'points to a missing model', v['model'])
    for group, base_only in ((SOLID, False), (FULL_BASE, True)):
        for block in group:
            m = json.load(open(model_path('combinedarms:block/' + blocks.SHAPES[block])))
            if not any(fills(e, base_only) for e in m['elements']):
                err(block, 'would leave a see-through hole: its model must', 'cover its base' if base_only else 'fill the cube')
    check_opaque()
    for name, sound in json.load(open(os.path.join(A, 'combinedarms', 'sounds.json'))).items():
        for one in sound['sounds']:
            if not os.path.exists(os.path.join(A, 'combinedarms', 'sounds', one['name'].split(':')[1] + '.ogg')):
                err(name, 'has no file', one['name'])
    if len(sys.argv) > 1:
        check_vanilla(sys.argv[1])
    for e in errors:
        print('ERROR', e)
    print(f'{len(errors)} errors')
    sys.exit(1 if errors else 0)


if __name__ == '__main__':
    main()
