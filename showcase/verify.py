"""Compares a world a real server has opened and saved with what make_world.py put in it.

python3 showcase/verify.py <world folder after the server saved it>
"""
import glob
import math
import os
import struct
import sys
import zlib
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_world  # noqa: E402
import tags  # noqa: E402
from world import parse  # noqa: E402


def region_chunks(path):
    raw = open(path, 'rb').read()
    for i in range(1024):
        where = struct.unpack_from('>I', raw, i * 4)[0]
        if where:
            at = (where >> 8) * 4096
            size, kind = struct.unpack_from('>ib', raw, at)
            body = raw[at + 5:at + 4 + size]
            if kind == 2:
                yield tags.load(zlib.decompress(body))
            elif kind == 1:
                yield tags.load(body)
            else:
                raise SystemExit(f'{path}: compression type {kind}')


def folder(world, kind):
    for place in ('dimensions/minecraft/overworld/' + kind, kind):
        found = glob.glob(os.path.join(world, place, '*.mca'))
        if found:
            print(f'{kind}: {place}')
            return found
    raise SystemExit(f'no {kind} files under {world}')


def blocks(world):
    """{(chunk x, section y, chunk z): (palette, packed data)}"""
    out, versions, tiles = {}, Counter(), set()
    for path in folder(world, 'region'):
        for chunk in region_chunks(path):
            versions[(chunk.get('DataVersion'), chunk.get('Status'))] += 1
            tiles |= {(t['x'], t['y'], t['z'], t['id']) for t in chunk.get('block_entities', [])}
            for s in chunk.get('sections', []):
                states = s.get('block_states')
                if states:
                    out[(chunk['xPos'], s['Y'], chunk['zPos'])] = (states['palette'], states.get('data'))
    print('chunks by version and status:', dict(versions))
    print('a palette:', str(next(p for p, d in out.values() if len(p) > 5))[:700])
    return out, tiles


def entry(e):
    """One palette entry as (name, properties), in the old form or the newer one that shortens default states to a name."""
    if isinstance(e, dict) and set(e) == {''}:
        e = e['']
    if isinstance(e, str):
        name, _, rest = e.partition('[')
        return name.removeprefix('minecraft:'), dict(kv.split('=') for kv in rest.rstrip(']').split(',') if kv)
    name = e.get('Name') or e.get('name') or e.get('id')
    if name is None:
        raise SystemExit(f'unknown palette entry: {e}')
    return name.removeprefix('minecraft:'), e.get('Properties') or e.get('properties') or {}


