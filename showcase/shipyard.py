"""One building plot for every ship class at the proposed size, each after a real yard. The water is in the north.

The clear floor of every dock, slip and hall here is exactly the plot of its class in classes.py.
"""
import math

from classes import hull, plot
from plan import *  # noqa: F401,F403
from plan import Plan, girder, quarter, slab, stair
from yard import *  # noqa: F401,F403
from yard import (BLUE_PAINT, WHITE_PAINT, YELLOW_PAINT, block, board, chamber, depth, gate, goliath, hammerhead, keel, marks, roof_lights, sea, shadow, staging, stair_tower, tower, truss)


def pt_boat_shop(base):
    """Three berths of 9 × 21 under one glazed roof, and rails down into the water. After Elco's boat works at Bayonne, New Jersey."""
    w, l, _ = plot('PT boat')
    p = Plan(base, 45, 57)
    p.floor(0, 18, 44, 56, QUAY)
    x0, x1, z0, z1, eaves = 2, 42, 22, 52, 9
    p.room(x0, 0, z0, x1, eaves - 1, z1, LIGHT_GRAY, SHOP_FLOOR)
    p.walls(x0, 0, z0, x1, 1, z1, HULL_RED)
    for z in range(z0 + 2, z1 - 1, 5):
        for x in (x0, x1):
            p.fill(x, 3, z, x, 6, z + 3, HANGAR_GLASS)
    p.fill(x0 + 2, 3, z1, x1 - 2, 6, z1, HANGAR_GLASS)
    p.gable(x0, z0, x1, z1, eaves, GREEN_ROOF, 'z', 1, LIGHT_GRAY, step=3)
    top = eaves + 7                                                    # a glazed monitor along the ridge
    p.fill(17, top - 1, z0, 27, top + 2, z1, HANGAR_GLASS)
    p.clear(18, top - 3, z0 + 1, 26, top + 2, z1 - 1)
    p.fill(16, top + 3, z0 - 1, 28, top + 3, z1 + 1, GREEN_ROOF)
    for z in range(z0 + 5, z1, 8):
        truss(p, x0 + 1, x1 - 1, eaves, z, 3, under=True)
        roof_lights(p, (9, 22, 35), (z,), eaves - 1)
    for i, c in enumerate((9, 22, 35)):
        za = z0 + 5
        marks(p, c, za, w, l, -1)
        shadow(p, 'PT boat', c, za + 2, -1, DECK_GRAY)
        p.fill(c - 4, 0, z0, c + 4, 7, z0, 'air')                      # doors to the water, rolled up
        p.fill(c - 4, 7, z0, c + 4, 8, z0, GARAGE)
        for z in range(za + 3, za + l - 3, 4):
            p.set(c, 0, z, DOCK_WOOD)
        for x in (c - 2, c + 2):
            p.fill(x, -1, z0 - 4, x, -1, z0 + 4, girder('z'))
        if i != 1:
            staging(p, c - 5 if i == 0 else c + 5, za + 1, za + l - 2, 0, 1, -1 if i == 0 else 1)
    # the middle berth runs down a slip into the water; the others are lifted across
    p.fill(15, -7, 0, 29, -2, 21, CONCRETE)
    for i, z in enumerate(range(20, -1, -1)):
        y = -1 - i // 4
        p.clear(18, y + 1, z, 26, 0, z)
        p.fill(18, y, z, 26, y, z, DOCK_WOOD)
        for x in (20, 24):
            p.set(x, y, z, girder('z'))
        if y < -1:
            p.fill(18, y + 1, z, 26, -2, z, 'water') if y + 1 <= -2 else None
    for x in (16, 17, 27, 28):
        p.fill(x, -1, 0, x, -1, 21, QUAY)
    for x in (17, 27):
        p.fill(x, 0, 2, x, 0, 18, 'cherry_fence')
    p.fill(6, 0, z1 - 2, 14, 0, z1 - 2, 'smithing_table')
    p.fill(30, 0, z1 - 2, 38, 1, z1 - 2, 'stripped_mangrove_log[axis=x]')
    p.door(22, 0, z1, 'warped_door', 'south')
    p.put('hangar/tool_chest', 16, 0, 46, 0)
    p.put('naval/crane_mount', 38, 0, 20, 180, 'naval/crane_jib', 'jib', 30)
    p.put('cargo/timber_stack', 6, 0, 54, 90)
    board(p, 'PT boat', 33, 55)
    return p


