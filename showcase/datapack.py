"""The world's data pack: commands that put the pack's models down as scenery.

/function weapon:<name>      a weapon, radar or part, facing the way you look
/function munition:<name>    a shell, bomb, missile or drone
/function crew:<name>        a crew member
/function ca:remove          takes away the nearest one
/function ca:pick            chooses the nearest one, so it can be moved
/function ca:up, down, north, south, east, west     moves the chosen one a quarter block
"""
import json
import os
import re

import numpy as np

import preview as pv
import skins
from displays import _flip, _local, _pitch, extent, info
from tags import Tag, byte, integer, single
from world import quaternion, transformation

FORMAT = 121            # Minecraft 26.3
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
        'item_display': 'none', 'view_range': single(4), 'Tags': ['ca_model', 'ca_last'],
        'transformation': transformation(translation=_pitch(offset, up), left=quaternion('x', -up), scale=m['scale'])})


def near(v):
    v = round(float(v), 4)
    return f'{v:g}' if v else ''


def write(root, path, lines):
    path = os.path.join(root, path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')


def placer(root, space, name, parts):
    """parts: [(model, offset in the weapon's own frame, elevation)]"""
    write(root, f'data/{space}/function/{name}.mcfunction', [
        '# Puts it down where you stand, facing the way you look.',
        'tag @e[tag=ca_last] remove ca_last',
        'scoreboard players add #next ca_id 1',
        *(f'execute if entity @s[y_rotation={r}] align xyz positioned ~0.5 ~ ~0.5 rotated {yaw} 0 run function ca:put/{space}/{name}' for r, yaw in SIDES),
        'scoreboard players operation @e[tag=ca_last] ca_id = #next ca_id'])
    lines = []
    for i, (mid, at, up) in enumerate(parts):
        lines.append(f'execute positioned ^{near(at[0])} ^{near(at[1])} ^{near(at[2])} summon item_display run function ca:part/{space}/{name}_{i + 1}')
        write(root, f'data/ca/function/part/{space}/{name}_{i + 1}.mcfunction', ['data merge entity @s ' + part(mid, up), 'tp @s ~ ~ ~ ~ ~'])
    write(root, f'data/ca/function/put/{space}/{name}.mcfunction', lines)


def assembly(entry):
    _, mount, second, key, up = entry
    lift = 0.0 if info(mount)['pivot'][1] <= 0 else -extent(mount, second, key, up)[4]
    base = np.array([0.0, lift + 0.01, 0.0])
    parts = [(mount, base, 0.0)]
    if second:
        parts.append((second, base + _local(mount, info(mount)['attach'][key]), up))
    return parts


def build(root):
    """Writes the pack into a folder; returns {kind: [names]}."""
    write(root, 'pack.mcmeta', [json.dumps({'pack': {'description': 'Combined Arms: place the pack models as scenery', 'min_format': FORMAT, 'max_format': FORMAT}}, indent=2)])
    write(root, 'data/minecraft/tags/function/load.json', [json.dumps({'values': ['ca:load']})])
    write(root, 'data/ca/function/load.mcfunction', ['scoreboard objectives add ca_id dummy'])
    write(root, 'data/ca/function/pick.mcfunction', [
        'tag @e[tag=ca_last] remove ca_last',
        'scoreboard players reset #pick ca_id',
        'scoreboard players operation #pick ca_id = @n[tag=ca_model,distance=..12] ca_id',
        'execute as @e[tag=ca_model,distance=..24] if score @s ca_id = #pick ca_id run tag @s add ca_last'])
    write(root, 'data/ca/function/remove.mcfunction', ['function ca:pick', 'tag @e[tag=ca_last] remove ca_model', 'kill @e[tag=ca_last]'])
    for way, step in MOVES.items():
        write(root, f'data/ca/function/{way}.mcfunction', [f'execute as @e[tag=ca_last] at @s run tp @s {step}'])
    names = {'weapon': [], 'munition': [], 'crew': []}
    for group, entries in pv.ASSEMBLIES.items():
        space = 'munition' if group == 'munitions' else 'weapon'
        for e in entries:
            name = slug(e[0])
            assert name not in names[space], name
            names[space].append(name)
            placer(root, space, name, assembly(tuple(e) + (None,) * (4 - len(e)) + ((0,) if len(e) < 5 else ())))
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
