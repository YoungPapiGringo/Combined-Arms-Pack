"""Hangars, runways and the other buildings of an airfield. Hangars stand empty: the aircraft are yours."""
from plan import *  # noqa: F401,F403
from plan import Plan, girder, slab, stair

RUNWAY = 37                                # width of the runway pieces: 31 to land on and a shoulder on either side
SEVEN = {'0': 'abcdef', '1': 'bc', '2': 'abged', '3': 'abgcd', '4': 'fgbc', '5': 'afgcd', '6': 'afgedc', '7': 'abc', '8': 'abcdefg', '9': 'abcdfg'}


def digit(p, d, x, z, state=WHITE):
    """A runway number five wide and nine long, read by a pilot flying north."""
    for part in SEVEN[d]:
        a, b, c, e = {'a': (0, 0, 4, 0), 'g': (0, 4, 4, 4), 'd': (0, 8, 4, 8), 'f': (0, 0, 0, 4), 'b': (4, 0, 4, 4), 'e': (0, 4, 0, 8), 'c': (4, 4, 4, 8)}[part]
        p.fill(x + a, -1, z + b, x + c, -1, z + e, state)


def _strip(p, z0, z1):
    p.floor(0, z0, 36, z1, 'cracked_stone_bricks')
    p.floor(3, z0, 33, z1, ASPHALT)
    for x in (4, 32):
        p.fill(x, -1, z0, x, -1, z1, WHITE)


def _edge_lights(p, zs):
    for z in zs:
        for x in (1, 35):
            p.put('airfield/runway_light', x, 0, z, 0, glow=True)


def runway_end(base):
    """Start of a runway: threshold bars, number, touchdown marks, approach and glide-path lights. Continue it with runway_middle."""
    p = Plan(base, RUNWAY, 81)
    _strip(p, 0, 80)
    for x in (*range(6, 17, 3), *range(20, 31, 3)):                    # threshold bars
        p.fill(x, -1, 60, x + 1, -1, 70, WHITE)
    p.fill(5, -1, 73, 31, -1, 73, WHITE)
    digit(p, '3', 11, 47)
    digit(p, '6', 21, 47)
    for x in (9, 11, 13, 23, 25, 27):                                  # touchdown zone
        p.fill(x, -1, 25, x, -1, 35, WHITE)
    for a, b in ((8, 10), (26, 28)):
        p.fill(a, -1, 5, b, -1, 15, WHITE)
    p.dashes(18, 0, 18, 42, WHITE, 6, 4)
    for x in (18, 12, 24, 6, 30):                                      # arrows on the run-up
        p.set(x, -1, 77, HAZARD)
        for k in (1, 2):
            p.set(x - k, -1, 77 + k, HAZARD)
            p.set(x + k, -1, 77 + k, HAZARD)
    for x in range(4, 33, 4):
        p.set(x, -1, 74, GREEN_LAMP)
    _edge_lights(p, range(5, 80, 10))
    p.put('airfield/papi', 0, 0, 38, 0)
    p.put('airfield/sign_runway', 35, 0, 64, 0)
    p.put('airfield/windsock', 1, 0, 22, 90)
    return p


def runway_middle(base):
    """Middle of a runway. Put as many as you like in a row; the centre line runs on."""
    p = Plan(base, RUNWAY, 61)
    p.floor(0, 0, 36, 60, ASPHALT)
    _strip(p, 0, 60)
    p.dashes(18, 0, 18, 60, WHITE, 6, 4)
    _edge_lights(p, range(5, 60, 10))
    import random
    r = random.Random(3)                                               # tyre marks and repairs
    for _ in range(9):
        x, z, n = r.randint(8, 28), r.randint(2, 46), r.randint(5, 13)
        for k in range(n):
            if p.get(x, -1, z + k) == ASPHALT:
                p.set(x, -1, z + k, 'coal_block')
    return p


def taxiway_junction(base):
    """Runway piece with a taxiway leaving to the right: curved corners, yellow line, hold line, blue lights and signs."""
    p = Plan(base, 61, 61)
    _strip(p, 0, 60)
    p.dashes(18, 0, 18, 60, WHITE, 6, 4)
    for x in range(34, 61):                                            # the taxiway, 15 wide, flaring at the runway
        flare = max(0, 9 - (x - 34))
        half = 7 + round(flare * flare / 9)
        for z in range(30 - half, 31 + half):
            p.set(x, -1, z, ASPHALT)
        for z in (30 - half - 1, 30 + half + 1):
            p.set(x, -1, z, 'cracked_stone_bricks')
    for z in range(16, 45):
        if p.get(32, -1, z) == WHITE and abs(z - 30) < 12:
            p.set(32, -1, z, ASPHALT)
    yellow = f'{YELLOW_LINE}[facing=east]'
    p.fill(26, -1, 30, 60, -1, 30, yellow)
    for z in range(19, 42):                                            # hold line: two solid, two broken
        for x in (42, 43):
            if p.get(x, -1, z) in (ASPHALT, yellow):
                p.set(x, -1, z, HAZARD if x == 43 or z % 3 else ASPHALT)
    for x in range(36, 61, 5):
        for z in (21, 39):
            if p.get(x, -1, z) != ASPHALT:
                p.put('airfield/taxiway_light', x, 0, z, 0, glow=True)
    for z in (5, 15, 45, 55):
        for x in (1, 35):
            p.put('airfield/runway_light', x, 0, z, 0, glow=True)
    p.put('airfield/sign_runway', 44, 0, 20, 270)
    p.put('airfield/sign_taxi', 38, 0, 42, 90)
    return p