def uboat_pens(base):
    """Four pens of 9 × 49 under six metres of concrete, two flooded and two dry, workshops behind. After Saint-Nazaire, France."""
    w, l, d = plot('Submarine, WW2')
    p = Plan(base, 73, 87)
    f = depth(d)
    p.floor(0, 0, 72, 86, QUAY)
    p.fill(0, 0, 2, 72, 17, 84, CONCRETE)
    p.clear(3, 0, 2, 69, 9, 82)
    pitch = 17
    for i in range(4):
        c = 11 + i * pitch
        dry = i in (1, 2)
        p.fill(c - 8, 0, 2, c - 7, 11, 60, CONCRETE) if i else None
        p.fill(c - 6, f - 1, 0, c + 6, -2, 2 + l + 3, CONCRETE)
        p.clear(c - 4, f + 1, 0, c + 4, -1, 1 + l + 1)
        z0 = 3
        if dry:
            sea(p, c, 0, 0, 4, f)
            gate(p, c, 1, 4, f, HULL_RED, 2)
            keel(p, c, z0 + 3, z0 + l - 3, f)
            shadow(p, 'Submarine, WW2', c, z0 + 2, f, DECK_GRAY)
            for x in (c - 3, c + 3):
                for z in range(8, l, 12):
                    p.set(x, f, z, LAMP)
        else:
            sea(p, c, 0, 1 + l + 1, 4, f)
        for x, way in ((c - 4, 'east'), (c + 4, 'west')):              # ladders, bollards and yellow edges
            for y in range(f + 1 if dry else -4, 0):
                p.set(x, y, 30, f'ladder[facing={way}' + (',waterlogged=true]' if not dry and y < -1 else ']'))
        for x in (c - 5, c + 5):
            p.fill(x, -1, 3, x, -1, 2 + l + 2, HAZARD)
            for z in range(8, l, 10):
                p.set(x, 0, z, 'flower_pot')
        for z in range(6, 60, 9):                                      # a travelling crane and lamps
            p.set(c, 9, z, PANEL_LAMP)
        for x in (c - 7 if i else 3, c + 8 if i < 3 else 69):
            p.fill(x, 8, 3, x, 8, 58, girder('z')) if p.get(x, 8, 10) == 'air' else None
        p.fill(c - 6, 8, 22 + i * 6, c + 7, 8, 23 + i * 6, HAZARD)
        p.fill(c - 6, 7, 2, c + 6, 9, 2, STEEL)                        # the armoured door, raised
        p.fill(c - 6, 6, 2, c + 6, 6, 2, HAZARD)
        p.words(str(i + 6), c + 0.5, 11.2, 1.95, 180, 7)
    # workshops behind the pens, on two floors
    p.fill(3, 0, 60, 69, 9, 60, CONCRETE)
    p.floor(3, 61, 69, 82, PLATE, 4)
    for x in range(3 + 16, 69, 17):
        p.fill(x, 0, 61, x, 9, 82, CONCRETE)
        for y in (0, 5):
            p.door(x, y, 72, 'waxed_copper_door', 'east')
    for i in range(4):
        c = 11 + i * 17
        p.clear(c - 1, 0, 60, c + 1, 2, 60)
        for y in (3, 9):
            p.set(c, y, 70, LAMP)
        for k in range(5):
            p.set(c + 3 + k - 2 if i % 2 else c - 3 + k, k, 80, stair(PLATE, 'east'))
            p.set(c + 3 + k - 2 if i % 2 else c - 3 + k, 4, 80, 'air')
        p.fill(c - 5, 0, 82, c + 5, 0, 82, ('smithing_table', 'lapis_block', 'fletching_table', 'chiseled_nether_bricks')[i])
        for z in (64, 68):
            p.bed(c - 3, 5, z, 'gray_bed', 'west')
            p.bed(c + 4, 5, z, 'gray_bed', 'west')
    p.put('submarine/torpedo_rack', 11, 0, 66, 90)
    p.put('hangar/hoist', 45, 0, 68, 0)
    p.fill(34, 0, 83, 38, 4, 84, 'air')                                # the land door
    p.fill(33, 5, 83, 39, 5, 84, HAZARD)
    # the roof: solid concrete, then walls that carry beams with gaps, to burst bombs before they reach it
    p.clear(1, 14, 3, 71, 17, 83)
    p.fill(2, 14, 4, 70, 14, 82, CONCRETE)
    for x in range(3, 71, 8):
        p.fill(x, 15, 5, x, 16, 81, CONCRETE)
    for z in range(5, 82, 3):
        p.fill(3, 17, z, 67, 17, z + 1, PLATE)
    for x, z in ((9, 12), (59, 12), (9, 74), (59, 74)):
        p.fill(x - 3, 15, z - 3, x + 3, 17, z + 3, CONCRETE)
        p.disc(x, z, 3, 18, SANDBAGS, 2)
        p.put('naval/aa_20mm_quad_mount', x, 18, z, 180, 'naval/aa_20mm_quad_barrels', 'barrels', 35)
    board(p, 'Submarine, WW2', 20, 85)
    return p


