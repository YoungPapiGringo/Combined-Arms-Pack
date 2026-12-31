"""The showcase: every block, fitting and model of the pack on labelled stands."""
import math
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tools'))
import blocks as bk  # noqa: E402
import extra_blocks as extra  # noqa: E402
import generate as gen  # noqa: E402
import preview as pv  # noqa: E402
import skins  # noqa: E402
import waxed  # noqa: E402
from displays import extent, info, put, weapon  # noqa: E402
from tags import byte  # noqa: E402
from world import lasting  # noqa: E402

PLINTH, PATH, EDGE = 'polished_granite', 'waxed_exposed_chiseled_copper', 'polished_tuff'


def wrap(text, width=15, lines=2):
    """Splits a label over sign lines."""
    out, line = [], ''
    for word in text.split():
        if line and len(line) + 1 + len(word) > width:
            out.append(line)
            line = word
        else:
            line = f'{line} {word}'.strip()
    out.append(line)
    if len(out) > lines:
        out = out[:lines - 1] + [' '.join(out[lines - 1:])]
    return out + [''] * (lines - len(out))


def label(w, x, y, z, facing, name, vanilla='', wall=True):
    """Naval name on top, the vanilla block's name below."""
    top, low = wrap(name), wrap(vanilla) if vanilla else ['', '']
    if vanilla and not top[1]:
        top = [top[0], '']
    w.sign(x, y, z, facing, [(top[0], 'black'), (top[1], 'black'), (low[0], 'dark_blue'), (low[1], 'dark_blue')], wall)


def heading(w, x, y, z, words, yaw=0.0, scale=4.0):
    w.text(x, y, z, words, yaw, scale)


def plain(block):
    return lasting(block).replace('_', ' ').capitalize()


class Rows:
    """Lays stands out in rows that face south, each row in front of a path."""

    def __init__(self, w, x0, x1, z):
        self.w, self.x0, self.x1, self.z, self.x = w, x0, x1, z, x0

    def next_row(self, depth, title=None):
        self.x = self.x0
        self.z += depth
        if title:
            heading(self.w, (self.x0 + self.x1) / 2, 7, self.z - 3.5, title)

    def room(self, width):
        return self.x + width <= self.x1 + 1


# ---------------------------------------------------------------- blocks

# The fourth batch has a section of its own, so the first stands stay where they were.
NEW_FAMILIES = ('cobbled_deepslate', 'deepslate_tiles', 'deepslate_bricks', 'prismarine', 'polished_andesite')
NEW_GLASS = ('light_gray', 'magenta', 'purple', 'pink')


def families():
    out = [(b, s, n, [k for k in gen.SHAPE_NAMES if (s, k) in gen.FAMILY_SHAPES]) for b, s, n, _ in gen.FAMILIES if b not in NEW_FAMILIES]
    return out + [(b, b, n, ['stairs', 'slab']) for b, _, n in waxed.FAMILIES]


def family_bay(w, x, z, block, stem, name, shapes):
    """Six wide: a stepped wall of the material with its stairs, slab, and wall or fence."""
    w.fill(x, 0, z - 2, x + 4, 0, z, PLINTH)
    w.fill(x, 1, z - 2, x + 4, 2, z - 2, block)
    w.fill(x + 1, 3, z - 2, x + 3, 3, z - 2, block)
    if 'stairs' in shapes:
        w.set(x, 3, z - 2, f'{stem}_stairs[facing=east,half=bottom]')
        w.set(x + 4, 3, z - 2, f'{stem}_stairs[facing=west,half=bottom]')
        w.set(x, 1, z - 1, f'{stem}_stairs[facing=north,half=bottom]')
        w.set(x + 1, 1, z - 1, f'{stem}_stairs[facing=north,half=bottom]')
    if 'slab' in shapes:
        w.set(x + 2, 1, z - 1, f'{stem}_slab[type=bottom]')
        w.set(x + 2, 4, z - 2, f'{stem}_slab[type=bottom]')
    for shape in ('wall', 'fence'):
        if shape in shapes:
            w.set(x + 3, 1, z - 1, f'{stem}_{shape}')
            w.set(x + 4, 1, z - 1, f'{stem}_{shape}')
            break
    label(w, x + 2, 0, z + 1, 'south', name, plain(block))