def flight_line(base):
    """Apron with five marked parking spots, blast fences, a fuel point and tall floodlights. Each spot holds a jet 17 wide."""
    p = Plan(base, 105, 49)
    p.floor(0, 0, 104, 48, CONCRETE)
    p.floor(0, 0, 104, 13, ASPHALT)
    p.fill(0, -1, 7, 104, -1, 7, f'{YELLOW_LINE}[facing=east]')
    for i in range(5):
        c = 12 + i * 20
        p.fill(c, -1, 8, c, -1, 38, f'{YELLOW_LINE}[facing=south]')
        p.fill(c - 3, -1, 30, c + 3, -1, 30, f'{YELLOW_LINE}[facing=east]')
        p.frame(c - 9, 15, c + 9, 41, -1, WHITE)
        p.fill(c - 3, -1, 41, c + 3, -1, 41, HAZARD)
        for x, z in ((c - 4, 26), (c + 4, 26), (c, 20)):
            p.set(x, -1, z, 'brown_glazed_terracotta')
        p.put('hangar/power_cart', c + 7, 0, 39, 180)
        p.put('airfield/fuel_pump', c - 7, 0, 43, 180)
        for x in range(c - 8, c + 9):                                  # jet-blast fence behind every spot
            p.set(x, 0, 46, girder('y'))
            p.set(x, 1, 46, stair(CORRUGATED, 'south'))
            p.set(x, 1, 47, girder('y'))
            p.set(x, 0, 47, girder('y'))
            p.set(x, 2, 47, stair(CORRUGATED, 'south'))
            p.set(x, 2, 48, CORRUGATED)
            p.fill(x, 0, 48, x, 1, 48, CORRUGATED)
    for x in (2, 52 - 30, 52 + 30, 102):
        p.put('airfield/flight_line_mast', x, 0, 44, 0)
    for x in range(4, 104, 10):
        p.put('airfield/taxiway_light', x, 0, 0, 0, glow=True)
    p.put('hangar/fire_truck', 42, 0, 43, 90)
    return p


def hardened_shelter(base):
    """Concrete arch that survives a near miss. Holds one jet 19 wide and 25 long behind thick sliding doors."""
    p = Plan(base, 35, 47)
    p.floor(0, 0, 34, 46, CONCRETE)
    p.vault(2, 32, 3, 38, 0, 13, CONCRETE, 3)
    for z in range(3, 39, 6):                                          # ribs outside
        for x in range(2, 33):
            for y in range(14, -1, -1):
                if p.blocks.get((x, y, z)) == CONCRETE:
                    p.set(x, y, z, PLATE)
                    break
    p.floor(5, 3, 29, 38, SHOP_FLOOR)
    c = 17
    for x in range(5, 30):                                             # back wall with a jet-exhaust duct
        for y in range(0, 13):
            if p.blocks.get((x, y, 4)) == 'air':
                p.set(x, y, 3, CONCRETE)
                p.set(x, y, 4, CONCRETE)
    p.clear(c - 3, 0, 3, c + 3, 3, 4)
    for x in range(c - 3, c + 4):
        p.fill(x, 0, 3, x, 3, 3, LOUVERS)
    # doors half open: two leaves on rails in front
    for a, b in ((0, 8), (26, 34)):
        p.fill(a, 0, 40, b, 10, 41, HAZE)
        p.fill(a, 0, 42, b, 0, 42, HAZARD)
        p.fill(a, 10, 42, b, 10, 42, HAZE)
        for x in range(a, b + 1, 4):
            p.fill(x, 1, 42, x, 9, 42, girder('y'))
    p.fill(0, -1, 40, 34, -1, 40, girder('x'))
    p.fill(0, -1, 41, 34, -1, 41, girder('x'))
    p.fill(0, 11, 39, 34, 12, 41, CONCRETE)
    p.fill(2, 0, 38, 32, 12, 39, CONCRETE)                             # the front wall round the opening
    p.clear(6, 0, 38, 28, 10, 39)
    p.fill(c, -1, 5, c, -1, 46, f'{YELLOW_LINE}[facing=south]')
    for z in (10, 20, 30):
        for x in (9, 25):
            for y in range(12, 5, -1):
                if p.blocks.get((x, y, z)) == 'air':
                    p.set(x, y, z, LAMP)
                    break
    p.fill(6, 0, 12, 6, 0, 14, 'smithing_table')
    p.put('hangar/tool_chest', 7, 0, 18, 270)
    p.put('hangar/missile_rack', 27, 0, 14, 0)
    p.put('hangar/power_cart', 27, 0, 22, 0)
    p.put('hangar/fuel_cart', 7, 0, 25, 0)
    p.words('S-07', 4.5, 6.2, 43.05, 0, 4)
    return p


