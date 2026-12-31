"""Brings a showcase world someone is already building in up to date, without touching what they built.

python3 showcase/update.py <folder to write the data pack to> <repository at the fourth version> <fifth> <sixth>

The result is the current data pack plus /function ca:update. The world can be at any of those versions; the update
finds out which, and works through the world area by area so the server never has to keep much of it loaded.
- Where the older version had built, a block is changed only if the block that version put there is still in place.
- Chunks that were plain grass are changed only if they still are.
- A building goes on its lot only if the whole lot is empty grass.
- A building that left the showcase, moved or looks different now is taken away only if nobody changed it; otherwise it stays.
- Showcase models are swapped, and weapons the owner placed get their new size.
"""
import itertools
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(os.path.dirname(HERE), 'tools')]
VERSION = 7
GROUND = '#ca:ground'             # grass turns to dirt under a stand, so either counts as untouched
PART = 9000                       # commands in one function
TURN = 24000                      # commands in one tick; Minecraft stops a chain after 65,536
ZONE = 14                         # chunks along the side of one area
SKY = 200                         # empty air to compare untouched land with
COPY = 240                        # ground level of the copies that old buildings are compared with
SEEN = 130                        # and of the copy of what stands there now
MOST = 32768                      # blocks one fill can change
CODES = {'d': 4, 'e': 5, 'f': 6}      # the versions it can start from

DIGEST = '''
def digest(plan):
    import hashlib, json
    plain = lambda v: {k: plain(x) for k, x in v.items()} if isinstance(v, dict) else [plain(x) for x in v] if isinstance(v, list) else getattr(v, 'value', v)
    things = sorted(json.dumps(plain({k: v for k, v in e.items() if k not in ('UUID', 'Tags')}), sort_keys=True) for e in plan.entities)
    return hashlib.sha1(json.dumps([sorted([*p, s] for p, s in plan.blocks.items()), sorted([*p, plain(v)] for p, v in plan.extra.items()), things], sort_keys=True).encode()).hexdigest()
'''
exec(DIGEST)

DUMP = DIGEST + '''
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
        placed.append(['munition' if group.startswith('munitions') else 'weapon', datapack.slug(e[0]), parts[0][0], parts[-1][0], float(parts[0][1][1])])
boxes = [dict(name=s['name'], box=s['box'], look=digest(w.plans[s['name']])) for s in getattr(w, 'sites', [])]
from array import array
names, cells = {}, array('i')                                         # the blocks go into a file of their own: x, y, z and the number of the state
for p, s in w.blocks.items():
    cells.extend((*p, names.setdefault(s, len(names))))
with open(sys.argv[2], 'wb') as f:
    cells.tofile(f)
json.dump({'sites': boxes, 'states': [full(s) for s in names], 'extra': [[*p, plain(v)] for p, v in w.extra.items()], 'sizes': getattr(datapack, 'SIZES', None),
           'things': [[e['Pos'][0].value, e['Pos'][2].value] for e in w.entities], 'placed': placed}, sys.stdout)
'''


def old_world(repo):
    """What an older version built: {'sites', 'blocks': {(x, y, z): (name, properties)}, 'extra', ...}."""
    from array import array
    with tempfile.NamedTemporaryFile() as f:
        out = subprocess.run([sys.executable, '-c', DUMP, repo, f.name], capture_output=True, text=True)
        if out.returncode:
            raise SystemExit(out.stderr)
        cells = array('i')
        cells.frombytes(f.read())
    before = json.loads(out.stdout)
    states = [(name, props) for name, props in before.pop('states')]
    same = {n: n for n in set(cells)}                                  # one object per number: millions of blocks share them
    before['blocks'] = {(same[cells[i]], cells[i + 1], same[cells[i + 2]]): states[cells[i + 3]] for i in range(0, len(cells), 4)}
    return before


def state_text(name, props):
    return name + ('[' + ','.join(f'{k}={v}' for k, v in sorted(props.items())) + ']' if props else '')


def tagged(v, key=''):
    """What a sign holds, read back from JSON, as the game stores it."""
    import tags
    if isinstance(v, dict):
        return {k: tagged(x, k) for k, x in v.items()}
    if isinstance(v, list):
        return [tagged(x, key) for x in v]
    return v if not isinstance(v, (int, float)) else tags.byte(v) if key in ('is_waxed', 'has_glowing_text', 'Slot') else tags.integer(v) if isinstance(v, int) else tags.double(v)


