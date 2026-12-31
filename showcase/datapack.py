"""The world's data pack: commands that put the pack's models down as scenery.

/function weapon:<name>      a weapon, radar or part, facing the way you look. Wing-mounted ones hang from the first block above you
/function munition:<name>    a shell, bomb, missile or drone
/function crew:<name>        a crew member
/function ca:remove          takes away the nearest one
/function ca:pick            chooses the nearest one, so it can be moved
/function ca:up, down, north, south, east, west     moves the chosen one a quarter block
/function go:<place>         takes you to a part of the showcase
/function ca:mix_camo        mixes the camouflage blocks within 12 blocks of you, so the pattern doesn't repeat
"""
import json
import os
import re

import numpy as np

import extra_blocks as extra
import preview as pv
import skins
from displays import _flip, _local, _pitch, extent, info
from tags import Tag, byte, integer, single
from world import quaternion, transformation

FORMAT = 121            # Minecraft 26.3
SIZES = 'ca_v3'         # marks models placed with this version's sizes and shapes
REACH = 12
SIDES = (('-45..45', 0), ('45.01..135', 90), ('135.01..179.99', 180), ('-180..-135.01', 180), ('-135..-45.01', -90))
MOVES = {'up': '~ ~0.25 ~', 'down': '~ ~-0.25 ~', 'north': '~ ~ ~-0.25', 'south': '~ ~ ~0.25', 'east': '~0.25 ~ ~', 'west': '~-0.25 ~ ~'}


def slug(name):
    return re.sub(r'_+', '_', re.sub(r'[^a-z0-9]+', '_', name.lower().replace('-inch', 'in'))).strip('_')


def snbt(v):
    if isinstance(v, Tag):
        if v.kind == 5:
            return f'{round(v.value, 5):g}f' if abs(v.value) >= 1e-4 else '0f'
        return f'{v.value}' + {1: 'b', 3: ''}[v.kind]
    if isinstance(v, str):
        return json.dumps(v)
    if isinstance(v, list):
        return '[' + ','.join(snbt(x) for x in v) + ']'
    return '{' + ','.join((k if re.fullmatch(r'[A-Za-z_]+', k) else json.dumps(k)) + ':' + snbt(x) for k, x in v.items()) + '}'


def part(mid, up):
    """The display's data for one model, the same as displays.put."""
    m = info(mid)
    offset = _flip((np.array([8, 8, 8]) - np.array(m['pivot'])) * np.array(m['scale']) / 16.0)
    return snbt({
        'item': {'id': 'minecraft:paper', 'count': integer(1), 'components': {'minecraft:item_model': 'combinedarms:' + mid}},
        'item_display': 'none', 'view_range': single(4), 'Tags': ['ca_model', 'ca_last', SIZES],
        'transformation': transformation(translation=_pitch(offset, up), left=quaternion('x', -up), scale=m['scale'])})


def near(v):
    v = round(float(v), 4)
    return f'{v:g}' if v else ''