def submarine_hall(base):
    """Two berths of 11 × 81 in a hall 33 high, with a shiplift that lowers finished boats into the water. After Devonshire Dock Hall, Barrow, England."""
    w, l, d = plot('Submarine, modern')
    p = Plan(base, 45, 199)
    p.floor(0, 88, 44, 198, CONCRETE)
    c, lanes = 22, (13, 31)
    # the shiplift: a platform between two rows of winch towers, level with the ground
    p.fill(c - 14, -12, 0, c - 11, -2, 91, CONCRETE)
    p.fill(c + 11, -12, 0, c + 14, -2, 91, CONCRETE)
    p.floor(c - 14, 0, c - 11, 91, QUAY)
    p.floor(c + 11, 0, c + 14, 91, QUAY)
    p.fill(c - 9, -2, 4, c + 9, -2, 88, girder('x'))
    p.floor(c - 10, 4, c + 10, 88, 'dead_tube_coral_block')
    for z in range(6, 88, 9):
        for x in (c - 12, c + 12):
            p.fill(x - 1, 0, z, x + 1, 2, z + 2, BLUE_PAINT)
            p.fill(x - 1, 3, z, x + 1, 3, z + 2, slab(HAZE))
            p.fill(c - 10 if x < c else c + 10, 1, z + 1, x - 2 if x > c else x + 2, 1, z + 1, 'copper_chain[axis=x]')
        p.fill(c - 9, -1, z + 1, c + 9, -1, z + 1, girder('x'))
    for x in (c - 14, c + 14):
        p.fill(x, 0, 0, x, 0, 90, YELLOW_RAIL)
    marks(p, c, 5, w, l, -1)
    # rails from the platform to both berths
    p.floor(3, 89, 41, 97, ASPHALT)
    for lane in lanes:
        for x in (lane - 3, lane + 3):
            p.fill(x, -1, 92, x, -1, 190, girder('z'))
    for x in range(8, 38):
        for z in (91, 95):
            p.set(x, -1, z, girder('x'))
    # the hall
    x0, x1, z0, z1, top = 2, 42, 98, 194, 29
    p.fill(x0, 0, z0, x0, top, z1, 'waxed_oxidized_copper')
    p.fill(x1, 0, z0, x1, top, z1, 'waxed_oxidized_copper')
    p.fill(x0, 0, z1, x1, top, z1, 'waxed_oxidized_copper')
    p.fill(x0, 0, z0, x1, top, z0, 'waxed_oxidized_copper')
    p.floor(x0, z0, x1, z1, EPOXY)
    for lane in lanes:
        for x in (lane - 3, lane + 3):
            p.fill(x, -1, z0, x, -1, z1 - 4, girder('z'))
    for y in (0, 1, 2):
        p.walls(x0, y, z0, x1, y, z1, NAVY)
    p.walls(x0, 24, z0, x1, 25, z1, CURTAIN_GLASS)
    for z in range(z0, z1 + 1, 12):
        for x in (x0, x1):
            p.fill(x, 0, z, x, top, z, girder('y'))
    p.gable(x0, z0, x1, z1, top + 1, PANEL, 'z', 1, 'waxed_oxidized_copper', step=6)
    for lane in lanes:                                                 # one tall door for each berth, half open
        p.fill(lane - 7, 0, z0, lane + 7, 21, z0, 'air')
        p.fill(lane - 7, 14, z0, lane + 7, 21, z0, GARAGE)
        p.fill(lane - 7, 13, z0, lane + 7, 13, z0, HAZARD)
    for z in range(z0 + 6, z1, 12):
        truss(p, x0 + 1, x1 - 1, top - 1, z, 3, under=True)
        roof_lights(p, (lanes[0], c, lanes[1]), (z,), top - 2)
    for x in (x0 + 1, x1 - 1, c):
        p.fill(x, 20, z0 + 1, x, 20, z1 - 1, girder('z'))
    for z in range(z0 + 6, z1, 12):
        p.fill(c, 0, z, c, 19, z, girder('y'))
    for lane, z in ((lanes[0], 130), (lanes[1], 160)):                 # overhead cranes
        a, b = (x0 + 1, c) if lane < c else (c, x1 - 1)
        p.fill(a, 21, z, b, 22, z, YELLOW_PAINT)
        p.fill(a, 21, z + 3, b, 22, z + 3, YELLOW_PAINT)
        p.fill(lane - 1, 21, z + 1, lane + 1, 22, z + 2, HAZE)
        p.fill(lane, 13, z + 1, lane, 20, z + 1, 'copper_chain[axis=y]')
        p.set(lane, 12, z + 1, 'netherite_block')
    for lane in lanes:
        za = z0 + 5
        marks(p, lane, za, w, l, -1)
        shadow(p, 'Submarine, modern', lane, za + 2, -1, DECK_GRAY)
        for z in range(za + 6, za + l - 5, 5):
            for x in (lane - 1, lane, lane + 1):
                p.set(x, 0, z, DOCK_WOOD)
        staging(p, lane - 7 if lane < c else lane + 7, za + 12, za + 54, 0, 2, -1 if lane < c else 1)
    rings = za + 60                                                    # two hull rings waiting to be joined
    for lane, z in ((lanes[0], rings), (lanes[0], rings + 8)):
        for y in range(0, 10):
            for x in range(lane - 5, lane + 6):
                r = math.hypot(x - lane, y - 4.5)
                if 3.6 <= r <= 4.8:
                    p.fill(x, y, z, x, y, z + 3, PRIMER if y > 1 else 'acacia_wood[axis=z]')
    block(p, 6, 184, 38, 193, 2, PANEL, CURTAIN_GLASS, door=False)
    p.door(22, 0, 184, OFFICE_DOOR, 'north')
    p.fill(19, 0, z1, 25, 3, z1, 'waxed_oxidized_copper')
    p.door(22, 0, z1, SECURITY_DOOR, 'south')
    p.door(22, 0, 193, OFFICE_DOOR, 'south')
    p.words('DOCK HALL', c + 0.5, 25.4, z0 - 0.05, 180, 9)
    board(p, 'Submarine, modern', 10, 197)
    return p


