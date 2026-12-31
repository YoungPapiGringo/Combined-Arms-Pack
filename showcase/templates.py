"""Turns the buildings into structure templates, with the commands that put them down.

/function build:<name>     shows an outline of the building in front of you, and its size
/function build:yes        builds it there
/function build:no         takes the outline away
/function build:menu       a list to click on

A building faces you when it's put down. Its box is emptied first; ground below it is only dug where the building needs it.
Templates are cut into pieces of 48 by 48 blocks, so the game never has to place a whole dock in one go.
"""
import gzip
import json
import math
import os

import buildings
import tags as nbt
from datapack import SIDES, SIZES, snbt, write
from world import CHUNK_VERSION, parse, transformation

PIECE = 48
AHEAD = 3                                   # the front of the building is this far in front of you
FACES = (('north', 'none'), ('east', 'clockwise_90'), ('south', '180'), ('west', 'counterclockwise_90'))
MARK = 'ca_b4'                              # buildings that belong to the showcase
YELLOW, AQUA, GREEN = 'yellow', 'aqua', 'green'


def drawn(base):
    """{name: plan} of every building, joined up and ready."""
    out = {}
    for name, *_ in buildings.ALL:
        out[name] = plan = buildings.make(name, base)
        for (x, y, z), state in list(plan.blocks.items()):             # grass turns to dirt under a solid block, so it starts out that way
            if state == 'grass_block' and plan.solid(plan.blocks.get((x, y + 1, z), 'air')):
                plan.blocks[(x, y, z)] = 'dirt'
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


def caret(plan, x, y, z):
    """A block of the plan, seen from where the player stood."""
    return f'^{plan.wide // 2 - x} ^{y} ^{plan.long - 1 - z + AHEAD}'


def say(words, colour=AQUA, who='@s'):
    return f'tellraw {who} ' + json.dumps({'text': words, 'color': colour})


def button(words, command, hint, colour):
    return {'text': words, 'color': colour, 'bold': True, 'click_event': {'action': 'run_command', 'command': command}, 'hover_event': {'action': 'show_text', 'value': hint}}


def load_area(plan, face):
    """Chunk boxes round a building put down facing a way, as offsets from the player: [(x0, z0, x1, z1)] in blocks, at most 256 chunks each.
    A template checks its unturned size for loaded chunks, so the area reaches a piece further than the building."""
    side, near, far = plan.wide // 2 + PIECE, -PIECE, plan.long + AHEAD + PIECE
    x0, z0, x1, z1 = {'north': (-side, -far, side, -near), 'south': (-side, near, side, far), 'east': (near, -side, far, side), 'west': (-far, -side, -near, side)}[face]
    out = []
    for x in range(x0, x1 + 1, 224):
        for z in range(z0, z1 + 1, 224):
            out.append((x, z, min(x + 223, x1), min(z + 223, z1)))
    return out


