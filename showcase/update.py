"""Brings a showcase world someone is already building in up to date, without touching what they built.

python3 showcase/update.py <repository at the first version> <repository at the second version> <folder to write the data pack to>

The result is the current data pack plus /function ca:update. The world can be at either version: the second one tagged
its showcase models, so the update looks for those tags and picks the matching set of changes. It changes a block only
where the block that version put there is still in place. Chunks that were plain grass then are changed only if they still are. Showcase models are
swapped by their own ids, and weapons the owner placed get their new size.
"""
import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(os.path.dirname(HERE), 'tools')]
GROUND = '#ca:ground'             # grass turns to dirt under a stand, so either counts as untouched
PART = 9000                       # commands in one function; Minecraft stops a function after 65,536
SKY = 200                         # empty air to compare untouched land with

DUMP = '''
import json, sys
sys.path[:0] = [sys.argv[1] + '/showcase', sys.argv[1] + '/tools']
import make_world, datapack, preview as pv
from world import parse
w, _ = make_world.build()
full = lambda s: [parse(s)[0], dict(w.registry[parse(s)[0]][1], **parse(s)[1])]
plain = lambda v: {k: plain(x) for k, x in v.items()} if isinstance(v, dict) else [plain(x) for x in v] if isinstance(v, list) else getattr(v, 'value', v)
placed = []
for group, items in pv.ASSEMBLIES.items():
    for e in items:
        e = tuple(e) + (None,) * (4 - len(e)) + ((0,) if len(e) < 5 else ())
        parts = datapack.assembly(e)
        placed.append(['munition' if group == 'munitions' else 'weapon', datapack.slug(e[0]), parts[0][0], parts[-1][0], float(parts[0][1][1])])
json.dump({'blocks': [[*p, *full(s)] for p, s in w.blocks.items()], 'extra': [[*p, plain(v)] for p, v in w.extra.items()],
           'uuids': [list(e['UUID'].value) for e in w.entities], 'placed': placed}, sys.stdout)
'''


def old_world(repo):
    out = subprocess.run([sys.executable, '-c', DUMP, repo], capture_output=True, text=True)
    if out.returncode:
        raise SystemExit(out.stderr)
    return json.loads(out.stdout)


def uuid_text(parts):
    h = ''.join(f'{p & 0xFFFFFFFF:08x}' for p in parts)
    return f'{h[:8]}-{h[8:12]}-{h[12:16]}-{h[16:20]}-{h[20:]}'


def state_text(name, props):
    return name + ('[' + ','.join(f'{k}={v}' for k, v in sorted(props.items())) + ']' if props else '')


def fills(edits):
    """Joins neighbouring edits that swap the same block for the same block. edits: {(x, y, z): (old name, new state)}."""
    out, done = [], set()
    for p in sorted(edits, key=lambda p: (p[1], p[2], p[0])):
        if p in done:
            continue
        x, y, z = p
        x1 = x
        while edits.get((x1 + 1, y, z)) == edits[p] and (x1 + 1, y, z) not in done:
            x1 += 1
        z1 = z
        while all(edits.get((k, y, z1 + 1)) == edits[p] and (k, y, z1 + 1) not in done for k in range(x, x1 + 1)):
            z1 += 1
        done |= {(a, y, b) for a in range(x, x1 + 1) for b in range(z, z1 + 1)}
        old, new = edits[p]
        out.append(f'fill {x} {y} {z} {x1} {y} {z1} {new} replace {old} strict')
    return out