def maintenance_hangar(base):
    """Modern hangar with a clear floor 51 × 41, doors on rails, a crane, workshops and offices along the back."""
    p = Plan(base, 65, 69)
    c, top = 32, 17
    p.floor(0, 0, 64, 68, CONCRETE)
    x0, x1, z0, z1 = 4, 60, 3, 58
    p.room(x0, 0, z0, x1, top, z1, PANEL, EPOXY)
    p.walls(x0, 0, z0, x1, 1, z1, HAZE)
    p.walls(x0, 12, z0, x1, 14, z1, CURTAIN_GLASS)
    p.walls(x0, 16, z0, x1, 17, z1, NAVY)
    for z in range(z0, z1 + 1, 11):
        for x in (x0, x1):
            p.fill(x, 0, z, x, top, z, girder('y'))
    p.gable(x0, z0, x1, z1, top + 1, CORRUGATED, 'z', 1, PANEL, step=6)
    for z in range(z0 + 11, z1, 11):
        p.fill(x0 + 1, top, z, x1 - 1, top, z, girder('x'))
        for x in range(x0 + 6, x1 - 2, 9):
            p.set(x, top - 1, z, LAMP)
    # the doors: six tall leaves, the middle four slid to the sides
    p.clear(x0 + 1, 0, z1, x1 - 1, 14, z1)
    p.fill(x0 + 1, 15, z1, x1 - 1, 15, z1, HAZE)
    for i, (a, b) in enumerate(((x0 + 1, x0 + 9), (x0 + 3, x0 + 11), (x1 - 9, x1 - 1), (x1 - 11, x1 - 3))):
        z = z1 + (i % 2)
        p.fill(a, 0, z, b, 14, z, 'waxed_oxidized_copper')
        p.fill(a, 0, z, b, 0, z, HAZARD)
        p.fill(a + 1, 9, z, b - 1, 11, z, HANGAR_GLASS)
    for z in (z1, z1 + 1):
        p.fill(x0 - 2, -1, z, x1 + 2, -1, z, girder('x'))
        p.fill(x0, 15, z, x1, 15, z, HAZE)
    p.words('HANGAR 2', c + 0.5, 15.9, z1 + 2.05, 0, 6)
    p.set(c - 12, 16, z1 + 1, 'gray_glazed_terracotta[facing=south]')
    p.set(c + 12, 16, z1 + 1, 'gray_glazed_terracotta[facing=south]')
    # floor markings
    p.fill(c, -1, z0 + 14, c, -1, 68, f'{YELLOW_LINE}[facing=south]')
    p.frame(x0 + 3, z0 + 13, x1 - 3, z1 - 2, -1, HAZARD)
    # crane bridge
    for x in (x0 + 1, x1 - 1):
        p.fill(x, 14, z0 + 12, x, 14, z1 - 1, girder('z'))
    p.fill(x0 + 1, 15, 36, x1 - 1, 15, 37, HAZARD)
    p.fill(c - 9, 9, 36, c - 9, 14, 36, 'copper_chain[axis=y]')
    p.set(c - 9, 8, 36, 'netherite_block')
    # two floors of shops and offices at the back
    zf = z0 + 10
    p.fill(x0 + 1, 0, zf, x1 - 1, 8, zf, PANEL)
    p.floor(x0 + 1, z0 + 1, x1 - 1, zf - 1, TILE, 4)
    p.floor(x0 + 1, z0 + 1, x1 - 1, zf, HAZE, 9)
    p.fill(x0 + 1, 10, zf, x1 - 1, 10, zf, HANDRAIL)
    for x in range(x0 + 14, x1 - 2, 14):
        p.fill(x, 0, z0 + 1, x, 8, zf, PANEL)
    for i, x in enumerate(range(x0 + 1, x1 - 8, 14)):
        p.fill(x + 3, 1, zf, x + 6, 2, zf, CURTAIN_GLASS)
        p.fill(x + 2, 6, zf, x + 10, 7, zf, CURTAIN_GLASS)
        p.door(x + 9, 0, zf, OFFICE_DOOR if i % 2 else SECURITY_DOOR, 'south')
        for y in (3, 8):
            p.set(x + 5, y, z0 + 5, 'sea_lantern')
        if x + 14 < x1 - 2:
            p.door(x + 13, 5, zf - 3, OFFICE_DOOR, 'east')
        p.put('office/desk', x + 3, 5, z0 + 3, 0)
        p.put('office/desk', x + 8, 5, z0 + 3, 0)
        p.fill(x + 1, 0, z0 + 1, x + 5, 0, z0 + 1, 'smithing_table' if i % 2 == 0 else 'lapis_block')
    for i in range(10):                                                # stairs from the hangar floor to the roof of the offices
        p.set(x1 - 1, i, zf + 11 - i, stair(PLATE, 'north'))
        if i:
            p.set(x1 - 1, i - 1, zf + 11 - i, stair(PLATE, 'south', 'top'))
    p.set(x1 - 1, 10, zf, 'air')
    p.set(x1 - 1, 9, zf + 1, PLATE)
    p.ladder(x0 + 2, 0, 9, z0 + 2, 'south')
    p.set(x0 + 2, 9, z0 + 2, 'ladder[facing=south]')
    # tools round the sides
    for z, mid in ((20, 'hangar/tool_chest'), (26, 'hangar/work_stand'), (34, 'hangar/engine_stand'), (42, 'hangar/tool_chest'), (50, 'hangar/drop_tank_rack')):
        p.put(mid, x0 + 3, 0, z, 270 if 'chest' in mid else 0)
    for z, mid in ((32, 'hangar/hoist'), (40, 'hangar/fuel_cart'), (46, 'hangar/tow_tractor'), (52, 'hangar/aircraft_jack')):
        p.put(mid, x1 - 3, 0, z, 0)
    for z in (22, 44):
        p.set(x0 + 1, 1, z, 'chiseled_cinnabar')
        p.set(x1 - 1, 1, z, 'chiseled_cinnabar')
    for x in (x0 + 8, c, x1 - 8):
        p.set(x, top + 3 if x != c else top + 6, 20, 'stripped_birch_wood[axis=y]')
    p.floor(0, 60, 64, 68, ASPHALT)
    p.fill(c, -1, 60, c, -1, 68, f'{YELLOW_LINE}[facing=south]')
    return p