STAND = {   # fittings that need a wall, water or a special spot: block -> how to place it
    'glow_lichen': 'glow_lichen[north=true]', 'resin_clump': 'resin_clump[north=true]', 'sculk_vein': 'sculk_vein[north=true]',
    'tripwire_hook': 'tripwire_hook[facing=south]',
}
WALL_BUTTONS = ('polished_blackstone_button', 'pale_oak_button', 'acacia_button', 'jungle_button', 'bamboo_button', 'crimson_button', 'warped_button')
FACING = ('beehive', 'bee_nest', 'jack_o_lantern', 'loom', 'lectern', 'blast_furnace', 'smoker', 'dropper', 'dispenser', 'stonecutter')


def single(w, x, z, block, name, vanilla=None):
    """Three wide: one block on a stand, or on a small wall if it hangs."""
    w.fill(x, 0, z - 1, x + 2, 0, z, PLINTH)
    c = x + 1
    back = EDGE
    if block in STAND or block in WALL_BUTTONS:
        w.fill(x, 1, z - 1, x + 2, 2, z - 1, back)
        w.set(c, 2, z, STAND.get(block) or f'{block}[face=wall,facing=south]')
    elif block.endswith('_door'):
        w.fill(x, 1, z - 1, x + 2, 3, z - 1, back)
        w.set(c, 1, z - 1, 'air')
        w.door(c, 1, z - 1, block, 'north')
        w.fill(x, 3, z - 1, x + 2, 3, z - 1, back)
    elif block.endswith('_trapdoor'):
        w.set(c, 1, z, f'{block}[facing=south,half=bottom,open=false]')
        w.set(c, 1, z - 1, back)
        w.set(c, 2, z - 1, back)
        w.set(c, 2, z, f'{block}[facing=south,half=bottom,open=true]')
    elif block.endswith(('_bars', '_pane', '_fence')):
        for dx in range(3):
            w.set(x + dx, 1, z - 1, block)
    elif block.endswith('_chain'):
        w.fill(c, 1, z - 1, c, 3, z - 1, f'{block}[axis=y]')
        w.set(x, 1, z, f'{block}[axis=x]')
    elif block.endswith('_lantern') and 'jack' not in block and 'sea' not in block:
        w.set(c, 1, z, f'{block}[hanging=false]')
        w.set(c - 1, 3, z - 1, back)
        w.fill(c - 1, 1, z - 1, c - 1, 3, z - 1, 'polished_tuff_wall')
        w.set(c, 3, z - 1, back)
        w.set(c, 2, z - 1, f'{block}[hanging=true]')
    elif block == 'cherry_button':
        w.fill(x, 2, z - 1, x + 2, 2, z, 'purpur_block')
        w.fill(x, 1, z - 1, x, 1, z - 1, 'polished_tuff_wall')
        w.fill(x + 2, 1, z - 1, x + 2, 1, z - 1, 'polished_tuff_wall')
        w.set(c, 1, z, 'cherry_button[face=ceiling,facing=south]')
    elif block == 'mangrove_button':
        w.set(c, 1, z, 'mangrove_button[face=floor,facing=east]')
    elif block in ('amethyst_cluster', 'medium_amethyst_bud', 'large_amethyst_bud'):
        w.fill(x, 1, z - 1, x + 2, 3, z - 1, EDGE if 'medium' in block else 'resin_bricks')
        w.set(c, 2, z, f'{block}[facing=south]')
    elif block == 'small_amethyst_bud':
        w.fill(x, 1, z - 1, x + 2, 2, z - 1, 'polished_deepslate')
        w.set(c, 1, z, f'{block}[facing=up]')
    elif block.endswith('_candle'):
        w.set(x, 1, z, f'{block}[candles=1]')
        w.set(c, 1, z, f'{block}[candles=4]')
        w.set(x + 2, 1, z, f'{block}[candles=2]')
    elif block.endswith('_bed'):
        w.bed(c, 1, z, block, 'north')
    elif block == 'grindstone':
        w.set(c, 1, z, 'grindstone[face=floor,facing=south]')
    elif block == 'note_block':
        for i, note in enumerate((1, 11, 21)):
            w.set(x + i, 1, z - 1, f'note_block[note={note}]')
    elif block.endswith('copper_bulb'):
        w.set(x, 1, z - 1, f'{block}[lit=false]')
        w.set(x + 2, 1, z - 1, f'{block}[lit=true]')
    elif block.endswith('copper_chest') or block in FACING:
        w.set(c, 1, z, f'{block}[facing=south]')
    elif block.endswith('_fence_gate'):
        w.set(c, 1, z, f'{block}[facing=south]')
    elif block in ('crafter',):
        w.set(c, 1, z, 'crafter[orientation=south_up]')
    elif block in ('purpur_pillar', 'bone_block', 'bamboo_block', 'stripped_bamboo_block', 'stripped_mangrove_log', 'stripped_cherry_log'):
        w.fill(c, 1, z - 1, c, 3, z - 1, f'{block}[axis=y]')
        w.set(x, 1, z - 1, f'{block}[axis=x]')
    elif block in ('lightning_rod', 'end_rod') or block.endswith('_lightning_rod'):
        w.set(c, 1, z, f'{block}[facing=up]')
    elif block == 'soul_campfire':
        w.fill(x, 1, z - 1, x + 2, 2, z - 1, 'nether_bricks')
        w.set(c, 1, z, 'nether_bricks')
        w.set(c, 2, z, 'soul_campfire[lit=true]')
    elif block.endswith('_glazed_terracotta'):
        w.set(x, 1, z - 1, f'{block}[facing=south]')
        w.set(c, 1, z, f'{block}[facing=south]')
        w.set(x + 2, 1, z - 1, f'{block}[facing=east]')
    elif block in ('daylight_detector', 'heavy_core', 'flower_pot', 'brewing_stand', 'cobweb', 'lodestone', 'beacon') or block.endswith(('_shulker_box', '_pressure_plate')):
        w.set(c, 1, z, block)
    else:
        w.fill(x, 1, z - 1, x + 2, 1, z - 1, block)
        w.set(c, 2, z - 1, block)
    label(w, c, 0, z + 1, 'south', name, vanilla or plain(block))