def stages_for(before, w, folder, code):
    """Writes everything that takes one older version to the current one, as functions under ca:update/<code>/.
    Returns (the functions in order, the chunks they touch)."""
    import datapack
    from datapack import snbt, write
    from world import parse

    flat = {}
    old = {(x, y, z): (name, props) for x, y, z, name, props in before['blocks']}
    old_extra = {tuple(e[:3]): e[3] for e in before['extra']}

    def ground(p):
        if p[1] not in flat:
            s = w.get(1 << 28, p[1], 0)
            flat[p[1]] = (parse(s)[0], dict(w.registry[parse(s)[0]][1], **parse(s)[1]))
        return flat[p[1]]

    def full(s):
        name, props = parse(s)
        return name, dict(w.registry[name][1], **props)

    def plain(v):
        return {k: plain(x) for k, x in v.items()} if isinstance(v, dict) else [plain(x) for x in v] if isinstance(v, list) else getattr(v, 'value', v)

    built_on = {(x >> 4, z >> 4) for x, _, z in old}
    edits, signs, land = {}, [], {}
    for p in set(old) | set(w.blocks):
        a = old.get(p) or ground(p)
        b = full(w.blocks[p]) if p in w.blocks else ground(p)
        text = w.extra.get(p)
        if a == b and (text is None or plain(text) == old_extra.get(p)):
            continue
        chunk = (p[0] >> 4, p[2] >> 4)
        fresh = chunk not in built_on
        was = GROUND if a[0] == 'grass_block' else a[0]
        if text is None:
            (land.setdefault(chunk, ({}, []))[0] if fresh else edits)[p] = (was, state_text(*b))
            continue
        at, sign = f'{p[0]} {p[1]} {p[2]}', state_text(*b) + snbt({k: v for k, v in text.items() if k != 'id'})
        lines = [f'execute if block {at} {was} run setblock {at} {sign} strict']
        if a[0] == b[0]:                                              # the same kind of sign with other words
            lines = [f'execute if block {at} {a[0]} run setblock {at} air strict', f'execute if block {at} air run setblock {at} {sign} strict']
        (land.setdefault(chunk, ({}, []))[1] if fresh else signs).extend(lines)

    commands = fills(edits) + signs
    base, call = f'data/ca/function/update/{code}/', f'ca:update/{code}/'
    stages = []
    for i in range(0, len(commands), PART):
        write(folder, f'{base}blocks_{i // PART + 1}.mcfunction', commands[i:i + PART])
        stages.append(f'{call}blocks_{i // PART + 1}')

    counts, puts = ['scoreboard players set #kept ca_id 0'], []
    for n, ((cx, cz), (swaps, words)) in enumerate(sorted(land.items())):
        x, z = cx * 16, cz * 16
        write(folder, f'{base}land/{n}.mcfunction', fills(swaps) + words)
        same = f'blocks {x} 0 {z} {x + 15} 10 {z + 15} {x} {SKY} {z} all'
        counts.append(f'execute unless {same} run scoreboard players add #kept ca_id 1')     # counted before anything changes
        puts.append(f'execute if {same} run function {call}land/{n}')
    write(folder, f'{base}land.mcfunction', counts + puts)
    stages.append(call + 'land')

    kills = [f'kill {uuid_text(u)}' for u in before['uuids']]
    write(folder, f'{base}models.mcfunction', ['kill @e[tag=ca_show]'] + kills + ['function ca:update/models'])
    stages.append(call + 'models')

    # weapons the owner placed: put down again at their new size and shape
    now = {(s, n): parts for s, n, parts in datapack.entries()}
    olds = f'@e[type=item_display,tag=ca_model,tag=!{datapack.SIZES}]'
    wants = lambda mid: 'if data entity @s item.components{"minecraft:item_model":"combinedarms:%s"}' % mid
    placed, gone = ['# Gives weapons placed with an older version their new size and shape.'], []
    for space, name, root, key, lift in sorted(before['placed'], key=lambda e: e[2] == e[3]):      # pairs first
        if (space, name) not in now:                                   # tank turrets: the gun stays, the turret goes
            placed.append(f'execute as {olds} {wants(root)} run kill @s')
            if key != root:
                placed.append(f'execute as {olds} {wants(key)} run tag @s add {datapack.SIZES}')
            gone.append((space, name))
            continue
        placed.append(f'execute as {olds} {wants(key)} run function {call}placed/{space}/{name}')
        write(folder, f'{base}placed/{space}/{name}.mcfunction', [
            'scoreboard players operation #group ca_id = @s ca_id',
            'tag @e[tag=ca_last] remove ca_last',
            f'execute as {olds} if score @s ca_id = #group ca_id {wants(root)} at @s positioned ~ ~{-lift:.4f} ~ run function ca:put/{space}/{name}',
            'scoreboard players operation @e[tag=ca_last] ca_id = #group ca_id',
            f'execute if entity @e[tag=ca_last] as {olds} if score @s ca_id = #group ca_id run kill @s'])
    write(folder, f'{base}placed.mcfunction', placed)
    stages.append(call + 'placed')
    for space, name in gone:                                           # an older data pack may still offer these
        write(folder, f'data/{space}/function/{name}.mcfunction', [
            'tellraw @s ' + json.dumps({'text': 'Tank turrets are built from blocks now. The guns are weapon:120_mm_tank_gun and others: type /function weapon: and press Tab.', 'color': 'yellow'})])
    write(folder, f'{base}go.mcfunction', [f'schedule function {s} {i * 4 + 1}t' for i, s in enumerate(stages)] + [f'schedule function ca:update/done {len(stages) * 4 + 20}t'])
    print(f'{code}: {len(edits)} blocks in {len(commands)} commands, {len(land)} fresh chunks, {len(kills)} models out, {len(placed) - 1} placed weapons to look for, {len(gone)} gone')
    return {(p[0] >> 4, p[2] >> 4) for p in edits} | set(land) | built_on