def ww2_hangar(base):
    """Barrel-roofed wartime hangar in dark green with big glazed ends. Clear floor 37 × 33."""
    p = Plan(base, 47, 45)
    c = 23
    p.floor(0, 0, 46, 44, CONCRETE)
    x0, x1, z0, z1 = 3, 43, 3, 38
    p.room(x0, 0, z0, x1, 7, z1, FOREST, SHOP_FLOOR)
    p.walls(x0, 0, z0, x1, 1, z1, OLIVE)
    p.vault(x0 - 1, x1 + 1, z0 - 1, z1 + 1, 8, 8, CORRUGATED, 1)
    for y in range(8, 17):                                             # ends of the vault
        for x in range(x0, x1 + 1):
            for z in (z0, z1):
                if p.blocks.get((x, y, z)) == 'air':
                    p.set(x, y, z, HANGAR_GLASS if y < 12 and (x - c) % 4 else FOREST)
    for z in range(z0 + 7, z1, 7):
        p.fill(x0 + 1, 8, z, x1 - 1, 8, z, girder('x'))
        for x in (c - 10, c, c + 10):
            p.set(x, 7, z, 'copper_lantern[hanging=true]')
        for x in (x0, x1):
            p.fill(x, 0, z, x, 7, z, 'crimson_planks')
    for z in range(z0 + 3, z1 - 2, 7):
        for x in (x0, x1):
            p.fill(x, 3, z, x, 5, z + 2, HANGAR_GLASS)
    p.clear(x0 + 5, 0, z1, x1 - 5, 7, z1)                              # doors, folded
    for a, b in ((x0 + 5, x0 + 9), (x1 - 9, x1 - 5)):
        p.fill(a, 0, z1, b, 6, z1, OLIVE)
        p.fill(a + 1, 3, z1, b - 1, 4, z1, HANGAR_GLASS)
    p.fill(x0 + 5, 7, z1, x1 - 5, 7, z1, 'crimson_planks')
    p.set(c, 11, z1, 'white_glazed_terracotta[facing=south]')
    p.words('SQUADRON 14', c + 0.5, 7.15, z1 + 1.05, 0, 4)
    # lean-to workshop on the side is left out: the tools stand along the walls
    p.fill(x0 + 1, 0, z0 + 1, x0 + 7, 0, z0 + 1, 'smithing_table')
    p.fill(x1 - 6, 0, z0 + 1, x1 - 1, 0, z0 + 1, 'lapis_block')
    p.put('hangar/aircraft_jack', x0 + 4, 0, z0 + 10, 0)
    p.put('hangar/work_stand', x1 - 3, 0, z0 + 12, 0)
    p.put('hangar/bomb_rack_cart', x0 + 3, 0, z0 + 24, 0)
    p.put('hangar/hoist', x1 - 4, 0, z0 + 22, 0)
    p.fill(x0 + 1, 0, z0 + 28, x0 + 2, 1, z0 + 30, 'stripped_cherry_log[axis=y]')
    for x, z in ((1, 40), (45, 40)):
        p.set(x, 0, z, 'red_candle[candles=3]')
    p.fill(c - 8, -1, 40, c + 8, -1, 44, MAT)
    return p