def singles():
    """[(title, [(block, naval name)])]"""
    pick = {}
    for ids, name, _ in gen.SINGLES:
        if ids[0] not in [c + '_stained_glass' for c in NEW_GLASS + extra.SHIP_GLASS] and ids[0] not in extra.SHIP_DOORS:
            pick[ids[0]] = name
    doors = [b for b in pick if b.endswith('door')]
    lights = [b for b in pick if any(k in b for k in ('lantern', 'froglight', 'bulb'))]
    hung = ['copper_bars', 'copper_chain', 'glow_lichen', 'resin_clump', 'sculk_vein']
    port = ['bamboo_block', 'stripped_bamboo_block', 'cobweb']
    rest = [b for b in pick if b not in doors + lights + hung + port]
    named = {k.split('.')[-1]: v.replace('Naval ', '') for k, v in gen.names().items()}
    small = [b for b in named if b.endswith(('_fence_gate', '_pressure_plate')) or b in ('polished_blackstone_button', 'nether_brick_fence', 'brown_stained_glass_pane')]
    boxes = [b for b in named if b.endswith('_shulker_box')]
    fit = [(ids[0], n) for ids, n in gen.SHAPED]
    cut = [b for b, _ in fit].index('amethyst_cluster')
    ship, parts = fit[:cut], fit[cut:]
    name = lambda b: (b, pick[b])
    return [
        ('Hull, deck and interior blocks', [name(b) for b in rest]),
        ('Port, base and camouflage blocks', [name(b) for b in port] + [(b, n) for b, _, n in waxed.CUBES]),
        ('Doors and hatches', [name(b) for b in doors] + [(b, n) for b, _, n in waxed.DOORS + waxed.TRAPDOORS]),
        ('Lights', [name(b) for b in lights] + [(b, n) for b, _, n in waxed.BULBS + waxed.LANTERNS] + [('jack_o_lantern', 'Floodlight')]),
        ('Rails, fences, chains, wall pieces and flags', [name(b) for b in hung] + [(b, n) for b, _, n in waxed.BARS + waxed.CHAINS + waxed.RODS]),
        ('Ship fittings', [(b, n) for b, n in ship if b != 'jack_o_lantern'] + [(b, n.split(' (')[0]) for b, n in gen.MACHINES]),
        ('Vehicle parts, gauges, cargo and furniture', parts + [('copper_chest', 'Steel Footlocker')]),
        ('Shipping boxes, gates, plates and panes', [(b, named[b]) for b in boxes + small]),
        ('Insignia and deck markings', [(c + '_glazed_terracotta', n.replace('Deck Marking: ', '')) for c, n, _, _ in bk.PICTURE_BLOCKS]),
    ]