def lookup(sections, x, y, z):
    s = sections.get((x >> 4, y >> 4, z >> 4))
    if s is None:
        return None
    palette, data = s
    if len(palette) == 1 or not data:
        return palette[0]
    bits = max(4, (len(palette) - 1).bit_length())
    per = 64 // bits
    i = (y & 15) << 8 | (z & 15) << 4 | (x & 15)
    return palette[(data[i // per] >> (i % per * bits)) & ((1 << bits) - 1)]


def main(world, *skip):
    """skip: chunks 'x,z' whose blocks may differ (someone built there), 'lot:<building>' for a building that was left out,
    and 'box:west,north,east,south' for ground where an older building stayed."""
    lots = [s[4:] for s in skip if s.startswith('lot:')]
    kept = [tuple(int(v) for v in s[4:].split(',')) for s in skip if s.startswith('box:')]
    skip = {tuple(int(v) for v in s.split(',')) for s in skip if ':' not in s}
    out = lambda x, z: any(x0 <= x < x1 + 1 and z0 <= z < z1 + 1 for x0, z0, x1, z1 in kept)
    built, _ = make_world.build()
    for lot in [s for s in built.sites if s['name'] in lots]:
        x0, z0, x1, z1 = lot['box']
        on = lambda x, z: x0 <= x <= x1 and z0 <= z <= z1
        built.blocks = {p: b for p, b in built.blocks.items() if not (on(p[0], p[2]) and p in built.site_cells)}
        built.entities = [e for e in built.entities if not ('ca_site' in e['Tags'] and on(e['Pos'][0].value, e['Pos'][2].value))]
    sections, tiles = blocks(world)
    wrong, missing, same = Counter(), 0, 0
    samples = {}
    for (x, y, z), state in built.blocks.items():
        if (x >> 4, z >> 4) in skip or out(x, z):
            continue
        got = lookup(sections, x, y, z)
        if got is None:
            missing += 1
            continue
        name, props = parse(state)
        want = dict(built.registry[name][1], **props)
        found, have = entry(got)
        if found in built.registry:                      # states left out are at their defaults
            have = dict(built.registry[found][1], **have)
        if name == 'daylight_detector':                  # follows the sun
            want.pop('power')
        if found == name and all(have.get(k) == str(v) for k, v in want.items()):
            same += 1
        else:
            key = (state, found + str({k: v for k, v in have.items() if str(want.get(k)) != v}))
            wrong[key] += 1
            samples.setdefault(key, (x, y, z))
    print(f'blocks: {same} the same, {sum(wrong.values())} different, {missing} in chunks that were not saved')
    for key, n in wrong.most_common(40):
        print('  ', n, 'x', key[0], '->', key[1], 'at', samples[key])
    print('bedrock at the bottom:', lookup(sections, 0, -64, 0), 'grass:', lookup(sections, 12, -1, 10))
    boxes = {p: 'minecraft:' + ('shulker_box' if 'shulker' in b else 'chest' if 'chest' in b else 'sign') for p, b in built.blocks.items() if parse(b)[0].endswith(('_shulker_box', '_chest', '_sign'))}
    gone = [p for p, kind in boxes.items() if (*p, kind) not in tiles]
    print(f'signs, chests and boxes with their contents record: {len(boxes) - len(gone)} of {len(boxes)}', gone[:5])
    gone = [p for p in gone if (p[0] >> 4, p[2] >> 4) not in skip and not out(p[0], p[2])]
    kinds, models = Counter(), Counter()
    for path in folder(world, 'entities'):
        for chunk in region_chunks(path):
            for e in chunk.get('Entities', []):
                if out(e['Pos'][0], e['Pos'][2]):
                    continue
                kinds[e['id']] += 1
                if e['id'].endswith('item_display'):
                    models[e.get('item', {}).get('components', {}).get('minecraft:item_model')] += 1
    built.entities = [e for e in built.entities if not out(e['Pos'][0].value, e['Pos'][2].value)]
    put = Counter(e['id'] for e in built.entities)
    print('entities put in :', dict(put))
    print('entities saved  :', dict(kinds))
    lost = Counter(e['item']['components']['minecraft:item_model'] for e in built.entities if e['id'].endswith('item_display')) - models
    print('models lost:', dict(lost))
    extra = models - Counter(e['item']['components']['minecraft:item_model'] for e in built.entities if e['id'].endswith('item_display'))
    print('models too many:', dict(extra))
    bad = sum(wrong.values()) + missing + len(lost) + len(gone) + len(extra)
    sys.exit(1 if bad else 0)


def commands():
    """Console commands for the test server: load everything, then try the data pack."""
    built, _ = make_world.build()
    cs = sorted({(x >> 4, z >> 4) for x, _, z in built.blocks} | {(math.floor(e['Pos'][0].value) >> 4, math.floor(e['Pos'][2].value) >> 4) for e in built.entities})
    x0, x1 = min(c[0] for c in cs), max(c[0] for c in cs)
    z0, z1 = min(c[1] for c in cs), max(c[1] for c in cs)
    for x in range(x0, x1 + 1, 15):
        for z in range(z0, z1 + 1, 15):
            if not any(x <= a < x + 15 and z <= b < z + 15 for a, b in cs):
                continue
            print(f'forceload add {x * 16} {z * 16} {min(x + 14, x1) * 16} {min(z + 14, z1) * 16}')


if __name__ == '__main__':
    if sys.argv[1] == '--commands':
        commands()
    else:
        main(*sys.argv[1:])