def helicopter_base(base):
    """Two lit pads in front of a hangar with two bays, each 17 wide and 25 deep, and a ready room between them."""
    p = Plan(base, 61, 71)
    p.floor(0, 0, 60, 70, CONCRETE)
    p.floor(0, 34, 60, 70, ASPHALT)
    c = 30
    # hangar: two bays and a middle block
    p.room(2, 0, 2, 58, 9, 30, HAZE, EPOXY, None)
    p.fill(2, 0, 2, 58, 9, 2, HAZE)
    p.fill(2, 0, 2, 58, 1, 2, NAVY)
    for x in range(5, 56, 6):
        p.fill(x, 5, 2, x + 2, 6, 2, HANGAR_GLASS)
    for x in (21, 39):
        p.fill(x, 0, 2, x, 9, 30, HAZE)
    p.fill(1, 10, 1, 59, 10, 31, DECK_GRAY)
    p.frame(1, 1, 59, 31, 11, slab(HAZE))
    for a, b in ((4, 19), (41, 56)):
        p.clear(a, 0, 30, b, 7, 30)
        p.fill(a, 7, 30, b, 8, 30, GARAGE)
        p.fill(a, 0, 31, a, 0, 31, HAZARD)
        for z in (9, 17, 25):
            p.fill(a - 1, 9, z, b + 1, 9, z, girder('x'))
            for x in (a + 4, b - 4):
                p.set(x, 8, z, LAMP)
        for z in range(5, 28, 5):
            x = 2 if a < 30 else 58
            p.fill(x, 5, z, x, 6, z + 2, HANGAR_GLASS)
        m = (a + b) // 2
        p.fill(m, -1, 4, m, -1, 46, f'{YELLOW_LINE}[facing=south]')
    # ready room, two floors
    p.clear(22, 0, 3, 38, 9, 29)
    p.floor(22, 3, 38, 29, TILE, 4)
    p.fill(22, 0, 18, 38, 3, 18, PANEL)
    p.door(30, 0, 18, OFFICE_DOOR, 'south')
    p.fill(24, 1, 30, 36, 2, 30, CURTAIN_GLASS)
    p.fill(24, 6, 30, 36, 8, 30, CURTAIN_GLASS)
    p.fill(29, 0, 30, 31, 2, 30, HAZE)
    p.door(30, 0, 30, OFFICE_DOOR, 'south')
    for x in (21, 39):
        p.door(x, 0, 24, SECURITY_DOOR, 'east' if x == 21 else 'west')
    for z in (21, 24):
        for x in (25, 27, 33, 35):
            p.put('hangar/ready_room_chair', x, 0, z, 180)
    p.put('office/monitor_wall', 30, 5, 5, 0)
    for x in (26, 34):
        p.put('office/desk_ops', x, 5, 10, 180)
    for y in (3, 9):
        for z in (8, 24):
            p.set(30, y, z, LAMP)
    for i in range(5):
        p.set(37, i, 5 + i, stair(PLATE, 'south'))
        p.set(37, 4, 5 + i, 'air')
    p.set(37, 4, 9, stair(PLATE, 'south'))
    p.fill(23, 0, 4, 28, 0, 4, 'lapis_block')
    # pads
    for cx in (15, 45):
        cz = 53
        p.disc(cx, cz, 12, -1, WHITE)
        p.disc(cx, cz, 11, -1, 'smooth_sandstone')
        p.disc(cx, cz, 8.4, -1, HAZARD)
        p.disc(cx, cz, 7.4, -1, 'smooth_sandstone')
        for dx in (-3, 3):
            p.fill(cx + dx, -1, cz - 4, cx + dx + (1 if dx < 0 else -1), -1, cz + 4, WHITE)
        p.fill(cx - 2, -1, cz, cx + 2, -1, cz, WHITE)
        for dx, dz in ((0, 12), (0, -12), (12, 0), (-12, 0), (9, 9), (-9, 9), (9, -9), (-9, -9)):
            p.set(cx + dx, -1, cz + dz, GREEN_LAMP)
    p.put('airfield/windsock', 30, 0, 68, 0)
    p.put('hangar/fire_truck', 30, 0, 38, 0)
    p.put('hangar/helicopter_dolly', 10, 0, 10, 0)
    p.put('hangar/tool_chest', 5, 0, 6, 270)
    p.put('hangar/work_stand', 54, 0, 8, 0)
    p.put('hangar/missile_rack', 43, 0, 6, 0)
    p.put('airfield/fuel_pump', 30, 0, 45, 0)
    p.words('HELICOPTER FLIGHT', c + 0.5, 9.6, 32.05, 0, 3)
    return p