def block_gallery(w, x0, x1, z):
    """Returns the z where the gallery ends (south edge)."""
    rows = Rows(w, x0, x1, z)
    heading(w, (x0 + x1) / 2, 8, z - 4, 'Paints, plates, decks and camouflage')
    rows.z += 2
    start = z - 4
    for block, stem, name, shapes in families():
        if not rows.room(5):
            rows.next_row(9)
        family_bay(w, rows.x, rows.z, block, stem, name, shapes)
        rows.x += 6
    for title, items in singles():
        rows.next_row(11, title)
        for block, name in items:
            if not rows.room(3):
                rows.next_row(7)
            single(w, rows.x, rows.z, block, name)
            rows.x += 4
    end = rows.z + 5
    for x in range(x0 - 3, x1 + 4):                    # paths between the rows
        for zz in range(start, end + 1):
            if w.get(x, 0, zz) != PLINTH:
                w.set(x, -1, zz, PATH if x0 - 2 <= x <= x1 + 2 else 'polished_granite')
    return end


def camo_mix(w, pattern, x0, y0, z0, x1, y1, z1, seed=1):
    """Fills a box with a pattern's four pieces, mixed at random."""
    _, block, _, _, mix = extra.CAMO[pattern]
    pieces = [block, mix] if mix == extra.TIGER_MIX else [block] + [f'{mix}[axis={a}]' for a in 'xyz']
    r = random.Random(f'{pattern}{seed}')
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1):
            for z in range(z0, z1 + 1):
                w.set(x, y, z, r.choice(pieces))


def camo_stand(w, x, z, pattern):
    """Nine wide: a wall of the pattern with its two blocks mixed, and steps of it in front."""
    name, block, _, shapes, mix = extra.CAMO[pattern]
    w.fill(x, 0, z - 2, x + 8, 0, z, PLINTH)
    camo_mix(w, pattern, x, 1, z - 2, x + 8, 5, z - 2)
    stem = {'deepslate_tiles': 'deepslate_tile', 'deepslate_bricks': 'deepslate_brick'}.get(block, block)
    if stem + '_stairs' in w.registry:
        for k in range(3):
            w.set(x + k, 1, z - 1, f'{stem}_stairs[facing=north,half=bottom]')
    if stem + '_slab' in w.registry:
        w.set(x + 3, 1, z - 1, f'{stem}_slab[type=bottom]')
        w.set(x + 4, 1, z - 1, f'{stem}_slab[type=bottom]')
    w.set(x + 6, 1, z - 1, block)
    w.set(x + 7, 1, z - 1, mix)
    label(w, x + 2, 0, z + 1, 'south', name, 'Mix both blocks at random')
    label(w, x + 6, 0, z + 1, 'south', 'Main block', plain(block))
    label(w, x + 7, 0, z + 1, 'south', 'Mix block', plain(mix))