class Snapshot:
    """A box of a world as it should be, ground included, that templates.pieces can cut up. lookup(x, y, z) names the block; extra: what its signs say."""

    def __init__(self, w, box, low, high, lookup, extra):
        x0, z0, x1, z1 = box
        self.registry, self.wide, self.long, self.entities = w.registry, x1 - x0 + 1, z1 - z0 + 1, []
        self.extra = {(x - x0, y, z - z0): v for (x, y, z), v in extra.items() if x0 <= x <= x1 and z0 <= z <= z1}
        self.low, self.high = low, high
        self.blocks = {}
        for x in range(x0, x1 + 1):
            for z in range(z0, z1 + 1):
                for y in range(low, high + 1):
                    state = lookup(x, y, z)
                    if state != 'air' or y < 0:                        # a template leaves out what is only air
                        self.blocks[(x - x0, y, z - z0)] = state

    def bounds(self):
        return self.low, self.high


def slices(box, low, high):
    """A box in parts of at most 32,768 blocks."""
    x0, z0, x1, z1 = box
    n = max(1, MOST // ((x1 - x0 + 1) * (high - low + 1)))
    return [(x0, low, z, x1, high, min(z + n - 1, z1)) for z in range(z0, z1 + 1, n)]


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
        while (x1 - x + 1) * (z1 - z + 2) <= MOST and all(edits.get((k, y, z1 + 1)) == edits[p] and (k, y, z1 + 1) not in done for k in range(x, x1 + 1)):
            z1 += 1
        done |= {(a, y, b) for a in range(x, x1 + 1) for b in range(z, z1 + 1)}
        old, new = edits[p]
        out.append(f'fill {x} {y} {z} {x1} {y} {z1} {new} replace {old} strict')
    return out


def say(words, colour='aqua'):
    return 'tellraw @a ' + json.dumps({'text': words, 'color': colour})


class Steps:
    """A list of areas to work through one after the other, as functions that call the next one."""

    def __init__(self, folder, code):
        self.folder, self.at, self.steps, self.chunks = folder, f'update/{code}', [], 0

    def write(self, name, lines):
        from datapack import write
        write(self.folder, f'data/ca/function/{self.at}/{name}.mcfunction', lines)
        return f'ca:{self.at}/{name}'

    def add(self, chunks, functions, again=()):
        """chunks: the area (west, north, east, south), at most 256 chunks. functions: [(name, how many commands)].
        again: functions to repeat before the area is let go, because models can turn up a moment after their chunk."""
        x0, z0, x1, z1 = chunks
        assert (x1 - x0 + 1) * (z1 - z0 + 1) <= 256, chunks
        self.chunks += (x1 - x0 + 1) * (z1 - z0 + 1)
        ticks, load = [[]], 0
        for name, n in functions:
            if load + n > TURN and ticks[-1]:
                ticks.append([])
                load = 0
            ticks[-1].append(name)
            load += n
        self.steps.append((chunks, ticks, again))

    def finish(self):
        """Writes the chain. Returns the function that starts it."""
        n = len(self.steps)
        for i, ((x0, z0, x1, z1), ticks, again) in enumerate(self.steps):
            area = f'{x0 * 16} {z0 * 16} {x1 * 16 + 15} {z1 * 16 + 15}'
            self.write(f's{i}', [f'forceload add {area}', 'title @a actionbar ' + json.dumps({'text': f'Updating the showcase: part {i + 1} of {n}', 'color': 'aqua'}), f'schedule function ca:{self.at}/w{i} 5t'])
            after = f'ca:{self.at}/s{i + 1}' if i + 1 < n else 'ca:update/done'
            wait = 30 if again else 2                                  # a killed crew member needs a second to disappear
            last = [f'schedule function ca:{self.at}/f{i} {wait}t']
            for k in range(len(ticks) - 1, -1, -1):
                last = [f'schedule function {self.write(f"t{i}_{k}", [f"function {f}" for f in ticks[k]] + last)} {20 if again and k == 0 else 2}t']
            self.write(f'w{i}', ['scoreboard players set #ready ca_id 1']
                       + [f'execute unless loaded {cx * 16} 0 {cz * 16} run scoreboard players set #ready ca_id 0' for cx in range(x0, x1 + 1) for cz in range(z0, z1 + 1)]
                       + [f'execute if score #ready ca_id matches 0 run return run schedule function ca:{self.at}/w{i} 10t'] + last)
            self.write(f'f{i}', [f'function {f}' for f in again] + [f'forceload remove {area}', f'schedule function {after} 2t'])
        return f'ca:{self.at}/s0'


def chunks_of(box):
    return tuple(v >> 4 for v in box)


def together(boxes):
    """Joins neighbouring boxes into areas of at most 256 chunks: [(area in chunks, [box])]."""
    out = []
    for box in sorted(boxes, key=lambda b: (b[3], b[0])):
        for one in out:
            a, c = one[0], chunks_of(box)
            both = (min(a[0], c[0]), min(a[1], c[1]), max(a[2], c[2]), max(a[3], c[3]))
            if (both[2] - both[0] + 1) * (both[3] - both[1] + 1) <= 256:
                one[0] = both
                one[1].append(box)
                break
        else:
            out.append([chunks_of(box), [box]])
    return out


def within(box):
    """Selector part for models on a lot, a block wider on every side."""
    x0, z0, x1, z1 = box
    return f'x={x0 - 1},y=-64,z={z0 - 1},dx={x1 - x0 + 2},dy=380,dz={z1 - z0 + 2}'


def leave(steps, w, folder, code, before, old, ground, state_of):
    """Buildings that were on the older version's lots: the ones still there keep their models, the others go if they are as they were built.
    Returns (names that stay, boxes that are dealt with here)."""
    import templates
    now = {s['name']: (list(s['box']), globals()['digest'](w.plans[s['name']])) for s in w.sites}
    stay = [s for s in before['sites'] if now.get(s['name']) == (list(s['box']), s['look'])]
    gone = [s for s in before['sites'] if s not in stay]
    for i, (area, boxes) in enumerate(together([s['box'] for s in stay])):
        f = steps.write(f'stay/{i}', [f'tag @e[tag=ca_site,{within(box)}] add {templates.MARK}' for box in boxes])
        steps.add(area, [(f, len(boxes))], (f,))
    signs = {tuple(e[:3]): tagged(e[3]) for e in before['extra']}
    for s in gone:
        name, box = s['name'], s['box']
        x0, z0, x1, z1 = box
        on = lambda p: x0 <= p[0] <= x1 and z0 <= p[2] <= z1
        ys = [p[1] for p in old if on(p)] + [p[1] for p in w.blocks if on(p) and p not in w.site_cells]
        low, high = min(ys), max(max(ys), 1)
        was = Snapshot(w, box, low, high, lambda x, y, z: state_text(*(old.get((x, y, z)) or ground((x, y, z)))), signs)
        plan = Snapshot(w, box, low, high, lambda x, y, z: state_of((x, y, z)), {p: v for p, v in w.extra.items() if p not in w.site_cells})
        cut = templates.export(folder, {f'{code}_old_{name}': was, f'{code}_new_{name}': plan})
        put = lambda kind, y: [f'place template ca:lot/{code}_{kind}_{name}_{i + 1} {x0 + a} {y + low} {z0 + c} none none 1 0 strict' for i, (a, c, _) in enumerate(cut[f'{code}_{kind}_{name}'])]
        parts = slices(box, low, high)
        # What changes by itself doesn't count: detectors follow the sun, copper ages, grass spreads. Both copies get one kind of each.
        alike = [f'{b} replace {t} strict' for b, t in (('daylight_detector', 'daylight_detector'), ('copper_block', '#ca:copper'), ('dirt', GROUND))]
        lines = [f'scoreboard players set #leave_{name} ca_id 1'] + put('old', COPY)
        for a, y0, c, d, y1, e in parts:
            lines.append(f'clone {a} {y0} {c} {d} {y1} {e} {a} {y0 + SEEN} {c} strict')
            lines += [f'fill {a} {y0 + up} {c} {d} {y1 + up} {e} {how}' for up in (SEEN, COPY) for how in alike]
            lines.append(f'execute unless blocks {a} {y0 + SEEN} {c} {d} {y1 + SEEN} {e} {a} {y0 + COPY} {c} all run scoreboard players set #leave_{name} ca_id 0')
            lines += [f'fill {a} {y0 + up} {c} {d} {y1 + up} {e} air strict' for up in (SEEN, COPY)]
        lines.append(f'execute if score #leave_{name} ca_id matches 0 run return run scoreboard players add #altered ca_id 1')
        lines += [f'fill {a} {max(0, y0)} {c} {d} {y1} {e} air strict' for a, y0, c, d, y1, e in parts] + put('new', 0)
        f = steps.write(f'leave/{name}', lines)
        g = steps.write(f'leave/{name}_models', [f'execute if score #leave_{name} ca_id matches 0 run tag @e[tag=ca_site,{within(box)}] add {templates.MARK}',
                                                 f'execute if score #leave_{name} ca_id matches 1 run kill @e[tag=ca_site,tag=!{templates.MARK},{within(box)}]'])
        steps.add(chunks_of(box), [(f, 2000), (g, 2)], (g,))
    return [s['name'] for s in stay], [s['box'] for s in gone]


def steps_for(before, w, folder, code, placing):
    """Writes everything that takes one older version to the current one. Returns the function that starts it."""
    import datapack
    from datapack import snbt
    from templates import MARK
    from world import parse

    steps = Steps(folder, code)
    flat = {}
    old = before['blocks']
    old_extra = {tuple(e[:3]): e[3] for e in before['extra']}

    def ground(p):
        if p[1] not in flat:
            s = w.get(1 << 28, p[1], 0)
            flat[p[1]] = (parse(s)[0], dict(w.registry[parse(s)[0]][1], **parse(s)[1]))
        return flat[p[1]]

    known = {}

    def full(s):
        if s not in known:
            name, props = parse(s)
            known[s] = (name, dict(w.registry[name][1], **props))
        return known[s]

    def plain(v):
        return {k: plain(x) for k, x in v.items()} if isinstance(v, dict) else [plain(x) for x in v] if isinstance(v, list) else getattr(v, 'value', v)

    zone = lambda cx, cz: (cx // ZONE, cz // ZONE)
    built_on = {(x >> 4, z >> 4) for x, _, z in old}
    zones = {}                                                         # zone -> {'edits', 'signs', 'land', 'kills', 'models', 'chunks'}

    def spot(cx, cz):
        a = zones.setdefault(zone(cx, cz), {'edits': {}, 'signs': [], 'land': {}, 'models': [], 'chunks': set()})
        a['chunks'].add((cx, cz))
        return a

    def state_of(p):
        """The current world's block, without the buildings."""
        s = w.under.get(p) if p in w.site_cells else w.blocks.get(p)
        return s if s is not None else state_text(*ground(p))

    stay, done = leave(steps, w, folder, code, before, old, ground, state_of)
    dealt = {(x, z) for x0, z0, x1, z1 in done for x in range(x0, x1 + 1) for z in range(z0, z1 + 1)}
    placing = [q for q in placing if q[2] not in stay]

    def soil(x, z):
        """Whether the top of the ground is grass or dirt here when the buildings are put down."""
        p = (x, -1, z)
        if (x, z) in dealt:
            name = parse(state_of(p))[0]
        elif p in w.site_cells:                                        # nothing changes here until the building comes
            name = (old.get(p) or ground(p))[0]
        else:
            name = parse(w.blocks[p])[0] if p in w.blocks else ground(p)[0]
        return name in ('grass_block', 'dirt')
    boxes = {s['name']: s['box'] for s in w.sites}
    wanted = []
    for _, _, name in placing:
        x0, z0, x1, z1 = boxes[name]
        wanted.append(f'scoreboard players set #want_{name} ca_id {sum(soil(x, z) for x in range(x0, x1 + 1) for z in range(z0, z1 + 1))}')
    changed = 0
    for p in itertools.chain(old, (p for p in w.blocks if p not in old)):
        if p in w.site_cells or (p[0], p[2]) in dealt:                 # belongs to a building: its template brings it
            continue
        a = old.get(p) or ground(p)
        b = full(w.blocks[p]) if p in w.blocks else ground(p)
        text = w.extra.get(p)
        if a == b and (text is None or plain(text) == old_extra.get(p)):
            continue
        changed += 1
        chunk = (p[0] >> 4, p[2] >> 4)
        here = spot(*chunk)
        edits, signs = here['land'].setdefault(chunk, ({}, [])) if chunk not in built_on else (here['edits'], here['signs'])
        was = GROUND if a[0] == 'grass_block' else a[0]
        if text is None:
            edits[p] = (was, state_text(*b))
            continue
        at, sign = f'{p[0]} {p[1]} {p[2]}', state_text(*b) + snbt({k: v for k, v in text.items() if k != 'id'})
        if a[0] == b[0]:                                               # the same kind of sign with other words
            signs += [f'execute if block {at} {a[0]} run setblock {at} air strict', f'execute if block {at} air run setblock {at} {sign} strict']
        else:
            signs.append(f'execute if block {at} {was} run setblock {at} {sign} strict')

    for x, z in before['things']:                                      # its models go: every area they stand in gets a visit
        spot(int(x // 16), int(z // 16))
    for e in w.entities:
        if 'ca_site' in e['Tags']:
            continue
        x, y, z = (round(v.value, 4) for v in e['Pos'])
        data = {k: v for k, v in e.items() if k not in ('id', 'Pos', 'Motion', 'UUID')}
        spot(int(x // 16), int(z // 16))['models'].append(f"summon {e['id']} {x:g} {y:g} {z:g} {snbt(data)}")

    # weapons the owner placed: put down again at their new size and shape, or taken away if the pack no longer has them
    now = {(s, n) for s, n, _ in datapack.entries()}
    wants = lambda mid: 'if data entity @s item.components{"minecraft:item_model":"combinedarms:%s"}' % mid
    olds = f'@e[type=item_display,tag=ca_model,tag=!{datapack.SIZES}]'
    everyone = '@e[type=item_display,tag=ca_model]'
    placed, gone = ['# Gives weapons placed with an older version their new size and shape.'], []
    for space, name, root, key, lift in sorted(before['placed'], key=lambda e: e[2] == e[3]):          # pairs first
        if (space, name) not in now:                                   # a tank turret goes, its gun stays
            placed.append(f'execute as {everyone} {wants(root)} run kill @s')
            if key != root:
                placed.append(f'execute as {everyone} {wants(key)} run tag @s add {datapack.SIZES}')
            gone.append((space, name))
        elif before['sizes'] != datapack.SIZES:
            placed.append(f'execute as {olds} {wants(key)} run function ca:{steps.at}/placed/{space}/{name}')
            steps.write(f'placed/{space}/{name}', [
                'scoreboard players operation #group ca_id = @s ca_id',
                'tag @e[tag=ca_last] remove ca_last',
                f'execute as {olds} if score @s ca_id = #group ca_id {wants(root)} at @s positioned ~ ~{-lift:.4f} ~ run function ca:put/{space}/{name}',
                'scoreboard players operation @e[tag=ca_last] ca_id = #group ca_id',
                f'execute if entity @e[tag=ca_last] as {olds} if score @s ca_id = #group ca_id run kill @s'])
    fix = (steps.write('placed', placed), len(placed))
    for space, name in gone:                                           # an older data pack may still offer these
        why = 'Tank turrets are built from blocks now. The guns are weapon:120_mm_tank_gun and others: type /function weapon: and press Tab.' if 'turret' in name else 'The landing craft and the hovercraft are gone. Vehicles are yours to build.' if name in ('landing_craft', 'hovercraft') else 'That model left the pack: it is easy to build from blocks.'
        datapack.write(folder, f'data/{space}/function/{name}.mcfunction', ['tellraw @s ' + json.dumps({'text': why, 'color': 'yellow'})])

    total = 0
    for k, (key, a) in enumerate(sorted(zones.items(), key=lambda kv: (abs(kv[0][0]) + abs(kv[0][1]), kv[0]))):
        todo = []
        commands = fills(a['edits']) + a['signs']
        for i in range(0, len(commands), PART):
            todo.append((steps.write(f'z{k}/blocks_{i // PART + 1}', commands[i:i + PART]), len(commands[i:i + PART])))
        counts, puts, size = [], [], 0
        for n, ((cx, cz), (swaps, words)) in enumerate(sorted(a['land'].items())):
            x, z = cx * 16, cz * 16
            lines = fills(swaps) + words
            size += len(lines) + 2
            f = steps.write(f'z{k}/land/{n}', lines)
            same = f'blocks {x} 0 {z} {x + 15} 10 {z + 15} {x} {SKY} {z} all'
            counts.append(f'execute unless {same} run scoreboard players add #kept ca_id 1')         # counted before anything changes
            puts.append(f'execute if {same} run function {f}')
        if counts:
            todo.append((steps.write(f'z{k}/land', counts + puts), size))
        x0, z0 = key[0] * ZONE * 16, key[1] * ZONE * 16
        side = ZONE * 16                                               # one block over the edge: a model right on a border counts for neither side
        kills = [f'kill @e[tag=ca_show,tag=!ca_site,tag=!{MARK},x={x0 - 1},y=-64,z={z0 - 1},dx={side},dy=380,dz={side}]']
        out = (steps.write(f'z{k}/kills', kills), len(kills))
        todo += [out, fix]
        if a['models']:
            todo.append((steps.write(f'z{k}/models', a['models']), len(a['models'])))
        total += sum(n for _, n in todo)
        xs, zs = [c[0] for c in a['chunks']], [c[1] for c in a['chunks']]
        steps.add((min(xs), min(zs), max(xs), max(zs)), todo, (out[0], fix[0]))
    for area, name, _ in placing:
        steps.add(area, [(name, 100)])
    print(f'{code}: {changed} blocks changed in {len(zones)} areas, {total} commands, {len(placing)} buildings, {steps.chunks} chunks loaded in turn, {len(gone)} weapons gone')
    return steps.write('start', wanted + [f'function {steps.finish()}'])


def buildings(w, folder, parts):
    """The functions that put each building on its lot if the lot is empty. Returns [(area in chunks, function)]."""
    from datapack import write
    from park import SHORE
    from templates import MARK
    out, afloat = [], {name for name, *_ in SHORE}
    write(folder, 'data/ca/function/update/keep.mcfunction', ['tag @s add ca_show', f'tag @s add {MARK}', 'tag @s add ca_site', 'tag @s remove ca_model', 'tag @s remove ca_new'])
    for site in w.sites:
        x0, z0, x1, z1 = site['box']
        lines = ['scoreboard players set #empty ca_id 1']
        for x in range(x0, x1 + 1, 16):
            for z in range(z0, z1 + 1, 16):
                a, b = min(x + 15, x1), min(z + 15, z1)
                lines.append(f'execute unless blocks {x} 0 {z} {a} 24 {b} {x} {SKY} {z} all run scoreboard players set #empty ca_id 0')
        # and the ground: as much grass as there should be by now, or someone laid a floor (steps_for counts it)
        lines += [f'execute store result score #soil ca_id run clone {x0} -1 {z0} {x1} -1 {z1} {x0} {SKY} {z0} filtered {GROUND}', f'fill {x0} {SKY} {z0} {x1} {SKY} {z1} air strict',
                  f'execute unless score #soil ca_id = #want_{site["name"]} ca_id run scoreboard players set #empty ca_id 0',
                  'execute if score #empty ca_id matches 0 run return run scoreboard players add #lots ca_id 1']
        far = [x0, z0, x1, z1]
        if site['name'] not in afloat:                                 # a basin that was here: stairs set down in water would hold it and flood the dock
            lines += [f'fill {a} {y0} {c} {d} {y1} {e} stone replace water strict' for a, y0, c, d, y1, e in slices(site['box'], min(-1, w.plans[site['name']].bounds()[0]), -1)]
        for name, x, y, z, turn in site['parts']:
            plan = w.plans[name]
            low = plan.bounds()[0]
            for i, (px, pz, size) in enumerate(parts[name]):
                if turn:
                    a, b, how = x + plan.wide - 1 - px, z + plan.long - 1 - pz, '180'
                else:
                    a, b, how = x + px, z + pz, 'none'
                far = [min(far[0], a), min(far[1], b), max(far[2], a + size[0]), max(far[3], b + size[2])]     # the game wants this much loaded
                lines.append(f'place template ca:lot/{name}_{i + 1} {a} {y + low} {b} {how} none 1 0 strict')
        lines.append('execute as @e[tag=ca_new] run function ca:update/keep')
        write(folder, f'data/ca/function/update/lot/{site["name"]}.mcfunction', lines)
        out.append((tuple(v >> 4 for v in far), f'ca:update/lot/{site["name"]}', site['name']))
    return out


def main(folder, *repos):
    import datapack
    import make_world
    import templates
    from datapack import write

    w, _ = make_world.build()
    shutil.rmtree(folder, ignore_errors=True)
    datapack.build(folder, w.places)
    with open(os.path.join(folder, 'pack.mcmeta')) as f:
        meta = json.load(f)
    meta['filter'] = {'block': [{'namespace': '^(build|go)$'}, {'namespace': '^ca$', 'path': '^(function|structure)/build/.*'}]}       # the build commands and the places to go of the older pack in the world
    write(folder, 'pack.mcmeta', [json.dumps(meta, indent=2)])
    parts = templates.export(folder, w.plans)
    placing = buildings(w, folder, parts)
    write(folder, 'data/ca/tags/block/ground.json', [json.dumps({'values': ['minecraft:grass_block', 'minecraft:dirt']})])
    copper = [n for n in w.registry if ('copper' in n or n.endswith('lightning_rod')) and not n.startswith('waxed_') and not n.endswith('_ore') and 'torch' not in n and not n.startswith('raw_')]
    write(folder, 'data/ca/tags/block/copper.json', [json.dumps({'values': ['minecraft:' + n for n in sorted(copper)]})])
    starts = {code: steps_for(old_world(repo), w, folder, code, placing) for code, repo in zip(CODES, repos)}

    look = '-32 -32 31 31', '288 -112 399 -1'                          # enough to tell the versions apart
    road = ('0 -1 0', '0 -1 -10', '20 -1 15', '60 -1 -10', '100 -1 15')
    write(folder, 'data/ca/function/update.mcfunction', [
        '# Brings the showcase up to date. Your own builds stay as they are.',
        'execute unless dimension minecraft:overworld run return run ' + say('Go to the overworld of the showcase world first.', 'yellow'),
        'scoreboard players set #here ca_id 0'] + [f'execute if block {p} {make_world.ASPHALT} run scoreboard players set #here ca_id 1' for p in road] + [
        'execute unless block 0 -62 0 stone run scoreboard players set #here ca_id 0',
        'execute if score #here ca_id matches 0 run return run ' + say('This is not the showcase world, or you are too far from its spawn. Nothing was changed. Try again near the spawn.', 'yellow'),
        f'execute if score #updated ca_id matches {VERSION} run return run ' + say('The showcase is already up to date.', 'green'),
        'scoreboard players set #kept ca_id 0', 'scoreboard players set #lots ca_id 0', 'scoreboard players set #altered ca_id 0',
        say('Updating the showcase. This takes a few minutes; you can keep walking around. It says so when it is done.')]
        + [f'forceload add {a}' for a in look] + ['schedule function ca:update/look 40t'])
    write(folder, 'data/ca/function/update/look.mcfunction', ['scoreboard players set #ready ca_id 1']
          + [f'execute unless loaded {x} 0 {z} run scoreboard players set #ready ca_id 0' for x0, z0, x1, z1 in (map(int, a.split()) for a in look) for x in range(x0, x1, 16) for z in range(z0, z1, 16)]
          + ['execute if score #ready ca_id matches 0 run return run schedule function ca:update/look 20t', 'function ca:update/which']
          + [f'forceload remove {a}' for a in look] + ['function ca:update/go'])
    write(folder, 'data/ca/function/update/which.mcfunction', [
        '# Every version since the fourth marks its models.', 'scoreboard players set #from ca_id 0']
        + [f'execute if entity @e[tag=ca_b{n}] run scoreboard players set #from ca_id {n}' for n in CODES.values()] + [
        f'execute if entity @e[tag={templates.MARK}] run scoreboard players set #from ca_id {VERSION}'])
    write(folder, 'data/ca/function/update/go.mcfunction', [
        f'execute if score #from ca_id matches {VERSION} run return run ' + say('The showcase is already up to date.', 'green')]
        + [f'execute if score #from ca_id matches {n} run return run function {starts[c]}' for c, n in CODES.items()]
        + [say('This world is older than December 31. Start from the new world file, or run an earlier update first. Nothing was changed.', 'yellow')])
    write(folder, 'data/ca/function/update/done.mcfunction', [
        'execute if score #kept ca_id matches 1.. run ' + say('You had built where some new stands go, so those stands were left out.', 'yellow'),
        'execute if score #lots ca_id matches 1.. run ' + say('You had built where some new buildings go, so those were left out. Your builds are untouched.', 'yellow'),
        'execute if score #altered ca_id matches 1.. run ' + say('You had changed some of the older buildings, so those were left standing.', 'yellow'),
        f'scoreboard players set #updated ca_id {VERSION}',
        say('The showcase is up to date. Click the signs at spawn, or type /function go: and press Tab, to go to a section.', 'green')])


if __name__ == '__main__':
    main(*sys.argv[1:])