def control_tower(base):
    """Airfield control tower, 34 high, with a glass cab, a radar and offices at its foot."""
    p = Plan(base, 31, 27)
    p.floor(0, 0, 30, 26, CONCRETE)
    # base building
    p.room(2, 0, 4, 28, 4, 22, PRECAST, TILE, DECK_GRAY)
    p.frame(2, 4, 28, 22, 6, slab(PRECAST))
    for a, b in ((4, 9), (21, 26)):
        p.fill(a, 1, 22, b, 3, 22, CURTAIN_GLASS)
        p.fill(a, 1, 4, b, 3, 4, CURTAIN_GLASS)
    for x in (2, 28):
        p.fill(x, 1, 7, x, 3, 19, CURTAIN_GLASS)
    # shaft
    p.room(11, 0, 8, 19, 23, 16, PRECAST)
    p.fill(15, 6, 16, 15, 21, 16, CURTAIN_GLASS)
    p.fill(15, 6, 8, 15, 21, 8, CURTAIN_GLASS)
    p.floor(11, 8, 19, 16, TILE)
    # stairs round the inside: four flights of three with landings
    y, k = 0, 0
    path = [(12, 15, 'east'), (18, 15, 'north'), (18, 9, 'west'), (12, 9, 'south')]
    while y < 23:
        x, z, way = path[k % 4]
        dx, _, dz = DIRS[way]
        p.set(x, y - 1 if y else -1, z, PLATE)
        for i in range(1, 6):
            if y < 23:
                p.set(x + dx * i, y, z + dz * i, stair(PLATE, way))
                if y:
                    p.set(x + dx * i, y - 1, z + dz * i, stair(PLATE, OPPOSITE[way], 'top'))
                y += 1
        k += 1
    for y in range(4, 23, 6):
        p.set(15, y, 12, LAMP)
        p.fill(15, y - 4 if y > 4 else 0, 12, 15, y - 1, 12, girder('y'))
    p.fill(15, 0, 12, 15, 23, 12, girder('y'))
    for y in range(3, 23, 5):
        p.set(15, y, 12, LAMP)
    p.door(11, 0, 15, SECURITY_DOOR, 'west')
    p.fill(13, 0, 22, 17, 3, 22, PRECAST)
    p.fill(14, 0, 22, 16, 2, 22, CURTAIN_GLASS)
    p.door(15, 0, 22, OFFICE_DOOR, 'south')
    p.fill(12, 3, 23, 18, 3, 24, slab(HAZE, 'top'))
    # widening head and the cab
    p.fill(9, 24, 6, 21, 24, 18, PRECAST)
    p.fill(8, 25, 5, 22, 25, 19, PRECAST)
    for x in range(9, 22):
        for z, d in ((5, 'south'), (19, 'north')):
            p.set(x, 24, z, stair(PRECAST, d, 'top'))
    for z in range(6, 19):
        for x, d in ((8, 'east'), (22, 'west')):
            p.set(x, 24, z, stair(PRECAST, d, 'top'))
    x, z, way = 18, 9, 'west'                                          # last steps come up through the floor
    p.fill(11, 24, 8, 19, 24, 16, PLATE)
    p.floor(9, 6, 21, 18, LINO, 25)
    p.frame(8, 5, 22, 19, 26, GUARD)
    p.walls(10, 26, 7, 20, 26, 17, PRECAST)
    p.walls(10, 27, 7, 20, 29, 17, BRIDGE_GLASS)
    p.clear(11, 26, 8, 19, 29, 16)
    p.fill(9, 30, 6, 21, 30, 18, HAZE)
    p.frame(9, 6, 21, 18, 31, slab(HAZE))
    p.door(15, 26, 7, WHITE_DOOR, 'north')
    p.ladder(12, 22, 25, 13, 'east')
    for y in range(20, 26):
        p.set(11, y, 13, PRECAST)
        p.set(12, y, 13, 'ladder[facing=east]')
    p.set(12, 25, 13, 'ladder[facing=east]')
    for x in (12, 14, 16, 18):
        p.set(x, 26, 16, 'target' if x % 4 else 'loom[facing=north]')
    for z in (10, 13):
        p.set(19, 26, z, 'loom[facing=west]')
    p.put('office/chair_office', 14, 26, 14, 0)
    p.put('office/chair_office', 17, 26, 14, 0)
    p.set(15, 29, 12, LAMP)
    p.put('sensor/radar_airport', 15, 31, 12, 180, 'sensor/radar_airport_dish', 'dish')
    for x, z in ((10, 7), (20, 17)):
        p.set(x, 31, z, 'lightning_rod[facing=up]')
    p.set(20, 31, 7, 'waxed_exposed_copper_lantern[hanging=false]')
    p.set(10, 31, 17, 'waxed_exposed_copper_lantern[hanging=false]')
    # ground floor
    for x in (6, 24):
        p.put('office/desk', x, 0, 8, 0)
        p.put('office/desk', x, 0, 18, 180)
        p.set(x, 4, 13, LAMP)
    p.put('office/filing_cabinets', 24, 0, 13, 90)
    p.put('office/vending_machine', 9, 0, 6, 0)
    for x in (12, 18):
        p.set(x, 0, 24, 'polished_tuff_wall')
        p.set(x, 1, 24, 'polished_tuff_wall')
        p.set(x, 2, 24, 'polished_tuff_wall')
    p.words('TOWER', 15.5, 4.0, 25.05, 0, 2.5)
    return p