def glass_stand(w, x, z, colour, name):
    w.fill(x, 0, z - 1, x + 4, 0, z, PLINTH)
    glass = colour + '_stained_glass'
    around = {'magenta': 'quartz_bricks', 'purple': 'polished_diorite', 'pink': 'prismarine_bricks', 'orange': 'polished_andesite', 'cyan': 'polished_andesite'}.get(colour, 'polished_tuff')
    w.fill(x, 1, z - 1, x + 2, 3, z - 1, around)
    w.fill(x, 2, z - 1, x + 2, 2, z - 1, glass)
    for dx in (3, 4):
        w.set(x + dx, 1, z - 1, glass + '_pane')
        w.set(x + dx, 2, z - 1, glass + '_pane')
    label(w, x + 1, 0, z + 1, 'south', name, plain(glass))
    label(w, x + 3, 0, z + 1, 'south', name + ' Pane', plain(glass + '_pane'))


def pave(w, x0, x1, z0, z1):
    for x in range(x0 - 3, x1 + 4):
        for z in range(z0, z1 + 1):
            if w.get(x, 0, z) != PLINTH:
                w.set(x, -1, z, PATH if x0 - 2 <= x <= x1 + 2 else 'polished_granite')


def new_blocks(w, x0, x1, z):
    """The fourth batch: camouflage walls, see-through windows and more surfaces. Returns its south edge."""
    start = z - 4
    heading(w, (x0 + x1) / 2, 9, z - 4, 'New camouflage: mix the main and mix blocks at random')
    x = x0
    z += 2
    for pattern in extra.CAMO:
        if x + 8 > x1:
            x, z = x0, z + 11
        camo_stand(w, x, z, pattern)
        x += 11
    z += 13
    heading(w, (x0 + x1) / 2, 7, z - 4, 'New windows, hull, aircraft, tank and base surfaces')
    x = x0
    names = {ids[0]: name for ids, name, _ in gen.SINGLES}
    for colour in NEW_GLASS:
        glass_stand(w, x, z, colour, names[colour + '_stained_glass'])
        x += 6
    family_bay(w, x, z, 'cobbled_deepslate', 'cobbled_deepslate', 'Sky Blue Paint', ['stairs', 'slab', 'wall'])
    x += 6
    for block, name, *_ in extra.CUBES + extra.PILLARS:
        if x + 2 > x1:
            x, z = x0, z + 8
        single(w, x, z, block, name.replace(' (gives light)', ''))
        x += 4
    z += 5
    pave(w, x0, x1, start, z)
    return z


def panel_stand(w, x, z, block, name, lies):
    """Five wide: a wall of the block. Blocks that lie like logs show an end and a sideways one in front."""
    w.fill(x, 0, z - 2, x + 4, 0, z, PLINTH)
    if block == 'chiseled_sandstone':                               # launch cells: the lids are on top
        w.fill(x, 1, z - 2, x + 4, 1, z - 1, block)
    else:
        w.fill(x, 1, z - 2, x + 4, 3, z - 2, f'{block}[axis=y]' if lies else block)
        if lies:
            w.set(x + 1, 1, z - 1, f'{block}[axis=z]')
            w.set(x + 3, 1, z - 1, f'{block}[axis=x]')
        else:
            w.set(x + 2, 1, z - 1, block)
    label(w, x + 2, 0, z + 1, 'south', name, plain(block))


def ship_blocks(w, x0, x1, z):
    """The fifth batch: blocks for building modern ships, and the six engines. Returns its south edge."""
    start = z - 4
    heading(w, (x0 + x1) / 2, 8, z - 4, 'Blocks for building modern ships')
    x = x0
    z += 2

    def bay(width):
        nonlocal x, z
        if x + width > x1:
            x, z = x0, z + 9
        x += width + 1
        return x - width - 1

    names = {ids[0]: name for ids, name, _ in gen.SINGLES}
    family_bay(w, bay(5), z, 'polished_andesite', 'polished_andesite', 'Stealth Superstructure', ['stairs', 'slab'])
    for block, name, _, shapes in extra.SHIP_SHAPED:
        family_bay(w, bay(5), z, block, block, name, list(shapes))
    for block, name, *_ in extra.SHIP_CUBES:
        panel_stand(w, bay(5), z, block, name, False)
    for block, name, *_ in extra.SHIP_PILLARS:
        panel_stand(w, bay(5), z, block, name, True)
    for colour in extra.SHIP_GLASS:
        glass_stand(w, bay(5), z, colour, names[colour + '_stained_glass'])
    for block in extra.SHIP_DOORS:
        single(w, bay(3), z, block, names[block].split(' (')[0])
    for block, name in gen.MACHINES:
        if block != 'lodestone':
            single(w, bay(3), z, block, name.split(' (')[0])
    z += 5
    pave(w, x0, x1, start, z)
    return z


