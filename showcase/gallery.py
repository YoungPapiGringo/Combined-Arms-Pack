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


# ---------------------------------------------------------------- blocks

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


# ---------------------------------------------------------------- models

def model_rows(w, x0, x1, z, title, entries, gap=2.0, size=1.0, limit=None, raised=False):
    """Weapons in rows, facing south, spaced by their real size. raised: what reaches below its own floor stands on a step."""
    x = x0
    row, depth = [], []

    def flush(z):
        if not row:
            return z
        reach_back = max(-e[2][2] for e in row)
        reach_front = max(e[2][3] for e in row)
        zc = z + math.ceil(reach_back) + 1
        shift = max(0, (x1 - x0 - (x - x0)) // 2)                      # the row stands under the middle of its heading
        for (name, mount, second, key, up), cx, _ in row:
            cx += shift
            e = extent(mount, second, key, up, size)
            step = math.ceil(-e[4] - 0.3) if raised and info(mount)['pivot'][1] <= 0 else 0
            if step > 0:
                w.fill(math.floor(cx + e[0] + 0.3), 0, zc - 1, math.ceil(cx + e[1] - 0.3) - 1, step - 1, zc, PLINTH)
            weapon(w, mount, (cx, 0.02 + max(0, step), zc + 0.5) if info(mount)['pivot'][1] <= 0 else (cx, 0.02 - e[4], zc + 0.5), second, key, 0, up, size)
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
    top, rows, x = z - 4, [[]], x0
    for name, mid in entries:
        e = extent(mid)
        width, length = max(3, math.ceil(e[1] - e[0]) + 2), max(2, math.ceil(e[3] - e[2]))
        if x + width > x1:
            rows.append([])
            x = x0
        rows[-1].append((name, mid, e, width, length))
        x += width + 1
    for row in rows:
        x = x0 + max(0, (x1 - x0 - sum(r[3] + 1 for r in row)) // 2)
        for name, mid, e, width, length in row:
            c = x + width / 2
            w.fill(x, 0, z, x + width - 2, 0, z + length, PLINTH)
            put(w, mid, (c - 0.5, 1.15 - e[4] if 'mine' not in mid or 'naval' in mid else 1.02, z + 0.3 - e[2]), 0, glow='flare' in mid or 'tracer' in mid)
            label(w, math.floor(c - 0.5), 0, z + length + 1, 'south', name)
            x += width + 1
        z += max(9, max(r[4] for r in row) + 7)
    for xx in range(x0 - 3, x1 + 4):
        for zz in range(top, z):
            if w.get(xx, 0, zz) != PLINTH:
                w.set(xx, -1, zz, PATH if x0 - 2 <= xx <= x1 + 2 else 'polished_granite')
    return z + 3


def wing_rows(w, x0, x1, z, title, entries, skin):
    """Wing-mounted weapons, hanging under pieces of wing three blocks up."""
    heading(w, (x0 + x1) / 2, 8, z, title)
    top, todo = z, []
    for name, mid, *_ in entries:
        e = extent(mid)
        todo.append((name, mid, max(4, math.ceil(e[1] - e[0]) + 3)))
    total = sum(t[2] for t in todo)
    fair = total / math.ceil(total / 60)                               # rows of about the same length
    rows = [[]]
    for t in todo:
        if sum(r[2] for r in rows[-1]) + t[2] / 2 > fair and rows[-1]:
            rows.append([])
        rows[-1].append(t)
    z += 2
    for row in rows:
        total = sum(r[2] for r in row)
        x, c = x0 + max(0, (x1 - x0 - total) // 2), z + 4
        w.fill(x, 3, c - 1, x + total - 1, 3, c + 1, skin)             # the wing: you look up at what hangs below it
        for post in (x, x + total - 1):
            w.fill(post, 0, c, post, 2, c, 'polished_tuff_wall')
        for name, mid, width in row:
            at = x + width / 2
            put(w, mid, (at, 3.0, c + 0.5), 0)
            label(w, math.floor(at), 0, c + 5, 'south', name, wall=False)
            x += width
        z = c + 7
    for xx in range(x0 - 3, x1 + 4):
        for zz in range(top - 2, z):
            w.set(xx, -1, zz, PATH if x0 - 2 <= xx <= x1 + 2 else 'polished_granite')
    return z + 2


def crew_row(w, x0, x1, z):
    left, right = x0, x1
    x0 += (x1 - x0 - 51) // 2
    heading(w, x0 + 26, 7, z - 2, 'Crew (every role has four faces)')
    for i, (role, (name, _)) in enumerate(skins.ROLES.items()):
        x = x0 + i * 3
        w.fill(x, 0, z, x + 1, 0, z, PLINTH)
        for k in range(2):
            person(w, f'{role}_{(i + k * 2) % 4 + 1}', x + k * 1.05 + 0.45, 1, z + 0.5, 0, name)
        label(w, x, 0, z + 1, 'south', name)
    for xx in range(left - 3, right + 4):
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


def effects_row(w, x0, x1, z):
    left, right = x0, x1
    x0 += (x1 - x0 - 66) // 2
    heading(w, (left + right) / 2, 7, z - 2, 'Battle effects (one picture per moment)')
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
    for xx in range(left - 3, right + 4):
        for zz in range(z - 4, z + 6):
            if w.get(xx, 0, zz) != PLINTH:
                w.set(xx, -1, zz, PATH)
    return z + 10


# ---------------------------------------------------------------- the sorted columns

def _names():
    return {k.split('.')[-1]: v.replace('Naval ', '').replace('Deck Marking: ', '').replace('opens by hand', 'by hand').replace(' (decorative)', '').replace(' (gives light)', '') for k, v in gen.names().items() if k.startswith('block.')}


def _families():
    """{block: (stem, shapes)} of every block that has stairs or slabs."""
    out = {b: (stem, [k for k in gen.SHAPE_NAMES if (stem, k) in gen.FAMILY_SHAPES]) for b, stem, *_ in gen.FAMILIES}
    out.update({b: (b, ['stairs', 'slab']) for b, *_ in waxed.FAMILIES})
    out.update({b: (b, list(shapes)) for b, _, _, shapes in extra.SHIP_SHAPED + extra.BASE_SHAPED})
    return out


INSIDE = ('raw_gold_block', 'shroomlight', 'chiseled_quartz_block', 'lapis_block')           # cubes shown as furniture, not as a wall
PANELS = {b: False for b, *_ in extra.CUBES + extra.SHIP_CUBES + extra.BASE_CUBES if b not in INSIDE}
PANELS.update({b: True for b, *_ in extra.PILLARS + extra.SHIP_PILLARS + extra.BASE_PILLARS})
PANELS.update({b: False for b in ('chiseled_tuff', 'netherite_block', 'cracked_polished_blackstone_bricks', 'cracked_nether_bricks', 'chiseled_resin_bricks', 'waxed_exposed_chiseled_copper', 'waxed_copper_block', 'waxed_exposed_copper', 'waxed_weathered_copper',
                                  'waxed_oxidized_copper', 'waxed_chiseled_copper', 'waxed_oxidized_chiseled_copper', 'honeycomb_block', 'fletching_table')})
FAMILIES = _families()


def stand(w, x, z, block, names):
    """Shows one block the way that suits it."""
    if block in FAMILIES:
        family_bay(w, x, z, block, FAMILIES[block][0], names[block], FAMILIES[block][1])
    elif block.endswith('_stained_glass'):
        glass_stand(w, x, z, block[:-14], names[block])
    elif block in PANELS:
        panel_stand(w, x, z, block, names[block], PANELS[block])
    else:
        single(w, x, z, block, names[block])


def block_section(w, x0, x1, z, title, blocks):
    """Returns the south edge of the section."""
    heading(w, (x0 + x1) / 2, 8, z + 1, title)
    top, names = z, _names()
    camo = blocks == 'camo'
    blocks = list(extra.CAMO) if camo else blocks.split()
    wide = {b: 9 if camo else 5 if b in FAMILIES or b in PANELS or b.endswith('_stained_glass') else 3 for b in blocks}
    pitch = 11 if camo else 9 if max(wide.values()) > 3 else 7
    z += 6
    rows, x = [[]], x0
    for b in blocks:
        if x + wide[b] - 1 > x1:
            rows.append([])
            x = x0
        rows[-1].append(b)
        x += wide[b] + 1
    for i, row in enumerate(rows):
        x = x0 + (x1 - x0 + 2 - sum(wide[b] + 1 for b in row)) // 2
        z += pitch if i else 0
        for b in row:
            camo_stand(w, x, z, b) if camo else stand(w, x, z, b, names)
            x += wide[b] + 1
    z += 5
    pave(w, x0, x1, top, z)
    return z


CONTROLS = {'Ship controls': 'control/controls', 'Cockpit controls': 'control/cockpit', 'Tank controls': 'control/tank_controls', 'Launcher hatch': 'naval/vls_hatch', 'Smoke canister': 'munition/smoke_canister'}
ENTRIES = {e[0]: tuple(e) + (None,) * (4 - len(e)) + ((0,) if len(e) < 5 else ()) for group, items in pv.ASSEMBLIES.items() if group != 'effects' for e in items}


def model_section(w, x0, x1, z, title, *what):
    if what[0] == 'crew':
        return crew_row(w, x0, x1, z + 5)
    if what[0] == 'effects':
        return effects_row(w, x0, x1, z + 5)
    names = [n.strip() for n in what[-1].split(';')]
    if what[0].startswith('wing:'):
        return wing_rows(w, x0, x1, z, title, [ENTRIES[n] for n in names], what[0][5:])
    if what[0] == 'table':
        return table_row(w, x0, x1, z + 5, title, [(n[0].upper() + n[1:], CONTROLS.get(n) or ENTRIES[n][1]) for n in names])
    return model_rows(w, x0, x1, z, title, [ENTRIES[n] for n in names], raised=what[0] == 'raised')


def column(w, x0, x1, south, title, sections, draw):
    """Sections one behind the other, the first one nearest the road at the south end. Returns [(title, x, z)]: where to stand for each."""
    height = {}
    for s in sections:                                                 # once on paper, to know how deep each one is
        height[s[0]] = draw(type(w)(w.registry, w.solid), x0, x1, 0, *s) + 2
    places, z = [], south
    for s in sections:
        z -= height[s[0]]
        draw(w, x0, x1, z, *s)
        places.append((s[0], (x0 + x1) // 2, z + height[s[0]] - 2))
    heading(w, (x0 + x1) / 2, 11, south + 0.5, title, 0, 6)
    return places


def covered(columns):
    """Stops the build if a block or model of the pack stands nowhere."""
    names, seen = _names(), set()
    for _, blocks in columns:
        for b in (list(extra.CAMO) if blocks == 'camo' else blocks.split()):
            if blocks == 'camo':
                block, mix = extra.CAMO[b][1], extra.CAMO[b][4]
                seen |= {block, mix}
                stem = next((stem for bb, (stem, _) in FAMILIES.items() if bb == block), block)
                b = stem
            seen.add(b)
            stem = FAMILIES.get(b, (b,))[0]
            seen |= {f'{stem}_{k}' for k in ('stairs', 'slab', 'wall', 'fence', 'pane')}
    seen |= {f'{colour}_stained_glass_pane' for colour in ('brown',)}
    aged = [b for b in names if any(b.startswith(p) for p in ('exposed_', 'weathered_', 'oxidized_', 'waxed_')) or b in ('nether_brick_fence',)]
    return sorted(set(names) - seen - set(aged))