def air_terminal(base):
    """Passenger terminal with a glass front, check-in, seats, a baggage belt and a gate with boarding steps. Good as a spawn."""
    p = Plan(base, 71, 41)
    p.floor(0, 0, 70, 40, QUAY)
    c = 35
    x0, x1, z0, z1, top = 3, 67, 6, 30, 9
    p.room(x0, 0, z0, x1, top, z1, PANEL, EPOXY)
    p.fill(x0 + 1, 0, z1, x1 - 1, top, z1, CURTAIN_GLASS)
    p.fill(x0 + 1, 1, z0, x1 - 1, top - 2, z0, CURTAIN_GLASS)
    for x in range(x0, x1 + 1, 8):
        p.fill(x, 0, z1, x, top, z1, PRECAST)
        p.fill(x, 0, z0, x, top, z0, PRECAST)
        p.fill(x, 0, z1 + 5, x, top, z1 + 5, PRECAST)
    p.fill(x0 - 2, top + 1, z0 - 2, x1 + 2, top + 1, z1 + 6, PRECAST)  # the roof reaches over the drop-off
    p.fill(x0 - 2, top + 2, z0 - 2, x1 + 2, top + 2, z1 + 6, slab(HAZE))
    p.fill(x0 + 14, top + 2, z0 + 6, x1 - 14, top + 4, z1 - 6, PANEL)  # raised middle with a skylight
    p.fill(x0 + 15, top + 1, z0 + 7, x1 - 15, top + 3, z1 - 7, 'air')
    p.fill(x0 + 15, top + 4, z0 + 7, x1 - 15, top + 4, z1 - 7, CLEAR)
    p.walls(x0 + 14, top + 3, z0 + 6, x1 - 14, top + 3, z1 - 6, CURTAIN_GLASS)
    for x in (c - 1, c, c + 1):
        p.clear(x, 0, z1, x, 2, z1)
    p.fill(c - 2, 0, z1, c - 2, 3, z1, HAZE)
    p.fill(c + 2, 0, z1, c + 2, 3, z1, HAZE)
    p.fill(c - 2, 3, z1, c + 2, 3, z1, HAZE)
    p.words('ARRIVALS AND DEPARTURES', c + 0.5, top + 0.95, z1 + 7.6, 0, 5)
    for x in range(x0 + 4, x1 - 2, 8):
        for z in (z0 + 4, z1 - 4):
            p.set(x, top + 1, z, LAMP)
        p.set(x, top + 1, z1 + 3, LAMP)
    # check-in on the left, seats in the middle, belt on the right
    p.fill(x0 + 4, 0, z0 + 6, x0 + 20, 0, z0 + 6, PRECAST)
    p.fill(x0 + 4, 1, z0 + 6, x0 + 20, 1, z0 + 6, slab(NAVY))
    p.fill(x0 + 2, 0, z0 + 3, x0 + 22, 4, z0 + 3, NAVY)
    p.words('CHECK-IN', x0 + 12.5, 2.9, z0 + 4.05, 0, 3)
    for x in range(x0 + 5, x0 + 21, 4):
        p.person('officer_2' if x % 8 else 'sailor_1', x, 0, z0 + 5, 0)
    for z in (z0 + 11, z0 + 15, z0 + 19):
        for x in (c - 5, c - 2, c + 2, c + 5):
            p.put('office/bench', x, 0, z, 0)
    p.fill(x1 - 20, 0, z0 + 8, x1 - 6, 0, z0 + 10, 'cut_sandstone')
    p.fill(x1 - 18, 0, z0 + 9, x1 - 8, 1, z0 + 9, NAVY)
    p.words('BAGGAGE', x1 - 12.5, 4.0, z0 + 9.5, 0, 3)
    for x, z in ((x1 - 19, z0 + 8), (x1 - 12, z0 + 10), (x1 - 7, z0 + 8)):
        p.put('cargo/parcels_cage', x, 0, z + 5, 0)
    p.put('office/vending_machine', x1 - 2, 0, z0 + 20, 90)
    p.put('office/vending_machine', x1 - 2, 0, z0 + 18, 90)
    p.put('office/monitor_wall', c, 4, z0 + 1, 0)
    p.fill(c - 1, 0, z0, c + 1, 2, z0, 'air')
    p.door(c, 0, z0, OFFICE_DOOR, 'north')
    for x in (c - 1, c + 1):
        p.fill(x, 0, z0, x, 2, z0, HAZE)
    p.set(c, 2, z0, HAZE)
    p.put('airfield/airstairs', 12, 0, 2, 90)
    # outside: a kerb, a road, planters
    p.floor(0, 37, 70, 40, ASPHALT)
    for x in range(6, 68, 12):
        if abs(x - c) > 5:
            p.fill(x, 0, z1 + 2, x + 4, 0, z1 + 2, CONCRETE)
            p.fill(x, 1, z1 + 2, x + 4, 1, z1 + 2, LEAVES)
    for x in range(4, 70, 6):
        p.set(x, 0, 36, 'acacia_fence')
    return p