# ---------------------------------------------------------------- models

def model_rows(w, x0, x1, z, title, entries, gap=2.0, size=1.0, limit=None):
    """Weapons in rows, facing south, spaced by their real size."""
    x = x0
    row, depth = [], []

    def flush(z):
        if not row:
            return z
        reach_back = max(-e[2][2] for e in row)
        reach_front = max(e[2][3] for e in row)
        zc = z + math.ceil(reach_back) + 1
        for (name, mount, second, key, up), cx, _ in row:
            weapon(w, mount, (cx, 0.02, zc + 0.5) if info(mount)['pivot'][1] <= 0 else (cx, 0.02 - extent(mount, second, key, up, size)[4], zc + 0.5), second, key, 0, up, size)
            front = zc + math.ceil(reach_front) + 2
            label(w, math.floor(cx), 0, front, 'south', name, wall=False)
        return zc + math.ceil(reach_front) + 5

    heading(w, (x0 + x1) / 2, 8, z, title)
    top = z
    z += 2
    for entry in entries:
        name, mount, second, key, up = entry
        e = extent(mount, second, key, up, size)
        width = max(e[1] - e[0] + gap, 3.0)
        if x + width > x1 and row:
            z = flush(z)
            row, x = [], x0
        row.append((entry, x + width / 2 - (e[0] + e[1]) / 2, e))
        x += width
    z = flush(z)
    del depth, limit
    for xx in range(x0 - 3, x1 + 4):
        for zz in range(top - 2, z):
            w.set(xx, -1, zz, PATH if x0 - 2 <= xx <= x1 + 2 else 'polished_granite')
    return z + 2


def table_row(w, x0, x1, z, title, entries):
    """Small things (munitions) on plinths."""
    heading(w, (x0 + x1) / 2, 7, z - 2, title)
    x = x0
    top = z - 4
    longest = 0
    for name, mid in entries:
        e = extent(mid)
        width = max(3, math.ceil(e[1] - e[0]) + 2)
        length = e[3] - e[2]
        if x + width > x1:
            x, z, longest = x0, z + max(13, longest + 7), 0
        c = x + width / 2
        w.fill(x, 0, z, x + width - 2, 0, z + max(2, math.ceil(length)), PLINTH)
        put(w, mid, (c - 0.5, 1.15 - e[4] if 'mine' not in mid or 'naval' in mid else 1.02, z + 0.3 - e[2]), 0, glow='flare' in mid or 'tracer' in mid)
        label(w, math.floor(c - 0.5), 0, z + max(2, math.ceil(length)) + 1, 'south', name)
        x += width + 1
        longest = max(longest, math.ceil(length))
    z += max(13, longest + 7)
    for xx in range(x0 - 3, x1 + 4):
        for zz in range(top, z):
            if w.get(xx, 0, zz) != PLINTH:
                w.set(xx, -1, zz, PATH if x0 - 2 <= xx <= x1 + 2 else 'polished_granite')
    return z + 3


def crew_row(w, x0, z):
    heading(w, x0 + 26, 7, z - 2, 'Crew (every role has four faces)')
    for i, (role, (name, _)) in enumerate(skins.ROLES.items()):
        x = x0 + i * 3
        w.fill(x, 0, z, x + 1, 0, z, PLINTH)
        for k in range(2):
            person(w, f'{role}_{(i + k * 2) % 4 + 1}', x + k * 1.05 + 0.45, 1, z + 0.5, 0, name)
        label(w, x, 0, z + 1, 'south', name)
    for xx in range(x0 - 3, x0 + 54):
        for zz in range(z - 4, z + 7):
            if w.get(xx, 0, zz) != PLINTH:
                w.set(xx, -1, zz, PATH)
    return z + 10