def covered_slip(base):
    """A slip of 13 × 65 under a great timber roof with rows of windows, rounded at the land end. After No. 3 Covered Slip, Chatham, England (1838)."""
    w, l, d = plot('Corvette')
    p = Plan(base, 41, 95)
    c, z0, za = 20, 14, 74                                             # the straight part runs from z0 to za, then the round end
    p.floor(0, 12, 40, 94, QUAY)
    wall = 17
    high = lambda r: 6 + round((wall - r) * 1.45) if r > 9 else 6 + round(8 * 1.45) + round((9 - r) * 0.55)

    def dist(x, z):
        return abs(x - c) if z <= za else math.hypot(x - c, z - za)

    for x in range(0, 41):
        for z in range(z0, 95):
            r = dist(x, z)
            if r > wall + 0.4:
                continue
            p.set(x, -1, z, DOCK_WOOD)
            y = high(min(r, wall))
            outer = high(min(r + 1, wall)) if r + 1 <= wall + 0.4 else 0
            p.fill(x, max(outer + 1, 0) if outer < y else y, z, x, y, z, WHITE if r > wall - 1 and y <= 6 else 'polished_blackstone_bricks' if r > 9 else CORRUGATED)
            if r + 1 > wall + 0.4:                                     # the outer wall: white boards with windows
                a = z if z <= za else round(math.degrees(math.atan2(x - c, z - za)) / 3.4)
                p.fill(x, 0, z, x, 5, z, WHITE)
                if a % 5 in (1, 2, 3):
                    p.fill(x, 2, z, x, 4, z, FROSTED)
    for x in range(0, 41):                                             # two tiers of roof lights, all the way round
        for z in range(z0 + 1, 94):
            r = dist(x, z)
            a = z if z <= za else round(math.degrees(math.atan2(x - c, z - za)) / 5)
            y = high(min(r, wall))
            if a % 4 in (0, 1) and (13 <= r < 15 or 5 <= r < 7) and r <= wall and p.blocks.get((x, y, z)) not in (None, 'air'):
                p.set(x, y, z, CLEAR)
    for z in range(z0, za + 1, 6):                                     # timber posts and braces
        for s in (-1, 1):
            x = c + s * 9
            p.fill(x, 0, z, x, 17, z, 'stripped_mangrove_log[axis=y]')
            p.fill(x, 0, z, x, 0, z, CONCRETE)
            for i in range(1, 6):
                p.set(x - s * i, 12 + i, z, 'stripped_mangrove_log[axis=x]')
                if z + i <= za:
                    p.set(x, 12 + i, z + i, 'stripped_mangrove_log[axis=z]')
                if i < 5:
                    p.set(x + s * i, 9 + i if 9 + i < high(9 + i) else 9, z, 'stripped_mangrove_log[axis=x]')
        p.fill(c - 8, 18, z, c + 8, 18, z, 'stripped_mangrove_log[axis=x]')
        p.set(c, 17, z, 'copper_lantern[hanging=true]')
    for s in (-1, 1):
        p.fill(c + s * 9, 17, z0, c + s * 9, 17, za, 'stripped_mangrove_log[axis=z]')
        p.fill(c + s * 12, 0, z0 + 3, c + s * 15, 0, z0 + 3, 'smithing_table')
        for z in range(z0 + 4, za, 12):
            p.set(c + s * 13, 5, z, 'copper_lantern[hanging=true]') if p.get(c + s * 13, 6, z) != 'air' else None
            p.put('cargo/timber_stack', c + s * 13, 0, z + 5, 0) if z % 24 else p.put('cargo/barrels', c + s * 14, 0, z + 5, 90)
    # the slip: level under the roof, then down into the water
    marks(p, c, z0 + 3, w, l, -1)
    shadow(p, 'Corvette', c, z0 + 5, -1, 'stripped_mangrove_log[axis=z]')
    for z in range(z0 + 6, z0 + l - 2, 4):
        p.set(c, 0, z, DOCK_WOOD)
    p.fill(c - 9, -9, 0, c + 9, -2, z0 - 1, CONCRETE)
    for i, z in enumerate(range(z0 - 1, -1, -1)):
        y = -1 - i // 3
        p.clear(c - 6, y + 1, z, c + 6, 0, z)
        p.fill(c - 6, y, z, c + 6, y, z, DOCK_WOOD)
        if y + 1 <= -2:
            p.fill(c - 6, y + 1, z, c + 6, -2, z, 'water')
    p.fill(c - 8, -1, 0, c - 7, -1, z0, QUAY)
    p.fill(c + 7, -1, 0, c + 8, -1, z0, QUAY)
    p.fill(c - 1, 0, 88, c + 1, 3, 93, 'air')
    for z in range(88, 94):
        for x in (c - 1, c, c + 1):
            if dist(x, z) > wall - 2 and dist(x, z) <= wall + 0.4:
                p.clear(x, 0, z, x, 3, z)
    board(p, 'Corvette', 6, 93)
    return p


