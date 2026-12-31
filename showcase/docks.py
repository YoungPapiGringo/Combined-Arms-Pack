"""Docks and dry docks. The water is always in the north: stand on the shore, look out to sea, and put them down."""
from plan import *  # noqa: F401,F403
from plan import Plan, girder, piling, slab, stair

WATER = -2                                # the water's top block, one below the ground


def _light_line(p, x, zs):
    for z in zs:
        p.lamp_post(x, z)


def _shed(p, x0, z0, x1, z1, wall, roof, high=4, door='south', axis='x'):
    """A small gabled building with a door and a few windows."""
    p.room(x0, 0, z0, x1, high - 1, z1, wall, EPOXY)
    p.gable(x0, z0, x1, z1, high, roof, axis, 1, wall)
    cx, cz = (x0 + x1) // 2, (z0 + z1) // 2
    for z in range(z0 + 2, z1 - 1, 3):
        for x in (x0, x1):
            p.set(x, 1, z, CURTAIN_GLASS)
    for x in range(x0 + 2, x1 - 1, 3):
        for z in (z0, z1):
            p.set(x, 1, z, CURTAIN_GLASS)
    x, z = {'south': (cx, z1), 'north': (cx, z0), 'east': (x1, cz), 'west': (x0, cz)}[door]
    p.door(x, 0, z, SECURITY_DOOR, door)
    p.set(cx, high - 1, cz, 'copper_lantern[hanging=true]')


def dry_dock(base):
    """Graving dock with stepped sides, a caisson gate, two crane tracks and a pump house. Fits a ship 25 wide and 121 long."""
    p = Plan(base, 65, 141)
    c, deep = 32, -13                                                  # you stand on the dock floor at y = -12
    p.floor(0, 0, 64, 140, QUAY)
    p.fill(c - 19, deep, 0, c + 19, -2, 136, CONCRETE)
    steps = ((-12, -9, 14), (-8, -6, 15), (-5, -3, 16), (-2, -1, 17))
    for y0, y1, half in steps:
        p.clear(c - half, y0, 6, c + half, y1, 132 + (half - 14))
    for y0, y1, half in steps[:-1]:                                    # yellow edge on every step
        for x in (c - half - 1, c + half + 1):
            p.fill(x, y1, 6, x, y1, 132 + half - 14, HAZARD if y1 == -3 else CONCRETE)
    # the sea end: a sill, the caisson gate and its walkway
    p.fill(c - 17, -12, 0, c + 17, -2, 1, 'water')
    p.clear(c - 17, -1, 0, c + 17, -1, 1)
    p.fill(c - 18, -12, 2, c + 18, -1, 5, HULL_RED)
    p.fill(c - 18, -4, 2, c + 18, -2, 2, BLACK)
    p.fill(c - 17, -11, 5, c + 17, -2, 5, 'dead_tube_coral_block')
    for x in range(c - 15, c + 16, 6):
        p.fill(x, -12, 5, x, -2, 5, girder('y'))
    p.floor(c - 18, 2, c + 18, 5, PLATE)
    for z in (2, 5):
        p.fill(c - 18, 0, z, c + 18, 0, z, YELLOW_RAIL)
    for x in (c - 12, c + 12):
        p.set(x, 0, 3, 'pale_oak_button[face=floor,facing=north]')
    # floor: keel blocks down the middle, bilge blocks either side, drains and lights
    p.fill(c - 14, deep, 6, c + 14, deep, 132, CONCRETE)
    for z in range(6, 133):
        for x in (c - 13, c + 13):
            p.set(x, deep, z, GRATE)
    for z in range(14, 128, 3):
        p.set(c, -12, z, CONCRETE)
        p.set(c, -11, z, slab(DOCK_WOOD))
        if z % 6 == 2:
            for x in (c - 5, c + 5):
                p.set(x, -12, z, f'{DOCK_WOOD}')
    for z in range(10, 131, 12):
        for x in (c - 15, c + 15):
            p.set(x, -9, z, LAMP)
        for x in (c - 17, c + 17):
            p.set(x, -4, z + 6 if z < 130 else z, PANEL_LAMP)
    # ways down: a wide flight at the land end, ladders on the sides
    p.clear(c - 5, -12, 131, c + 5, -1, 137)
    p.fill(c - 5, deep, 125, c + 5, deep, 137, CONCRETE)
    for i in range(12):
        z = 126 + i
        p.clear(c - 2, -12 + i, z, c + 2, -1, z)
        p.fill(c - 2, -12, z, c + 2, -12 + i, z, CONCRETE)
        p.fill(c - 2, -12 + i, z, c + 2, -12 + i, z, stair(CONCRETE, 'south'))
        for x in (c - 3, c + 3):
            p.fill(x, -12, z, x, -12 + i, z, CONCRETE)
            p.set(x, -11 + i, z, HANDRAIL)
    p.fill(c - 5, deep, 137, c + 5, -1, 137, CONCRETE)
    p.clear(c - 2, -1, 137, c + 2, -1, 137)
    p.fill(c - 2, -1, 137, c + 2, -1, 137, stair(CONCRETE, 'south'))
    for z in (40, 88):
        for d in ('east', 'west'):
            s = 1 if d == 'east' else -1
            for y in range(-12, 0):
                k = 14 if y <= -9 else 15 if y <= -6 else 16 if y <= -3 else 17
                p.set(c - s * k, y, z, f'ladder[facing={d}]')
    # rim, crane tracks, bollards and lights
    for x in (c - 18, c + 18):
        p.fill(x, -1, 6, x, -1, 136, HAZARD)
        p.fill(x, 0, 7, x, 0, 135, GUARD)
        for z in (40, 88):
            p.set(x, 0, z, 'air')
    p.fill(c - 18, -1, 137, c + 18, -1, 138, QUAY)
    for x in range(c - 18, c + 19):
        if abs(x - c) > 2:
            p.set(x, 0, 137 if abs(x - c) < 6 else 136, GUARD)
    for x in (3, 11, 53, 61):
        p.fill(x, -1, 6, x, -1, 134, girder('z'))
    for z in (22, 58, 94, 124):
        for x in (12, 52):
            p.put('port/bollard_big', x, 0, z, 90 if x < c else 270)
    _light_line(p, 1, range(12, 136, 20))
    _light_line(p, 63, range(12, 136, 20))
    p.put('port/portal_crane', 57, 0, 72, 90)
    p.put('port/portal_crane', 7, 0, 30, 270)
    # pump house
    p.room(2, 0, 100, 10, 4, 112, HAZE, SHOP_FLOOR)
    p.gable(2, 100, 10, 112, 5, GREEN_ROOF, 'z', 1, HAZE)
    p.door(10, 0, 106, FIRE_DOOR, 'east')
    for z in (102, 104, 108, 110):
        p.set(10, 2, z, CURTAIN_GLASS)
        p.set(2, 2, z, CURTAIN_GLASS)
        p.set(5, 0, z, 'smoker[facing=east]')
        p.fill(4, 0, z, 4, 2, z, 'purpur_pillar[axis=y]')
    p.fill(4, 3, 102, 4, 3, 110, 'purpur_pillar[axis=z]')
    p.set(7, 4, 106, 'copper_lantern[hanging=true]')
    p.words('PUMP HOUSE', 11.05, 4.2, 106.5, 270, 1.6)
    # work going on
    for x, z in ((55, 110), (59, 110), (55, 118)):
        p.put('cargo/steel_beams' if x == 55 else 'cargo/pipe_stack', x, 0, z, 0)
    p.crates(57, 0, 24)
    p.container(55, 0, 40, 7, CONTAINERS[1], opened=True)
    p.put('port/shore_power', 13, 0, 80, 90)
    p.put('port/welding_set', c - 8, -12, 50, 40)
    p.put('port/scaffold', c + 11, -12, 64, 90)
    p.put('port/scaffold', c - 11, -12, 98, 270)
    for z in (20, 116):
        p.set(c - 11, -12, z, 'orange_candle[candles=2]')
    return p


