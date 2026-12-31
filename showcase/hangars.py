"""Hangars. The clear floor of each is a plot from classes.py: your three hangar plots, or an aircraft's parking space at 1:1.

Doors face south. They stand empty: the aircraft are yours.
"""
import math

from classes import HANGARS, air_plot
from plan import *  # noqa: F401,F403
from plan import Plan, girder, slab, stair
from yard import block, bore, hill, roof_lights, stair_tower, truss

YELLOW_X, YELLOW_Z = f'{YELLOW_LINE}[facing=east]', f'{YELLOW_LINE}[facing=south]'


def spot(p, name, cx, z0, y=-1, colour=WHITE):
    """The parking space of an aircraft class, marked on the floor. z0 is its north end."""
    w, l = air_plot(name)
    a, b = cx - w // 2, cx + w // 2
    for x, dx in ((a, 1), (b, -1)):                                    # corners only, so the floor stays calm
        for z, dz in ((z0, 1), (z0 + l - 1, -1)):
            for k in range(4):
                p.set(x + dx * k, y, z, colour)
                p.set(x, y, z + dz * k, colour)
    return a, b, z0 + l - 1


def shell(p, x0, heights, z0, z1, skin, thick=1, inside=None, ground=False):
    """A curved roof running along z. heights: the top block over each column from x0 on. skin(arc, z) names the block."""
    n, s, arc = len(heights), 0.0, []
    for i in range(n):
        s += math.hypot(1, heights[i] - heights[i - 1]) if i else 0
        arc.append(round(s))
    for i, h in enumerate(heights):
        near = min(heights[max(0, i - 1)], heights[min(n - 1, i + 1)])
        low = 0 if ground and i in (0, n - 1) else min(h, near + 1)
        for z in range(z0, z1 + 1):
            state = skin(arc[i], z)
            if state:
                p.fill(x0 + i, max(0, low - thick + 1), z, x0 + i, h, z, state)
            if inside:
                inside(x0 + i, low - thick, z, arc[i])
    return arc[-1]


def curve(half, high, power=2.0, foot=0):
    """Heights of a round or pointed arch over 2 * half + 1 columns. power 2 is an ellipse; less is more pointed."""
    return [foot + round((high - foot) * max(0.0, 1 - (abs(i - half) / (half + 0.4)) ** power) ** (1 / power)) for i in range(2 * half + 1)]


def end_wall(p, x0, heights, z, state, below=0, glass=None, every=4):
    """Closes the end of a curved roof from `below` up."""
    for i, h in enumerate(heights):
        for y in range(below, h + 1):
            if p.blocks.get((x0 + i, y, z), 'air') == 'air' or y < h:
                p.set(x0 + i, y, z, glass if glass and i % every and y % 5 and y < h - 1 else state)


def leaves(p, x0, x1, z, high, wide, state, window=HANGAR_GLASS, opened=1.0, sill=HAZARD):
    """Sliding doors on two rails: leaves stacked at both sides, leaving the middle open."""
    n = max(1, round((x1 - x0 + 1) * (1 - opened) / 2 / wide) + 1)
    for side in (0, 1):
        for i in range(n):
            a = x0 + i * wide if side == 0 else x1 - (i + 1) * wide + 1
            zz = z + i % 2
            p.fill(a, 0, zz, a + wide - 1, high - 1, zz, state)
            p.fill(a, 0, zz, a + wide - 1, 0, zz, sill)
            if window:
                p.fill(a + 1, high - 5, zz, a + wide - 2, high - 3, zz, window)
    for zz in (z, z + 1):
        p.fill(x0 - 2, -1, zz, x1 + 2, -1, zz, girder('x'))


def shop_floor(p, x0, z0, z1, side=1):
    """The things that stand along the wall of a hangar. side: 1 the wall is to the west, -1 to the east."""
    kinds = ('hangar/tool_chest', 'hangar/work_stand', 'hangar/engine_stand', 'hangar/hoist', 'hangar/fuel_cart', 'hangar/aircraft_jack', 'hangar/power_cart', 'hangar/drop_tank_rack')
    for i, z in enumerate(range(z0, z1, 8)):
        mid = kinds[(i + (0 if side > 0 else 3)) % len(kinds)]
        p.put(mid, x0 + side * (0 if 'chest' in mid else 1), 0, z, 270 if side > 0 else 90)