def grass_strip(base):
    """WW2 landing strip of steel matting, with tents, a timber tower, sandbagged parking and fuel in the grass."""
    p = Plan(base, 61, 91)
    p.floor(0, 0, 60, 90, GRASS)
    p.floor(6, 0, 28, 90, MAT)
    for z in range(4, 90, 12):
        for x in (5, 29):
            p.set(x, 0, z, 'copper_lantern[hanging=false]')
    for k, z in enumerate((14, 38)):                                   # parking bays walled with sandbags
        p.floor(29, z, 50, z + 16, MAT)
        p.fill(34, 0, z - 1, 51, 2, z - 1, SANDBAGS)
        p.fill(34, 0, z + 17, 51, 2, z + 17, SANDBAGS)
        p.fill(51, 0, z - 1, 51, 2, z + 17, SANDBAGS)
        p.fill(34, 3, z - 1, 51, 3, z - 1, slab(SANDBAGS))
        p.fill(34, 3, z + 17, 51, 3, z + 17, slab(SANDBAGS))
        p.fill(51, 3, z - 1, 51, 3, z + 17, slab(SANDBAGS))
        p.fill(36, 4, z + 1, 50, 4, z + 15, NETTING) if k else None
        if k:
            for x, zz in ((36, z + 1), (50, z + 1), (36, z + 15), (50, z + 15)):
                p.fill(x, 0, zz, x, 3, zz, 'cherry_fence')
        p.put('hangar/bomb_rack_cart', 48, 0, z + 3, 90)
        p.put('hangar/chock', 40, 0, z + 9, 0)
    # tower on legs
    for x in (36, 42):
        for z in (64, 70):
            p.fill(x, 0, z, x, 8, z, piling('y'))
    for y in (3,):
        p.frame(36, 64, 42, 70, y, 'cherry_fence')
    p.floor(35, 63, 43, 71, DOCK_WOOD, 8)
    p.room(36, 9, 64, 42, 11, 70, OLIVE)
    p.walls(36, 10, 64, 42, 11, 70, HANGAR_GLASS)
    p.posts(((36, 64), (42, 64), (36, 70), (42, 70)), 9, 11, OLIVE)
    p.gable(36, 64, 42, 70, 12, GREEN_ROOF, 'x', 1, OLIVE)
    p.door(39, 9, 70, 'warped_door', 'south')
    p.frame(35, 63, 43, 71, 9, 'cherry_fence')
    p.ladder(39, 0, 8, 72, 'south')
    p.fill(39, 0, 71, 39, 7, 71, DOCK_WOOD)
    p.set(39, 9, 71, 'air')
    p.set(39, 9, 72, 'air')
    p.set(38, 9, 66, 'jukebox')
    p.set(39, 9, 66, 'cartography_table')
    p.set(39, 11, 67, 'copper_lantern[hanging=true]')
    for i in range(3):
        p.put('base/tent', 54, 0, 64 + i * 9, 90)
    p.put('airfield/windsock', 32, 0, 60, 90)
    p.put('cargo/drums_olive', 47, 0, 70, 0)
    p.put('cargo/drums_olive', 47, 0, 73, 90)
    p.put('cargo/jerrycan_rack', 47, 0, 76, 90)
    p.fill(45, 0, 80, 47, 1, 82, 'stripped_cherry_log[axis=y]')
    p.put('base/quad_50_mount', 33, 0, 84, 180, 'base/quad_50_guns', 'guns', 35)
    p.disc(33, 84, 3, 0, SANDBAGS, 2)
    p.set(33, 0, 87, 'air')
    p.set(4, 0, 88, 'waxed_exposed_lightning_rod[facing=up]')
    return p


BUILDINGS = [
    ('maintenance_hangar', 'Maintenance hangar', 'airfield', maintenance_hangar), ('hardened_shelter', 'Hardened jet shelter', 'airfield', hardened_shelter), ('ww2_hangar', 'WW2 hangar', 'airfield', ww2_hangar),
    ('helicopter_base', 'Helicopter base', 'airfield', helicopter_base), ('control_tower', 'Control tower', 'airfield', control_tower), ('flight_line', 'Flight line, five spots', 'airfield', flight_line),
    ('runway_end', 'Runway end', 'airfield', runway_end), ('runway_middle', 'Runway middle (repeat it)', 'airfield', runway_middle), ('taxiway_junction', 'Runway with taxiway', 'airfield', taxiway_junction),
    ('grass_strip', 'WW2 landing strip', 'airfield', grass_strip), ('air_terminal', 'Air terminal', 'spawn', air_terminal),
]