def ship_hall(base):
    """Covered building dock: a hall 41 high over a dock, with an overhead crane, so nobody sees what you build. Fits 25 × 91."""
    p = Plan(base, 57, 111)
    c = 28
    p.floor(0, 0, 56, 110, QUAY)
    p.fill(c - 16, -12, 0, c + 16, -2, 100, CONCRETE)
    p.clear(c - 14, -11, 0, c + 14, -1, 98)
    p.fill(c - 14, -11, 0, c + 14, -2, 1, 'water')
    p.fill(c - 15, -11, 3, c + 15, -1, 5, HULL_RED)
    p.floor(c - 15, 3, c + 15, 5, PLATE)
    p.clear(c - 14, -11, 2, c + 14, -1, 2)
    p.fill(c - 14, -11, 2, c + 14, -2, 2, 'water')
    for z in (3, 5):
        p.fill(c - 14, 0, z, c + 14, 0, z, YELLOW_RAIL)
    for z in range(12, 96, 3):
        p.set(c, -11, z, CONCRETE)
        p.set(c, -10, z, slab(DOCK_WOOD))
    for x in (c - 15, c + 15):
        p.fill(x, -1, 6, x, -1, 98, HAZARD)
        p.fill(x, 0, 7, x, 0, 98, YELLOW_RAIL)
    p.fill(c - 15, 0, 99, c + 15, 0, 99, YELLOW_RAIL)
    for z in range(10, 98, 8):
        for x in (c - 15, c + 15):
            p.set(x, -5, z, LAMP)
    for z in (30, 70):
        for y in range(-11, 0):
            p.set(c - 14, y, z, 'ladder[facing=east]')
            p.set(c + 14, y, z, 'ladder[facing=west]')
        for x in (c - 15, c + 15):
            p.set(x, 0, z, 'air')
    # the hall: steel frame, ribbed walls, a band of glass, a shallow roof
    x0, x1, z0, z1, top = 4, 52, 7, 106, 30
    for x in (x0, x1):
        p.fill(x, 0, z0, x, top, z1, PANEL)
        p.fill(x, 0, z0, x, 5, z1, NAVY)
        p.fill(x, 22, z0 + 2, x, 25, z1 - 2, CURTAIN_GLASS)
        for z in range(z0, z1 + 1, 11):
            p.fill(x, 0, z, x, top, z, girder('y'))
    p.fill(x0, 0, z1, x1, top, z1, PANEL)
    p.fill(x0, 0, z1, x1, 5, z1, NAVY)
    p.fill(x0 + 4, 22, z1, x1 - 4, 25, z1, CURTAIN_GLASS)
    p.gable(x0, z0, x1, z1, top + 1, CORRUGATED, 'z', 1, PANEL, step=4)
    for z in range(z0, z1 + 1, 11):                                    # roof trusses
        p.fill(x0 + 1, top, z, x1 - 1, top, z, girder('x'))
        for x in range(x0 + 6, x1 - 5, 8):
            p.set(x, top - 1, z, LAMP)
    # the sea doors, folded to either side: the opening is 31 wide and 29 high
    p.fill(x0, 0, z0, c - 16, top, z0, 'waxed_exposed_copper')
    p.fill(c + 16, 0, z0, x1, top, z0, 'waxed_exposed_copper')
    p.fill(c - 15, 28, z0, c + 15, top, z0, 'waxed_exposed_copper')
    for x in range(c - 12, c + 13, 6):
        p.set(x, 27, z0, RED_LAMP if (x - c) % 12 else LAMP)
    # overhead crane: rails on brackets, a yellow bridge, a hook on its chain
    for x in (x0 + 1, x1 - 1):
        p.fill(x, 19, z0 + 1, x, 19, z1 - 1, girder('z'))
        for z in range(z0, z1, 11):
            p.set(x, 18, z if z > z0 else z + 1, stair(HAZE, 'west' if x < c else 'east', 'top'))
    for z in (58, 61):
        p.fill(x0 + 1, 20, z, x1 - 1, 21, z, HAZARD)
    p.fill(x0 + 1, 20, 59, x1 - 1, 20, 60, SAFETY_GRATE)
    p.fill(c + 3, 20, 59, c + 4, 21, 60, HAZE)
    p.fill(c + 3, 9, 59, c + 3, 19, 59, 'copper_chain[axis=y]')
    p.set(c + 3, 8, 59, 'netherite_block')
    # galleries along both sides, and shops under them
    for x, s in ((x0 + 1, 1), (x1 - 1, -1)):
        a, b = sorted((x, x + s * 4))
        p.floor(a, 40, b, z1 - 1, GRATE, 9)
        edge = x + s * 4
        p.fill(edge, 10, 40, edge, 10, z1 - 1, HANDRAIL)
        for z in range(40, z1, 11):
            p.fill(edge, 0, z, edge, 8, z, girder('y'))
        p.put('hangar/tool_chest', x + s, 0, 50, 270 if s > 0 else 90)
        p.set(x, 0, 53, 'smithing_table')
        p.set(x, 0, 54, 'smithing_table')
        p.set(x, 0, 60, 'chiseled_nether_bricks')
        p.set(x, 1, 60, 'chiseled_nether_bricks')
        p.put('port/welding_set', x + s, 0, 66, 90 if s > 0 else 270)
        p.put('cargo/steel_beams' if s > 0 else 'cargo/pipe_stack', x + s * 2, 0, 80, 0)
    for i in range(10):                                                # stairs up to the galleries
        p.set(x0 + 2, i, 39 - 9 + i, stair(PLATE, 'south'))
        p.set(x1 - 2, i, 39 - 9 + i, stair(PLATE, 'south'))
        if i:
            p.set(x0 + 2, i - 1, 39 - 9 + i, stair(PLATE, 'north', 'top'))
            p.set(x1 - 2, i - 1, 39 - 9 + i, stair(PLATE, 'north', 'top'))
    p.floor(x0 + 1, 100, x1 - 1, 105, SHOP_FLOOR)
    p.fill(c - 4, 0, z1, c + 4, 7, z1, 'air')                           # lorry door in the land end
    p.fill(c - 4, 6, z1, c + 4, 7, z1, GARAGE)
    p.words('BUILDING HALL 1', c + 0.5, 13.0, z1 + 1.05, 0, 7)
    p.put('port/scaffold', c - 12, -11, 40, 270)
    p.put('port/scaffold', c + 12, -11, 78, 90)
    return p