def person(w, skin, x, y, z, yaw=0.0, name=None, pose=None):
    data = {'Tags': ['ca_show'], 'profile': {'texture': 'combinedarms:entity/crew/' + skin, 'model': 'wide'}, 'immovable': byte(1), 'hide_description': byte(1),
            'Invulnerable': byte(1), 'Silent': byte(1), 'NoGravity': byte(1)}
    if pose:
        data['pose'] = pose
    w.entity('mannequin', x, y, z, data, yaw)


def effects_row(w, x0, z):
    heading(w, x0 + 26, 7, z - 2, 'Battle effects (one picture per moment)')
    names = [f'explosion_{i}' for i in range(1, 7)] + [f'smoke_{i}' for i in range(1, 5)] + [f'muzzle_flash_{i}' for i in range(1, 4)] + [f'splash_{i}' for i in range(1, 5)] + ['rocket_flame', 'rotor_disc', 'propeller_disc', 'wake']
    x = x0
    for name in names:
        mid = 'effect/' + name
        big = name.split('_')[0] in ('explosion', 'splash')
        size = 0.5 if name.startswith('explosion') else 0.4 if name == 'rotor_disc' else 0.6 if big or 'smoke' in name else 1.0
        width = 3 if name != 'rotor_disc' else 6
        e = extent(mid, size=size)
        w.set(x + width // 2, 0, z, PLINTH)
        put(w, mid, (x + width // 2 + 0.5, 1.1 - e[4], z + 0.5), 0, size=size, glow=not name.startswith(('smoke', 'splash', 'wake', 'rotor', 'prop')))
        label(w, x + width // 2, 0, z + 1, 'south', name.replace('_', ' ').capitalize())
        x += width
    for xx in range(x0 - 3, x + 3):
        for zz in range(z - 4, z + 6):
            if w.get(xx, 0, zz) != PLINTH:
                w.set(xx, -1, zz, PATH)
    return z + 10


GROUPS = [('Modern ship weapons', 'weapons_modern'), ('WW2 ship weapons', 'weapons_ww2'), ('Submarine and deck gear', 'submarine_and_deck'),
          ('Radars and directors', 'sensors'), ('Tank guns and base weapons', 'vehicles'), ('Aircraft and helicopter parts', 'aircraft')]


def model_gallery(w, x0, x1, z):
    for title, key in GROUPS:
        z = model_rows(w, x0, x1, z, title, pv.ASSEMBLIES[key])
    z = table_row(w, x0, x1, z + 2, 'Munitions', [(n.capitalize(), m) for n, m, *_ in pv.ASSEMBLIES['munitions']])
    z = table_row(w, x0, x1, z + 2, 'Controls you hold, and small parts', [('Ship controls', 'control/controls'), ('Cockpit controls', 'control/cockpit'), ('Tank controls', 'control/tank_controls'),
                                                                    ('Launcher hatch', 'naval/vls_hatch'), ('Smoke canister', 'munition/smoke_canister')])
    z = effects_row(w, x0, z + 2)
    return crew_row(w, x0, z + 2)


# The fifth batch stands beside the first, so nothing that was there has to move.
NEW_GROUPS = (
    (('More modern ship weapons', 'weapons_new'), ('More submarine gear', 'sub_gear'), ('More deck gear', 'deck_gear'), ('More base weapons', 'base_weapons_more'), ('Base radars', 'base_radars')),
    (('Hangar bay', 'hangar'), ('Flight deck', 'flight_deck'), ('Medical bay', 'medical')),
)


def new_models(w, columns):
    """columns: [(west edge, east edge, north edge)], one for each entry of NEW_GROUPS. Returns their south edges."""
    ends = []
    for (x0, x1, z), groups in zip(columns, NEW_GROUPS):
        for title, key in groups:
            z = model_rows(w, x0, x1, z, title, pv.ASSEMBLIES[key])
            if key == 'deck_gear':
                z = table_row(w, x0, x1, z + 2, 'More missiles, bombs, torpedoes and drones', [(n, m) for n, m, *_ in pv.ASSEMBLIES['munitions_new']])
        ends.append(z)
    return ends
