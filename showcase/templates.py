"""Turns the buildings into structure templates, so the update can put them on their lots in a world someone is building in.

Templates are cut into pieces of 48 by 48 blocks, so the game never has to place a whole dock in one go.
"""
import gzip
import math
import os

import buildings
import tags as nbt
from datapack import SIZES
from world import CHUNK_VERSION, parse

PIECE = 48
FRESH = {name for part in (buildings.shipyard, buildings.hangars, buildings.waterfront, buildings.strongholds) for name, *_ in part.BUILDINGS}
MARK = 'ca_b5'                              # buildings that belong to the showcase


def drawn(base):
    """{name: plan} of every building, joined up and ready."""
    out = {}
    for name, *_ in buildings.ALL:
        out[name] = plan = buildings.make(name, base)
        out_of_lot = [p for p in plan.blocks if not (0 <= p[0] < plan.wide and 0 <= p[2] < plan.long)]
        assert not out_of_lot, (name, out_of_lot[:3])
        for (x, y, z), state in list(plan.blocks.items()):             # grass turns to dirt under a solid block, so it starts out that way
            if state not in ('grass_block', 'dirt'):
                continue
            over = plan.blocks.get((x, y + 1, z), 'air')
            if state == 'grass_block' and (plan.solid(over) or name in FRESH and ('half=bottom' in over or 'type=bottom' in over)):
                plan.blocks[(x, y, z)] = 'dirt'
            elif state == 'dirt' and name in FRESH and over == 'air':  # and bare dirt next to grass grows over
                plan.blocks[(x, y, z)] = 'grass_block'
        plan.connect()
    return out


def full(plan, state):
    name, props = parse(state)
    return name, dict(plan.registry[name][1], **props)


def pieces(plan):
    """[(x, z, size, NBT)]: the parts of a building's template, by their north-west corner."""
    low, high = plan.bounds()
    out = []
    for x0 in range(0, plan.wide, PIECE):
        for z0 in range(0, plan.long, PIECE):
            size = (min(PIECE, plan.wide - x0), high - low + 1, min(PIECE, plan.long - z0))
            inside = lambda x, z: x0 <= x < x0 + PIECE and z0 <= z < z0 + PIECE
            palette, index, cells = [], {}, []
            for (x, y, z), state in sorted(plan.blocks.items(), key=lambda b: (b[0][1], b[0][2], b[0][0])):
                if not inside(x, z) or (state == 'air' and y >= 0):
                    continue
                if state not in index:
                    index[state] = len(palette)
                    name, props = full(plan, state)
                    palette.append({'Name': 'minecraft:' + name, **({'Properties': dict(sorted(props.items()))} if props else {})})
                cell = {'pos': [nbt.integer(x - x0), nbt.integer(y - low), nbt.integer(z - z0)], 'state': nbt.integer(index[state])}
                if (x, y, z) in plan.extra:
                    cell['nbt'] = plan.extra[(x, y, z)]
                cells.append(cell)
            things = []
            for e in plan.entities:
                x, y, z = (v.value for v in e['Pos'])
                a, b = min(max(math.floor(x), 0), plan.wide - 1), min(max(math.floor(z), 0), plan.long - 1)
                if not inside(a, b):
                    continue
                data = {k: v for k, v in e.items() if k not in ('Pos', 'Motion', 'UUID', 'Tags')}
                data['Tags'] = ['ca_model', 'ca_new', SIZES] + [t for t in e['Tags'] if t.startswith('ca_g')]
                things.append({'pos': [nbt.double(x - x0), nbt.double(y - low), nbt.double(z - z0)], 'blockPos': [nbt.integer(a - x0), nbt.integer(math.floor(y) - low), nbt.integer(b - z0)], 'nbt': data})
            if cells or things:
                out.append((x0, z0, size, {'DataVersion': nbt.integer(CHUNK_VERSION), 'size': [nbt.integer(v) for v in size], 'palette': palette, 'blocks': cells, 'entities': things}))
    return out


def export(root, plans):
    """Writes the templates into the data pack. Returns {name: [(x, z, size)]}."""
    folder = os.path.join(root, 'data', 'ca', 'structure', 'lot')
    os.makedirs(folder, exist_ok=True)
    parts = {}
    for name, plan in plans.items():
        parts[name] = []
        for i, (x, z, size, data) in enumerate(pieces(plan)):
            with open(os.path.join(folder, f'{name}_{i + 1}.nbt'), 'wb') as f:
                f.write(gzip.compress(nbt.dump(data), 6, mtime=0))
            parts[name].append((x, z, size))
    return parts