def lattice_hangar(base):
    """HANGAR1, 47 × 47 clear, under a pointed vault of crossing concrete ribs. After Nervi's hangar at Orvieto, Italy (1935)."""
    w, l = HANGARS['HANGAR1']
    p = Plan(base, w + 14, l + 14)
    c, z0, z1 = 30, 3, 3 + l
    p.floor(0, 0, 60, 60, CONCRETE)
    x0, x1 = c - w // 2 - 1, c + w // 2 + 1
    p.floor(x0, z0 - 1, x1, z1 + 1, SHOP_FLOOR)
    foot = 10
    top = curve(w // 2 + 1, 22, 1.7, foot)
    ribs = lambda a, z: (a + z) % 10 in (0, 1) or (a - z) % 10 in (0, 1)
    shell(p, x0, top, z0 - 1, z1 + 1, lambda a, z: PRECAST if ribs(a, z) else CLEAR if ((a + z) // 10 + 2 * ((a - z) // 10)) % 5 == 0 else CORRUGATED,
          inside=lambda x, y, z, a: p.set(x, y, z, PRECAST) if y >= foot and ribs(a, z) else None)
    for s, x in ((-1, x0), (1, x1)):                                   # side walls between leaning buttresses
        p.fill(x, 0, z0 - 1, x, foot, z1 + 1, PRECAST)
        for z in range(z0 + 1, z1, 8):
            p.fill(x, 2, z + 2, x, 7, z + 5, HANGAR_GLASS)
            for k in range(foot):
                p.fill(x + s * (1 + (foot - 1 - k) // 3), k, z - 1, x + s, k, z, CONCRETE)
    end_wall(p, x0, top, z0 - 1, PRECAST, 0, HANGAR_GLASS)
    p.fill(x0, 0, z0 - 1, x1, 1, z0 - 1, PRECAST)
    end_wall(p, x0, top, z1 + 1, PRECAST, 10, HANGAR_GLASS)            # glass above the doors
    p.fill(x0, 9, z1 + 1, x1, 10, z1 + 1, PRECAST)
    p.clear(x0 + 1, 0, z1 + 1, x1 - 1, 8, z1 + 1)
    leaves(p, x0 + 1, x1 - 1, z1 + 1, 9, 7, 'waxed_oxidized_copper', opened=0.8)
    for z in range(z0 + 6, z1, 12):
        for x in (c - 12, c, c + 12):
            y = top[x - x0] - 3
            p.set(x, y, z, 'copper_lantern[hanging=true]')
            p.fill(x, y + 1, z, x, top[x - x0] - 1, z, 'copper_chain[axis=y]')
    p.fill(c, -1, z0, c, -1, 60, YELLOW_Z)
    spot(p, 'Heavy bomber, WW2', c, z0 + 9)
    shop_floor(p, x0 + 2, z0 + 6, z1 - 6, 1)
    shop_floor(p, x1 - 2, z0 + 6, z1 - 6, -1)
    p.words('HANGAR 1   47 x 47', c + 0.5, 9.3, z1 + 2.05, 0, 4)
    p.door(x0 + 8, 0, z0 - 1, 'poplar_door', 'north')
    p.fill(x0 + 7, 0, z0 - 1, x0 + 7, 1, z0 - 1, PRECAST)
    return p


def type_c_hangar(base):
    """HANGAR1, 47 × 47 clear and 11 high, in brick with a ridged roof, doors at both ends and offices on the side. After the RAF Type C hangar (1934)."""
    w, l = HANGARS['HANGAR1']
    p = Plan(base, w + 20, l + 14)
    c, z0, z1 = 27, 6, 6 + l - 1
    x0, x1, high = c - w // 2 - 1, c + w // 2 + 1, 11
    p.floor(0, 0, 66, 60, CONCRETE)
    p.room(x0, 0, z0 - 1, x1, high + 2, z1 + 1, HULL_RED, SHOP_FLOOR)
    for z in range(z0 + 2, z1 - 4, 8):                                 # tall steel windows between brick piers
        for x in (x0, x1):
            p.fill(x, 3, z, x, 9, z + 4, HANGAR_GLASS)
        p.fill(x0 - 1, 0, z - 2, x0 - 1, high, z - 1, HULL_RED)
    p.walls(x0, high + 1, z0 - 1, x1, high + 1, z1 + 1, CONCRETE)
    p.walls(x0, high + 3, z0 - 1, x1, high + 3, z1 + 1, slab(CONCRETE) if 'granite' not in CONCRETE else 'polished_granite_slab[type=bottom]')
    for k in range(6):                                                 # six ridges across the building, hipped at the ends
        a = z0 + k * 8 - (1 if k else 0)
        for i in range(8):
            h = high + 1 + min(i, 7 - i)
            for x in range(x0 + 1, x1):
                y = min(h, high + 1 + min(x - x0 - 1, x1 - 1 - x))
                if a + i <= z1:
                    p.set(x, y, a + i, HANGAR_GLASS if 9 < (x - x0) < w - 8 and i in (1, 2) else DECK_GRAY)
                    if y + 1 <= h and False:
                        p.set(x, h, a + i, DECK_GRAY)
        truss(p, x0 + 1, x1 - 1, high - 1, min(a + 7, z1), 2)
    for z in (z0 - 1, z1 + 1):                                         # an opening the full width at both ends
        p.clear(x0 + 1, 0, z, x1 - 1, high - 1, z)
        p.fill(x0, high, z, x1, high, z, CONCRETE)
    leaves(p, x0 + 1, x1 - 1, z1 + 1, high, 8, NAVY, opened=0.9)
    p.fill(x0 + 1, 0, z0 - 2, x1 - 1, high - 1, z0 - 2, NAVY)          # the north doors are shut
    for x in range(x0 + 1, x1 - 1, 8):
        p.fill(x + 1, 6, z0 - 2, min(x + 6, x1 - 2), 8, z0 - 2, HANGAR_GLASS)
        p.fill(x, 0, z0 - 2, x, high - 1, z0 - 2, girder('y'))
    p.fill(x0 - 2, -1, z0 - 2, x1 + 2, -1, z0 - 2, girder('x'))
    p.clear(x0 + 1, 0, z0 - 1, x1 - 1, high - 1, z0 - 1)
    for x in (x0 - 4, x0 - 1, x1 + 1, x1 + 4):                         # gantries that carry the open doors past the walls
        for zz in (z1 + 1, z1 + 3):
            p.fill(x, 0, zz, x, high, zz, girder('y'))
    for a, b in ((x0 - 4, x0 - 1), (x1 + 1, x1 + 4)):
        for zz in (z1 + 1, z1 + 3):
            p.fill(a, high, zz, b, high, zz, girder('x'))
    # offices along the east side, two floors
    a = x1
    p.room(a, 0, z0 + 2, a + 7, 3, z1 - 6, HULL_RED, TILE)
    p.room(a, 5, z0 + 2, a + 7, 8, z1 - 6, HULL_RED, TILE, DECK_GRAY)
    for y in (3, 6):
        p.fill(x1, y, z0 + 3, x1, y + 1, z1 - 7, 'air') if y == 0 else None
    for z in range(z0 + 5, z1 - 9, 5):
        for y in (1, 6):
            p.fill(a + 7, y, z, a + 7, y + 1, z + 2, CURTAIN_GLASS)
    for z in (z0 + 16, z0 + 29):
        for y in (0, 5):
            p.fill(a + 1, y, z, a + 6, y + 3, z, 'jungle_planks')
            p.door(a + 2, y, z, OFFICE_DOOR, 'south')
    for z in (z0 + 9, z0 + 22, z0 + 35):
        for y in (3, 8):
            p.set(a + 4, y, z, 'sea_lantern')
        p.put('office/desk', a + 5, 5, z, 90)
    p.put('office/desk', a + 5, 0, z0 + 9, 90)
    for i in range(5):                                                 # stairs up
        p.set(a + 6, i, z0 + 20 + i, stair(PLATE, 'south'))
        p.clear(a + 6, max(i + 1, 4), z0 + 20 + i, a + 6, i + 3, z0 + 20 + i)
    p.door(x1, 0, z0 + 20, 'poplar_door', 'east')
    p.door(a + 4, 0, z1 - 6, 'poplar_door', 'south')
    p.fill(c, -1, z0, c, -1, 60, YELLOW_Z)
    spot(p, 'Medium bomber, WW2', c, z0 + 1)
    spot(p, 'Fighter, WW2', c - 10, z0 + 28)
    spot(p, 'Fighter, WW2', c + 10, z0 + 28)
    shop_floor(p, x0 + 2, z0 + 6, z1 - 4, 1)
    p.words('HANGAR 1   47 x 47', c + 0.5, high + 0.2, z1 + 2.05, 0, 3)
    return p


def bellman_hangar(base):
    """29 × 53 clear and 8 high, all steel, doors at both ends; room for two medium bombers. After the Bellman hangar (1936), at its real size."""
    p = Plan(base, 45, 63)
    c, z0, z1 = 22, 5, 57
    x0, x1, high = c - 15, c + 15, 8
    p.floor(0, 0, 44, 62, CONCRETE)
    p.room(x0, 0, z0 - 1, x1, high, z1 + 1, FOREST, SHOP_FLOOR)
    for z in range(z0 - 1, z1 + 2, 6):
        for x in (x0, x1):
            p.fill(x, 0, z, x, high, z, girder('y'))
        for x in (x0 - 1, x1 + 1):
            p.fill(x, 0, z, x, 0, z, CONCRETE)
    for z in range(z0 + 2, z1 - 3, 6):
        for x in (x0, x1):
            p.fill(x, 4, z, x, 6, z + 2, HANGAR_GLASS)
    p.gable(x0, z0 - 1, x1, z1 + 1, high + 1, CORRUGATED, 'z', 1, FOREST, step=4)
    for z in range(z0 + 5, z1, 6):
        truss(p, x0 + 1, x1 - 1, high, z, 4, under=True)
        if z % 12 == 10:
            roof_lights(p, (c - 8, c, c + 8), (z,), high - 1)
    for z in (z0 - 1, z1 + 1):
        p.clear(x0 + 1, 0, z, x1 - 1, high - 1, z)
        for x in (x0 - 5, x0 - 3, x1 + 3, x1 + 5):                     # outriggers for the doors
            p.fill(x, 0, z, x, high, z, girder('y'))
        p.fill(x0 - 6, high, z, x1 + 6, high, z, girder('x'))
        p.fill(x0 - 6, -1, z, x1 + 6, -1, z, girder('x'))
    for a in (x0 - 5, x0 + 1, x1 - 4, x1 + 2):                         # the south doors, half open, and the north ones shut
        p.fill(a, 0, z1 + 1, a + 3, high - 1, z1 + 1, OLIVE)
        p.fill(a, 5, z1 + 1, a + 3, 5, z1 + 1, HANGAR_GLASS)
    p.fill(x0 + 1, 0, z0 - 1, x1 - 1, high - 1, z0 - 1, OLIVE)
    p.fill(x0 + 1, 5, z0 - 1, x1 - 1, 5, z0 - 1, HANGAR_GLASS)
    p.door(c, 0, z0 - 1, 'poplar_door', 'north')
    spot(p, 'Medium bomber, WW2', c, z0 + 2)
    spot(p, 'Medium bomber, WW2', c, z0 + 28)
    p.fill(c, -1, z1 + 1, c, -1, 62, YELLOW_Z)
    p.put('hangar/bomb_rack_cart', x0 + 3, 0, 32, 0)
    p.put('hangar/tool_chest', x0 + 2, 0, 27, 270)
    p.put('hangar/hoist', x1 - 3, 0, 30, 0)
    p.fill(x1 - 1, 0, 26, x1 - 1, 0, 28, 'smithing_table')
    return p


def blister_pen(base):
    """Two arched fighter shelters inside an earth bank shaped like an E, with a crew shelter in the middle arm. After the RAF's wartime fighter pens."""
    w, l = air_plot('Fighter, WW2')
    p = Plan(base, 69, 41)
    c = 34
    p.floor(4, 6, 64, 40, 'cracked_stone_bricks')
    p.floor(8, 30, 60, 40, ASPHALT)

    def bank(x0, z0, x1, z1, high=5):
        """An earth bank with grass on its slopes."""
        for y in range(high):
            p.fill(x0 - (high - 1 - y), y, z0 - (high - 1 - y), x1 + (high - 1 - y), y, z1 + (high - 1 - y), GRASS)
            if y:
                p.fill(x0 - (high - 1 - y), y - 1, z0 - (high - 1 - y), x1 + (high - 1 - y), y - 1, z1 + (high - 1 - y), DIRT)
    bank(6, 4, 62, 5)
    for x in (5, 63):
        bank(x, 4, x, 26)
    p.clear(10, 0, 9, 58, 5, 40)
    p.fill(10, 0, 8, 58, 3, 8, BLAST)                                  # the inner face is held up by timber and sandbags
    for x in (9, 59):
        p.fill(x, 0, 9, x, 3, 27, SANDBAGS)
    bank(c, 8, c, 24, 5)
    for x in (c - 4, c + 4):
        p.fill(x, 0, 9, x, 3, 25, SANDBAGS)
        p.clear(x - 1 if x < c else x + 1, 0, 9, x - 1 if x < c else x + 1, 5, 28)
    p.fill(c - 1, 0, 10, c + 1, 2, 27, 'air')                          # the crew shelter
    p.fill(c - 2, 0, 9, c - 2, 2, 27, CONCRETE)
    p.fill(c + 2, 0, 9, c + 2, 2, 27, CONCRETE)
    p.fill(c - 2, 3, 9, c + 2, 3, 28, CONCRETE)
    p.fill(c - 2, 0, 9, c + 2, 2, 9, CONCRETE)
    p.fill(c - 2, 0, 28, c + 2, 2, 28, CONCRETE)
    p.door(c, 0, 28, 'poplar_door', 'south')
    p.fill(c - 1, 0, 10, c - 1, 0, 22, 'dark_oak_slab[type=bottom]') if 'dark_oak_slab' in p.registry else None
    for z in (13, 21):
        p.set(c, 2, z, 'copper_lantern[hanging=true]')
    for cx in (c - 14, c + 14):                                        # the shelters: 21 wide, 14 deep, open at both ends
        heights = curve(10, 7, 2.0, 1)
        shell(p, cx - 10, heights, 11, 25, lambda a, z: PLATE if z in (11, 18, 25) else FOREST if (a // 3 + z // 4) % 3 else OLIVE, ground=True)
        spot(p, 'Fighter, WW2', cx, 12)
        for x in (cx - 10, cx + 10):
            p.fill(x, 0, 11, x, 0, 25, SANDBAGS)
        p.fill(cx, -1, 24, cx, -1, 40, YELLOW_Z)
        p.set(cx, heights[10] - 1, 18, 'copper_lantern[hanging=true]')
        p.put('hangar/tool_chest', cx - 7, 0, 10, 0)
        p.put('hangar/chock', cx + 4, 0, 22, 0)
    p.put('base/quad_50_mount', c, 4, 6, 180, 'base/quad_50_guns', 'guns', 35)
    p.put('cargo/drums_olive', c - 5, 0, 32, 0)
    p.put('hangar/bomb_rack_cart', c + 5, 0, 32, 0)
    for i in range(4):                                                 # steps up to the gun
        p.set(c - 5 + i if False else c + 6 + 0, i, 12 - 0, 'air') if False else None
    del l, w
    return p


def quonset_camp(base):
    """Four round-roofed huts of 7 × 15 and a store of 13 × 31, at their real sizes. After the Quonset hut, Rhode Island (1941)."""
    p = Plan(base, 63, 47)
    p.floor(0, 20, 62, 26, ASPHALT)
    p.fill(0, -1, 23, 62, -1, 23, YELLOW_X)

    def hut(cx, half, high, z0, z1, door, skin):
        p.floor(cx - half, z0, cx + half, z1, TILE)
        heights = curve(half, high, 2.0, 1)
        shell(p, cx - half, heights, z0, z1, lambda a, z: skin if z % 4 else PLATE, ground=True)
        for z in (z0, z1):
            end_wall(p, cx - half, heights, z, OLIVE)
        for z in range(z0 + 3, z1 - 2, 4):                             # windows that stick out of the curve
            for s in (-1, 1):
                p.set(cx + s * half, 1, z, HANGAR_GLASS)
                p.set(cx + s * half, 2, z, HANGAR_GLASS) if heights[0] >= 2 else None
        for z in range(z0 + 3, z1, 6):
            p.set(cx, high - 1, z, 'copper_lantern[hanging=true]')
        z, face = (z1, 'south') if door == 'south' else (z0, 'north')
        p.door(cx, 0, z, 'poplar_door', face)
        for s in (-2, 2):
            if half > 3 or True:
                p.set(cx + s, 1, z, CLEAR)
    for i, cx in enumerate((6, 18, 30, 42)):
        hut(cx, 3, 4, 3, 17, 'south', CORRUGATED if i % 2 else OLIVE)
        p.fill(cx, -1, 18, cx, -1, 20, CONCRETE)
        for z in (5, 8, 11):
            for s, face in ((-1, 'west'), (1, 'east')):
                if i < 2:
                    p.bed(cx + s, 0, z, 'green_bed', face)
        if i == 2:
            p.fill(cx - 2, 0, 5, cx - 2, 0, 12, 'smithing_table')
        if i == 3:
            p.put('office/desk', cx, 0, 7, 0)
            p.put('office/desk', cx, 0, 11, 0)
    hut(20, 6, 7, 29, 45, 'north', CORRUGATED)                         # the big store, open at one end
    p.floor(13, 29, 27, 45, SHOP_FLOOR)
    p.floor(28, 29, 62, 46, CONCRETE)
    heights = curve(6, 7, 2.0, 1)
    p.clear(17, 0, 29, 23, 4, 29)
    p.fill(17, 5, 29, 23, 5, 29, HAZARD)
    p.put('cargo/crate_stack', 16, 0, 41, 0)
    p.put('cargo/drums_olive', 24, 0, 42, 0)
    p.put('cargo/ammo_stack', 16, 0, 36, 0)
    del heights
    hut(48, 6, 7, 29, 45, 'north', OLIVE)
    p.clear(45, 0, 29, 51, 4, 29)
    p.fill(45, 5, 29, 51, 5, 29, HAZARD)
    p.put('hangar/engine_stand', 45, 0, 38, 0)
    p.put('hangar/tool_chest', 52, 0, 40, 90)
    for x, z in ((54, 6), (57, 12)):
        p.tree(x, z, 0, 6)
    p.put('base/field_kitchen', 52, 0, 15, 0)
    p.disc(35, 37, 2, 0, SANDBAGS, 1)
    p.put('airfield/windsock', 35, 0, 37, 0)
    return p


def seaplane_hangar(base):
    """37 × 117 under three thin concrete domes, open to the water on the long side, with ramps. After the seaplane hangars at Tallinn, Estonia (1917)."""
    bay, span = 39, 37
    p = Plan(base, 3 * bay + 10, 79)
    z0, z1 = 30, 30 + span + 1                                         # the hall; the water is in the north
    x0, x1 = 4, 4 + 3 * bay + 1
    p.floor(0, 18, p.wide - 1, 78, QUAY)
    p.floor(x0, z0, x1, z1, SHOP_FLOOR)
    # ramps down into the water, one for each bay
    p.fill(0, -8, 0, p.wide - 1, -2, 18, CONCRETE)
    p.clear(1, -1, 0, p.wide - 2, 0, 17)
    p.fill(1, -7, 0, p.wide - 2, -2, 17, 'water')
    for i in range(3):
        c = x0 + 1 + i * bay + bay // 2
        for k, z in enumerate(range(26, -1, -1)):
            y = -1 - k // 4
            p.fill(c - 14, y, z, c + 14, y, z, CONCRETE if (k // 2) % 2 else SHOP_FLOOR)
            p.clear(c - 14, y + 1, z, c + 14, 0, z)
            if y + 1 <= -2:
                p.fill(c - 14, y + 1, z, c + 14, -2, z, 'water')
        for x in (c - 15, c + 15):
            p.fill(x, -8, 0, x, -1, 27, QUAY)
            for z in range(4, 27, 6):
                p.set(x, 0, z, 'flower_pot')
        # one dome: flat and square, with a ring of windows at the top
        top, rise = 9, 9
        for x in range(c - bay // 2, c + bay // 2 + 1):
            for z in range(z0, z1 + 1):
                d = math.hypot(x - c, z - (z0 + z1) / 2)
                r = bay / 2 * 1.36
                y = top + round(rise * (math.sqrt(max(0, 1 - (d / r) ** 2)) - 0.2)) - 1
                p.set(x, y, z, CLEAR if 3.5 < d < 5.5 else PRECAST if d <= 3.5 else 'cobbled_deepslate' if d > 18.3 else CONCRETE)
                p.set(x, y + 1, z, DECK_GRAY) if d > 5.5 and d <= 18.3 else None
                if d <= 3.5:
                    p.set(x, y + 1, z, DECK_GRAY)
        # arches on all four sides carry it
        for x in range(c - bay // 2, c + bay // 2 + 1):
            t = abs(x - c) / (bay / 2)
            low = 9 - round(5 * max(0, t - 0.55) / 0.45)
            for z in (z0, z1):
                p.fill(x, low, z, x, 9, z, CONCRETE)
        p.clear(c - 14, 0, z0, c + 14, 6, z0)
        p.fill(c - bay // 2, 0, z1, c + bay // 2, 9, z1, CONCRETE)     # the land side is walled, with big windows
        for x in range(c - 14, c + 13, 6):
            p.fill(x, 2, z1, x + 3, 7, z1, HANGAR_GLASS)
        p.fill(c - 14, 7, z0, c + 14, 8, z0, HANGAR_GLASS)
        for x in (c - 14, c + 12):                                     # folded doors
            p.fill(x, 0, z0 - 1, x + 2, 6, z0 - 1, NAVY)
        spot(p, 'Heavy bomber, WW2', c, z0 + 4)
        p.words(f'{i + 1}', c + 0.5, 6.9, z0 - 0.05, 180, 7)
        for x in (c - 9, c + 9):
            p.set(x, 8, z0 + 12, 'copper_lantern[hanging=true]')
            p.set(x, 8, z0 + 26, 'copper_lantern[hanging=true]')
        shop_floor(p, c - 16, z0 + 8, z1 - 4, 1)
    for x in (x0, x0 + bay, x0 + 2 * bay, x1):                         # piers, end walls and corner towers
        for z in (z0, z1):
            p.fill(x - 1, 0, z - 1, x + 1, 9, z + 1, CONCRETE)
    for x in (x0, x1):
        p.fill(x, 0, z0, x, 9, z1, CONCRETE)
        for z in range(z0 + 6, z1 - 5, 7):
            p.fill(x, 2, z, x, 7, z + 3, HANGAR_GLASS)
    for x in (x0 - 3, x1 - 3):
        for z in (z0 - 3, z1 - 3):
            p.room(x, 0, z, x + 6, 13, z + 6, STUCCO, TILE, DECK_GRAY)
            for y in (2, 9):
                p.fill(x + 2, y, z, x + 4, y + 1, z, CURTAIN_GLASS)
                p.fill(x + 2, y, z + 6, x + 4, y + 1, z + 6, CURTAIN_GLASS)
            p.frame(x, z, x + 6, z + 6, 15, STUCCO)
    p.fill(x0 + 1, 0, z0 - 2, x0 + 3, 2, z0 + 3, 'air')
    p.fill(x0 + 3, 0, z1 - 3, x0 + 3, 2, z1 - 2, 'air')
    c = x0 + 1 + bay + bay // 2
    p.door(c, 0, z1, 'poplar_door', 'south')
    p.fill(c - 1, 0, z1, c - 1, 2, z1, CONCRETE)
    p.fill(c + 1, 0, z1, c + 1, 2, z1, CONCRETE)
    p.put('naval/crane_mount', x1 + 2, 0, 22, 180, 'naval/crane_jib', 'jib', 35)
    return p


def patrol_hangar(base):
    """HANGAR2, 69 × 81 clear and 17 high, spanned by one box truss above lifting fabric doors, offices behind. After Hangar 511, NAS Jacksonville, Florida."""
    w, l = HANGARS['HANGAR2']
    p = Plan(base, w + 14, l + 32)
    c, top = 41, 19
    z0, z1 = 18, 18 + l - 1
    x0, x1 = c - w // 2 - 1, c + w // 2 + 1
    p.floor(0, 0, p.wide - 1, p.long - 1, CONCRETE)
    p.room(x0, 0, z0 - 1, x1, top, z1 + 1, PANEL, EPOXY)
    p.walls(x0, 0, z0 - 1, x1, 3, z1 + 1, PRECAST)
    p.walls(x0, 12, z0 - 1, x1, 15, z1 + 1, 'light_gray_stained_glass' if False else CURTAIN_GLASS)
    p.walls(x0, 17, z0 - 1, x1, 18, z1 + 1, NAVY)
    p.floor(x0, z0 - 1, x1, z1 + 1, 'smooth_quartz', top + 1)
    p.frame(x0, z0 - 1, x1, z1 + 1, top + 2, PANEL)
    for z in range(z0 + 5, z1, 10):                                    # roof trusses inside, columns in the walls
        truss(p, x0 + 1, x1 - 1, top - 2, z, 3)
        for x in (x0, x1):
            p.fill(x, 0, z, x, top, z, girder('y'))
        for x in range(x0 + 8, x1 - 4, 13):
            p.set(x, top - 3, z, LAMP)
    # the box truss over the door stands out in front and above the roof
    for zz in (z1 + 1, z1 + 5):
        truss(p, x0 - 2, x1 + 2, top - 2, zz, 8)
    for x in range(x0 - 2, x1 + 3, 6):
        for y in (top - 2, top + 5):
            p.fill(x, y, z1 + 1, x, y, z1 + 5, girder('z'))
    for x in (x0 - 2, x1 + 2):
        for zz in (z1 + 1, z1 + 5):
            p.fill(x - 1 if x < c else x, 0, zz, x if x < c else x + 1, top + 5, zz, PRECAST)
        p.fill(x, top - 2, z1 + 1, x, top + 5, z1 + 5, LATTICE)
    p.floor(x0 - 1, z1 + 2, x1 + 1, z1 + 4, GRATE, top + 5)
    p.clear(x0 + 1, 0, z1 + 1, x1 - 1, top - 3, z1 + 1)                # three fabric doors, raised to different heights
    part = w // 3
    for i, open_to in enumerate((top - 4, 9, top - 4)):
        a = x0 + 1 + i * part
        p.fill(a, open_to, z1 + 1, a + part - 1, top - 3, z1 + 1, WHITE)
        for y in range(open_to + 2, top - 3, 3):
            p.fill(a, y, z1 + 1, a + part - 1, y, z1 + 1, PRECAST)
        p.fill(a, open_to, z1 + 1, a + part - 1, open_to, z1 + 1, HAZARD)
        if i:
            p.fill(a, 0, z1 + 1, a, top - 3, z1 + 1, girder('y')) if open_to == 9 else p.fill(a, open_to, z1 + 1, a, top - 3, z1 + 1, girder('y'))
    p.fill(c, -1, z0 + 6, c, -1, p.long - 1, YELLOW_Z)
    p.frame(x0 + 2, z0 + 1, x1 - 2, z1 - 1, -1, YELLOW_X.replace('orange_glazed_terracotta[facing=east]', HAZARD))
    spot(p, 'Heavy transport', c, z0 + 11)
    for x in (x0 + 1, x1 - 1):                                         # crane on rails
        p.fill(x, top - 4, z0 + 1, x, top - 4, z1 - 1, girder('z'))
    p.fill(x0 + 1, top - 3, z0 + 30, x1 - 1, top - 3, z0 + 31, HAZARD)
    p.fill(c + 11, 10, z0 + 30, c + 11, top - 4, z0 + 30, 'copper_chain[axis=y]')
    p.set(c + 11, 9, z0 + 30, 'netherite_block')
    # three floors of shops, offices and crew rooms at the back
    roof = block(p, x0, 2, x1, z0 - 1, 3, PRECAST, CURTAIN_GLASS, door=False, trim=NAVY)
    for k in range(3):
        y = k * 5
        p.fill(x0 + 1, y, 10, x1 - 1, y + 3, 10, STUCCO)
        for x in range(x0 + 12, x1 - 8, 12):
            p.fill(x, y, 11, x, y + 3, z0 - 2, STUCCO)
            p.door(x - 4, y, 10, OFFICE_DOOR, 'south')
        for x in range(x0 + 5, x1, 12):
            p.set(x, y + 3, 14, 'sea_lantern')
            p.set(x, y + 3, 6, 'sea_lantern')
            p.put('office/desk', x, y, 14, 0)
        if k:                                                          # windows that look down into the hangar
            for x in range(x0 + 3, x1 - 6, 8):
                p.fill(x, y + 1, z0 - 1, x + 5, y + 2, z0 - 1, CURTAIN_GLASS)
        p.door(x1 - 4, y, 10, OFFICE_DOOR, 'south')
    p.door(c, 0, 2, SECURITY_DOOR, 'north')
    p.fill(c - 1, 0, 2, c - 1, 3, 2, NAVY)
    p.fill(c + 1, 0, 2, c + 1, 3, 2, NAVY)
    p.door(c + 2, 0, z0 - 1, SECURITY_DOOR, 'south')
    p.door(c + 2, 0, 10, OFFICE_DOOR, 'south')
    p.words('HANGAR 2   69 x 81', c + 0.5, 6.0, 1.95, 180, 5)
    p.words('HANGAR 2', c + 0.5, top + 0.3, z1 + 6.05, 0, 9)
    shop_floor(p, x0 + 3, z0 + 8, z1 - 4, 1)
    shop_floor(p, x1 - 3, z0 + 8, z1 - 4, -1)
    p.put('hangar/fire_truck', 4, 0, z1 + 8, 90)
    del roof
    return p


def airship_hangar(base):
    """Two HANGAR3 plots end to end, 77 × 163 clear and 47 high, with doors shaped like orange peel. After Hangar One, Moffett Field, California (1933)."""
    w, l = HANGARS['HANGAR3'][0], 2 * HANGARS['HANGAR3'][1] + 1
    p = Plan(base, w + 16, l + 44)
    c, z0, z1 = 46, 22, 22 + l - 1
    half, high = w // 2 + 1, 47
    x0 = c - half
    p.floor(0, 0, p.wide - 1, p.long - 1, CONCRETE)
    p.floor(x0, z0 - 1, c + half, z1 + 1, SHOP_FLOOR)
    top = curve(half, high, 1.85, 6)
    lights = lambda a: a % 42 in (14, 15, 16, 17)
    shell(p, x0, top, z0, z1, lambda a, z: (HANGAR_GLASS if z % 12 not in (0, 1) else HAZE) if lights(a) else HAZE if z % 12 else LIGHT_GRAY)
    for x in (x0, c + half):
        p.fill(x, 0, z0, x, top[0], z1, HAZE)
        p.fill(x, 0, z0, x, 1, z1, CONCRETE)
    for z in range(z0 + 2, z1, 12):                                    # arched trusses: an outer and an inner line, braced
        inner = curve(half - 4, high - 4, 1.85, 3)
        shell(p, x0 + 4, inner, z, z, lambda a, zz: 'stripped_bamboo_block[axis=y]')
        for i in range(0, len(inner), 3):
            x, y = x0 + 4 + i, inner[i]
            for yy in range(y + 1, top[min(len(top) - 1, i + 4)]):
                p.set(x, yy, z, LATTICE)
        for s in (-1, 1):
            x = c + s * (half - 2)
            for y in range(0, 14, 1):
                p.set(x, y, z, LATTICE if y % 4 else girder('x'))
    for x in (c - 14, c + 14):                                         # catwalks and lamps under the roof
        y = 35
        p.fill(x - 1, y, z0, x + 1, y, z1, GRATE)
        for s in (-2, 2):
            p.fill(x + s, y + 1, z0, x + s, y + 1, z1, HANDRAIL)
            p.fill(x + s, y, z0, x + s, y, z1, girder('z'))
        for z in range(z0 + 6, z1, 12):
            p.set(x, y - 1, z, LAMP)
    # doors: quarter domes on rails. The north pair is shut, the south pair is rolled back.
    for z, way, shut in ((z0 - 1, -1, True), (z1 + 1, 1, False)):
        for s in (-1, 1):
            for x in range(-half, half + 1):
                for y in range(0, high + 1):
                    t = 1 - (y / (high + 0.4)) ** 1.85
                    if t <= 0:
                        continue
                    wide = (half + 0.4) * t ** (1 / 1.85) if y > 6 else half + 0.4
                    if abs(x) > wide:
                        continue
                    k = math.sqrt(max(0, 1 - (x / (half + 0.4)) ** 2)) * 15 * (wide / (half + 0.4))
                    if shut:
                        if (x < 0) == (s < 0) or x == 0:
                            zz = z + way * round(k)
                            nxt = z + way * round(math.sqrt(max(0, 1 - ((abs(x) + 1) / (half + 0.4)) ** 2)) * 15 * (wide / (half + 0.4)))
                            p.fill(c + x, y, min(zz, nxt), c + x, y, max(zz, nxt), WHITE if y % 9 == 8 else LIGHT_GRAY if x % 13 else HAZE)
                    elif abs(x) > half * 0.62 and (x < 0) == (s < 0):  # what is left of an open door
                        zz = z + way * round(k)
                        nxt = z + way * round(math.sqrt(max(0, 1 - ((abs(x) + 1) / (half + 0.4)) ** 2)) * 15 * (wide / (half + 0.4)))
                        p.fill(c + x, y, min(zz, nxt), c + x, y, max(zz, nxt), WHITE if y % 9 == 8 else LIGHT_GRAY if x % 13 else HAZE)
        for x in range(-half, half + 1):                               # the curved rail on the ground
            k = round(math.sqrt(max(0, 1 - (x / (half + 0.4)) ** 2)) * 15)
            p.set(c + x, -1, z + way * k, girder('x'))
    p.fill(c, -1, z0, c, -1, p.long - 1, YELLOW_Z)
    for i in range(2):                                                 # both plots marked on the floor
        a = z0 + i * 82
        p.frame(c - w // 2 + 3, a, c + w // 2 - 3, a + 80, -1, HAZARD)
        spot(p, 'Strategic bomber', c, a + 13)
    # shops along both sides, a stair tower up to a catwalk
    for s in (-1, 1):
        x = c + s * (half - 9)
        for z in range(z0 + 18, z1 - 20, 40):
            a, b = sorted((x, x + s * 5))
            p.room(a, 0, z, b, 3, z + 14, STUCCO, TILE, 'smooth_quartz')
            p.door(x, 0, z + 7, SECURITY_DOOR, 'east' if s < 0 else 'west')
            p.fill(x, 1, z + 2, x, 2, z + 4, CURTAIN_GLASS)
            p.fill(x, 1, z + 10, x, 2, z + 12, CURTAIN_GLASS)
            p.set((a + b) // 2, 4, z + 4, 'sea_lantern')
            p.fill(x + s * 4, 0, z + 1, x + s * 4, 0, z + 12, 'smithing_table')
    stair_tower(p, c - 22, z0 + 60, 0, 6)                              # six flights end level with the catwalk
    p.fill(c - 18, 35, z0 + 67, c - 16, 35, z0 + 67, GRATE)
    p.fill(c - 16, 36, z0 + 67, c - 16, 36, z0 + 67, 'air')
    p.words('HANGAR 3   2 x 77 x 81', c + 0.5, 0.05, z1 + 18.5, 0, 6)
    return p


def bomber_shelter(base):
    """77 × 39 clear and 17 high: a fabric arch with doors that fold back like an eyelid. After the B-2 Shelter System, Diego Garcia."""
    p = Plan(base, 91, 61)
    c, z0, z1 = 45, 7, 45
    half, high = 39, 18
    x0 = c - half
    p.floor(0, 0, 90, 60, CONCRETE)
    p.floor(x0, z0 - 1, c + half, z1 + 1, EPOXY)
    top = curve(half, high, 2.6, 2)
    shell(p, x0, top, z0, z1, lambda a, z: LIGHT_GRAY if z % 6 == 1 else WHITE if a % 24 not in (11, 12) else FROSTED, ground=True)
    for z in range(z0, z1 + 1, 6):                                     # aluminium frames inside
        inner = curve(half - 2, high - 2, 2.6, 0)
        shell(p, x0 + 2, inner, z, z, lambda a, zz: LATTICE)
    for x in range(c - 30, c + 31, 12):
        for z in (z0 + 9, z0 + 21, z0 + 33):
            p.set(x, top[x - x0] - 3, z, LAMP)
            p.set(x, top[x - x0] - 2, z, 'copper_chain[axis=y]')
    # the clamshells: quarter domes that turn about the ground at each side. The back is shut, the front folded up.
    for z, way, shut in ((z0 - 1, -1, True), (z1 + 1, 1, False)):
        for x in range(-half, half + 1):
            h = top[x + half]
            if shut:                                                   # a quarter of an ellipsoid, six deep
                last = None
                for y in range(0, h + 1):
                    k = round(6 * math.sqrt(max(0, 1 - (y / (h + 0.4)) ** 2)) * math.sqrt(max(0, 1 - (x / (half + 0.4)) ** 2)))
                    p.fill(c + x, y, z + way * k, c + x, y, z + way * (last if last is not None else k), LIGHT_GRAY if x % 13 == 0 else WHITE)
                    last = k
            else:                                                      # folded: three ribs stacked above the opening
                for i in range(3):
                    y = h + 1 - i * 2 if abs(x) < half - 6 else h
                    p.fill(c + x, max(0, y - 1), z + i, c + x, max(0, y), z + i, HAZE if i % 2 else WHITE)
    p.fill(c, -1, z0, c, -1, 60, YELLOW_Z)
    spot(p, 'Jet fighter', c - 24, z0 + 8)
    spot(p, 'Jet fighter', c + 24, z0 + 8)
    p.frame(c - 28, z0 + 4, c + 28, z1 - 4, -1, WHITE)
    for x in (x0 - 3, c + half + 3):                                   # air conditioning, generators and guy ropes
        p.fill(x - 1, 0, 14, x + 1, 1, 19, LOUVERS)
        p.put('cargo/generator', x, 0, 26, 0)
        for z in (9, 33, 43):
            p.fill(x - 1, 0, z, x + 1, 0, z + 1, CONCRETE)
    shop_floor(p, x0 + 5, z0 + 6, z1 - 4, 1)
    shop_floor(p, c + half - 5, z0 + 6, z1 - 4, -1)
    p.put('base/light_tower', 8, 0, 54, 0)
    p.put('base/light_tower', 82, 0, 54, 0)
    return p


def alert_hangar(base):
    """Four pockets of 17 × 23, each with doors front and back, and the crew's rooms between them. After the US Air Defense Command's alert hangars of the 1950s."""
    w, l = air_plot('Jet fighter')
    p = Plan(base, 99, 51)
    p.floor(0, 0, 98, 50, CONCRETE)
    p.floor(0, 38, 98, 50, ASPHALT)
    z0, z1, high = 9, 9 + l + 1, 9
    for i, x0 in enumerate((2, 20, 60, 78)):
        x1 = x0 + w + 1
        p.room(x0, 0, z0, x1, high, z1, PANEL, EPOXY)
        p.walls(x0, 0, z0, x1, 1, z1, NAVY)
        c = (x0 + x1) // 2
        p.gable(x0, z0, x1, z1, high + 1, CORRUGATED, 'z', 0, PANEL, step=3)
        for z in (z0 + 6, z0 + 12, z0 + 18):
            truss(p, x0 + 1, x1 - 1, high, z, 3, under=True)
            roof_lights(p, (c - 4, c + 4), (z,), high - 1)
        for z in (z0, z1):
            p.clear(x0 + 1, 0, z, x1 - 1, high - 2, z)
            p.fill(x0 + 1, high - 1, z, x1 - 1, high - 1, z, HAZARD)
            for a in (x0 + 1, x1 - 4):                                 # tall leaves that swing out
                p.fill(a if a == x0 + 1 else x1 - 1, 0, z + (1 if z == z1 else -4), a if a == x0 + 1 else x1 - 1, high - 2, z + (4 if z == z1 else -1), 'waxed_oxidized_copper')
        spot(p, 'Jet fighter', c, z0 + 1)
        p.fill(c, -1, z0 + 1, c, -1, 50, YELLOW_Z)
        p.put('hangar/power_cart', x0 + 2, 0, z0 + 4, 0)
        p.put('hangar/tool_chest', x1 - 2, 0, z0 + 5, 90)
        p.words(str(i + 1), c + 0.5, high + 0.3, z1 + 1.05, 0, 5)
    # the crew: two floors, a pole and a stair, and doors straight into the pockets
    a, b = 39, 59
    for k in range(2):
        y = k * 5
        p.room(a, y, z0 - 2, b, y + 3, z1 + 2, HULL_RED, LINO)
        for x in range(a + 3, b - 3, 5):
            for z in (z0 - 2, z1 + 2):
                p.fill(x, y + 1, z, x + 2, y + 2, z, CURTAIN_GLASS)
        for x in (a + 5, b - 5):
            for z in (z0 + 4, z0 + 12, z0 + 20):
                p.set(x, y + 3, z, 'sea_lantern')
    p.floor(a, z0 - 2, b, z1 + 2, DECK_GRAY, 9)
    p.frame(a, z0 - 2, b, z1 + 2, 10, HULL_RED)
    c = 49
    p.fill(c - 1, 0, z1 + 2, c + 1, 3, z1 + 2, HULL_RED)
    p.door(c, 0, z1 + 2, SECURITY_DOOR, 'south')
    for i in range(5):
        p.fill(b - 2, i, z0 + 14 + i, b - 1, i, z0 + 14 + i, stair(PLATE, 'south'))
        p.clear(b - 2, max(i + 1, 4), z0 + 14 + i, b - 1, i + 3, z0 + 14 + i)
    p.fill(b - 3, 5, z0 + 14, b - 3, 5, z0 + 17, HANDRAIL)
    p.fill(c - 1, 4, z0 + 8, c + 1, 4, z0 + 10, 'air')                 # the pole
    p.fill(c, 0, z0 + 9, c, 8, z0 + 9, 'iron_bars' if 'iron_bars' in p.registry else HANDRAIL)
    for x, z in ((c - 2, z0 + 9), (c + 2, z0 + 9), (c, z0 + 7)):
        p.set(x, 5, z, HANDRAIL)
    for x, way in ((a, 'west'), (b, 'east')):
        p.fill(x, 0, z0 + 11, x, 3, z0 + 11, HULL_RED)
        p.door(x, 0, z0 + 11, FIRE_DOOR, way)
    p.fill(20, 0, z0 + 10, 21, 3, z0 + 12, 'air')                      # and from pocket to pocket
    p.fill(77, 0, z0 + 10, 79, 3, z0 + 12, 'air')
    for z in (z0 + 1, z0 + 5):
        for x, face in ((a + 3, 'west'), (a + 8, 'west'), (b - 8, 'east'), (b - 3, 'east')):
            p.bed(x, 5, z, 'blue_bed', face)
    for z in (z0 + 16, z0 + 19):
        for x in (a + 4, a + 7, a + 10):
            p.put('hangar/ready_room_chair', x, 0, z, 180)
    p.fill(a + 1, 0, z0 - 1, a + 8, 0, z0 - 1, 'lapis_block')
    p.put('base/siren', c, 10, z0 + 8, 0)
    p.words('ALERT', c + 0.5, 6.1, z1 + 3.05, 0, 5)
    return p


def mountain_airbase(base):
    """A hangar inside a hill: a tunnel 19 wide with two doors, parking for nine jets, briefing room, power and fuel. After Željava, Yugoslavia (1968)."""
    w, l = air_plot('Jet fighter')
    p = Plan(base, 115, 101)
    p.floor(0, 82, 114, 100, ASPHALT)
    ground = hill(p, 0, 0, 114, 84, 27, 7, 'south')
    left, right, high, back = 27, 87, 11, 24

    bore(p, left - 10, back, left + 10, 84, high)
    bore(p, right - 10, back, right + 10, 84, high)
    bore(p, left - 10, back - 10, right + 10, back + 10, high)
    for x0 in (left, right):                                           # open the corners again
        p.clear(x0 - 9, 0, back - 9, x0 + 9, 6, back + 11)
    p.clear(left - 9, 0, back - 8, right + 9, 6, back + 8)
    for c in (left, right):                                            # portals with a thick rolling door
        p.fill(c - 14, 0, 79, c + 14, 14, 82, CONCRETE)
        p.clear(c - 10, 0, 79, c + 10, high - 2, 82)
        p.fill(c + 5, 0, 80, c + 10, high - 2, 81, HAZE)
        p.fill(c + 5, 0, 82, c + 5, high - 2, 82, HAZARD)
        p.fill(c - 14, -1, 80, c + 14, -1, 80, girder('x'))
        p.fill(c - 10, high - 1, 82, c + 10, high - 1, 82, HAZARD)
        for x in (c - 14, c + 14):
            for k in range(8):                                         # wing walls hold back the hill
                p.fill(x, 0, 83 + k, x, 13 - k, 83 + k, CONCRETE)
        p.fill(c - 14, -1, 83, c + 14, -1, 100, ASPHALT)
        p.fill(c, -1, back, c, -1, 100, YELLOW_Z)
        for z in range(back, 80, 8):
            for x in (c - 5, c + 5):
                p.set(x, high - 1, z, LAMP)
    p.fill(left, -1, back, right, -1, back, YELLOW_X)
    for x in range(left + 12, right - 8, 8):
        for z in (back - 5, back + 5):
            p.set(x, high - 1, z, LAMP)
    for c in (left, right):                                            # parking: nose to tail in the legs, side by side at the back
        for z in (back + 14, back + 14 + l + 2):
            if z + l < 80:
                spot(p, 'Jet fighter', c, z)
    # side rooms between the legs, reached through steel doors
    for i, (z, name) in enumerate(((44, 'BRIEFING'), (58, 'POWER'))):
        p.clear(left + 14, 0, z, right - 14, 4, z + 8)
        p.walls(left + 13, 0, z - 1, right - 13, 5, z + 9, CONCRETE)
        p.floor(left + 13, z - 1, right - 13, z + 9, TILE)
        p.fill(left + 13, 5, z - 1, right - 13, 5, z + 9, CONCRETE)
        for c, s in ((left, 1), (right, -1)):
            a, b = sorted((c + s * 10, c + s * 13))
            p.clear(a, 0, z + 3, b, 2, z + 5)
            p.fill(a, -1, z + 3, b, -1, z + 5, TILE)
            p.fill(a, 3, z + 2, b, 3, z + 6, CONCRETE)
            for zz in (z + 2, z + 6):
                p.fill(a, 0, zz, b, 3, zz, CONCRETE)
            p.fill(c + s * 12, 0, z + 3, c + s * 12, 2, z + 3, HAZARD)
            p.fill(c + s * 12, 0, z + 5, c + s * 12, 2, z + 5, HAZARD)
            p.words(name, c + s * 9.4 + (0.5), 3.4, z + 4.5, 270 if s > 0 else 90, 3)
        for x in range(left + 18, right - 14, 8):
            p.set(x, 4, z + 4, 'sea_lantern')
        if i == 0:
            for x in range(left + 20, right - 18, 3):
                for zz in (z + 4, z + 6):
                    p.put('hangar/ready_room_chair', x, 0, zz, 180)
            p.fill(left + 24, 1, z, right - 24, 3, z, 'lapis_block')
        else:
            for x in range(left + 18, right - 18, 7):
                p.fill(x, 0, z + 1, x + 3, 1, z + 3, 'smoker[facing=south]')
                p.set(x + 1, 2, z + 2, 'purpur_pillar[axis=y]')
                p.fill(x + 1, 3, z + 2, x + 1, 4, z + 2, 'purpur_pillar[axis=y]')
    for x, z in ((30, 26), (52, 12), (66, 20), (80, 34), (44, 40), (60, 52), (88, 18), (22, 38), (70, 66), (46, 66)):
        h = ground(x, z)
        if h > 14:
            p.tree(x, z, h, 7)
    for x, z in ((57, 34), (40, 24)):                                  # radar and a gun on top
        h = ground(x, z)
        p.disc(x, z, 4, h - 1, CONCRETE)
        p.clear(x - 4, h, z - 4, x + 4, h + 4, z + 4)
        p.disc(x, z, 4, h, SANDBAGS, 3)
        p.put('base/interceptor_launcher', x, h, z, 0, 'base/interceptor_box', 'box', 45) if x == 57 else p.put('base/quad_50_mount', x, h, z, 0, 'base/quad_50_guns', 'guns', 40)
    for x in range(48, 67, 6):
        p.put('airfield/taxiway_light', x, 0, 86, 0, glow=True)
    p.put('hangar/tow_tractor', 57, 0, 92, 90)
    del w
    return p


BUILDINGS = [
    ('lattice_hangar', 'Lattice-vault hangar', 'hangars', lattice_hangar), ('type_c_hangar', 'Brick wartime hangar', 'hangars', type_c_hangar), ('bellman_hangar', 'Steel wartime hangar', 'hangars', bellman_hangar),
    ('blister_pen', 'Fighter pen with blister hangars', 'hangars', blister_pen), ('quonset_camp', 'Quonset camp', 'hangars', quonset_camp), ('seaplane_hangar', 'Domed seaplane hangar', 'hangars', seaplane_hangar),
    ('patrol_hangar', 'Patrol aircraft hangar', 'hangars', patrol_hangar), ('airship_hangar', 'Airship hangar', 'hangars', airship_hangar), ('bomber_shelter', 'Bomber shelter with clamshell doors', 'hangars', bomber_shelter),
    ('alert_hangar', 'Alert hangar, four pockets', 'hangars', alert_hangar), ('mountain_airbase', 'Air base inside a mountain', 'hangars', mountain_airbase),
]