def half_built_ship(base):
    """Hull of a frigate on the way up: painted at the bow, primer amidships, bare frames at the stern. Stand it on the keel blocks."""
    from ship import LENGTH, _half
    p = Plan(base, 15, 95)
    c = 7
    inside = {(x, y, z) for z in range(LENGTH) for y in range(-7, 4) for x in range(-6, 7) if abs(x) <= _half(z, y)}
    top = lambda z: 3 if z < 40 else 3 - int((z - 40) / 9) * 2 if z < 66 else -3
    for (x, y, z) in inside:
        yy = y + 7
        edge = any((x + a, y + b, z + d) not in inside for a, b, d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)))
        frame = z % 4 == 0
        cell = (c + x, yy, z + 2)
        if z >= 66:                                                   # keel and bare frames
            if abs(x) <= 0 and y == min(k[1] for k in inside if k[0] == 0 and k[2] == z):
                p.set(*cell, PRIMER)
            elif frame and edge and y <= 1:
                p.set(*cell, girder('y') if y > -6 else girder('x'))
            continue
        if y > top(z):
            if frame and edge and abs(x) == _half(z, y):
                p.set(*cell, girder('y'))
            continue
        if y == 3:
            p.set(*cell, DECK_GRAY if z < 24 else PRIMER)
        elif edge:
            p.set(*cell, (HULL_RED if y <= -3 else BLACK if y <= -1 else HAZE) if z < 18 else PRIMER if z < 48 or y < -2 else 'acacia_wood[axis=y]')
        elif y == -1 and z > 10:
            p.set(*cell, PRIMER)
        elif z in (24, 40, 56):
            p.set(*cell, 'acacia_wood[axis=y]')
        else:
            p.set(*cell, 'air')
    p.fill(c - 2, 11, 30, c + 2, 13, 34, PRIMER)                       # the first block of the superstructure
    p.clear(c - 1, 11, 31, c + 1, 12, 33)
    for x in (c - 1, c + 1):
        p.set(x, 12, 34, 'air')
    p.put('port/welding_set', c, 11, 26, 30)
    p.person('engineer_2', c - 2, 11, 22, 200)
    p.person('engineer_4', c + 2, 11, 28, 90)
    return p


