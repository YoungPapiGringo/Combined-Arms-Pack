"""Three big dry docks after real ones, and a floating dock. The other docks are in drydocks.py."""
import math

from classes import plot
from plan import *  # noqa: F401,F403
from plan import Plan, girder, quarter, stair
from yard import *  # noqa: F401,F403
from yard import BLUE_PAINT, WHITE_PAINT, YELLOW_PAINT, block, board, chamber, depth, gate, goliath, keel, marks, sea_line, shadow


def stepped_dock(base):
    """Granite dock of 17 × 105 with steps all the way round. After Dry Dock One, Norfolk Naval Shipyard, Virginia (1834)."""
    w, l, d = plot('Frigate')
    p = Plan(base, 55, 135)
    c, f = 27, depth(d) - 4                                            # old docks were deep for their size
    p.floor(0, 0, 54, 134, QUAY)
    z0 = 5
    half = chamber(p, c, 2, z0 + l - 8, w, f, 6, QUAY, stair(CONCRETE, 'north').split('_stairs')[0], True, 3)
    p.fill(c - w // 2, f, z0, c + w // 2, f, z0 + l - 8, 'andesite')
    gate(p, c, 2, half, f, BLACK, 3, TEAK)
    marks(p, c, z0, w, l, f)
    sea_line(p, c, half, 5, z0 + l - 8)
    for z in range(z0 + l - 8, z0 + l - 8 + half + 2):                 # and round the rounded end
        r = half + 1
        x = int(math.sqrt(max(0, (r + 0.4) ** 2 - (z - (z0 + l - 8)) ** 2)))
        nxt = int(math.sqrt(max(0, (r + 0.4) ** 2 - (z + 1 - (z0 + l - 8)) ** 2)))
        for s in (-1, 1):
            p.fill(c + s * min(x, nxt + 1), -1, z, c + s * x, -1, z, BLUE_PAINT)
        if z > z0 + l - 8:
            p.fill(c - half, -1, z0 + l - 7, c + half, -1, z0 + l - 7, 'air') if z == z0 + l - 7 else None
    keel(p, c, z0 + 4, z0 + l - 12, f, 5)
    shadow(p, 'Frigate', c, z0 + 2, f, DECK_GRAY)
    for z in (24, 58, 92):                                             # stone stairs cut into both sides
        for s, way in ((-1, 'west'), (1, 'east')):
            x, y = c + s * (w // 2), f + 1
            while y < 0:
                for k in range(2):
                    p.fill(x + s, y, z + k, x + s, -1, z + k, 'air')
                    p.set(x + s, y, z + k, stair(CONCRETE, way))
                    p.fill(x + s, f, z + k, x + s, y - 1, z + k, QUAY)
                x, y = x + s, y + 1
    for z in range(10, 118, 14):
        for s in (-1, 1):
            p.set(c + s * (half + 2), 0, z, 'daylight_detector' if z % 28 == 10 else 'flower_pot')
            p.lamp_post(c + s * (half + 5), z + 7)
    # an engine house in red brick with a tall chimney, and a hand crane
    p.room(3, 0, 112, 15, 6, 126, HULL_RED, SHOP_FLOOR)
    p.gable(3, 112, 15, 126, 7, DECK_GRAY, 'z', 1, HULL_RED)
    for z in (114, 118, 122):
        for x in (3, 15):
            p.fill(x, 2, z, x, 4, z + 1, CURTAIN_GLASS)
    p.fill(9, 0, 126, 9, 2, 126, HULL_RED)
    p.door(9, 0, 126, 'warped_door', 'south')
    for z in (115, 119, 123):
        p.fill(6, 0, z, 7, 1, z, 'blast_furnace[facing=east]')
    p.tube(20, 121, 2, 0, 21, HULL_RED, None)
    p.tube(20, 121, 2, 19, 21, BLACK, None)
    p.set(9, 6, 119, 'copper_lantern[hanging=true]')
    p.put('naval/crane_mount', 46, 0, 40, 270, 'naval/crane_jib', 'jib', 35)
    p.put('cargo/timber_stack', 50, 0, 60, 0)
    p.put('cargo/barrels', 49, 0, 52, 0)
    for x, z in ((49, 122), (43, 128), (36, 130)):
        p.tree(x, z, 0, 6)
    board(p, 'Frigate', 27, 132)
    return p


def goliath_dock(base):
    """Building dock of 25 × 175 under two yellow gantry cranes, with a wide assembly ground beside it. After Harland & Wolff, Belfast."""
    w, l, d = plot('Amphibious ship')
    p = Plan(base, 91, 197)
    c, f = 28, depth(d)
    p.floor(0, 0, 90, 196, CONCRETE)
    z0 = 6
    half = chamber(p, c, 2, z0 + l - 1, w, f, 1, CONCRETE, None, False, 3)
    p.fill(c - half - 3, f, 0, c + half + 3, f, 1, CONCRETE)
    gate(p, c, 2, half, f, HULL_RED, 4)
    marks(p, c, z0, w, l, f)
    keel(p, c, z0 + 5, z0 + l - 6, f, 6)
    shadow(p, 'Amphibious ship', c, z0 + 2, f, DECK_GRAY)
    sea_line(p, c, half, 6, z0 + l - 1)
    for x in (c - half - 1, c + half + 1):
        p.fill(x, 0, 7, x, 0, z0 + l, GUARD)
    p.fill(c - half, 0, z0 + l + 1, c + half, 0, z0 + l + 1, GUARD)
    for z in range(16, 180, 20):
        for x in (c - half, c + half):
            p.set(x, -3, z, LAMP)
        for x, way in ((c - half, 'east'), (c + half, 'west')):
            if z % 60 == 16:
                p.set(x + (-1 if way == 'east' else 1), 0, z, 'air')
                for y in range(f + 1, 0):
                    p.set(c - w // 2 if way == 'east' and y < f + 1 + (-1 - f) // 2 else x if way == 'east' else c + w // 2 if y < f + 1 + (-1 - f) // 2 else x, y, z, f'ladder[facing={way}]')
    left, right = 5, 85
    for x in (left, right):                                            # crane rails
        p.fill(x - 1, -1, 4, x + 1, -1, 192, DECK_GRAY)
        p.fill(x, -1, 4, x, -1, 192, girder('z'))
    goliath(p, left, right, 62, 50, YELLOW_PAINT, WHITE_PAINT, 13, 0.62)
    goliath(p, left, right, 134, 56, YELLOW_PAINT, WHITE_PAINT, 13, 0.3)
    # the assembly ground: sections of ship on stands
    p.floor(50, 6, 80, 188, ASPHALT)
    for i, (z, high) in enumerate(((22, 8), (44, 11), (84, 7), (108, 10), (156, 8))):
        p.frame(53, z - 2, 77, z + 12, -1, WHITE)
        p.fill(55, 1, z, 75, high, z + 10, PRIMER if i % 2 else HAZE)
        for y in range(2, high, 4):
            p.clear(56, y, z, 74, min(y + 2, high - 1), z + 9)
        for x in (57, 65, 73):
            for zz in (z + 1, z + 9):
                p.set(x, 0, zz, DOCK_WOOD)
        p.fill(65, 2, z, 65, high - 1, z + 9, 'acacia_wood[axis=y]')
    p.put('port/scaffold', 51, 0, 48, 270)
    p.put('port/welding_set', 52, 0, 100, 60)
    p.put('cargo/steel_beams', 60, 0, 130, 0)
    p.put('cargo/pipe_stack', 68, 0, 130, 0)
    block(p, 38, 184, 60, 193, 2, PANEL, CURTAIN_GLASS)
    for x, z in ((2, 20), (2, 100), (2, 180), (88, 20), (88, 100), (88, 180)):
        p.mast(x, z)
    board(p, 'Amphibious ship', 20, 194)
    return p


def carrier_dock(base):
    """Dock of 45 × 173 for carriers, spanned by a blue gantry crane that lifts whole sections. After Dry Dock 12, Newport News, Virginia. 1:2."""
    w, l, d = plot('Aircraft carrier')
    p = Plan(base, 121, 197)
    c, f = 40, depth(d)
    p.floor(0, 0, 120, 196, CONCRETE)
    z0 = 7
    half = chamber(p, c, 3, z0 + l - 1, w, f, 1, CONCRETE, None, False, 3)
    p.fill(c - half - 3, f, 0, c + half + 3, f, 2, CONCRETE)
    gate(p, c, 3, half, f, HULL_RED, 4)
    marks(p, c, z0, w, l, f)
    keel(p, c, z0 + 5, z0 + l - 6, f, 7)
    for s in (-13, 13):
        for z in range(z0 + 11, z0 + l - 10, 9):
            p.set(c + s, f + 1, z, DOCK_WOOD)
    shadow(p, 'Aircraft carrier', c, z0 + 3, f, DECK_GRAY)
    for x in (c - half - 1, c + half + 1):
        p.fill(x, 0, 8, x, 0, z0 + l, GUARD)
    sea_line(p, c, half, 7, z0 + l - 1)
    p.fill(c - half, 0, z0 + l + 1, c + half, 0, z0 + l + 1, GUARD)
    for z in (30, 90, 150):                                            # stair wells beside the dock
        for s, way in ((-1, 'west'), (1, 'east')):
            a = c + s * (half + 1)
            p.set(a, 0, z, 'air')
            for i, y in enumerate(range(f + 1, 0)):
                zz = z + (-1 - f) - 1 - i
                x = c + s * (half + 1)
                p.fill(x, f + 1, zz, x, 0 if y > -4 else -1, zz, 'air')
                p.set(x, y, zz, stair(PLATE, 'north'))
                p.set(x, 0, zz, GUARD) if y < -3 else None
            p.fill(c + s * half, f + 1, z + 6, c + s * half, f + 3, z + 7, 'air')
            p.fill(a, f + 1, z + (-1 - f), a, f + 3, z + (-1 - f), 'air')
            p.fill(c + s * (w // 2 + 1), f + 1, z + (-1 - f), a, f + 3, z + (-1 - f), 'air')
            del way
    for z in range(16, 180, 18):
        for s in (-1, 1):
            p.set(c + s * half, -3, z, LAMP)
    left, right = 8, 112
    for x in (left, right):
        p.fill(x - 1, -1, 4, x + 1, -1, 192, DECK_GRAY)
        p.fill(x, -1, 4, x, -1, 192, girder('z'))
    goliath(p, left, right, 104, 45, BLUE_PAINT, WHITE_PAINT, 15, 0.7)
    # the platen: carrier sections being put together
    p.floor(68, 6, 107, 190, ASPHALT)
    for i, (z, high, wide) in enumerate(((20, 11, 33), (52, 8, 29), (126, 12, 33), (160, 7, 25))):
        a = 87 - wide // 2
        p.frame(a - 2, z - 2, a + wide + 1, z + 16, -1, WHITE)
        p.fill(a, 1, z, a + wide - 1, high, z + 14, PRIMER if i % 2 else HAZE)
        for y in range(2, high, 4):
            for x in range(a + 1, a + wide - 2, 8):
                p.clear(x, y, z, min(x + 6, a + wide - 2), min(y + 2, high - 1), z + 13)
        for x in range(a + 2, a + wide - 1, 7):
            for zz in (z + 1, z + 13):
                p.set(x, 0, zz, DOCK_WOOD)
    p.fill(75, 13, 22, 82, 22, 30, HAZE)                               # the island, waiting for the last lift
    p.fill(76, 17, 21, 81, 18, 31, BRIDGE_GLASS)
    p.fill(75, 20, 22, 82, 20, 22, 'stripped_pale_oak_wood[axis=y]')
    for x, z in ((3, 24), (3, 104), (3, 184), (117, 24), (117, 104), (117, 184)):
        p.mast(x, z)
    block(p, 60, 186, 100, 194, 3, PANEL, CURTAIN_GLASS)
    p.put('port/scaffold', 69, 0, 56, 270)
    p.put('port/welding_set', 70, 0, 118, 90)
    board(p, 'Aircraft carrier', 30, 194, 0, ', 1:2')
    return p


def sectional_dock(base):
    """Floating dock of 25 × 185 made of eleven sections that sailed separately and were joined on the spot. After USS Artisan (ABSD-1)."""
    w, l, d = plot('Battleship')
    n, part = 11, 17
    p = Plan(base, 47, n * part + 2)
    c, half = 23, w // 2 + 1
    x0, x1 = c - half - 9, c + half + 9
    for i in range(n):
        z = 1 + i * part
        p.fill(x0, -8, z, x1, -2, z + part - 2, HULL_RED if i % 2 else BLACK)
        p.fill(x0 + 1, -7, z + 1, x1 - 1, -3, z + part - 3, 'air')
        p.fill(x0, -3, z, x1, -2, z + part - 2, OLIVE)
        p.fill(x0, -1, z, x1, -1, z + part - 2, DECK_GRAY)
        p.fill(x0 + 2, -1, z + part - 1, x1 - 2, -1, z + part - 1, STEEL) if i < n - 1 else None
        for a in (c - half - 5, c + half + 1):                         # each section carries its own piece of wing wall
            p.fill(a, 0, z + 1, a + 4, 13, z + part - 3, OLIVE)
            p.clear(a + 1, 0, z + 2, a + 3, 5, z + part - 4)
            p.clear(a + 1, 7, z + 2, a + 3, 12, z + part - 4)
            p.floor(a, z + 1, a + 4, z + part - 3, PLATE, 13)
            inner = a + 4 if a < c else a
            for zz in (z + 4, z + 11):
                p.set(inner, 9, zz, 'light_gray_stained_glass')
            p.set(inner, 4, z + 7, LAMP)
            for xx in (a, a + 4):
                p.fill(xx, 14, z + 1, xx, 14, z + part - 3, GUARD)
            if i < n - 1:
                p.fill(a + 1, 13, z + part - 2, a + 3, 13, z + part, GRATE)
            p.door(inner, 0, z + 3, 'pale_oak_door', 'east' if a < c else 'west')
            for y in range(0, 14):
                p.set(a + 2, y, z + 2, 'ladder[facing=south]')
            if i in (2, 8):
                p.put('naval/crane_mount', a + 2, 14, z + 8, 270 if a < c else 90, 'naval/crane_jib', 'jib', 45)
    z0 = 2
    marks(p, c, z0, w, l, -1)
    keel(p, c, z0 + 6, z0 + l - 6, -1, 7)
    shadow(p, 'Battleship', c, z0 + 2, -1, LIGHT_GRAY)
    p.put('port/welding_set', c + 9, 0, 40, 200)
    p.put('port/scaffold', c - 10, 0, 90, 270)
    p.words(f'BATTLESHIP DOCK\n{w} x {l}', c + 0.5, 0.05, 0.4, 180, 2)
    return quarter(p)                                                  # it lies along the yard, bow to the east


BUILDINGS = [('sectional_dock', 'Sectional floating dock', 'harbour', sectional_dock)]     # the dry docks are in drydocks.py