def main(first, second, folder):
    import datapack
    import make_world
    from datapack import snbt, write

    w, _ = make_world.build()
    shutil.rmtree(folder, ignore_errors=True)
    datapack.build(folder)
    base = 'data/ca/function/'
    write(folder, 'data/ca/tags/block/ground.json', [json.dumps({'values': ['minecraft:grass_block', 'minecraft:dirt']})])
    chunks = stages_for(old_world(first), w, folder, 'a') | stages_for(old_world(second), w, folder, 'b')

    summons = []
    for e in w.entities:
        x, y, z = (round(v.value, 4) for v in e['Pos'])
        data = {k: v for k, v in e.items() if k not in ('id', 'Pos', 'Motion', 'UUID')}
        summons.append(f"summon {e['id']} {x:g} {y:g} {z:g} {snbt(data)}")
    write(folder, f'{base}update/models.mcfunction', summons)

    x0, x1 = min(c[0] for c in chunks), max(c[0] for c in chunks)
    z0, z1 = min(c[1] for c in chunks), max(c[1] for c in chunks)
    boxes = [(x, z, min(x + 14, x1), min(z + 14, z1)) for x in range(x0, x1 + 1, 15) for z in range(z0, z1 + 1, 15)]
    boxes = [b for b in boxes if any(b[0] <= cx <= b[2] and b[1] <= cz <= b[3] for cx, cz in chunks)]
    area = [f'{a * 16} {b * 16} {c * 16} {d * 16}' for a, b, c, d in boxes]
    say = lambda words, colour='aqua': 'tellraw @a ' + json.dumps({'text': words, 'color': colour})
    write(folder, f'{base}update.mcfunction', ['# Brings the showcase up to date. Your own builds stay as they are.', 'scoreboard players set #updated ca_id 0',
                                              say('Updating the showcase. This takes about a minute...')]
          + ['forceload add ' + a for a in area] + ['schedule function ca:update/wait 40t'])
    write(folder, f'{base}update/wait.mcfunction', ['scoreboard players set #ready ca_id 1']
          + [f'execute unless loaded {cx * 16} 0 {cz * 16} run scoreboard players set #ready ca_id 0' for cx, cz in sorted(chunks)]
          + ['execute if score #ready ca_id matches 0 run schedule function ca:update/wait 20t', 'execute if score #ready ca_id matches 1 run function ca:update/go'])
    write(folder, f'{base}update/go.mcfunction', ['# The second version tagged its showcase models; the first one did not.',
                                                 'execute if entity @e[tag=ca_show] run return run function ca:update/b/go', 'function ca:update/a/go'])
    write(folder, f'{base}update/done.mcfunction', ['forceload remove ' + a for a in area] + [
        'execute if score #kept ca_id matches 1.. run ' + say('You had built where some new stands go, so those stands were left out.', 'yellow'),
        'scoreboard players set #updated ca_id 3',
        say('The showcase is up to date. From spawn, follow the road right for the new weapons, hangar and medical bay. The new ship blocks are to the left, past the camouflage.', 'green')])
    print(f'{len(summons)} models in, {len(chunks)} chunks')


if __name__ == '__main__':
    main(*sys.argv[1:4])