def destroyer_ways(base):
    """Two building berths of 13 × 81 side by side with staging, cranes and a plate shop. After the wartime shipways at Boston Navy Yard."""
    w, l, d = plot('Destroyer, WW2')
    p = Plan(base, 63, 123)
    lanes = (16, 46)
    p.floor(0, 6, 62, 122, CONCRETE)
    for c in lanes:
        p.fill(c - 8, -9, 0, c + 8, -2, 13, CONCRETE)
        for i, z in enumerate(range(11, -1, -1)):                      # the end of the ways runs into the water
            y = -1 - i // 2
            p.clear(c - 6, y + 1, z, c + 6, 0, z)
            p.fill(c - 6, y, z, c + 6, y, z, DOCK_WOOD)
            if y + 1 <= -2:
                p.fill(c - 6, y + 1, z, c + 6, -2, z, 'water')
        for x in (c - 7, c + 7):
            p.fill(x, -1, 0, x, -1, 12, QUAY)
        za = 13
        p.floor(c - 6, za, c + 6, za + l - 1, DOCK_WOOD)
        marks(p, c, za, w, l, -1)
        shadow(p, 'Destroyer, WW2', c, za + 2, -1, 'stripped_mangrove_log[axis=z]')
        keel(p, c, za + 4, za + l - 5, -1, 3)
        staging(p, c - 7, za + 2, za + l - 4, 0, 3, -1)
        staging(p, c + 7, za + 2, za + l - 4, 0, 3, 1)
        for z in range(za + 2, za + l, 12):                            # light masts
            for s in (-1, 1):
                p.fill(c + s * 9, 0, z, c + s * 9, 14, z, girder('y'))
                p.set(c + s * 9, 15, z, LAMP)
        for y in range(0, 9):
            p.set(c - 9, y, za + l - 3, 'ladder[facing=south]') if p.get(c - 9, y, za + l - 4) != 'air' else None
    c = 31                                                             # crane track between the berths, with two cranes
    for x in (c - 4, c + 4):
        p.fill(x, -1, 6, x, -1, 96, girder('z'))
    hammerhead(p, c, 34, 30, 22, 13, 7, way='x')
    p.put('port/portal_crane', c, 0, 74, 90)
    # frames of the next ship
    b, long = hull('Destroyer, WW2')
    c, za = lanes[1], 15
    for i in range(0, 48, 3):
        t = (i + 0.5) / long
        h = max(1, int(outline(t, b)))
        for x in (c - h, c + h):
            p.fill(x, 1, za + i, x, 6 if i > 8 else 7, za + i, PRIMER)
        p.fill(c - h, 1, za + i, c + h, 1, za + i, PRIMER)
        if i > 8:
            p.fill(c - h, 4, za + i, c + h, 4, za + i, girder('x'))
    p.fill(c, 1, za, c, 1, za + long - 1, PRIMER)
    # plate shop across the land end
    x0, x1, z0, z1 = 3, 59, 99, 119
    p.room(x0, 0, z0, x1, 8, z1, HULL_RED, SHOP_FLOOR)
    for x in range(x0 + 2, x1 - 3, 5):
        for z in (z0, z1):
            p.fill(x, 2, z, x + 3, 6, z, HANGAR_GLASS)
    for i in range(3):                                                 # sawtooth roof: glass to the north
        a = z0 + i * 7
        for k in range(7):
            p.fill(x0, 9 + (6 - k) // 2, a + k, x1, 9 + (6 - k) // 2, a + k, CORRUGATED)
        p.fill(x0, 9, a, x1, 12, a, HANGAR_GLASS)
        for x in (x0, x1):
            for k in range(7):
                p.fill(x, 9, a + k, x, 9 + (6 - k) // 2, a + k, HULL_RED)
    for lane in lanes:
        p.fill(lane - 4, 0, z0, lane + 4, 6, z0, 'air')
        p.fill(lane - 4, 6, z0, lane + 4, 7, z0, GARAGE)
    p.fill(26, 0, z1, 36, 5, z1, GARAGE)
    p.door(23, 0, z1, SECURITY_DOOR, 'south')
    for x in range(8, 58, 9):
        p.set(x, 8, 109, 'copper_lantern[hanging=true]')
        p.fill(x, 0, 113, x + 4, 0, 115, 'dead_tube_coral_block' if x % 2 else 'smithing_table')
    p.put('port/welding_set', 20, 0, 106, 0)
    p.put('cargo/steel_beams', 44, 0, 107, 90)
    board(p, 'Destroyer, WW2', 10, 121)
    return p


def stepped_dock(base):
    """Granite dock of 17 × 105 with steps all the way round. After Dry Dock One, Norfolk Naval Shipyard, Virginia (1834)."""
    w, l, d = plot('Frigate')
    p = Plan(base, 55, 135)
    c, f = 27, depth(d) - 4                                            # old docks were deep for their size
    p.floor(0, 0, 54, 134, QUAY)
    z0 = 5
    half = chamber(p, c, 2, z0 + l - 8, w, f, 6, QUAY, stair(CONCRETE, 'north').split('_stairs')[0], True, 3)
    p.fill(c - w // 2, f, z0, c + w // 2, f, z0 + l - 8, 'andesite')
    sea(p, c, 0, 1, half, f)
    p.fill(c - half - 3, f, 0, c + half + 3, f, 1, QUAY)
    gate(p, c, 2, half, f, BLACK, 3, TEAK)
    marks(p, c, z0, w, l, f)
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


def land_level_yard(base):
    """Two level berths of 17 × 107 with rails onto a floating dock that lowers the ship into the water. After Bath Iron Works, Maine."""
    w, l, d = plot('Destroyer, modern')
    p = Plan(base, 71, 251)
    lanes, edge = (18, 52), 116                                        # the shore is at z = 116
    p.floor(0, edge, 70, 250, CONCRETE)
    # the floating dock, tied up at the end of the first berth
    c, half = lanes[0], w // 2 + 3
    x0, x1 = c - half - 4, c + half + 4
    p.fill(x0, -7, 2, x1, -2, edge - 1, BLUE_PAINT)
    p.fill(x0 + 1, -6, 3, x1 - 1, -3, edge - 2, 'air')
    p.floor(x0, 2, x1, edge - 1, DECK_GRAY)
    for a in (x0, x1 - 3):
        p.fill(a, 0, 6, a + 3, 14, edge - 6, BLUE_PAINT)
        p.clear(a + 1, 0, 7, a + 2, 12, edge - 7)
        p.floor(a, 6, a + 3, edge - 6, PLATE, 14)
        p.fill(a, 15, 6, a, 15, edge - 6, GUARD)
        p.fill(a + 3, 15, 6, a + 3, 15, edge - 6, GUARD)
        inner = a + 3 if a == x0 else a
        p.fill(inner, 11, 6, inner, 12, edge - 6, WHITE_PAINT)
        for z in range(12, edge - 8, 12):
            p.set(inner, 5, z, LAMP)
        p.door(inner, 0, edge - 9, 'pale_oak_door', 'east' if a == x0 else 'west')
        ladder_x = a + 1 if a == x0 else a + 2
        for y in range(0, 15):
            p.set(ladder_x, y, edge - 7, 'ladder[facing=north]')
        p.put('naval/crane_mount', a + 1, 15, 40, 90 if a else 270, 'naval/crane_jib', 'jib', 35)
    marks(p, c, 5, w, l, -1)
    # both berths: rails, cradles, staging
    for lane in lanes:
        za = edge + 6
        for x in (lane - 5, lane - 2, lane + 2, lane + 5):
            p.fill(x, -1, edge - 1 if lane == c else edge + 1, x, -1, za + l + 2, girder('z'))
            if lane == c:
                p.fill(x, -1, 5, x, -1, edge - 1, girder('z'))
        marks(p, lane, za, w, l, -1)
        shadow(p, 'Destroyer, modern', lane, za + 2, -1, DECK_GRAY)
        for z in range(za + 6, za + l - 5, 8):
            p.fill(lane - 5, 0, z, lane + 5, 0, z, YELLOW_PAINT)
            p.set(lane, 0, z, DOCK_WOOD)
        staging(p, lane - 10, za + 10, za + 82, 0, 3, -1)
    for x in (30, 40, 65):                                             # crane tracks with three cranes
        p.fill(x, -1, edge + 1, x, -1, 228, HAZARD)
    p.put('port/portal_crane', 35, 0, 150, 270)
    p.put('port/portal_crane', 35, 0, 196, 90)
    p.put('port/portal_crane', 66, 0, 172, 90)
    for z in range(edge + 8, 228, 24):
        p.put('airfield/flight_line_mast', 3, 0, z, 0)
    # the assembly hall behind, with doors as tall as a ship's section
    x0, x1, z0, z1, top = 3, 67, 230, 248, 21
    p.room(x0, 0, z0, x1, top, z1, PANEL, EPOXY)
    p.walls(x0, 0, z0, x1, 4, z1, BLUE_PAINT)
    p.walls(x0, 16, z0, x1, 18, z1, CURTAIN_GLASS)
    p.fill(x0, top + 1, z0, x1, top + 1, z1, HAZE)
    p.frame(x0, z0, x1, z1, top + 2, slab(HAZE))
    for lane in lanes:
        p.fill(lane - 9, 0, z0, lane + 9, 15, z0, 'air')
        p.fill(lane - 9, 12, z0, lane + 9, 15, z0, GARAGE)
        p.fill(lane - 9, 11, z0, lane + 9, 11, z0, HAZARD)
        for i, z in enumerate((236, 240)):                             # a section of the next ship, standing in the hall
            p.fill(lane - 6, 1, z, lane + 6, 7 + i * 3, z + 2, PRIMER)
            p.clear(lane - 5, 2, z, lane + 5, 4, z + 2)
            p.clear(lane - 5, 6, z, lane + 5, 6 + i * 3, z + 2) if i else None
        roof_lights(p, (lane - 5, lane + 5), (236, 243), top)
    p.fill(33, 0, z1, 37, 3, z1, BLUE_PAINT)
    p.door(35, 0, z1, SECURITY_DOOR, 'south')
    p.words('ASSEMBLY HALL', 35.5, 6.5, z1 + 1.05, 0, 6)
    board(p, 'Destroyer, modern', 58, 250)
    return p


def gantry_slip(base):
    """Two slips of 15 × 119 inside a forest of steel towers with cranes on top. After the Arrol Gantry in Belfast, where Titanic was built."""
    w, l, d = plot('Cruiser')
    p = Plan(base, 59, 139)
    lanes, rows, high = (17, 41), (4, 29, 54), 37
    p.floor(0, 8, 58, 138, CONCRETE)
    for c in lanes:
        p.fill(c - 9, -9, 0, c + 9, -2, 12, CONCRETE)
        for i, z in enumerate(range(11, -1, -1)):
            y = -1 - i // 2
            p.clear(c - 7, y + 1, z, c + 7, 0, z)
            p.fill(c - 7, y, z, c + 7, y, z, DOCK_WOOD)
            if y + 1 <= -2:
                p.fill(c - 7, y + 1, z, c + 7, -2, z, 'water')
        for x in (c - 8, c + 8):
            p.fill(x, -1, 0, x, -1, 12, QUAY)
        za = 12
        p.floor(c - 7, za, c + 7, za + l - 1, DOCK_WOOD)
        marks(p, c, za, w, l, -1)
        shadow(p, 'Cruiser', c, za + 2, -1, 'stripped_mangrove_log[axis=z]')
        keel(p, c, za + 4, za + l - 5, -1, 3)
    towers = range(14, 134, 23)
    for x in rows:                                                     # three rows of towers
        for z in towers:
            tower(p, x - 2, z - 2, x + 2, z + 2, 0, high, band=8)
        truss(p, 10, 136, high - 3, x - 2, 4, axis='z')
        truss(p, 10, 136, high - 3, x + 2, 4, axis='z')
        truss(p, 10, 136, 18, x, 3, axis='z')
        p.fill(x - 1, high + 1, 10, x + 1, high + 1, 136, GRATE)
        for s in (-2, 2):
            p.fill(x + s, high + 1, 10, x + s, high + 1, 136, HANDRAIL)
    for z in towers:                                                   # and girders across them
        truss(p, rows[0] + 3, rows[1] - 3, high - 4, z, 5)
        truss(p, rows[1] + 3, rows[2] - 3, high - 4, z, 5)
        for c in lanes:
            p.set(c, high - 5, z, LAMP)
    for c, z in ((lanes[0], 48), (lanes[1], 92), (lanes[0], 106)):     # travelling cranes under the girders
        p.fill(c - 9, 31, z, c + 9, 32, z + 1, HULL_RED)
        p.fill(c, 14, z, c, 30, z, 'copper_chain[axis=y]')
        p.set(c, 13, z, 'netherite_block')
    hammerhead(p, rows[1], 72, high + 6, 18, 11, 5, way='x')           # the turning crane on the middle row
    p.clear(rows[1] - 1, high + 2, 71, rows[1] + 1, high + 5, 73)
    for x in (rows[0], rows[2]):                                       # stairs up between two towers, a ladder onto the top
        stair_tower(p, x - 2, 112, 0, 6)
        p.fill(x + 2, 35, 119, x + 2, high + 1, 119, girder('y'))
        p.ladder(x + 1, 36, high + 1, 119, 'west')
    for c in lanes:
        staging(p, c - 9, 40, 94, 0, 2, -1)
    p.put('cargo/steel_beams', 17, 0, 134, 90)
    p.put('port/welding_set', 41, 0, 134, 0)
    board(p, 'Cruiser', 29, 137)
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
    sea(p, c, 0, 1, half, f)
    gate(p, c, 2, half, f, HULL_RED, 4)
    marks(p, c, z0, w, l, f)
    keel(p, c, z0 + 5, z0 + l - 6, f, 6)
    shadow(p, 'Amphibious ship', c, z0 + 2, f, DECK_GRAY)
    p.fill(c - half - 1, -1, 6, c - half - 1, -1, z0 + l, HAZARD)
    p.fill(c + half + 1, -1, 6, c + half + 1, -1, z0 + l, HAZARD)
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
        p.put('airfield/flight_line_mast', x, 0, z, 0)
    board(p, 'Amphibious ship', 20, 194)
    return p


def battleship_lock(base):
    """Great dock of 25 × 185 with a sliding gate and water at both ends, so it's a lock too. After the Normandie Dock, Saint-Nazaire."""
    w, l, d = plot('Battleship')
    p = Plan(base, 71, 223)
    c, f = 35, depth(d)
    p.floor(0, 0, 70, 222, QUAY)
    z0, z1 = 12, 12 + l - 1
    half = chamber(p, c, 0, 222, w, f, 3, CONCRETE, None, False, 3)
    for a, b in ((0, 4), (z1 + 9, 222)):                               # water outside both gates
        sea(p, c, a, b, half, f)
        for y in range(f + 1, -1):
            i = min(3, (y - f - 1) * 4 // (-1 - f))
            for s in (-1, 1):
                for x in range(w // 2 + i + 1, half + 1):
                    p.fill(c + s * x, y, a, c + s * x, y, b, CONCRETE)
    for z, side in ((5, 1), (z1 + 4, -1)):                             # each gate slides into a chamber in the side
        p.fill(c - half - 3, f, z - 1, c + half + 3, f, z + 5, CONCRETE)
        a, b = (c + half + 1, c + half + 17) if side > 0 else (c - half - 17, c - half - 1)
        p.fill(a - 1, f, z - 2, b + 1, -2, z + 6, CONCRETE)
        p.clear(a, f + 1, z, b, -1, z + 4)
        p.fill(c - half, f + 1, z, c + half, -1, z + 4, HULL_RED if side > 0 else 'dead_tube_coral_block')
        p.fill(c - half, -1, z, c + half, -1, z + 4, PLATE)
        for zz in (z, z + 4):
            p.fill(c - half, 0, zz, c + half, 0, zz, YELLOW_RAIL)
        p.fill(a, -1, z, b, -1, z + 4, SAFETY_GRATE)
        p.fill(a, f + 1, z + 1, b, f + 1, z + 1, girder('x'))
        p.fill(a, f + 1, z + 3, b, f + 1, z + 3, girder('x'))
        h, k = (a + 8, z + 8) if side > 0 else (a + 2, z - 12)         # the winding house that pulls it
        p.room(h, 0, k, h + 6, 5, k + 8, CONCRETE, SHOP_FLOOR, CONCRETE)
        p.door(h if side > 0 else h + 6, 0, k + 4, 'waxed_copper_door', 'west' if side > 0 else 'east')
        for x in (h, h + 6):
            p.fill(x, 3, k + 2, x, 4, k + 6, HANGAR_GLASS)
        p.fill(h + 2, 0, k + 6, h + 4, 2, k + 7, 'chiseled_nether_bricks')
        p.set(h + 3, 5, k + 4, LAMP)
    p.clear(c - half, -1, 4, c + half, -1, 4)
    marks(p, c, z0, w, l, f)
    keel(p, c, z0 + 6, z1 - 6, f, 7)
    shadow(p, 'Battleship', c, z0 + 2, f, DECK_GRAY)
    for x in (c - half - 1, c + half + 1):
        for z in range(z0, z1 + 1):
            p.set(x, -1, z, HAZARD)
            if z % 40 not in (20, 21):
                p.set(x, 0, z, GUARD)
    for z in range(z0 + 8, z1, 40):                                    # stairs down the steps, both sides
        zz = z - z % 40 + 20
        for s, way in ((-1, 'west'), (1, 'east')):
            for i, y in enumerate(range(f + 1, 0)):
                x = c + s * (w // 2 - (-1 - f) + 3 + i + 1)
                for k in (0, 1):
                    p.fill(x, f + 1, zz + k, x, y, zz + k, CONCRETE)
                    p.set(x, y, zz + k, stair(CONCRETE, way))
                    p.fill(x, y + 1, zz + k, x, -1, zz + k, 'air')
    for z in range(z0 + 4, z1, 18):
        for s in (-1, 1):
            p.set(c + s * half, -2, z, LAMP)
            p.put('port/bollard_big', c + s * (half + 3), 0, z + 6, 90 if s < 0 else 270)
            p.lamp_post(c + s * (half + 6), z)
    # the pump house stands beside the south gate; cranes run along both edges
    x0, z = 57, 160
    p.room(x0, 0, z, 69, 7, z + 26, CONCRETE, SHOP_FLOOR, CONCRETE)
    for zz in range(z + 3, z + 24, 5):
        for x in (x0, 69):
            p.fill(x, 3, zz, x, 5, zz + 2, HANGAR_GLASS)
        p.fill(x0 + 5, 0, zz, x0 + 7, 1, zz + 1, 'smoker[facing=west]')
        p.fill(x0 + 6, 2, zz, x0 + 6, 6, zz, 'purpur_pillar[axis=y]')
    p.fill(x0 + 4, 8, z + 4, x0 + 8, 9, z + 22, CONCRETE)
    p.door(x0, 0, z + 13, 'waxed_copper_door', 'west')
    p.fill(x0 + 3, 7, z + 2, x0 + 3, 7, z + 24, 'sea_lantern')
    for x in (c - half - 9, c + half + 9):
        p.fill(x - 3, -1, 24, x - 3, -1, 150, girder('z'))
        p.fill(x + 3, -1, 24, x + 3, -1, 150, girder('z'))
    p.put('port/portal_crane', c - half - 9, 0, 60, 270)
    p.put('port/portal_crane', c + half + 9, 0, 110, 90)
    board(p, 'Battleship', 12, 220)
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
    sea(p, c, 0, 2, half, f)
    gate(p, c, 3, half, f, HULL_RED, 4)
    marks(p, c, z0, w, l, f)
    keel(p, c, z0 + 5, z0 + l - 6, f, 7)
    for s in (-13, 13):
        for z in range(z0 + 11, z0 + l - 10, 9):
            p.set(c + s, f + 1, z, DOCK_WOOD)
    shadow(p, 'Aircraft carrier', c, z0 + 3, f, DECK_GRAY)
    for x in (c - half - 1, c + half + 1):
        p.fill(x, -1, 7, x, -1, z0 + l, HAZARD)
        p.fill(x, 0, 8, x, 0, z0 + l, GUARD)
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
        p.put('airfield/flight_line_mast', x, 0, z, 0)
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


BUILDINGS = [
    ('pt_boat_shop', 'PT boat works', 'shipyard', pt_boat_shop), ('uboat_pens', 'U-boat pens', 'shipyard', uboat_pens), ('submarine_hall', 'Submarine hall and shiplift', 'shipyard', submarine_hall),
    ('covered_slip', 'Covered timber slip', 'shipyard', covered_slip), ('destroyer_ways', 'Destroyer shipways', 'shipyard', destroyer_ways), ('stepped_dock', 'Stepped granite dock', 'shipyard', stepped_dock),
    ('land_level_yard', 'Land-level shipyard', 'shipyard', land_level_yard), ('gantry_slip', 'Great gantry slips', 'shipyard', gantry_slip), ('goliath_dock', 'Building dock with goliath cranes', 'shipyard', goliath_dock),
    ('battleship_lock', 'Battleship dock and lock', 'shipyard', battleship_lock), ('carrier_dock', 'Carrier dock', 'shipyard', carrier_dock), ('sectional_dock', 'Sectional floating dock', 'shipyard', sectional_dock),
]