def ghost(plan):
    """Summons for the outline: a yellow frame, a pane on the ground and the name."""
    _, high = plan.bounds()
    w, d, top = plan.wide, plan.long, max(high, 3) + 1                # a runway still gets a box you can see
    x0, z0 = -(w // 2) - 0.5, -(d + AHEAD - 1) - 0.5
    bars = []
    for y in (0.0, top - 0.25):
        for z in (z0, z0 + d - 0.25):
            bars.append(((x0, y, z), (w, 0.25, 0.25)))
        for x in (x0, x0 + w - 0.25):
            bars.append(((x, y, z0), (0.25, 0.25, d)))
    for x in (x0, x0 + w - 0.25):
        for z in (z0, z0 + d - 0.25):
            bars.append(((x, 0.0, z), (0.25, top, 0.25)))
    out = []
    for block, at, size in [('yellow_concrete', *b) for b in bars] + [('yellow_stained_glass', (x0, 0.02, z0), (w, 0.02, d))]:
        out.append('summon block_display ~ ~ ~ ' + snbt({'Tags': ['ca_ghost'], 'block_state': {'Name': 'minecraft:' + block}, 'view_range': nbt.single(8), 'brightness': {'sky': nbt.integer(15), 'block': nbt.integer(15)},
                                                        'transformation': transformation(translation=at, scale=size)}))
    return out


def export(root, plans):
    """Writes the templates and their commands into the data pack. Returns the names."""
    folder = os.path.join(root, 'data', 'ca', 'structure', 'build')
    os.makedirs(folder, exist_ok=True)
    parts = {}
    groups = 0
    title = {name: words for name, words, *_ in buildings.ALL}
    for name, plan in plans.items():
        low, high = plan.bounds()
        groups = max(groups, plan.groups)
        parts[name] = []
        for i, (x, z, size, data) in enumerate(pieces(plan)):
            with open(os.path.join(folder, f'{name}_{i + 1}.nbt'), 'wb') as f:
                f.write(gzip.compress(nbt.dump(data), 6, mtime=0))
            parts[name].append((x, z, size))
        size = f'{plan.wide} wide, {plan.long} long' + (f', {high + 1} high' if high > 0 else '') + (f', {-low - 1} deep' if low < -2 else '')
        write(root, f'data/build/function/{name}.mcfunction', [
            f'# {title[name]}: {size}. Shows its outline in front of you.', 'function ca:build/clear',
            *(f'execute if entity @s[y_rotation={r}] align xyz positioned ~0.5 ~ ~0.5 rotated {yaw} 0 run function ca:build/show/{name}' for r, yaw in SIDES),
            'tellraw @s ' + json.dumps([{'text': f'{title[name]}: {size}. ', 'color': AQUA}, button('[Build it here]', '/function build:yes', 'Or type /function build:yes', GREEN), ' ', button('[Cancel]', '/function build:no', 'Or type /function build:no', 'red')])])
        write(root, f'data/ca/function/build/show/{name}.mcfunction', [
            f'summon marker ~ ~ ~ {{Tags:["ca_site"],data:{{name:"{name}"}}}}', 'execute as @e[type=marker,tag=ca_site] run function ca:build/face'] + ghost(plan) + [
            f'execute positioned ^ ^3 ^2 run summon text_display ~ ~ ~ ' + snbt({'Tags': ['ca_ghost', 'ca_words'], 'billboard': 'center', 'text': {'text': f'{title[name]}\n{plan.wide} x {plan.long}', 'color': 'yellow'}, 'background': nbt.integer(0x60000000)}),
            'execute as @e[tag=ca_ghost,tag=!ca_words] run tp @s ~ ~ ~ ~180 0'])
        points = lambda area: [(x, z) for x0, z0, x1, z1 in area for x in (*range(x0, x1, 16), x1) for z in (*range(z0, z1, 16), z1)]
        write(root, f'data/ca/function/build/load/{name}.mcfunction', [f'execute if entity @s[tag=ca_{face}] run forceload add ~{a} ~{b} ~{c} ~{d}' for face, _ in FACES for a, b, c, d in load_area(plan, face)])
        write(root, f'data/ca/function/build/free/{name}.mcfunction', [f'execute if entity @s[tag=ca_{face}] run forceload remove ~{a} ~{b} ~{c} ~{d}' for face, _ in FACES for a, b, c, d in load_area(plan, face)])
        write(root, f'data/ca/function/build/check/{name}.mcfunction', ['scoreboard players set #ready ca_id 1'] + [
            f'execute if entity @s[tag=ca_{face}] run function ca:build/check/{name}_{face}' for face, _ in FACES])
        for face, _ in FACES:
            write(root, f'data/ca/function/build/check/{name}_{face}.mcfunction', [f'execute unless loaded ~{x} ~ ~{z} run return run scoreboard players set #ready ca_id 0' for x, z in points(load_area(plan, face))])
        lines = []
        roof = max(high, 3)
        step = 32768 // (plan.wide * (roof + 1))                       # empty the box first, 32,768 blocks at a time
        for z in range(0, plan.long, step):
            lines.append(f'fill {caret(plan, 0, 0, z)} {caret(plan, plan.wide - 1, roof, min(z + step, plan.long) - 1)} air strict')
        for face, turn in FACES:
            for i, (x, z, _) in enumerate(parts[name]):
                lines.append(f'execute if entity @s[tag=ca_{face}] positioned {caret(plan, x, low, z)} run place template ca:build/{name}_{i + 1} ~ ~ ~ {turn} none 1 0 strict')
        write(root, f'data/ca/function/build/put/{name}.mcfunction', lines)

    write(root, 'data/ca/function/build/face.mcfunction', ['tp @s ~ ~ ~ ~ 0'] + [
        f'execute if entity @s[y_rotation={r}] run tag @s add ca_{({0: "south", 90: "west", 180: "north", -90: "east"})[yaw]}' for r, yaw in SIDES])
    write(root, 'data/ca/function/build/clear.mcfunction', ['kill @e[tag=ca_ghost]', 'kill @e[type=marker,tag=ca_site,tag=!ca_yes]'])
    write(root, 'data/build/function/no.mcfunction', ['function ca:build/clear', say('Nothing was built.')])
    write(root, 'data/build/function/yes.mcfunction', [
        'execute unless entity @e[type=marker,tag=ca_site,tag=!ca_yes] run return run ' + say('Pick a building first: type /function build: and press Tab.', YELLOW),
        'execute if entity @e[type=marker,tag=ca_yes] run return run ' + say('Still busy with the last one. Try again in a moment.', YELLOW),
        'kill @e[tag=ca_ghost]', 'tag @e[type=marker,tag=ca_site] add ca_yes',
        'execute as @e[type=marker,tag=ca_yes,limit=1] at @s run function ca:build/start with entity @s data', say('Building...'), 'schedule function ca:build/wait 10t'])
    write(root, 'data/ca/function/build/start.mcfunction', ['$function ca:build/load/$(name)'])
    write(root, 'data/ca/function/build/wait.mcfunction', ['execute as @e[type=marker,tag=ca_yes,limit=1] at @s run function ca:build/try with entity @s data'])
    write(root, 'data/ca/function/build/try.mcfunction', [
        '$function ca:build/check/$(name)', 'execute if score #ready ca_id matches 0 run return run schedule function ca:build/wait 10t',
        '$function ca:build/put/$(name)', 'function ca:build/number', '$function ca:build/free/$(name)',
        say('Done. /function ca:remove takes away single models, and WorldEdit can move or cut the blocks.', GREEN, '@a[distance=..400]'), 'kill @s'])
    write(root, 'data/ca/function/build/number.mcfunction', [line for k in range(groups) for line in (
        f'execute if entity @e[tag=ca_new,tag=ca_g{k}] run scoreboard players add #next ca_id 1', f'scoreboard players operation @e[tag=ca_new,tag=ca_g{k}] ca_id = #next ca_id')] + ['tag @e[tag=ca_new] remove ca_new'])
    menu = []
    for group, words in buildings.GROUPS:
        row = [{'text': f'\n{words}: ', 'color': 'gold'}]
        for name, what, g, _ in buildings.ALL:
            if g == group:
                row += [button(f'[{what}]', f'/function build:{name}', f'{plans[name].wide} x {plans[name].long} blocks', AQUA), ' ']
        menu.append('tellraw @s ' + json.dumps(row))
    write(root, 'data/build/function/menu.mcfunction', ['# Every building, to click on. Stand where its front should be, look the way it should go, then click.'] + menu)
    return parts