def write(root, path, lines):
    path = os.path.join(root, path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')


def placer(root, space, name, parts, hangs=False):
    """parts: [(model, offset in the weapon's own frame, elevation)]. hangs: it goes under the first block over your head."""
    where = f'ca:hang/{name}' if hangs else f'ca:put/{space}/{name}'
    if hangs:
        write(root, f'data/ca/function/hang/{name}.mcfunction', [f'execute unless block ~ ~{y} ~ #ca:clear run return run execute positioned ~ ~{y} ~ run function ca:put/{space}/{name}' for y in range(2, 13)]
              + [f'execute positioned ~ ~3 ~ run function ca:put/{space}/{name}'])
    write(root, f'data/{space}/function/{name}.mcfunction', [
        '# Hangs it from the first block over your head, facing the way you look.' if hangs else '# Puts it down where you stand, facing the way you look.',
        'tag @e[tag=ca_last] remove ca_last',
        'scoreboard players add #next ca_id 1',
        *(f'execute if entity @s[y_rotation={r}] align xyz positioned ~0.5 ~ ~0.5 rotated {yaw} 0 run function {where}' for r, yaw in SIDES),
        'scoreboard players operation @e[tag=ca_last] ca_id = #next ca_id'])
    lines = []
    for i, (mid, at, up) in enumerate(parts):
        lines.append(f'execute positioned ^{near(at[0])} ^{near(at[1])} ^{near(at[2])} summon item_display run function ca:part/{space}/{name}_{i + 1}')
        write(root, f'data/ca/function/part/{space}/{name}_{i + 1}.mcfunction', ['data merge entity @s ' + part(mid, up), 'tp @s ~ ~ ~ ~ ~'])
    write(root, f'data/ca/function/put/{space}/{name}.mcfunction', lines)


def assembly(entry):
    _, mount, second, key, up = entry
    lift = 0.0 if info(mount)['pivot'][1] <= 0 or mount in HANGS else -extent(mount, second, key, up)[4]
    base = np.array([0.0, lift + (0.0 if mount in HANGS else 0.01), 0.0])
    parts = [(mount, base, 0.0)]
    if second:
        parts.append((second, base + _local(mount, info(mount)['attach'][key]), up))
    return parts


def mixer(root):
    """Camouflage: gives every camo block near the player one of its pattern's pieces at random."""
    span = range(-REACH, REACH + 1)
    write(root, 'data/ca/function/mix_camo.mcfunction', ['# Stand by your build. Runs over every block within 12 blocks of you.'] + [f'execute align xyz positioned ~ ~{y} ~ run function ca:mix/plane' for y in span])
    write(root, 'data/ca/function/mix/plane.mcfunction', [f'execute positioned ~ ~ ~{z} run function ca:mix/row' for z in span])
    write(root, 'data/ca/function/mix/row.mcfunction', [f'execute positioned ~{x} ~ ~ if block ~ ~ ~ #ca:camo run function ca:mix/block' for x in span])
    every, choose = [], []
    for pattern, (_, block, _, _, mix) in extra.CAMO.items():
        ids = ['minecraft:' + block, 'minecraft:' + mix]
        every += ids
        write(root, f'data/ca/tags/block/camo_{pattern}.json', [json.dumps({'values': ids})])
        choose.append(f'execute if block ~ ~ ~ #ca:camo_{pattern} run return run function ca:mix/{pattern}')
        pieces = [block, mix] if mix == extra.TIGER_MIX else [block] + [f'{mix}[axis={a}]' for a in 'xyz']
        write(root, f'data/ca/function/mix/{pattern}.mcfunction', [f'execute store result score #piece ca_id run random value 1..{len(pieces)}'] + [
            f'execute if score #piece ca_id matches {i + 1} run setblock ~ ~ ~ {piece} strict' for i, piece in enumerate(pieces)])
    write(root, 'data/ca/tags/block/camo.json', [json.dumps({'values': every})])
    write(root, 'data/ca/function/mix/block.mcfunction', choose)


HANGS = {e[1] for g in ('wing_modern', 'wing_ww2') for e in pv.ASSEMBLIES[g]}               # these hang under a wing: their pivot is the wing's underside


def entries():
    """[(space, name, parts)] of everything that can be placed."""
    out = []
    for group, items in pv.ASSEMBLIES.items():
        for e in items:
            e = tuple(e) + (None,) * (4 - len(e)) + ((0,) if len(e) < 5 else ())
            out.append(('munition' if group.startswith('munitions') else 'weapon', slug(e[0]), assembly(e)))
    return out


def build(root, places):
    """Writes the pack into a folder; returns {kind: [names]}. places: [(name, words, x, z, yaw)] for /function go:<name>."""
    write(root, 'pack.mcmeta', [json.dumps({'pack': {'description': 'Combined Arms: place the pack models as scenery', 'min_format': FORMAT, 'max_format': FORMAT}}, indent=2)])
    write(root, 'data/minecraft/tags/function/load.json', [json.dumps({'values': ['ca:load']})])
    write(root, 'data/ca/function/load.mcfunction', ['scoreboard objectives add ca_id dummy', 'scoreboard players add #next ca_id 0'])
    write(root, 'data/ca/function/pick.mcfunction', [
        'tag @e[tag=ca_last] remove ca_last',
        'scoreboard players reset #pick ca_id',
        'scoreboard players operation #pick ca_id = @n[tag=ca_model,distance=..12] ca_id',
        'execute as @e[tag=ca_model,distance=..24] if score @s ca_id = #pick ca_id run tag @s add ca_last'])
    write(root, 'data/ca/function/remove.mcfunction', ['function ca:pick', 'tag @e[tag=ca_last] remove ca_model', 'kill @e[tag=ca_last]'])
    for way, step in MOVES.items():
        write(root, f'data/ca/function/{way}.mcfunction', [f'execute as @e[tag=ca_last] at @s run tp @s {step}'])
    write(root, 'data/ca/tags/block/clear.json', [json.dumps({'values': ['minecraft:air', 'minecraft:cave_air', 'minecraft:void_air', 'minecraft:water']})])
    names = {'weapon': [], 'munition': [], 'crew': []}
    for space, name, parts in entries():
        assert name not in names[space], name
        names[space].append(name)
        placer(root, space, name, parts, parts[0][0] in HANGS)
    mixer(root)
    for name, words, x, z, yaw in places:
        write(root, f'data/go/function/{name}.mcfunction', [f'# {words}', f'tp @s {x}.5 0 {z}.5 {(yaw + 180) % 360 - 180} 5'])
    for role in skins.ROLES:
        for face in range(1, 5):
            name = f'{role}_{face}'
            names['crew'].append(name)
            data = snbt({'profile': {'texture': 'combinedarms:entity/crew/' + name, 'model': 'wide'}, 'immovable': byte(1), 'hide_description': byte(1),
                         'Invulnerable': byte(1), 'Silent': byte(1), 'Tags': ['ca_model', 'ca_last']})
            write(root, f'data/crew/function/{name}.mcfunction', [
                '# Puts a crew member where you stand, facing the way you look.',
                'tag @e[tag=ca_last] remove ca_last',
                'scoreboard players add #next ca_id 1',
                f'execute rotated ~ 0 summon mannequin run function ca:part/crew/{name}',
                'scoreboard players operation @e[tag=ca_last] ca_id = #next ca_id'])
            write(root, f'data/ca/function/part/crew/{name}.mcfunction', ['data merge entity @s ' + data, 'tp @s ~ ~ ~ ~ ~'])
    return names