def floating_dock(base):
    """Steel dock that sinks, takes a ship in, and lifts it out of the water. Tow it anywhere. Fits a ship 21 wide."""
    p = Plan(base, 41, 101)
    low = -8                                                          # its bottom; the water's top is y = -2
    p.fill(0, low, 0, 40, -2, 100, HULL_RED)
    p.fill(1, low + 1, 1, 39, -3, 99, 'air')
    p.fill(0, -3, 0, 40, -2, 100, BLACK)
    p.floor(0, 0, 40, 100, DECK_GRAY)
    for x in (0, 35):                                                  # the two side walls
        a, b = x, x + 5
        p.fill(a, 0, 4, b, 14, 96, HAZE)
        p.clear(a + 1, 0, 5, b - 1, 5, 95)
        p.clear(a + 1, 7, 5, b - 1, 13, 95)
        p.floor(a + 1, 5, b - 1, 95, GRATE, 6)
        p.floor(a, 4, b, 96, PLATE, 14)
        inner = b if x == 0 else a
        outer = a if x == 0 else b
        p.fill(inner, 12, 4, inner, 13, 96, HAZARD)
        p.fill(inner, 15, 5, inner, 15, 95, GUARD)
        p.fill(outer, 15, 5, outer, 15, 95, GUARD)
        for z in range(10, 95, 10):
            p.set(inner, 3, z, LAMP)
            p.set(outer, 3, z, 'light_gray_stained_glass')
            p.set(inner, 9, z + 5 if z < 90 else z, LOUVERS)
            p.set(a + 2, 5, z, 'copper_lantern[hanging=true]')
        for z in (14, 86):
            p.door(inner, 0, z, 'pale_oak_door', 'east' if x == 0 else 'west')
            p.set(a + 2, 6, z, 'air')
        for z in (14, 86):
            for y in range(0, 15):
                p.set(a + 2, y, z, 'ladder[facing=south]')
                p.set(a + 2, y, z - 1, HAZE)
            p.set(a + 2, 14, z, 'pale_oak_trapdoor[facing=south,half=top,open=true]')
        p.fill(a + 1, 15, 46, b - 1, 18, 54, LIGHT_GRAY)               # control houses
        p.clear(a + 2, 15, 47, b - 2, 17, 53)
        p.fill(a + 1, 17, 47, b - 1, 17, 53, BRIDGE_GLASS)
        p.clear(a + 2, 17, 47, b - 2, 17, 53)
        p.door((a + b) // 2, 15, 54, WHITE_DOOR, 'south')
        p.door((a + b) // 2, 15, 46, WHITE_DOOR, 'north')
        p.set(b - 2, 15, 49, 'target')
        p.set(b - 2, 15, 50, 'target')
        p.put('naval/crane_mount', a + 2, 15, 26, 270 if x == 0 else 90, 'naval/crane_jib', 'jib', 25)
        p.put('naval/crane_mount', a + 2, 15, 74, 270 if x == 0 else 90, 'naval/crane_jib', 'jib', 40)
        for z in (8, 92):
            p.set(a + 2, 15, z, 'daylight_detector')
            p.set(a + 4, 15, z, 'flower_pot')
    for z in range(10, 92, 3):
        p.set(20, 0, z, CONCRETE)
        p.set(20, 1, z, slab(DOCK_WOOD))
        if z % 9 == 1:
            for x in (15, 25):
                p.set(x, 0, z, DOCK_WOOD)
    for z in (0, 100):                                                 # its number and lights at either end
        p.fill(7, -1, z, 33, -1, z, HAZARD)
    for x in (2, 38):
        p.set(x, 15, 4, 'waxed_exposed_copper_lantern[hanging=false]')
        p.set(x, 15, 96, 'copper_lantern[hanging=false]')
    p.put('port/scaffold', 10, 0, 60, 270)
    p.put('port/welding_set', 28, 0, 36, 200)
    p.put('port/gangway_tower', 10, 0, 90, 90)
    return p


def naval_pier(base):
    """Concrete pier on piles with power, fuel and lights for ships on both sides, behind a guarded gate."""
    p = Plan(base, 27, 141)
    x0, x1 = 1, 25
    p.fill(x0, -2, 0, x1, -2, 126, CONCRETE)
    p.floor(x0, 0, x1, 140, QUAY)
    p.fill(x0 + 5, -1, 0, x1 - 5, -1, 140, ASPHALT)
    for z in range(3, 126, 8):
        for x in (x0 + 1, x1 - 1, 9, 17):
            p.fill(x, -13, z, x, -3, z, CONCRETE)
        p.fill(x0 + 1, -3, z, x1 - 1, -3, z, CONCRETE)
    p.floor(0, 127, 26, 140, QUAY)
    p.fill(x0 + 5, -1, 127, x1 - 5, -1, 140, ASPHALT)
    p.dashes(13, 2, 13, 124, WHITE, 3, 3)
    for x, out in ((x0, 0), (x1, 26)):
        p.fill(x, -1, 0, x, -1, 126, HAZARD)
        for z in range(6, 124, 12):                                    # rubber fenders and bollards
            p.fill(out, -4, z, out, -1, z, 'stripped_poplar_log[axis=y]')
            p.put('port/bollard_big', x + (1 if out == 0 else -1), 0, z + 6 if z < 118 else z + 3, 90 if out == 0 else 270)
        for z in range(18, 120, 24):
            y_ = x + (2 if out == 0 else -2)
            p.put('port/shore_power', y_, 0, z, 90 if out == 0 else 270)
        for z in (30, 78):
            y_ = x + (3 if out == 0 else -3)
            p.fill(y_, 0, z, y_, 0, z + 16, 'purpur_pillar[axis=z]')
            p.set(y_, 0, z - 1, 'pale_oak_button[face=floor,facing=north]')
    for z in range(10, 125, 20):
        for x, yaw in ((x0 + 4, 270), (x1 - 4, 90)):
            if (z // 20) % 2 == (x < 13):
                p.put('base/street_light', x, 0, z, yaw)
    # the end of the pier: a light and mooring dolphins
    p.fill(11, 0, 1, 15, 0, 3, CONCRETE)
    p.tube(13, 2, 1, 1, 5, WHITE, None)
    p.fill(13, 1, 2, 13, 5, 2, WHITE)
    p.disc(13, 2, 2, 6, HAZARD)
    p.set(13, 7, 2, GREEN_LAMP)
    p.set(13, 8, 2, slab(HAZE))
    p.put('port/fender_big', 5, -2, 0, 0)
    p.put('port/fender_big', 21, -2, 0, 0)
    # gate, guard booth, fence
    p.fence_line(0, 128, 5, 128)
    p.fence_line(21, 128, 26, 128)
    for x in (6, 20):
        p.fill(x, 0, 128, x, 5, 128, CONCRETE)
        p.set(x, 6, 128, LAMP)
    p.fill(6, 6, 128, 20, 7, 128, HAZE)
    p.words('PIER 4', 13.5, 6.3, 129.05, 0, 5)
    p.put('base/guard_booth', 13, 0, 131, 0)
    p.put('base/barrier_arm', 9, 0, 130, 0)
    p.put('base/barrier_arm', 17, 0, 130, 180)
    p.put('base/camera_pole', 23, 0, 130, 0)
    for x in (4, 22):
        p.fill(x, 0, 133, x, 0, 139, 'jungle_fence')
    # stores along the middle
    p.container(8, 0, 40, 7, CONTAINERS[1])
    p.container(16, 0, 62, 7, CONTAINERS[3])
    p.crates(17, 0, 44)
    p.crates(8, 0, 88, 'hay_block[axis=y]')
    p.put('cargo/missile_crates', 17, 0, 92, 0)
    p.put('cargo/pallet_boxes', 9, 0, 66, 0)
    p.put('port/gangway_tower', 22, 0, 50, 270)
    return p


def submarine_pen(base):
    """WW2 bunker for submarines: two flooded bays and one dry bay under a roof five metres thick. Each bay fits 11 × 81."""
    p = Plan(base, 65, 107)
    p.floor(0, 0, 64, 106, CONCRETE)
    p.fill(0, 0, 4, 64, 17, 104, CONCRETE)
    p.clear(2, 0, 4, 62, 11, 102)
    for x in (21, 22, 42, 43):                                         # walls between the bays
        p.fill(x, 0, 4, x, 11, 102, CONCRETE)
    p.clear(1, 16, 7, 63, 17, 101)                                     # the roof steps back twice
    p.fill(4, 16, 10, 60, 17, 98, CONCRETE)
    for z in range(9, 100, 9):                                         # buttresses: the wall is cut back between them
        for x, inner in ((0, 1), (64, 63)):
            p.clear(x, 1, z, x, 13, z + 5)
            if z % 2:
                p.fill(inner, 9, z + 2, inner, 9, z + 3, LOUVERS)
    for x in (*range(4, 26, 8), *range(39, 60, 8)):
        p.clear(x, 1, 104, x + 5, 13, 104)
    p.floor(0, 4, 64, 104, PLATE, 14)
    p.fill(1, 14, 5, 63, 14, 103, CONCRETE)
    for i, (a, b) in enumerate(((3, 19), (24, 40), (45, 61))):
        p.fill(a - 1, -13, 0, b + 1, -2, 92, CONCRETE)
        wet = i < 2
        p.clear(a + 3, -12, 0, b - 3, -1, 89)
        if wet:
            p.fill(a + 3, -12, 0, b - 3, -2, 89, 'water')
        else:
            p.fill(a + 3, -12, 0, b - 3, -2, 1, 'water')
            p.fill(a + 2, -12, 2, b - 2, -1, 4, HULL_RED)
            p.floor(a + 2, 2, b - 2, 4, PLATE)
            for z in range(10, 86, 3):
                p.set((a + b) // 2, -12, z, CONCRETE)
                p.set((a + b) // 2, -11, z, slab(DOCK_WOOD))
        c = (a + b) // 2
        for x in (a + 2, b - 2):
            p.fill(x, -1, 5, x, -1, 90, HAZARD)
        p.fill(a + 2, -1, 90, b - 2, -1, 90, HAZARD)
        for z in range(12, 90, 14):
            for x in (a + 2, b - 2):
                p.set(x, 0, z, 'flower_pot')
            p.fill(a - 1 if a > 3 else a, 11, z, b, 11, z, girder('x'))  # crane beams and lamps
            p.set(c, 10, z, PANEL_LAMP)
        for z in (40, 72):
            p.set(a + 3, -1, z, 'ladder[facing=east]')
            for y in range(-12 if not wet else -4, -1):
                p.set(a + 3, y, z, 'ladder[facing=east' + (',waterlogged=true]' if wet else ']'))
        # armoured doors, hung open over the mouth
        p.fill(a, 8, 3, b, 11, 3, STEEL)
        p.fill(a, 7, 3, b, 7, 3, HAZARD)
        p.words(str(i + 1), c + 0.5, 12.6, 3.95, 180, 9)
        p.fill(a, -1, 91, b, -1, 102, SHOP_FLOOR)
    for x in (21, 42):                                                 # openings between the bays at the back
        p.clear(x, 0, 94, x + 1, 3, 98)
    p.clear(30, 0, 103, 34, 4, 104)                                    # land door
    p.fill(29, 0, 104, 29, 5, 104, STEEL)
    p.fill(35, 0, 104, 35, 5, 104, STEEL)
    p.fill(29, 5, 104, 35, 5, 104, HAZARD)
    for z in (20, 60, 90):                                             # flak on the roof
        for x in (14, 50):
            p.disc(x, z, 4, 18, SANDBAGS, 3)
            if z != 60:
                p.put('naval/aa_20mm_quad_mount', x, 18, z, 180, 'naval/aa_20mm_quad_barrels', 'barrels', 35)
    # stores and workshops at the back
    p.put('submarine/torpedo_rack', 6, 0, 97, 90)
    p.put('submarine/torpedo_rack', 12, 0, 97, 90)
    p.put('hangar/bomb_cart', 17, 0, 98, 0)
    for x in (26, 27, 28):
        p.set(x, 0, 101, 'smithing_table')
    p.put('hangar/tool_chest', 37, 0, 100, 180)
    p.put('hangar/hoist', 53, 0, 96, 0)
    p.fill(58, 0, 95, 61, 1, 101, 'stripped_cherry_log[axis=y]')
    for x in (12, 32, 53):
        p.fill(x - 4, 0, 102, x + 4, 0, 102, 'lapis_block')
        p.set(x, 5, 102, LAMP)
    return p


def timber_wharf(base):
    """Old wooden wharf with a net shed, a hand crane and lanterns. For fishing ports and WW2 harbours."""
    p = Plan(base, 33, 47)
    p.floor(0, 36, 32, 46, QUAY)
    p.floor(2, 0, 30, 35, DOCK_WOOD)
    p.fill(2, -2, 0, 30, -2, 0, piling('x'))
    p.clear(13, -1, 0, 19, -1, 19)                                     # a slip between two arms
    for z in range(1, 36, 5):
        for x in (2, 7, 12, 20, 25, 30):
            p.fill(x, -9, z, x, -2, z, piling())
            if x in (2, 30, 12, 20) and z < 34:
                p.set(x, -1, z, piling())
                p.set(x, 0, z, piling())
                if x in (2, 30):
                    p.set(x, 1, z, 'copper_lantern[hanging=false]' if z % 10 == 1 else slab(DOCK_WOOD))
        p.fill(2, -2, z, 12, -2, z, piling('x'))
        p.fill(20, -2, z, 30, -2, z, piling('x'))
    p.fill(12, -2, 20, 20, -2, 20, piling('x'))
    for z in range(2, 34):
        for x in (2, 30):
            if z % 5 != 1:
                p.set(x, 0, z, 'cherry_fence')
    for z in (6, 12):
        for x, d in ((13, 'east'), (19, 'west')):
            for y in range(-5, 0):
                p.set(x, y, z, f'ladder[facing={d}' + (',waterlogged=true]' if y < -1 else ']'))
    # net shed
    p.room(21, 0, 22, 29, 3, 34, RED_ROOF, DOCK_WOOD)
    p.gable(21, 22, 29, 34, 4, GREEN_ROOF, 'z', 1, RED_ROOF)
    for z in (24, 27, 31):
        p.set(29, 1, z, CURTAIN_GLASS)
        p.set(29, 2, z, CURTAIN_GLASS)
    p.clear(21, 0, 27, 21, 2, 29)
    p.set(25, 3, 28, 'copper_lantern[hanging=true]')
    p.fill(27, 0, 32, 28, 1, 33, 'stripped_cherry_log[axis=y]')
    p.put('cargo/barrels', 27, 0, 25, 90)
    p.put('cargo/fruit_crates', 23, 0, 32, 180)
    # hand crane and cargo
    p.put('naval/crane_mount', 9, 0, 5, 180, 'naval/crane_jib', 'jib', 30)
    p.put('cargo/barrels', 5, 0, 12, 90)
    p.put('cargo/crate_stack', 5, 0, 18, 0)
    p.put('cargo/fruit_crates', 9, 0, 18, 0)
    p.put('cargo/timber_stack', 7, 0, 28, 0)
    p.put('cargo/pallet_sacks', 11, 0, 25, 0)
    for x in (4, 28):
        p.lamp_post(x, 38)
    p.put('office/bench', 16, 0, 38, 180)
    return p


def container_terminal(base):
    """Quay with a tall ship-to-shore crane, stacks of containers, traffic lanes and a gate. Room for a cargo ship alongside."""
    p = Plan(base, 101, 95)
    p.floor(0, 0, 100, 94, ASPHALT)
    p.floor(0, 0, 100, 5, QUAY)
    p.fill(0, -13, 0, 100, -2, 1, CONCRETE)
    p.fill(0, -1, 0, 100, -1, 0, HAZARD)
    for x in range(6, 100, 11):
        p.put('port/bollard_big', x, 0, 1, 180)
    for z in (4, 30):
        p.fill(0, -1, z, 100, -1, z, girder('x'))
    p.put('port/container_crane', 26, 0, 17, 180)
    p.put('port/container_crane', 72, 0, 17, 180)
    # stacks: four long blocks of containers, two to four high
    import random
    r = random.Random(5)
    for bx in (8, 31, 57, 80):
        for row in range(3):
            for k in range(4):
                z = 37 + k * 9
                for h in range(r.choice((1, 2, 2, 3, 3))):
                    p.container(bx + row * 4, h * 3, z, 8, r.choice(CONTAINERS), opened=False)
        p.frame(bx - 1, 36, bx + 11, 73, -1, WHITE)
    for z in (33, 76):
        p.dashes(2, z, 98, z, WHITE, 3, 3)
    for x in (26, 52, 75):
        p.dashes(x, 38, x, 72, WHITE, 3, 3)
    p.put('cargo/tank_container', 50, 0, 60, 0)
    p.put('cargo/reefer_container', 50, 0, 46, 0)
    p.put('cargo/container_open', 50, 0, 53, 0)
    for x, z in ((4, 34), (96, 34), (4, 74), (96, 74)):
        p.put('airfield/flight_line_mast', x, 0, z, 0)
    # office
    p.room(4, 0, 80, 24, 7, 90, PANEL, TILE, CONCRETE)
    p.floor(5, 81, 23, 89, TILE, 3)
    for y in (1, 5):
        p.fill(4, y, 82, 4, y + 1, 88, CURTAIN_GLASS)
        p.fill(24, y, 82, 24, y + 1, 88, CURTAIN_GLASS)
        p.fill(6, y, 80, 22, y + 1, 80, CURTAIN_GLASS)
        p.fill(6, y, 90, 22, y + 1, 90, CURTAIN_GLASS)
    p.fill(13, 0, 90, 15, 2, 90, PANEL)
    p.door(14, 0, 90, OFFICE_DOOR, 'south')
    p.frame(4, 80, 24, 90, 9, slab(HAZE))
    for i in range(4):
        p.set(18 + i, i, 82, stair(PLATE, 'east'))
        p.set(18 + i, 3, 82, 'air')
    p.fill(17, 3, 82, 18, 3, 82, 'air')
    for x in (8, 12, 16):
        for y in (0, 4):
            p.put('office/desk', x, y, 85, 180)
        p.set(x, 7, 85, LAMP)
        p.set(x, 3, 85, LAMP)
    for x in (8, 20):
        p.set(x, 9, 85, 'stripped_birch_wood[axis=y]')
    # gate
    p.fence_line(0, 94, 60, 94)
    p.fence_line(84, 94, 100, 94)
    for x in (61, 83):
        p.fill(x, 0, 94, x, 6, 94, CONCRETE)
    p.fill(61, 6, 93, 83, 7, 94, PANEL)
    p.fill(61, 8, 93, 83, 8, 94, slab(PANEL))
    p.words('CONTAINER TERMINAL', 72.5, 6.2, 95.05, 0, 4, 'dark_blue')
    for x in (66, 78):
        p.put('base/guard_booth', x + 1 if x < 70 else x - 1, 0, 90, 0)
        p.put('base/barrier_arm', x - 3 if x < 70 else x + 3, 0, 91, 0 if x < 70 else 180)
        p.set(x if x < 70 else x, 7, 92, LAMP)
    for x in range(61, 84, 11):
        p.fill(x, 0, 84, x, 0, 92, 'jungle_fence')
    return p


def slipway(base):
    """Boathouse with a concrete slip down into the water, for patrol boats up to 9 wide and 25 long."""
    p = Plan(base, 33, 63)
    p.floor(0, 20, 32, 62, QUAY)
    c = 16
    p.fill(c - 8, -12, 0, c + 8, -2, 38, CONCRETE)
    p.fill(c - 9, -1, 0, c - 8, -1, 38, QUAY)
    p.fill(c + 8, -1, 0, c + 9, -1, 38, QUAY)
    for i, z in enumerate(range(33, -1, -1)):                          # one down for every three blocks out
        y = -1 - (i // 3)
        if y == -1:
            p.fill(c - 6, -1, z, c + 6, -1, z, CONCRETE)
        else:
            p.clear(c - 6, y + 1, z, c + 6, -1, z)
            p.fill(c - 6, y + 1, z, c + 6, y + 1, z, slab(CONCRETE) if i % 3 == 0 else 'air')
        for yy in range(y + 1, WATER + 1):
            for x in range(c - 6, c + 7):
                if p.get(x, yy, z) == 'air':
                    p.set(x, yy, z, 'water')
                elif 'slab' in p.get(x, yy, z):
                    p.set(x, yy, z, slab(CONCRETE).replace(']', ',waterlogged=true]'))
        for x in (c - 3, c + 3):
            p.set(x, y, z, girder('z'))
    for x in (c - 7, c + 7):
        p.fill(x, 0, 2, x, 0, 32, GUARD)
        for z in (8, 20, 30):
            p.set(x, 0, z, 'flower_pot')
    p.fill(c - 7, -1, 0, c - 7, -1, 33, HAZARD)
    p.fill(c + 7, -1, 0, c + 7, -1, 33, HAZARD)
    # the hall
    x0, x1, z0, z1 = 4, 28, 34, 60
    p.room(x0, 0, z0, x1, 9, z1, CORRUGATED, SHOP_FLOOR)
    p.fill(x0, 0, z0, x1, 1, z1, HAZE)
    p.clear(x0 + 1, 0, z0 + 1, x1 - 1, 9, z1 - 1)
    p.gable(x0, z0, x1, z1, 10, GREEN_ROOF, 'z', 1, CORRUGATED, step=2)
    p.clear(c - 6, 0, z0, c + 6, 8, z0)
    p.fill(c - 6, 8, z0, c + 6, 9, z0, GARAGE)
    p.fill(c - 8, 0, z0, c - 7, 9, z0, HAZE)
    p.fill(c + 7, 0, z0, c + 8, 9, z0, HAZE)
    for z in range(z0 + 3, z1 - 2, 4):
        for x in (x0, x1):
            p.fill(x, 5, z, x, 6, z + 1, HANGAR_GLASS)
    for z in (z0 + 6, z0 + 13, z0 + 20):
        p.fill(x0 + 1, 10, z, x1 - 1, 10, z, girder('x'))
        for x in (c - 5, c + 5):
            p.set(x, 9, z, LAMP)
    for x in (c - 3, c + 3):
        p.fill(x, -1, z0, x, -1, z1 - 4, girder('z'))
    for z in range(z0 + 4, z1 - 5, 4):
        p.set(c, 0, z, DOCK_WOOD)
        for x in (c - 2, c + 2):
            p.set(x, 0, z, slab(DOCK_WOOD))
    p.set(c, 0, z1 - 3, 'daylight_detector')                           # winch
    p.fill(c, 0, z1 - 4, c, 0, z1 - 4, 'copper_chain[axis=z]')
    p.door(x0 + 4, 0, z1, SECURITY_DOOR, 'south')
    p.fill(c - 1, 0, z1, c + 5, 4, z1, GARAGE)
    p.fill(x0 + 1, 0, z0 + 8, x0 + 1, 0, z0 + 11, 'smithing_table')
    p.put('hangar/tool_chest', x0 + 2, 0, z0 + 14, 270)
    p.put('cargo/drums_pallet', x1 - 3, 0, z0 + 4, 0)
    p.put('hangar/engine_stand', x1 - 3, 0, z0 + 14, 0)
    p.fill(x1 - 1, 0, z0 + 18, x1 - 1, 1, z0 + 21, 'lapis_block')
    p.words('PATROL BOATS', c + 0.5, 11.2, z1 + 1.05, 0, 3)
    p.put('airfield/fuel_pump', 2, 0, 30, 90)
    for x, z in ((2, 24), (30, 24), (2, 60), (30, 60)):
        p.lamp_post(x, z)
    return p


BUILDINGS = [
    ('dry_dock', 'Dry dock', 'docks', dry_dock), ('ship_hall', 'Covered building hall', 'docks', ship_hall), ('half_built_ship', 'Ship under construction', 'docks', half_built_ship),
    ('floating_dock', 'Floating dry dock', 'docks', floating_dock), ('naval_pier', 'Naval pier', 'docks', naval_pier), ('submarine_pen', 'Submarine pen (WW2)', 'docks', submarine_pen),
    ('slipway', 'Patrol-boat slipway', 'docks', slipway), ('timber_wharf', 'Wooden wharf (WW2)', 'docks', timber_wharf), ('container_terminal', 'Container terminal', 'docks', container_terminal),
]
