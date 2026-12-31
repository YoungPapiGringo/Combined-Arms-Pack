"""Twenty-five more dry docks, as deep as real ones. Ground level is sea level: the blue line round every dock is the top of the water.

Every dock has ground or a building all the way round it, stairs down to the floor, and its class's plot marked on the floor.
"""
import math

from classes import plot
from drydocks import dock_crane, pit, plate, shed, stairwell, wall_lamps
from halls import WHITE_PAINT, furnish, hall, lawn, lot, shops
from hangars_more import star
from plan import *  # noqa: F401,F403
from plan import girder, stair
from yard import BLUE_PAINT, COBBLE, ORANGE_PAINT, RED_PAINT, STONE, YELLOW_PAINT, block, dig, gate, goliath, keel, marks, shadow, staging, tower

SAND_STONE, BRICK, GRANITE = 'sandstone', 'bricks', 'andesite'


def dock(p, name, c, z0, altars=1, lining=CONCRETE, tread=None, stairs=(-1, 1), more=0, side=None, ladders=True):
    """A whole dock: hole, gate at the north end, floor markings, blue line, stairs, lamps, ladders. Returns (half its width at the top, its last row, its floor)."""
    f = dig(name, more)
    half, z1 = pit(p, name, c, z0, f, altars, lining, tread, side=side)
    for s in stairs:
        stairwell(p, c + s * (half + 2), z1 - 2 if s > 0 else z0 + (-1 - f) + 6, f, lining, side=s)
    for s in (-1, 1):
        wall_lamps(p, c, z0 + 4, z1 - 2, f, s)
    if ladders:
        w, l, _ = plot(name)
        for z in (z0 + l // 3, z0 + 2 * l // 3):
            for y in range(f + 1, 0):
                x = c - half
                while p.get(x, y, z) != 'air' and x < c:
                    x += 1
                if x < c:
                    p.set(x, y, z, 'ladder[facing=east]')
    return half, z1, f


def seadoor(p, a, b, z, high, state=HAZE, up=True, frame=PRECAST, glass=None):
    """The opening for the ship in a wall that faces the sea (north): a door in panels, drawn up under the lintel or shut."""
    p.fill(a - 1, 0, z, b + 1, high + 1, z, frame)
    p.clear(a, 0, z, b, high, z)
    if up:
        n = max(2, high // 5)
        for k in range(3):
            p.fill(a, high - n + 1, z + 1 + k, b, high, z + 1 + k, state)
        p.fill(a, high - n + 1, z + 1, b, high - n + 1, z + 1, HAZARD)
    else:
        for y in range(0, high + 1):
            p.fill(a, y, z, b, y, z, state if y % 5 else HAZE)
        if glass:
            p.fill(a + 1, high - 4, z, b - 1, high - 2, z, glass)
        for x in range(a, b + 1, 6):
            p.fill(x, 0, z, x, high, z, girder('y'))


def bridge_crane(p, x0, x1, z, y, at, drop):
    for zz in (z, z + 4):
        p.fill(x0, y, zz, x1, y + 1, zz, YELLOW_PAINT)
    p.fill(at - 2, y + 1, z + 1, at + 2, y + 2, z + 3, HAZE)
    p.fill(at, y - drop, z + 2, at, y, z + 2, 'copper_chain[axis=y]')
    p.fill(at - 1, y - drop - 1, z + 2, at + 1, y - drop - 1, z + 2, HAZARD)


def hole(p, inside, f, bounds, lining=STONE, edge=QUAY, step=None):
    """A dock of any outline. inside(x, z): is this column part of it; step(x, z): how high the floor is there above f."""
    x0, z0, x1, z1 = bounds
    cells = {(x, z) for x in range(x0, x1 + 1) for z in range(z0, z1 + 1) if inside(x, z)}
    for x, z in cells:
        up = step(x, z) if step else 0
        p.fill(x, f, z, x, f + up, z, lining)
        p.clear(x, f + up + 1, z, x, -1, z)
    for x in range(x0 - 2, x1 + 3):
        for z in range(z0 - 2, z1 + 3):
            if (x, z) in cells or not (0 <= x < p.wide and 0 <= z < p.long):
                continue
            near = min((max(abs(dx), abs(dz)) for dx in range(-2, 3) for dz in range(-2, 3) if (x + dx, z + dz) in cells), default=9)
            if near < 9:
                p.fill(x, f, z, x, -2, z, lining)
                p.set(x, -1, z, BLUE_PAINT if near == 1 else edge)
    return cells


def lamp_rows(p, spots, f):
    for x, z in spots:
        for y in range(f + 2, -3, 6):
            if p.get(x, y, z) not in ('air',):
                p.set(x, y, z, LAMP)


# ---------------------------------------------------------------- great docks in the open

def puget_dock(base):
    """A carrier dock with broad steps down both sides, four cranes that swing out over the deck and a pump house as big as a church. After Dry Dock 6 at Puget Sound, Washington (1962)."""
    name = 'Aircraft carrier'
    w, l, _ = plot(name)
    p = lot(base, 125, l + 26)
    p.floor(0, 0, p.wide - 1, p.long - 1, CONCRETE)
    c, z0 = 56, 8
    half, z1, f = dock(p, name, c, z0, 4, CONCRETE, PRECAST)
    for s in (-1, 1):                                                  # rails and cranes
        x = c + s * (half + 12)
        for dx in (-3, 3):
            p.fill(x + dx, -1, 4, x + dx, -1, z1 + 4, girder('z'))
        for z in ((50, 128) if s < 0 else (36, 104)):
            dock_crane(p, x, z, (HAZE, ORANGE_PAINT)[s > 0], -s, 17, 27)
        for z in range(14, z1, 26):
            p.lamp_post(c + s * (half + 6), z, 0, 7)
    hall(p, 98, 22, 118, 58, 13, 'arch', 6, PRECAST, HULL_RED, GREEN_ROOF, SHOP_FLOOR, trim=WHITE_PAINT, ribs=9, band=CURTAIN_GLASS, band_y=(3, 10), gap=3)       # the pump house
    for z in (30, 40, 50):
        p.tube(108, z, 4, 0, 4, BLUE_PAINT, None)
        p.disc(108, z, 3, 4, HAZE)
        p.fill(108, 5, z, 108, 7, z, ORANGE_PAINT)
    p.fill(107, 0, 58, 109, 2, 58, PRECAST)
    p.door(108, 0, 58, SECURITY_DOOR, 'south')
    for i, z in enumerate((70, 96, 122)):
        shed(p, 98, z, 118, z + 20, 7, (HULL_RED, CORRUGATED, HULL_RED)[i], DECK_GRAY, 'x', step=2)
        p.put(('cargo/steel_beams', 'hangar/engine_stand', 'cargo/steel_coil')[i], 108, 0, z + 8, 0)
    p.put('cargo/crate_stack', 100, 0, 150, 0)
    p.put('hangar/forklift', 110, 0, 152, 0)
    plate(p, name, c - 12, z1 + 9, f)
    return p


def pearl_dock(base):
    """A battleship dock with palms along it, two old steam cranes and a pump house with a tiled roof. After Dry Dock 1 at Pearl Harbor, Hawaii (1919)."""
    name = 'Battleship'
    w, l, _ = plot(name)
    p = lot(base, 83, l + 28)
    p.floor(0, 0, p.wide - 1, p.long - 1, GRASS)
    c, z0 = 36, 8
    p.floor(8, 0, 70, p.long - 1, SAND_STONE)
    half, z1, f = dock(p, name, c, z0, 3, CONCRETE, SAND_STONE)
    for s, z in ((-1, 60), (1, 130)):
        x = c + s * (half + 11)
        for dx in (-3, 3):
            p.fill(x + dx, -1, 4, x + dx, -1, z1 + 4, girder('z'))
        dock_crane(p, x, z, BLACK, -s, 13, 19)
    for z in range(10, p.long - 6, 17):                                # palms
        for x in (4, 78):
            for y in range(9):
                p.set(x, y, z, 'stripped_jungle_log[axis=y]')
            for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                for k in range(1, 4):
                    p.set(x + dx * k, 9 - (k == 3), z + dz * k, 'jungle_leaves[persistent=true]')
            p.set(x, 9, z, 'jungle_leaves[persistent=true]')
    p.room(63, 0, 30, 77, 8, 56, STUCCO, SHOP_FLOOR)                   # the pump house
    p.gable(63, 30, 77, 56, 9, RED_ROOF, 'z', 2, STUCCO, step=2)
    for z in range(33, 54, 5):
        for x in (63, 77):
            p.fill(x, 2, z, x, 5, z + 2, CURTAIN_GLASS)
            p.set(x, 6, z + 1, CURTAIN_GLASS)
    for z in (37, 48):
        p.tube(70, z, 3, 0, 3, FOREST, None)
        p.fill(70, 4, z, 70, 6, z, BROWN)
    p.fill(69, 0, 56, 71, 2, 56, STUCCO)
    p.door(70, 0, 56, OFFICE_DOOR, 'south')
    p.set(70, 8, 43, LAMP)
    for z in (76, 150, 176):
        p.put('cargo/timber_stack' if z == 76 else 'cargo/pipe_stack', 68, 0, z, 0)
    plate(p, name, c - 12, z1 + 10, f)
    return p


def malta_tandem(base):
    """Two docks end to end below a wall of yellow limestone, so one destroyer can be shut in behind another. After Docks 1 and 2 at Cospicua, Malta (1847)."""
    name = 'Destroyer, WW2'
    w, l, _ = plot(name)
    p = lot(base, 67, 2 * l + 39)
    p.floor(0, 0, p.wide - 1, p.long - 1, SAND_STONE)
    c = 24
    h1, a1, f = dock(p, name, c, 8, 3, SAND_STONE, 'smooth_stone', stairs=(1,))
    z2 = a1 + 9
    h2, z1, f = dock(p, name, c, z2, 3, SAND_STONE, 'smooth_stone', stairs=(1,))
    p.clear(c - w // 2, f + 1, a1 + 1, c + w // 2, -1, z2 - 5)         # one long hole with a gate in the middle
    p.fill(c - h2 - 1, f, a1 + 1, c + h2 + 1, f, z2 - 5, SAND_STONE)
    for z in range(a1 + 1, z2 - 4):
        for s in (-1, 1):
            p.set(c + s * (h2 + 1), -1, z, BLUE_PAINT)
            for x in range(w // 2 + 1, h2 + 1):
                y = f + 1 + round((x - w // 2) * (-1 - f) / 4)
                p.clear(c + s * x, y, z, c + s * x, -1, z)
    for z in range(0, p.long):                                         # the bastion: a wall that leans back, with a walk on top
        for k in range(18):
            top = 15 if k > 3 else 4 + k * 3 + (k == 3) * 2
            x = 47 + k
            if x < p.wide:
                p.fill(x, 0, z, x, top, z, SAND_STONE if (z // 3 + k) % 5 else 'end_stone')
        p.fill(50, 16, z, 50, 17 if (z % 6) < 4 else 16, z, SAND_STONE)
    for z0 in range(12, p.long - 14, 22):                              # stores cut into it
        for x in range(47, 60):
            for z in range(z0, z0 + 9):
                h = 4 + round(3 * math.sqrt(max(0, 1 - ((z - z0 - 4) / 4.6) ** 2)))
                p.fill(x, 0, z, x, h, z, 'air')
        p.set(53, 7, z0 + 4, 'copper_lantern[hanging=true]')
        p.put(('cargo/barrels', 'cargo/timber_stack', 'cargo/ammo_stack', 'cargo/crate_stack', 'cargo/drums_olive', 'cargo/pipe_stack', 'cargo/barrels', 'cargo/crate_large')[z0 // 22 % 8], 56, 0, z0 + 4, 90)
    for i in range(16):                                                # a stair up to the walk
        z = p.long - 4 - i
        p.fill(44, 0, z, 46, i, z, SAND_STONE)
        p.fill(44, i, z, 46, i, z, stair(PLATE, 'north'))
        p.clear(47, i + 1, z, 47, i + 3, z)
    p.fill(44, 0, p.long - 24, 49, 15, p.long - 20, SAND_STONE)
    p.clear(44, 16, p.long - 24, 50, 19, p.long - 20)
    dock_crane(p, 9, 50, HAZE, 1, 12, 17)
    dock_crane(p, 9, 136, HAZE, 1, 12, 17)
    for dx in (-3, 3):
        p.fill(9 + dx, -1, 4, 9 + dx, -1, p.long - 6, girder('z'))
    plate(p, name, c, z1 + 9, f)
    return p


def island_dock(base):
    """A battleship dock blasted out of a sandstone island, with a cliff along one side, a white pump house of three floors and two cranes. After the Captain Cook dock in Sydney, Australia (1945)."""
    name = 'Battleship'
    w, l, _ = plot(name)
    p = lot(base, 87, l + 28)
    p.floor(0, 0, p.wide - 1, p.long - 1, CONCRETE)
    c, z0 = 58, 8
    for x in range(0, 32):                                             # the cliff
        for z in range(0, p.long):
            h = 21 - max(0, x - 20 + round(2.4 * math.sin(z / 9) + 1.6 * math.sin(z / 3.7 + 1))) * 2.4
            h = round(h + 1.4 * math.sin(x / 4 + z / 11))
            if h > 0:
                p.fill(x, 0, z, x, h - 1, z, ('sandstone', 'end_stone', TAN)[(z * 3 // 7 + x) % 5 % 3])
                if x < 22:
                    p.set(x, h, z, GRASS)
    for x, z in ((6, 12), (14, 30), (7, 52), (15, 74), (6, 98), (14, 122), (7, 148), (15, 172), (6, 196)):
        y = next(y for y in range(40, 0, -1) if p.get(x, y, z) != 'air') + 1
        p.tree(x, z, y, 6)
    half, z1, f = dock(p, name, c, z0, 3, CONCRETE, PRECAST)
    for z in (62, 142):
        dock_crane(p, c + half + 10, z, YELLOW_PAINT, -1, 14, 21)
    for dx in (-3, 3):
        p.fill(c + half + 10 + dx, -1, 4, c + half + 10 + dx, -1, z1 + 4, girder('z'))
    for z0b in (40, 110):                                              # workshops let into the foot of the cliff
        p.fill(18, 0, z0b, 36, 10, z0b + 28, CONCRETE)
        p.clear(19, 0, z0b + 1, 35, 8, z0b + 27)
        p.floor(19, z0b + 1, 35, z0b + 27, SHOP_FLOOR)
        for z in range(z0b + 2, z0b + 26, 8):
            p.fill(36, 0, z, 36, 6, z + 5, HAZE if z != z0b + 10 else 'air')
            p.fill(36, 7, z, 36, 8, z + 5, HANGAR_GLASS)
            p.set(27, 8, z + 2, LAMP)
            p.put(('hangar/engine_stand', 'cargo/steel_beams', 'hangar/hoist')[z // 8 % 3], 26, 0, z + 2, 90)
    top = block(p, 28, 174, 44, 196, 3, WHITE, CURTAIN_GLASS, trim=BLUE_PAINT)
    furnish(p, 28, 174, 44, 196, 3, 0, 5)
    del top
    plate(p, name, c + 4, z1 + 10, f)
    return p


def twin_build_dock(base):
    """One dock 61 wide in which an amphibious ship and a frigate are built side by side, under a red gantry crane 60 high. After the great building docks of Ulsan, Korea."""
    name, other = 'Amphibious ship', 'Frigate'
    w, l, _ = plot(name)
    w2, l2, _ = plot(other)
    p = lot(base, 125, l + 26)
    p.floor(0, 0, p.wide - 1, p.long - 1, CONCRETE)
    z0 = 8
    f = dig(name)
    c, half = 46, 30
    p.fill(c - half - 3, f, z0 - 6, c + half + 3, -1, z0 + l + 3, CONCRETE)
    p.clear(c - half, f + 1, z0 - 4, c + half, -1, z0 + l + 1)
    gate(p, c, z0 - 4, half, f, HULL_RED, 3)
    z1 = z0 + l - 1
    c1, c2 = c - 14, c + 17
    for nm, cc, zz in ((name, c1, z0), (other, c2, z0), (other, c2 - 0, z0 + 70)):
        ww, ll, _ = plot(nm)
        if zz + ll > z1 + 1:
            continue
        marks(p, cc, zz, ww, ll, f)
        keel(p, cc, zz + 3, zz + ll - 4, f, max(2, ww // 4))
        shadow(p, nm, cc, zz + 2, f, DECK_GRAY)
    p.fill(c - half - 1, -1, z0 - 1, c - half - 1, -1, z1 + 2, BLUE_PAINT)
    p.fill(c + half + 1, -1, z0 - 1, c + half + 1, -1, z1 + 2, BLUE_PAINT)
    p.fill(c - half - 1, -1, z1 + 3, c + half + 1, -1, z1 + 3, BLUE_PAINT)
    for s in (-1, 1):
        stairwell(p, c + s * (half + 2), z1 - 2, f, side=s)
        stairwell(p, c + s * (half + 2), z0 + 30, f, side=s)
        wall_lamps(p, c, z0 + 4, z1 - 2, f, s)
    for x0, z in ((c2 - 8, 126), (c2 + 3, 126), (c2 - 8, 146), (c2 + 3, 146)):                # hull blocks wait at the land end of the dock
        for dx in (0, 5):
            for dz in (0, 12):
                p.set(x0 + dx, f + 1, z + dz, DOCK_WOOD)
        p.walls(x0, f + 2, z, x0 + 5, f + 7, z + 12, (HULL_RED, HAZE, 'dead_tube_coral_block', HULL_RED)[(x0 + z) % 4])
        p.floor(x0, z, x0 + 5, z + 12, PLATE, f + 2)
    p.fill(9, -1, 4, 9, -1, z1 + 6, girder('z'))
    p.fill(115, -1, 4, 115, -1, z1 + 6, girder('z'))
    goliath(p, 9, 115, 70, 54, RED_PAINT, WHITE_PAINT, 11, 0.55)
    for z, state in ((22, HULL_RED), (48, HAZE), (100, HULL_RED), (128, 'dead_tube_coral_block'), (154, HAZE)):         # sections on the ground
        p.frame(86, z - 2, 108, z + 18, -1, HAZARD)
        p.walls(89, 1, z, 105, 9, z + 15, state)
        for y in (1, 5):
            p.floor(89, z, 105, z + 15, PLATE, y)
        for x in (89, 97, 105):
            for zz in (z, z + 15):
                p.set(x, 0, zz, DOCK_WOOD)
        p.fill(94, 6, z + 15, 100, 8, z + 15, 'air')
        p.fill(94, 2, z + 15, 100, 4, z + 15, 'air')
    plate(p, name, c1, z1 + 9, f)
    plate(p, other, c2, z1 + 9, f)
    return p


def three_in_a_row(base):
    """One dock 73 wide and 107 long for three modern destroyers at once, under two blue and white gantry cranes. After the shipyard on Changxing island, Shanghai."""
    name = 'Destroyer, modern'
    w, l, _ = plot(name)
    p = lot(base, 125, l + 40)
    p.floor(0, 0, p.wide - 1, p.long - 1, CONCRETE)
    f, z0, half, c = dig(name), 8, 36, 52
    z1 = z0 + l - 1
    p.fill(c - half - 3, f, z0 - 6, c + half + 3, -1, z1 + 4, CONCRETE)
    p.clear(c - half, f + 1, z0 - 4, c + half, -1, z1 + 2)
    gate(p, c, z0 - 4, half, f, HULL_RED, 3)
    for k in (-1, 0, 1):
        cc = c + k * 23
        marks(p, cc, z0, w, l, f)
        keel(p, cc, z0 + 3, z1 - 3, f, 4)
        shadow(p, name, cc, z0 + 2, f, DECK_GRAY)
        plate(p, name, cc, z1 + 9, f, k + 2)
    for s in (-1, 1):
        p.fill(c + s * (half + 1), -1, z0 - 1, c + s * (half + 1), -1, z1 + 3, BLUE_PAINT)
        stairwell(p, c + s * (half + 2), z1 - 2, f, side=s)
        stairwell(p, c + s * (half + 2), z0 + 28, f, side=s)
        wall_lamps(p, c, z0 + 4, z1 - 2, f, s)
        cc = c + s * 11 + (s > 0)                                      # staging between the ships
        staging(p, cc, z0 + 12, z1 - 14, f + 1, 3, 1)
        p.fill(cc, f + 1, z0 + 11, cc, f + 10, z0 + 11, 'ladder[facing=north]')
        p.fill(cc, f + 1, z0 + 12, cc, f + 9, z0 + 12, girder('y'))
    p.fill(c - half - 1, -1, z1 + 3, c + half + 1, -1, z1 + 3, BLUE_PAINT)
    p.fill(8, -1, 4, 8, -1, z1 + 14, girder('z'))
    p.fill(116, -1, 4, 116, -1, z1 + 14, girder('z'))
    goliath(p, 8, 116, 34, 40, BLUE_PAINT, WHITE_PAINT, 9, 0.3)
    goliath(p, 8, 116, 86, 40, WHITE_PAINT, BLUE_PAINT, 9, 0.7)
    for z in (20, 44, 68, 92):
        p.put('cargo/steel_beams' if z % 8 else 'cargo/pipe_stack', 104, 0, z, 0)
        p.frame(97, z - 5, 111, z + 8, -1, HAZARD)
    hall(p, 14, z1 + 15, 90, p.long - 3, 8, 'gable', 4, HAZE, BLUE_PAINT, BLUE_PAINT, SHOP_FLOOR, trim=WHITE_PAINT, waves=4, ribs=12, band=HANGAR_GLASS, band_y=(3, 5))
    for x in (24, 43, 62, 81):
        p.clear(x - 4, 0, p.long - 3, x + 4, 6, p.long - 3)
        p.fill(x - 5, 7, p.long - 3, x + 5, 7, p.long - 3, HAZARD)
        p.put('hangar/hoist', x, 0, z1 + 20, 0)
    return p


def joined_docks(base):
    """Two docks made into one by taking out the wall between them: a carrier fits, and beside it there is still the old floor for a submarine. After the yard at Murmansk, Russia, in use for the carrier since 2022."""
    name, other = 'Aircraft carrier', 'Submarine, modern'
    w, l, _ = plot(name)
    w2, l2, _ = plot(other)
    p = lot(base, 111, l + 26)
    p.floor(0, 0, p.wide - 1, p.long - 1, CONCRETE)
    z0, f = 8, dig(name)
    z1 = z0 + l - 1
    x0, x1 = 14, 14 + w + 23
    p.fill(x0 - 3, f, z0 - 6, x1 + 3, -1, z1 + 4, CONCRETE)
    p.clear(x0, f + 1, z0 - 4, x1, -1, z1 + 2)
    c, half = (x0 + x1) // 2, (x1 - x0) // 2
    gate(p, c, z0 - 4, half, f, HULL_RED, 3)
    c1, c2 = x0 + w // 2 + 1, x1 - 8
    for nm, cc, zz in ((name, c1, z0), (other, c2, z0 + 6), (other, c2, z0 + 90)):
        ww, ll, _ = plot(nm)
        marks(p, cc, zz, ww, ll, f)
        keel(p, cc, zz + 3, zz + ll - 4, f, max(2, ww // 4))
        shadow(p, nm, cc, zz + 2, f, DECK_GRAY)
    for z in range(z0 + 2, z1, 13):                                    # the stumps of the old wall
        p.fill(x1 - 17, f + 1, z, x1 - 15, f + 2 + z % 3, z + 2, HULL_RED if z % 2 else CONCRETE)
    for s, x in ((-1, x0 - 1), (1, x1 + 1)):
        p.fill(x, -1, z0 - 1, x, -1, z1 + 3, BLUE_PAINT)
        stairwell(p, x + s, z1 - 2, f, side=s)
        stairwell(p, x + s, z0 + 60, f, side=s)
        wall_lamps(p, c, z0 + 4, z1 - 2, f, s)
        for z in (54, 130):
            dock_crane(p, x + s * 9 if s > 0 else x - 7, z + 20 * s, (RED_PAINT, HAZE)[s > 0], -s, 16, 21)
    p.fill(x0 - 1, -1, z1 + 3, x1 + 1, -1, z1 + 3, BLUE_PAINT)
    for z in (30, 78, 160):
        p.put('cargo/crate_large', 104, 0, z, 0)
    plate(p, name, c1, z1 + 9, f)
    plate(p, other, c2 - 2, z1 + 9, f)
    star(p, c, 0, z1 + 12, 3, RED_PAINT)
    return p


# ---------------------------------------------------------------- old stone

def brooklyn_dock(base):
    """A granite dock with thirteen steps and a round end, and beside it a pump house of brick with tall arches. After Dry Dock 1 at the Brooklyn Navy Yard, New York (1851)."""
    name = 'Destroyer, WW2'
    w, l, _ = plot(name)
    p = lot(base, 71, l + 34)
    p.floor(0, 0, p.wide - 1, p.long - 1, COBBLE)
    c, z0, f = 26, 8, dig(name)
    z1 = z0 + l - 1
    n = 6
    zc = z1 - 2

    def reach(x, z):
        return max(abs(x - c), 0) if z <= zc else math.hypot(x - c, z - zc)
    for x in range(c - w // 2 - n - 3, c + w // 2 + n + 4):            # steps two high, all the way round
        for z in range(z0 - 4, zc + w // 2 + n + 4):
            d = reach(x, z) - w // 2 - 0.4
            if d <= 0:
                p.set(x, f, z, GRANITE)
                p.clear(x, f + 1, z, x, -1, z)
            elif d <= n:
                top = f + math.ceil(d) * 2 - (0 if math.ceil(d) < n else 1)
                p.fill(x, f, z, x, min(top, -2), z, 'polished_andesite' if (x + z) % 2 else GRANITE)
                p.clear(x, min(top, -2) + 1, z, x, -1, z)
            elif d <= n + 2:
                p.fill(x, f, z, x, -2, z, GRANITE)
                p.set(x, -1, z, BLUE_PAINT if d <= n + 1 else GRANITE)
    half = w // 2 + n
    gate(p, c, z0 - 4, half, f, HULL_RED, 3, TEAK)
    p.fill(c - half - 2, f, z0 - 6, c + half + 2, -2, z0 - 5, GRANITE)
    marks(p, c, z0, w, l, f)
    keel(p, c, z0 + 3, z1 - 3, f, 3)
    shadow(p, name, c, z0 + 2, f)
    for s in (-1, 1):                                                  # real stairs let into the steps
        for zz in (z0 + 16, z0 + 58):
            for k in range(-1 - f):
                x = c + s * (w // 2 + 1 + k // 2)
                p.fill(x, f, zz + k % 2, x, f + 1 + k, zz + k % 2, GRANITE) if k < -2 - f else None
        for z in range(z0 + 6, z1 - 2, 12):
            p.set(c + s * (w // 2 + 1), f + 1, z, LAMP)
            p.set(c + s * (w // 2 + 4), f + 7, z, LAMP)
    x0, x1, zz0, zz1 = 48, 66, 26, 62                                  # the pump house
    p.room(x0, 0, zz0, x1, 12, zz1, BRICK, 'cobblestone')
    for z in range(zz0 + 3, zz1 - 3, 7):
        for x in (x0, x1):
            p.fill(x, 2, z, x, 7, z + 3, CURTAIN_GLASS)
            p.fill(x, 8, z + 1, x, 8, z + 2, CURTAIN_GLASS)
            p.fill(x, 1, z, x, 1, z + 3, GRANITE)
    p.frame(x0, zz0, x1, zz1, 12, GRANITE)
    p.gable(x0, zz0, x1, zz1, 13, DECK_GRAY, 'z', 1, BRICK, step=2)
    p.clear(56, 0, zz1, 58, 4, zz1)
    p.fill(55, 5, zz1, 59, 5, zz1, GRANITE)
    p.tube(62, 20, 2, 0, 24, BRICK, None)
    p.tube(62, 20, 2, 23, 24, GRANITE, None)
    for z in (36, 50):                                                 # the beam engine
        p.fill(57, 0, z, 57, 7, z, BLACK)
        p.fill(52, 8, z, 62, 8, z, BLACK)
        p.tube(53, z, 1, 0, 4, BROWN, None)
        p.fill(62, 1, z, 62, 7, z, 'copper_chain[axis=y]')
        p.tube(62, z, 1, 0, 0, BROWN, None)
    p.set(57, 12, 43, LAMP)
    for x, z in ((50, 82), (60, 90), (52, 102), (64, 108)):
        p.tree(x, z, 0, 6)
    plate(p, name, c - 8, p.long - 8, f)
    return p


def nelson_dock(base):
    """A dock with stepped stone sides where a wooden ship of the line would stand on her keel for a hundred years, among cobbles, lamp posts and a mast house. After No. 2 Dock at Portsmouth, England (1802)."""
    name = 'Corvette'
    w, l, _ = plot(name)
    p = lot(base, 63, l + 34)
    p.floor(0, 0, p.wide - 1, p.long - 1, COBBLE)
    c, z0, f = 22, 8, dig(name)
    z1 = z0 + l - 1
    n = 5
    zc = z1 - 4
    for x in range(c - w // 2 - n - 3, c + w // 2 + n + 4):
        for z in range(z0 - 4, zc + w // 2 + n + 4):
            d = (abs(x - c) if z <= zc else math.hypot(x - c, (z - zc) * 1.0)) - w // 2 - 0.4
            if d <= 0:
                p.set(x, f, z, STONE)
                p.clear(x, f + 1, z, x, -1, z)
            elif d <= n:
                top = min(-2, f + math.ceil(d) * 2)
                p.fill(x, f, z, x, top, z, 'smooth_stone' if math.ceil(d) % 2 else STONE)
                p.clear(x, top + 1, z, x, -1, z)
            elif d <= n + 2:
                p.fill(x, f, z, x, -2, z, STONE)
                p.set(x, -1, z, BLUE_PAINT if d <= n + 1 else 'smooth_stone')
    half = w // 2 + n
    gate(p, c, z0 - 4, half, f, BLACK, 3, TEAK)
    p.fill(c - half - 2, f, z0 - 6, c + half + 2, -2, z0 - 5, STONE)
    marks(p, c, z0, w, l, f)
    keel(p, c, z0 + 3, z1 - 3, f, 3)
    shadow(p, name, c, z0 + 2, f)
    for s in (-1, 1):
        for zz in (z0 + 14, z0 + 42):
            for k in range(-2 - f):
                x = c + s * (w // 2 + 1 + k // 2)
                p.fill(x, f, zz + k % 2, x, f + 1 + k, zz + k % 2, STONE)
        for z in range(z0 + 6, z1, 9):                                 # shores: beams that would hold the hull upright
            p.set(c + s * (w // 2 + 2), f + 5, z, 'oak_log[axis=x]')
        for z in range(z0 + 2, z1 + 6, 13):
            p.fill(c + s * (half + 4), 0, z, c + s * (half + 4), 3, z, HANDRAIL)
            p.set(c + s * (half + 4), 4, z, 'copper_lantern[hanging=false]')
    x0, x1, zz0, zz1 = 43, 58, 16, 62                                  # the mast house: boards below, brick above
    p.room(x0, 0, zz0, x1, 9, zz1, BRICK, TEAK)
    p.walls(x0, 0, zz0, x1, 3, zz1, BLACK)
    for z in range(zz0 + 3, zz1 - 2, 6):
        for x in (x0, x1):
            p.fill(x, 5, z, x, 7, z + 2, CURTAIN_GLASS)
    p.floor(x0 + 1, zz0 + 1, x1 - 1, zz1 - 1, TEAK, 4)
    p.clear(x0 + 5, 4, zz0 + 5, x1 - 5, 4, zz1 - 1)
    p.gable(x0, zz0, x1, zz1, 10, RED_ROOF, 'z', 1, BRICK, step=2)
    p.clear(48, 0, zz1, 53, 5, zz1)
    for x in (48, 50, 53):
        p.fill(x, 0, zz0 + 4, x, 0, zz1 - 8, 'spruce_log[axis=z]')     # spars
    p.fill(x0 + 1, 0, zz0 + 1, x0 + 1, 5, zz0 + 1, 'ladder[facing=south]')
    p.set(50, 9, 39, 'copper_lantern[hanging=true]')
    for x in (12, 32):                                                 # anchors
        p.put('base/statue_anchor', x, 0, p.long - 10, 0)
    p.put('cargo/barrels', 47, 0, 76, 0)
    p.put('cargo/timber_stack', 54, 0, 84, 0)
    plate(p, name, c, p.long - 5, f)
    return p


def star_docks(base):
    """Five small docks that spread like the fingers of a hand from one round basin, each under a wooden roof on stone pillars. After the Five Finger docks of Karlskrona, Sweden (1775)."""
    name = 'PT boat'
    w, l, _ = plot(name)
    p = lot(base, 95, 77)
    p.floor(0, 0, p.wide - 1, p.long - 1, COBBLE)
    f = dig(name)
    c, cz, r = 47, 20, 13
    fingers = [math.radians(a) for a in (4, 47, 90, 133, 176)]

    def local(x, z, a):
        return (x - c) * math.cos(a) + (z - cz) * math.sin(a), -(x - c) * math.sin(a) + (z - cz) * math.cos(a)

    def inside(x, z):
        if math.hypot(x - c, z - cz) < r:
            return True
        return any(r - 2 < u < r + l + 2 and abs(v) < w / 2 for u, v in (local(x, z, a) for a in fingers))
    hole(p, inside, f, (1, 1, 93, 74), STONE, 'smooth_stone')
    p.fill(c - 7, f, 0, c + 7, -1, 3, STONE)                           # the way to the sea, shut by a gate
    p.clear(c - 5, f + 1, 1, c + 5, -1, 8)
    p.fill(c - 5, f, 1, c + 5, f, 8, STONE)
    p.fill(c - 5, f + 1, 2, c + 5, -1, 4, BLACK)
    p.fill(c - 6, -1, 2, c + 6, -1, 4, TEAK)
    p.fill(c - 5, 0, 2, c + 5, 0, 2, YELLOW_RAIL)
    p.fill(c - 5, 0, 4, c + 5, 0, 4, YELLOW_RAIL)
    for i, a in enumerate(fingers):
        for x in range(1, 94):
            for z in range(1, 76):
                u, v = local(x, z, a)
                if r + 1 < u < r + l + 6 and abs(v) < w / 2 + 3.6 and math.hypot(x - c, z - cz) > r + 3:      # a roof over each finger
                    y = 8 + round((w / 2 + 3.6 - abs(v)) * 0.8)
                    lower = [round((w / 2 + 3.6 - abs(local(x + dx, z + dz, a)[1])) * 0.8) + 8 for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1))]
                    p.fill(x, max(8, min(y, min(lower) + 1)), z, x, y, z, RED_ROOF)
        for k in range(4):                                             # its pillars
            for s in (-1, 1):
                u, v = r + 5 + k * 6.6, s * (w / 2 + 2.4)
                x, z = c + round(u * math.cos(a) - v * math.sin(a)), cz + round(u * math.sin(a) + v * math.cos(a))
                if p.get(x, -1, z) != 'air' and 0 < x < 94 and 0 < z < 76:
                    p.fill(x, 0, z, x, 8, z, 'smooth_stone')
        for u in range(r + 2, r + l + 1, 3):                           # keel blocks and lamps
            x, z = c + round(u * math.cos(a)), cz + round(u * math.sin(a))
            p.set(x, f + 1, z, DOCK_WOOD)
        for u in (r + 6, r + 16):
            x, z = c + round(u * math.cos(a)), cz + round(u * math.sin(a))
            y = next((y for y in range(8, 16) if p.get(x, y, z) != 'air'), None)
            if y:
                p.set(x, y - 1, z, 'copper_lantern[hanging=true]')
        u = r + l + 1.4                                                # a stair at the end of every finger
        for k in range(-1 - f):
            uu = r + l + 1 - k
            for v in (-3, -2, -1):
                x, z = c + round(uu * math.cos(a) - v * math.sin(a)), cz + round(uu * math.sin(a) + v * math.cos(a))
                if p.get(x, -1, z) == 'air':
                    top = -2 - k
                    if top > f:
                        p.fill(x, f, z, x, top, z, STONE)
        del u
        x, z = c + round((r + l + 8) * math.cos(a)), cz + round((r + l + 8) * math.sin(a))
    p.disc(c, cz, 4, f, 'gold_block', 3)
    for t in range(0, 360, 45):
        x, z = c + round((r + 1) * math.cos(math.radians(t))), cz + round((r + 1) * math.sin(math.radians(t)))
        if p.get(x, f + 2, z) != 'air':
            p.set(x, f + 2, z, LAMP)
    plate(p, name, 16, 70, f)
    p.put('cargo/timber_stack', 80, 0, 66, 0)
    p.put('cargo/barrels', 72, 0, 71, 0)
    return p


def cross_dock(base):
    """A cross of stone 97 long with room for four corvettes, one in each arm, round a basin with a pump tower at its corner. After the dock Peter the Great began at Kronstadt, Russia (1719)."""
    name = 'Corvette'
    w, l, _ = plot(name)
    p = lot(base, 129, 129)
    p.floor(0, 0, p.wide - 1, p.long - 1, COBBLE)
    f = dig(name)
    c, cz, h = 64, 62, 8

    def inside(x, z):
        return abs(x - c) <= h and 5 <= z <= cz + 60 or abs(z - cz) <= h and abs(x - c) <= 58 or abs(x - c) + abs(z - cz) <= h * 2 + 8
    hole(p, inside, f, (3, 3, 126, 126), 'smooth_stone', STONE, lambda x, z: 1 if (abs(x - c) == h and abs(z - cz) > 14) or (abs(z - cz) == h and abs(x - c) > 14) else 0)
    gate(p, c, 4, h, f, BLACK, 3, TEAK)
    p.fill(c - h - 2, f, 2, c + h + 2, -2, 3, 'smooth_stone')
    for way in (0, 1, 2, 3):                                           # keel blocks down every arm, to the middle
        for k in range(14, 58, 3):
            x, z = ((c, cz - k), (c, cz + k), (c - k, cz), (c + k, cz))[way]
            if z > 8:
                p.set(x, f + 1, z, DOCK_WOOD)
        for k in range(18, 58, 10):
            for s in (-1, 1):
                x, z = ((c + s * (h + 1), cz - k), (c + s * (h + 1), cz + k), (c - k, cz + s * (h + 1)), (c + k, cz + s * (h + 1)))[way]
                if z > 8:
                    p.set(x, f + 3, z, LAMP)
    p.disc(c, cz, 6, f, SAFETY_GRATE, 5)                               # the drain in the middle
    for s in (-1, 1):                                                  # stairs in the corners of the basin
        stairwell(p, c + s * (h + 2), cz + 44, f, STONE, side=s)
        stairwell(p, c + s * (h + 2), cz - 30, f, STONE, side=s)
    for s in (-1, 1):
        for x in range(c + s * 20, c + s * 58, s * 12):
            for z in (cz - h - 4, cz + h + 4):
                p.set(x, 0, z, 'stone_brick_wall')
                p.set(x, 1, z, 'copper_lantern[hanging=false]')
    x, z = 96, 96                                                      # the pump house with its onion top
    p.room(x - 9, 0, z - 9, x + 9, 11, z + 9, 'yellow_terracotta', 'smooth_stone', WHITE)
    for k in range(-9, 10, 6):
        for a, b in ((x + k, z - 9), (x + k, z + 9), (x - 9, z + k), (x + 9, z + k)):
            p.fill(a, 0, b, a, 11, b, WHITE)
    for k in (-6, 0, 6):
        for a in (x - 9, x + 9):
            p.fill(a, 3, z + k, a, 7, z + k, CURTAIN_GLASS)
        p.fill(x + k, 3, z - 9, x + k, 7, z - 9, CURTAIN_GLASS)
    p.clear(x - 1, 0, z + 9, x + 1, 3, z + 9)
    p.tube(x, z, 4, 12, 19, WHITE, None)
    for t in range(0, 360, 45):
        p.fill(x + round(4 * math.cos(math.radians(t))), 14, z + round(4 * math.sin(math.radians(t))), x + round(4 * math.cos(math.radians(t))), 17, z + round(4 * math.sin(math.radians(t))), CURTAIN_GLASS)
    for y, r in ((20, 5), (21, 5), (22, 4), (23, 3), (24, 2), (25, 1)):
        p.disc(x, z, r, y, GREEN_ROOF)
    p.fill(x, 26, z, x, 30, z, 'gold_block')
    p.tube(x, z, 3, 0, 3, BLACK, None)
    for a, b in ((20, 20), (34, 30), (100, 24), (112, 36), (24, 100), (36, 112), (18, 88), (112, 112)):
        p.tree(a, b, 0, 7)
    for a, b, a2, b2 in ((12, 12, 48, 46), (80, 12, 118, 46), (12, 80, 48, 118)):
        for xx in range(a, a2 + 1):
            for zz in range(b, b2 + 1):
                if p.get(xx, -1, zz) == COBBLE and p.get(xx, 0, zz) == 'air':
                    p.set(xx, -1, zz, GRASS)
    plate(p, name, 78, 120, f)
    return p


def venice_sheds(base):
    """Four brick sheds in a row over docks for small ships, with arches all along them, behind a gate with two towers. After the Arsenal of Venice, Italy."""
    name = 'PT boat'
    w, l, _ = plot(name)
    n = 4
    p = lot(base, n * 19 + 11, 71)
    p.floor(0, 0, p.wide - 1, p.long - 1, 'smooth_stone')
    f = dig(name)
    z0, x0 = 11, 6
    zz0, zz1 = 4, 40
    for i in range(n):
        a = x0 + i * 19
        b = a + 18
        c = a + 9
        p.floor(a, zz0, b, zz1, 'smooth_stone')
        for x in range(a, b + 1):
            y = 10 + round(5 * (1 - abs(x - c) / 9))
            y2 = 10 + round(5 * (1 - min(9, abs(x - c) + 1) / 9))
            p.fill(x, min(y, y2 + 1), zz0, x, y, zz1, RED_ROOF)
            for z in (zz0, zz1):
                p.fill(x, 0, z, x, y - 1, z, BRICK)
        for x in ((a, b) if i == n - 1 else (a,)):                     # arcades between the sheds
            p.fill(x, 0, zz0, x, 10, zz1, BRICK)
            for z in range(zz0 + 2, zz1 - 4, 7):
                for k in range(5):
                    p.fill(x, 0, z + k, x, 5 + (k in (1, 2, 3)) + (k == 2), z + k, 'air')
        half, z1, f = dock(p, name, c, z0, 0, STONE, None, stairs=(), ladders=True)
        for z in (zz0, zz1):                                           # a wide arch at both ends
            for x in range(c - 6, c + 7):
                h = 5 + round(5 * math.sqrt(max(0, 1 - ((x - c) / 6.6) ** 2)))
                p.fill(x, 0, z, x, h - 1, z, 'air')
                p.set(x, h, z, 'smooth_stone')
        for z in range(zz0 + 5, zz1, 9):
            p.fill(a + 1, 10, z, b - 1, 10, z, 'spruce_log[axis=x]')
            p.set(c, 9, z, 'copper_lantern[hanging=true]')
    for i in range(n - 1):
        stairwell(p, x0 + 19 * i + 9 + w // 2 + 2, z1 - 1, f, STONE, side=1)
    for x in (30, 56):                                                 # the gate and its towers
        p.room(x - 4, 0, 52, x + 4, 16, 60, BRICK, 'smooth_stone', 'smooth_stone')
        for k in range(-4, 5):
            for z in (52, 60):
                if k % 2 == 0:
                    p.set(x + k, 18, z, BRICK)
        for z in range(52, 61, 2):
            p.set(x - 4, 18, z, BRICK)
            p.set(x + 4, 18, z, BRICK)
        p.fill(x - 1, 9, 60, x + 1, 11, 60, CURTAIN_GLASS)
        p.door(x, 0, 52, OFFICE_DOOR, 'north')
        p.fill(x - 3, 0, 58, x - 3, 17, 58, 'ladder[facing=east]')
        p.fill(x - 3, 17, 58, x - 3, 17, 58, 'ladder[facing=east]')
    p.fill(35, 0, 55, 51, 9, 57, WHITE)
    for x in range(37, 50):
        h = 5 + round(3 * math.sqrt(max(0, 1 - ((x - 43) / 6.6) ** 2)))
        p.fill(x, 0, 55, x, h - 1, 57, 'air')
    p.fill(41, 10, 56, 45, 11, 56, WHITE)
    p.set(43, 12, 56, 'gold_block')
    for a, b in ((2, 25), (61, p.wide - 3)):
        p.fill(a, 0, 56, b, 6, 56, BRICK)
        for x in range(a, b + 1, 2):
            p.set(x, 7, 56, BRICK)
    plate(p, name, 14, 48, f)
    return p


def cherry_dock(base):
    """A dock of pale stone with cherry trees in flower along it and a pump house under a curved gray roof. After Dry Dock 1 at Yokosuka, Japan (1871)."""
    name = 'Destroyer, WW2'
    w, l, _ = plot(name)
    p = lot(base, 65, l + 30)
    p.floor(0, 0, p.wide - 1, p.long - 1, GRASS)
    c, z0 = 26, 8
    p.floor(8, 0, 44, p.long - 1, 'smooth_stone')
    half, z1, f = dock(p, name, c, z0, 4, 'polished_andesite', 'smooth_stone')
    for z in range(8, p.long - 4, 12):
        for x in (4, 48):
            p.fill(x, 0, z, x, 4, z, 'cherry_log[axis=y]')
            for y, r in ((4, 2), (5, 3), (6, 3), (7, 2)):
                for dx in range(-r, r + 1):
                    for dz in range(-r, r + 1):
                        if math.hypot(dx, dz) < r + 0.3 and 0 <= x + dx < p.wide and p.get(x + dx, y, z + dz) == 'air':
                            p.set(x + dx, y, z + dz, 'cherry_leaves[persistent=true]')
            if (x + z) % 5:
                p.set(x + 1, 0, z + 1, 'pink_petals')
    x0, x1, zz0, zz1 = 52, 62, 46, 66                                  # the pump house
    p.room(x0, 0, zz0, x1, 6, zz1, WHITE, 'smooth_stone')
    p.walls(x0, 0, zz0, x1, 1, zz1, 'polished_andesite')
    for z in range(zz0, zz1 + 1, 5):
        for x in (x0, x1):
            p.fill(x, 0, z, x, 6, z, BROWN)
    for z in range(zz0 + 2, zz1 - 1, 5):
        p.fill(x0, 3, z, x0, 4, z + 1, FROSTED)
        p.fill(x1, 3, z, x1, 4, z + 1, FROSTED)
    for z in range(zz0 - 2, zz1 + 3):
        t = 1 - abs(2 * (z - zz0 + 2) / (zz1 - zz0 + 4) - 1)
        for x in range(x0 - 1, x1 + 2):
            y = 7 + round(5 * t ** 1.5)
            p.set(x, y, z, DECK_GRAY)
            if x in (x0, x1) and zz0 <= z <= zz1:
                p.fill(x, 7, z, x, y - 1, z, WHITE)
    p.clear(x0, 0, 55, x0, 3, 57)
    p.fill(x0, 4, 54, x0, 4, 58, BROWN)
    p.tube(57, 56, 2, 0, 2, BLACK, None)
    p.set(57, 6, 56, 'copper_lantern[hanging=true]')
    for z in (22, 90):
        p.put('cargo/timber_stack' if z == 22 else 'cargo/barrels', 40, 0, z, 0)
    plate(p, name, c, z1 + 11, f)
    return p


# ---------------------------------------------------------------- under a roof

def refit_sheds(base):
    """Three frigate docks side by side, each under its own long gabled shed 30 high, with workshops for the crews between them. After the Frigate Refit Complex at Devonport, England (1977)."""
    name = 'Frigate'
    w, l, _ = plot(name)
    pitch = 39
    p = lot(base, 3 * pitch + 8, l + 38)
    p.floor(0, 0, p.wide - 1, p.long - 1, CONCRETE)
    z0 = 11
    for i in range(3):
        a = 4 + i * pitch
        b = a + 32
        c = a + 16
        zz1 = z0 + l + 8
        hall(p, a, 3, b, zz1, 22, 'gable', 8, (BLUE_PAINT, HAZE, 'dead_tube_coral_block')[i], CONCRETE, LIGHT_GRAY, SHOP_FLOOR, trim=WHITE_PAINT, ribs=10, sky=12, band=HANGAR_GLASS, band_y=(9, 15), gap=5)
        seadoor(p, c - 10, c + 10, 3, 20, WHITE_PAINT, i != 1, CONCRETE, HANGAR_GLASS)
        half, z1, f = dock(p, name, c, z0, 1)
        p.clear(c - 7, 0, zz1, c + 7, 14, zz1)                         # the land end stands open
        p.fill(c - 8, 15, zz1, c + 8, 16, zz1, WHITE_PAINT)
        bridge_crane(p, a + 1, b - 1, 40 + i * 22, 17, c - 4 + i * 3, 9)
        p.words(f'DOCK {i + 8}', c + 0.5, 17.6, zz1 + 1.06, 0, 6)
        plate(p, name, c, zz1 + 7, f)
        if i < 2:                                                      # shops between
            p.room(b, 0, 20, b + 7, 8, zz1 - 6, PANEL, SHOP_FLOOR, DECK_GRAY)
            p.floor(b + 1, 21, b + 6, zz1 - 7, PLATE, 4)
            for z in range(24, zz1 - 12, 14):
                for x in (b, b + 7):
                    p.clear(x, 0, z, x, 2, z + 2)
                    p.fill(x, 5, z + 5, x, 6, z + 10, CURTAIN_GLASS)
                p.fill(b + 1, 4, z + 5, b + 1, 4, z + 5, PLATE)
                p.set(b + 3, 3, z + 1, 'copper_lantern[hanging=true]')
                p.set(b + 3, 8, z + 1, 'copper_lantern[hanging=true]')
                p.put('hangar/tool_chest', b + 3, 0, z + 7, 90)
                p.put('office/desk', b + 3, 5, z + 7, 90)
            for k in range(5):
                p.fill(b + 3, k, zz1 - 9 - k, b + 4, k, zz1 - 9 - k, stair(PLATE, 'north'))
                p.clear(b + 3, max(4, k + 1), zz1 - 9 - k, b + 4, k + 3, zz1 - 9 - k)
    return p


def groton_hall(base):
    """A hall where submarines are put together from slices: steel rings stand on the floor, and a submarine's dock runs in under the same roof. After Electric Boat in Groton, Connecticut."""
    name = 'Submarine, modern'
    w, l, _ = plot(name)
    p = lot(base, 81, l + 36)
    p.floor(0, 0, p.wide - 1, p.long - 1, CONCRETE)
    x0, x1, zz0, zz1 = 4, 76, 3, l + 22
    z0, c = 11, 18
    hall(p, x0, zz0, x1, zz1, 25, 'south', 3, PANEL, NAVY, HAZE, SHOP_FLOOR, trim=NAVY, ribs=12, sky=14, waves=4, band=HANGAR_GLASS, band_y=(10, 18), gap=5)
    seadoor(p, c - 9, c + 9, zz0, 20, NAVY, True, PRECAST)
    half, z1, f = dock(p, name, c, z0, 1)
    for k in range(4):                                                 # hull rings, upright, on cradles
        z = 18 + k * 21
        for x in (45, 63):
            for t in range(0, 360, 4):
                a = math.radians(t)
                for dz in (0, 1, 2, 3, 4, 5):
                    p.set(x + round(6 * math.cos(a)), 8 + round(6 * math.sin(a)), z + dz, PRIMER if dz in (0, 5) else ('dead_tube_coral_block', HULL_RED)[(k + x) % 2])
            p.fill(x - 4, 0, z, x + 4, 1, z + 5, HAZARD)
            p.fill(x - 3, 2, z, x + 3, 2, z + 5, DOCK_WOOD) if p.get(x, 2, z) == 'air' else None
            p.fill(x - 5, 7, z + 1, x + 5, 7, z + 4, GRATE)            # a deck inside the ring
            p.fill(x + 7, 0, z + 2, x + 7, 7, z + 2, 'ladder[facing=east]')
            p.fill(x + 6, 0, z + 2, x + 6, 6, z + 2, girder('y'))
            p.fill(x + 5, 8, z + 2, x + 6, 9, z + 2, 'air')
            p.fill(x + 6, 7, z + 2, x + 6, 7, z + 2, GRATE)
    for x in (32, 38, 72):
        p.fill(x, -1, 8, x, -1, zz1 - 2, girder('z'))
    bridge_crane(p, x0 + 1, x1 - 1, 32, 20, 45, 5)
    bridge_crane(p, x0 + 1, x1 - 1, 70, 20, c, 10)
    p.fill(28, 0, zz1, 50, 20, zz1, NAVY)
    p.clear(30, 0, zz1, 48, 18, zz1)
    p.words('ASSEMBLY', 39.5, 19.6, zz1 + 1.06, 0, 8)
    p.fill(66, 0, zz1, 68, 2, zz1, NAVY)
    p.door(67, 0, zz1, SECURITY_DOOR, 'south')
    plate(p, name, c, zz1 + 7, f)
    return p


def northern_hall(base):
    """Two submarine docks under one roof 40 high, with pillars between them, a red star over the doors and a wall of windows. After the great hall of Sevmash at Severodvinsk, Russia."""
    name = 'Submarine, modern'
    w, l, _ = plot(name)
    p = lot(base, 85, l + 38)
    p.floor(0, 0, p.wide - 1, p.long - 1, 'snow_block')
    p.floor(3, 0, p.wide - 4, p.long - 1, CONCRETE)
    x0, x1, zz0, zz1 = 6, 78, 3, l + 24
    c = 42
    hall(p, x0, zz0, x1, zz1, 32, 'mansard', 6, HAZE, HULL_RED, LIGHT_GRAY, SHOP_FLOOR, trim=BLUE_PAINT, ribs=12, sky=12, band=HANGAR_GLASS, band_y=(8, 24), gap=3)
    z0 = 12
    for i, cc in enumerate((24, 60)):
        seadoor(p, cc - 10, cc + 10, zz0, 24, BLUE_PAINT, i == 0, WHITE_PAINT, HANGAR_GLASS)
        half, z1, f = dock(p, name, cc, z0, 2)
        plate(p, name, cc, zz1 + 9, f, i + 1)
        p.fill(cc - 8, 0, zz1, cc + 8, 17, zz1, WHITE_PAINT)
        p.clear(cc - 6, 0, zz1, cc + 6, 14, zz1)
    for z in range(zz0 + 10, zz1 - 4, 12):                             # the middle row of pillars
        p.fill(c - 1, 0, z, c + 1, 30, z + 1, HULL_RED)
        p.fill(c - 1, 0, z, c + 1, 1, z + 1, HAZARD)
    for y in (10, 20):
        p.fill(c - 2, y, zz0 + 6, c + 2, y, zz1 - 6, GRATE)
        for x in (c - 2, c + 2):
            p.fill(x, y + 1, zz0 + 6, x, y + 1, zz1 - 6, HANDRAIL)
    for z in (zz0 + 6, zz1 - 6):
        p.fill(c, 0, z, c, 21, z, 'ladder[facing=north]')
        p.fill(c, 0, z + 1, c, 20, z + 1, girder('y'))
    bridge_crane(p, x0 + 1, c - 3, 40, 26, 24, 12)
    bridge_crane(p, c + 3, x1 - 1, 66, 26, 60, 14)
    star(p, c, 24, zz1 + 1, 3, RED_PAINT)
    p.words('СЕВЕР', c + 0.5, 20, zz1 + 1.06, 0, 8)
    return p


def hanseatic_docks(base):
    """A frigate and a corvette in brick halls with stepped gables, joined by a clock tower. After the yards of the southern Baltic; our own design for Kaliningrad."""
    p = lot(base, 95, 147)
    p.floor(0, 0, p.wide - 1, p.long - 1, COBBLE)
    for name, c, zz1, r, high in (('Frigate', 24, 126, 18, 20), ('Corvette', 74, 88, 16, 16)):
        a, b = c - r, c + r
        hall(p, a, 3, b, zz1, high, 'gable', r - 4, BRICK, STONE, RED_ROOF, 'cobblestone', trim=None, ribs=10, piers=10, pier=HULL_RED, band=HANGAR_GLASS, band_y=(6, high - 6), gap=5)
        for z in (3, zz1):                                             # stepped gables stand above the roof
            for k in range(r, -1, -4):
                top = high + 2 + round((r - 4) * (1 - max(0, k - 3) / r)) + 2
                for x in (range(c - k, c + k + 1)):
                    if abs(x - c) > k - 4:
                        p.fill(x, high - 2, z, x, top, z, BRICK)
                        p.set(x, top + 1, z, STONE)
            for x in range(c - 6, c + 7, 6):
                for y in range(high - 1, high + 5):
                    p.set(x, y, z, CURTAIN_GLASS)
                    p.set(x + 1 if x < c else x - 1, y, z, CURTAIN_GLASS) if x != c else None
        seadoor(p, c - 10 if name == 'Frigate' else c - 8, c + 10 if name == 'Frigate' else c + 8, 3, high - 4, BROWN, True, STONE)
        half, z1, f = dock(p, name, c, 11, 1, STONE)
        p.clear(c - 5, 0, zz1, c + 5, 8, zz1)
        for x in range(c - 5, c + 6):
            p.fill(x, 0, zz1, x, 8 + round(3 * math.sqrt(max(0, 1 - ((x - c) / 5.6) ** 2))), zz1, 'air')
        plate(p, name, c, zz1 + 8, f)
        bridge_crane(p, a + 1, b - 1, 44, high - 3, c + 4, 6)
    p.room(42, 0, 40, 58, 30, 56, BRICK, 'cobblestone', STONE)         # the tower between them
    for z in (40, 56):
        for x in (46, 50, 54):
            for y in (8, 15):
                p.fill(x, y, z, x, y + 3, z, CURTAIN_GLASS)
    for dx in range(-4, 5):
        for dy in range(-4, 5):
            if dx * dx + dy * dy < 18:
                p.set(50 + dx, 25 + dy, 56, WHITE_PAINT if dx * dx + dy * dy < 12 else 'gold_block')
    p.fill(50, 25, 56, 50, 28, 56, BLACK)
    p.fill(50, 25, 56, 52, 25, 56, BLACK)
    for k in range(9):
        p.frame(42 + k, 40 + k, 58 - k, 56 - k, 31 + k * 2, GREEN_ROOF)
        p.frame(42 + k, 40 + k, 58 - k, 56 - k, 32 + k * 2, GREEN_ROOF)
    p.fill(50, 49, 48, 50, 53, 48, 'gold_block')
    p.clear(49, 0, 56, 51, 3, 56)
    for x in (42, 58):
        p.clear(x, 0, 47, x, 3, 49)
    p.fill(43, 0, 41, 43, 23, 41, 'ladder[facing=south]')
    for y in (7, 14, 21):
        p.floor(43, 41, 57, 55, TEAK, y)
        p.set(43, y, 41, 'ladder[facing=south]')
        p.set(50, y - 1, 50, 'copper_lantern[hanging=true]')
    for x, z in ((62, 104), (76, 110), (88, 102), (64, 124), (84, 128), (8, 138), (40, 138)):
        p.tree(x, z, 0, 7)
    return p


def dome_dock(base):
    """Two submarine docks under a warm white dome 90 long, with a lock for lorries, for a coast where the sea freezes. Our own design."""
    name = 'Submarine, WW2'
    w, l, _ = plot(name)
    p = lot(base, 95, l + 48)
    p.floor(0, 0, p.wide - 1, p.long - 1, 'snow_block')
    c, cz = 47, 34
    rx, rz, high = 43, 33, 27

    def shell(x, z):
        q = 1 - ((x - c) / rx) ** 2 - ((z - cz) / rz) ** 2
        return high * math.sqrt(q) if q > 0 else -1
    for x in range(c - rx, c + rx + 1):
        for z in range(max(0, cz - rz), cz + rz + 1):
            y = shell(x, z)
            if y < 0:
                continue
            p.set(x, -1, z, SHOP_FLOOR)
            y = round(y)
            low = min(round(max(-1, shell(x + dx, z + dz))) for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            rib = (x - c) % 9 == 0 or (z - cz) % 9 == 0
            p.fill(x, max(0, min(y, low + 1)), z, x, y, z, BLUE_PAINT if rib else FROSTED if (x * 2 + z) % 18 < 5 else WHITE)
            if not rib and y > 4 and (x + z) % 9 == 0:
                p.set(x, y + 1, z, 'snow[layers=2]')
    for i, cc in enumerate((c - 14, c + 14)):
        for x in range(cc - 8, cc + 9):                                # square mouths for the ships
            p.fill(x, 0, 1, x, 12, 9, ORANGE_PAINT if abs(x - cc) == 8 else 'air')
            p.fill(x, 12, 1, x, 12, 10, ORANGE_PAINT)
            for z in range(1, 16):
                for y in range(0, 12):
                    if abs(x - cc) < 8:
                        p.set(x, y, z, 'air')
        for z in range(1, 16):
            for x in (cc - 8, cc + 8):
                p.fill(x, 0, z, x, 12, z, ORANGE_PAINT) if shell(x, z) < 13 else None
            p.fill(cc - 8, 12, z, cc + 8, 12, z, ORANGE_PAINT) if shell(cc, z) < 24 and z < 12 else None
        half, z1, f = dock(p, name, cc, 8, 1)
        if i:
            p.fill(cc - 7, 0, 3, cc + 7, 11, 3, ORANGE_PAINT)
            p.fill(cc - 7, 5, 3, cc + 7, 5, 3, HAZE)
    for x, z in ((c, cz), (c - 22, cz + 8), (c + 22, cz + 8), (c, cz + 18), (c, cz - 14)):
        y = round(shell(x, z)) - 2
        while p.get(x, y, z) != 'air' and y > 0:
            y -= 1
        p.fill(x, y - 5, z, x, y, z, 'copper_chain[axis=y]')
        p.disc(x, z, 1, y - 6, LAMP)
    p.room(c - 7, 0, cz + rz - 8, c + 7, 9, cz + rz + 14, ORANGE_PAINT, SHOP_FLOOR, HAZE)       # the lock
    for z in (cz + rz - 8, cz + rz + 14):
        p.clear(c - 5, 0, z, c + 5, 7, z)
    p.fill(c - 5, 5, cz + rz + 14, c + 5, 7, cz + rz + 14, HAZE)
    p.set(c, 9, cz + rz + 3, LAMP)
    p.floor(c - 8, cz + rz + 15, c + 8, p.long - 1, CONCRETE)
    p.floor(18, p.long - 14, 76, p.long - 1, CONCRETE)
    p.put('cargo/crate_large', c - 24, 0, cz + 14, 0)
    p.put('hangar/forklift', c + 26, 0, cz + 12, 0)
    plate(p, name, c - 16, p.long - 6, f)
    plate(p, name, c + 16, p.long - 6, f)
    return p


def ring_dock(base):
    """A round dock 49 across, 20 deep, with five places like the petals of a flower and a road that winds down its wall. Our own design."""
    name = 'PT boat'
    w, l, _ = plot(name)
    p = lot(base, 85, 89)
    p.floor(0, 0, p.wide - 1, p.long - 1, CONCRETE)
    c, cz, r, f = 42, 44, 30, -17
    for x in range(c - r - 3, c + r + 4):
        for z in range(cz - r - 3, cz + r + 4):
            d = math.hypot(x - c, z - cz)
            if d < r + 0.5:
                p.set(x, f, z, CONCRETE if round(d) % 8 else PRECAST)
                p.clear(x, f + 1, z, x, -1, z)
            elif d < r + 2.5:
                p.fill(x, f, z, x, -2, z, CONCRETE)
                p.set(x, -1, z, BLUE_PAINT if d < r + 1.5 else PRECAST)
    p.fill(c - 9, f, 2, c + 9, -1, 13, CONCRETE)                       # the way in from the sea, over a sill as high as the road there
    p.fill(c - 8, f, 14, c + 8, -9, 20, CONCRETE)
    p.clear(c - 6, -8, 4, c + 6, -1, 20)
    gate(p, c, 5, 6, -9, HULL_RED, 3)
    p.fill(c - 7, -1, 4, c - 7, -1, 14, BLUE_PAINT)
    p.fill(c + 7, -1, 4, c + 7, -1, 14, BLUE_PAINT)
    turn = 1.12                                                        # the road: 5 wide, once round and a little more
    n = 1500
    for i in range(n):
        t = i / (n - 1)
        a = math.pi / 2 + t * turn * 2 * math.pi
        y = -1 - t * (-1 - f)
        for q in (r + 0.4, r - 0.6, r - 1.6, r - 2.6, r - 3.6, r - 4.6):
            x, z = c + round(q * math.cos(a)), cz + round(q * math.sin(a))
            yy = math.floor(y + 0.5)
            if math.hypot(x - c, z - cz) < r + 0.5:
                p.fill(x, f, z, x, yy, z, CONCRETE)
                p.clear(x, yy + 1, z, x, min(-1, yy + 5), z)
                if q == r - 4.6 and yy > f:
                    p.set(x, yy + 1, z, HAZARD if i % 90 < 45 else PRECAST)
    p.clear(c - 6, 0, cz + r - 6, c + 1, 0, cz + r + 1)
    p.fill(c - 8, -1, 14, c + 8, -1, 17, PLATE)                        # a bridge carries the road's rim over it
    p.fill(c - 8, 0, 14, c + 8, 0, 14, YELLOW_RAIL)
    p.fill(c - 8, 0, 17, c + 8, 0, 17, YELLOW_RAIL)
    for k in range(5):                                                 # the places
        a = math.radians(90 + 36 * (k - 2) * 1.35)
        for u in range(6, 6 + l - 2):
            for v in range(-(w // 2), w // 2 + 1):
                x, z = c + round(u * math.cos(a) - v * math.sin(a)), cz - 4 + round(u * math.sin(a) + v * math.cos(a))
                if p.get(x, f + 1, z) == 'air' and p.get(x, f, z) != 'air':
                    if abs(v) == w // 2 or u in (6, 6 + l - 3):
                        p.set(x, f, z, WHITE)
                    elif v == 0 and u % 3 == 0:
                        p.set(x, f + 1, z, DOCK_WOOD)
    p.tube(c, cz - 6, 3, f + 1, 12, HAZE, None)                        # a crane on a pillar in the middle
    p.disc(c, cz - 6, 4, 13, PLATE)
    p.room(c - 3, 14, cz - 9, c + 3, 17, cz - 3, YELLOW_PAINT, PLATE)
    for k in range(-10, 27):
        p.set(c + k, 18, cz - 6, YELLOW_PAINT)
        p.set(c + k, 20 if k < 14 else 19, cz - 6, YELLOW_PAINT)
        if k % 3 == 0:
            p.fill(c + k, 18, cz - 6, c + k, 20 if k < 14 else 19, cz - 6, YELLOW_PAINT)
    p.fill(c - 11, 16, cz - 8, c - 8, 19, cz - 4, CONCRETE)
    p.fill(c + 22, 2, cz - 6, c + 22, 17, cz - 6, 'copper_chain[axis=y]')
    p.set(c + 22, 1, cz - 6, HAZARD)
    for t in range(0, 360, 24):
        x, z = c + round((r + 1) * math.cos(math.radians(t))), cz + round((r + 1) * math.sin(math.radians(t)))
        for y in (f + 4, f + 11):
            if p.get(x, y, z) == CONCRETE:
                p.set(x, y, z, LAMP)
        x, z = c + round((r + 5) * math.cos(math.radians(t))), cz + round((r + 5) * math.sin(math.radians(t)))
        if t % 48 == 0 and 0 < x < p.wide - 1 and abs(t - 90) > 20 and abs(t - 270) > 20:
            p.lamp_post(x, z, 0, 6)
    plate(p, name, 14, 84, f)
    return p


def gallery_dock(base):
    """A cruiser dock with two floors of rooms inside its walls: workshops, stores and mess halls look out at the ship through long windows. Our own design."""
    name = 'Cruiser'
    w, l, _ = plot(name)
    p = lot(base, 55, l + 30)
    p.floor(0, 0, p.wide - 1, p.long - 1, CONCRETE)
    c, z0 = 27, 9
    f = dig(name, 1)
    z1 = z0 + l - 1
    p.fill(c - 23, f, z0 - 6, c + 23, -2, z1 + 6, CONCRETE)            # one block of concrete, hollowed out
    half, z1 = pit(p, name, c, z0, f, 0)
    wall = c
    del wall
    for s in (-1, 1):
        a, b = sorted((c + s * (half + 2), c + s * 21))
        for y0, y1 in ((f + 1, f + 6), (f + 8, -3)):
            p.fill(a, y0, z0 + 2, b, y1, z1 - 2, 'air')
            p.fill(a, y0 - 1, z0 + 2, b, y0 - 1, z1 - 2, TILE if y0 > f + 1 else SHOP_FLOOR)
            for z in range(z0 + 4, z1 - 6, 9):                         # windows to the dock
                x = c + s * (half + 1)
                p.fill(x, y0 + 1, z, x, min(y1 - 1, y0 + 3), z + 5, CURTAIN_GLASS)
            for k, z in enumerate(range(z0 + 14, z1 - 6, 18)):         # walls between the rooms, with openings
                p.fill(a, y0, z, b, y1, z, PRECAST)
                p.clear((a + b) // 2 - 1, y0, z, (a + b) // 2 + 1, y0 + 2, z)
            for k, z in enumerate(range(z0 + 6, z1 - 4, 9)):
                p.set((a + b) // 2, y1, z, LAMP)
                p.put((('hangar/engine_stand', 'cargo/pallet_boxes', 'hangar/tool_chest', 'cargo/steel_coil') if y0 == f + 1 else ('office/bench', 'office/desk', 'office/vending_machine', 'office/map_table'))[k % 4], c + s * 18, y0, z, 90 if s > 0 else 270)
        for z in (z0 + 24, z0 + 78):                                   # doors onto the floor of the dock
            x = c + s * (half + 1)
            p.clear(x, f + 1, z, x, f + 3, z + 1)
        x = c + s * 20                                                 # stairs from the ground to both floors
        for i in range(-1 - f):
            y, z = -1 - i, z1 - 8 - i
            p.fill(min(x, x + s), y, z, max(x, x + s), y, z, stair(PLATE, 'south'))
            p.fill(min(x, x + s), f, z, max(x, x + s), y - 1, z, CONCRETE) if y > f else None
            p.clear(min(x, x + s), y + 1, z, max(x, x + s), min(-1, y + 4), z)
        p.fill(x - 1, 0, z1 - 19, x - 1, 0, z1 - 8, HANDRAIL)
        p.fill(x + 1 + (s > 0), 0, z1 - 19, x + 1 + (s > 0), 0, z1 - 8, HANDRAIL)
        for zz in (z1 - 6, z1 - 24):
            p.fill(min(x, x + s), -2, zz, max(x, x + s), -2, zz, CONCRETE)
        for z in range(z0 + 6, z1, 22):                                # glass bricks in the quay let the daylight in
            p.fill(c + s * 14, -2, z, c + s * 17, -1, z + 5, FROSTED)
    wall_lamps(p, c, z0 + 9, z1 - 4, f, -1)
    wall_lamps(p, c, z0 + 9, z1 - 4, f, 1)
    for z in range(z0 + 10, z1, 24):
        for x in (2, 52):
            p.lamp_post(x, z, 0, 6)
    plate(p, name, c, z1 + 11, f)
    return p


def petal_dock(base):
    """A submarine dock with a roof in ten petals that stand open like a flower and close when a satellite comes over. Our own design."""
    name = 'Submarine, modern'
    w, l, _ = plot(name)
    p = lot(base, 65, l + 30)
    p.floor(0, 0, p.wide - 1, p.long - 1, CONCRETE)
    c, z0 = 32, 10
    half, z1, f = dock(p, name, c, z0, 2)
    for s in (-1, 1):
        for i in range(5):
            a = 6 + i * 18
            b = a + 15
            shut = i in (0, 1)
            for z in range(a, b + 1):
                inset = max(0, 3 - (z - a), 3 - (b - z))               # rounded corners
                for k in range(0, 27 - inset * 2):
                    if shut:
                        q = k / 26
                        x, y = 22 - 22 * math.sin(q * math.pi / 2), 14 * math.sin(q * math.pi / 2) ** 0.8 + 1
                        x, y = 22 * math.cos(q * math.pi / 2), 15 * math.sin(q * math.pi / 2)
                    else:
                        q = k / 26
                        x, y = 22 + 9 * q ** 1.6, 24 * q ** 0.85
                    xx, yy = c + s * round(x), round(y)
                    if 0 <= xx < p.wide:
                        p.set(xx, yy, z, HAZARD if k > 24 - inset * 2 else HAZE if (z - a) % 5 == 0 else NAVY)
                        if yy > 0 and shut:
                            nxt = 22 * math.cos(min(1, (k + 1) / 26) * math.pi / 2)
                            for fill in range(round(nxt), round(x)):
                                p.set(c + s * fill, yy, z, NAVY if (z - a) % 5 else HAZE)
                        if not shut:
                            nxt = round(24 * ((k + 1) / 26) ** 0.85)
                            for fill in range(yy, nxt):
                                p.set(xx, fill, z, NAVY if (z - a) % 5 else HAZE)
            for z in (a + 4, b - 4):                                   # rams that move it
                for k in range(8):
                    p.set(c + s * (15 + k if not shut else 15), k if not shut else k, z, ORANGE_PAINT)
            x = c + s * 24
            p.fill(min(x, x + s), 0, a, max(x, x + s), 0, b, HAZARD)
    for z in (14, 30):
        p.set(c, 13, z, LAMP)
        p.set(c, 14, z, girder('y'))
    p.room(c + 14, 0, z1 + 6, c + 28, 3, z1 + 16, HAZE, LINO, NAVY)    # the control room
    p.fill(c + 16, 1, z1 + 6, c + 26, 2, z1 + 6, BRIDGE_GLASS)
    p.door(c + 14, 0, z1 + 11, SECURITY_DOOR, 'west')
    p.put('office/desk_ops', c + 19, 0, z1 + 8, 0)
    p.put('office/desk_ops', c + 24, 0, z1 + 8, 0)
    p.set(c + 21, 3, z1 + 12, 'copper_lantern[hanging=true]')
    plate(p, name, c - 12, z1 + 12, f)
    return p


def tent_dock(base):
    """A frigate dock under a white tent hung from two rows of masts, open to the wind on all sides. Our own design for a hot coast."""
    name = 'Frigate'
    w, l, _ = plot(name)
    p = lot(base, 69, l + 30)
    p.floor(0, 0, p.wide - 1, p.long - 1, SAND_STONE)
    c, z0 = 34, 9
    half, z1, f = dock(p, name, c, z0, 2, CONCRETE)
    peaks = [20 + i * 23 for i in range(5)]
    for x in range(c - 28, c + 29):
        for z in range(6, z1 + 6):
            top = 0
            for pz in peaks:
                d = math.hypot((x - c) / 1.35, z - pz)
                top = max(top, 34 - 7.2 * d ** 0.52)
            edge = abs(x - c) / 28
            y = round(max(9, top) - 2 * edge ** 3)
            p.set(x, y, z, WHITE_PAINT if (x - c) % 7 else HAZE)
            for dx, dz in ((1, 0), (0, 1)):                            # close the steep places near the masts
                t2 = max(34 - 7.2 * math.hypot((x + dx - c) / 1.35, z + dz - pz) ** 0.52 for pz in peaks)
                y2 = round(max(9, t2) - 2 * (abs(x + dx - c) / 28) ** 3)
                for k in range(min(y, y2) + 1, max(y, y2)):
                    p.set(x, k, z, WHITE_PAINT)
    for pz in peaks:                                                   # pairs of masts lean over the dock, cables down to the quay
        for s in (-1, 1):
            for k in range(39):
                x = c + s * round(17 - 16 * k / 38)
                if p.get(x, k, pz) in ('air', WHITE_PAINT, HAZE):
                    p.set(x, k, pz, ORANGE_PAINT)
            for k in range(0, 13):
                p.set(c + s * (29 + k // 4), 11 - k if k < 12 else 0, pz + 11, 'copper_chain[axis=y]') if 11 - k >= 0 and 0 <= c + s * (29 + k // 4) < p.wide else None
            p.fill(c + s * 17 - 1, 0, pz - 1, c + s * 17 + 1, 0, pz + 1, PRECAST)
    for z in range(9, z1 + 4, 12):
        for s in (-1, 1):
            p.fill(c + s * 28, 0, z, c + s * 28, 7, z, girder('y'))
    for z in (24, 60, 96):
        p.set(c - 9, 12, z, LAMP)
        p.set(c + 9, 12, z, LAMP)
        p.set(c - 9, 13, z, girder('y'))
        p.set(c + 9, 13, z, girder('y'))
        for s in (-1, 1):
            y = 14
            while p.get(c + s * 9, y, z) == 'air' and y < 30:
                p.set(c + s * 9, y, z, 'copper_chain[axis=y]')
                y += 1
    p.put('cargo/pipe_stack', 8, 0, 40, 0)
    p.put('cargo/water_trailer', 60, 0, 70, 0)
    plate(p, name, c, z1 + 11, f)
    return p


def village_dock(base):
    """From the air there is a small village with a church, gardens and a lane. Under its lawn lie two submarine docks. Our own design, after the towns painted on American factories in 1942."""
    name = 'Submarine, WW2'
    w, l, _ = plot(name)
    p = lot(base, 79, l + 36)
    p.floor(0, 0, p.wide - 1, p.long - 1, GRASS)
    f = dig(name)
    zz0, zz1, lid = 4, l + 20, 9
    x0, x1 = 6, 72
    p.floor(x0, zz0, x1, zz1, SHOP_FLOOR)                              # the hall under the lawn: walls sloped with earth
    p.walls(x0, 0, zz0, x1, lid - 1, zz1, CONCRETE)
    for x in range(x0 - 6, x1 + 7):
        for z in range(zz0, zz1 + 1):
            out = max(x0 - x, x - x1)
            if out > 0:
                h = lid + 1 - round(out * 1.6)
                if h > 0 and 0 <= x < p.wide:
                    p.fill(x, 0, z, x, h - 1, z, DIRT)
                    p.set(x, h - 1, z, GRASS)
            else:
                p.fill(x, lid, z, x, lid, z, CONCRETE)
                p.set(x, lid + 1, z, GRASS)
    for i, c in enumerate((24, 54)):
        half, z1, f = dock(p, name, c, 11, 1)
        p.clear(c - 7, 0, zz0, c + 7, 7, zz0)
        for x in range(c - 7, c + 8):                                  # a net of leaves hides the mouth
            for y in range(4, 8):
                if (x * 3 + y * 5) % 4:
                    p.set(x, y, zz0, NETTING)
        plate(p, name, c, zz1 + 9, f)
        p.clear(c - 5, 0, zz1, c + 5, 6, zz1)
        p.fill(c - 6, 7, zz1, c + 6, 7, zz1, HAZARD)
        for z in range(14, zz1, 12):
            p.set(c, lid - 1, z, LAMP)
            p.set(c - 12 if i == 0 else c + 12, lid - 1, z, LAMP)
    for z in range(zz0 + 8, zz1 - 4, 10):                              # pillars between the docks
        p.fill(38, 0, z, 40, lid - 1, z + 1, PRECAST)
    g = lid + 2                                                        # the village on the lid
    p.fill(37, lid + 1, zz0, 41, lid + 1, zz1, 'dirt_path')
    p.fill(x0, lid + 1, 40, x1, lid + 1, 42, 'dirt_path')
    for x, z, wide, long, wall, roof, axis in ((12, 10, 9, 11, WHITE, RED_ROOF, 'z'), (26, 24, 9, 9, STUCCO, DECK_GRAY, 'x'), (46, 12, 11, 9, BRICK, RED_ROOF, 'x'), (62, 26, 8, 11, WHITE, GREEN_ROOF, 'z'), (12, 48, 11, 9, HULL_RED, DECK_GRAY, 'x'), (60, 50, 9, 11, STUCCO, RED_ROOF, 'z')):
        p.walls(x, g, z, x + wide, g + 3, z + long, wall)
        p.fill(x + 1, g, z + 1, x + wide - 1, g + 3, z + long - 1, 'air')
        p.floor(x + 1, z + 1, x + wide - 1, z + long - 1, TEAK, g - 1)
        p.gable(x, z, x + wide, z + long, g + 4, roof, axis, 1, wall)
        for xx in (x + 2, x + wide - 3):
            p.fill(xx, g + 1, z + long, xx + 1, g + 2, z + long, CURTAIN_GLASS)
        p.door(x + wide // 2, g, z + long, OFFICE_DOOR, 'south')
        p.fill(x + 2, g + 5, z + 2, x + 2, g + 9, z + 2, BRICK)
    p.room(48, g, 46, 55, g + 6, 62, STONE, 'cobblestone')             # the church, whose tower is the air shaft
    p.gable(48, 46, 55, 62, g + 7, DECK_GRAY, 'z', 1, STONE)
    p.walls(49, g, 63, 54, g + 16, 68, STONE)
    p.fill(50, g, 64, 53, g + 15, 67, 'air')
    for k in range(3):
        p.frame(49 + k, 63 + k, 54 - k, 68 - k, g + 17 + k * 2, DECK_GRAY)
        p.frame(49 + k, 63 + k, 54 - k, 68 - k, g + 18 + k * 2, DECK_GRAY)
    for y in range(g + 11, g + 14):
        p.fill(51, y, 68, 52, y, 68, LOUVERS)
    p.clear(51, g, 68, 52, g + 2, 68)
    p.clear(51, g, 62, 52, g + 2, 63)
    for x, z in ((24, 14), (33, 12), (58, 16), (68, 14), (24, 36), (58, 38), (30, 54), (28, 64), (44, 30)):
        p.tree(x, z, g, 5)
    for x in range(24, 35, 2):
        for z in range(48, 52):
            p.set(x, g - 1, z, 'coarse_dirt')
    for i in range(g):                                                 # a path up the bank, beside the front
        p.fill(x0 - 5, i, zz1 + 1 + (g - 1 - i), x0 - 2, i, zz1 + 1 + (g - 1 - i), stair('cobblestone', 'north')) if zz1 + 1 + (g - 1 - i) < p.long else None
        p.fill(x0 - 5, 0, zz1 + 1 + (g - 1 - i), x0 - 2, i - 1, zz1 + 1 + (g - 1 - i), DIRT) if i and zz1 + 1 + (g - 1 - i) < p.long else None
    p.fill(x0 - 5, 0, zz1 - 6, x0 + 1, lid, zz1, DIRT)
    p.fill(x0 - 5, lid + 1, zz1 - 6, x0 + 1, lid + 1, zz1, 'dirt_path')
    p.fill(x0, 0, zz1 - 6, x0 + 1, lid, zz1, CONCRETE)
    p.floor(12, zz1 + 1, x1, p.long - 1, ASPHALT)
    return p


def glass_sea(base):
    """A museum dock: a sheet of glass at the height of the sea is laid round the ship, so you walk under it as if you were under water. After the glass sea round the SS Great Britain in Bristol, England."""
    name = 'Corvette'
    w, l, _ = plot(name)
    p = lot(base, 63, l + 40)
    p.floor(0, 0, p.wide - 1, p.long - 1, 'smooth_stone')
    c, z0 = 31, 9
    f = dig(name)
    z1 = z0 + l - 1
    half = 15
    p.fill(c - half - 2, f, z0 - 6, c + half + 2, -1, z1 + 5, 'smooth_stone')
    p.clear(c - half, f + 1, z0 - 4, c + half, -1, z1 + 3)
    p.fill(c - half, f, z0 - 4, c + half, f, z1 + 3, TILE)
    gate(p, c, z0 - 4, half, f, HULL_RED, 3)
    marks(p, c, z0, w, l, f)
    keel(p, c, z0 + 3, z1 - 3, f, 3)
    shadow(p, name, c, z0 + 2, f)
    from classes import outline
    for x in range(c - half, c + half + 1):                            # the glass sea, with a hole the shape of the hull
        for z in range(z0 - 1, z1 + 4):
            t = (z - z0 - 1) / (l - 4)
            r = outline(min(1, max(0, t)), 11) + 1.4 if 0 <= t <= 1 else 0
            if abs(x - c) > r:
                p.set(x, -1, z, WHITE if (z - z0) % 8 == 0 or abs(x - c) == half else CLEAR if (x * 5 + z * 3) % 7 else CURTAIN_GLASS)
            elif abs(x - c) > r - 1:
                p.set(x, -1, z, BLUE_PAINT)
                p.set(x, 0, z, HANDRAIL)
    p.fill(c - half - 1, -1, z0 - 1, c - half - 1, -1, z1 + 4, BLUE_PAINT)
    p.fill(c + half + 1, -1, z0 - 1, c + half + 1, -1, z1 + 4, BLUE_PAINT)
    for z in range(z0 + 3, z1, 8):
        for s in (-1, 1):
            p.fill(c + s * (half - 1), f + 1, z, c + s * (half - 1), -2, z, WHITE)
            p.set(c + s * (half + 1), f + 4, z, LAMP)
            p.set(c + s * 10, f, z, PANEL_LAMP)
    for s in (-1, 1):
        stairwell(p, c + s * (half + 2), z1 - 2, f, 'smooth_stone', side=s)
    x0, x1, zz0, zz1 = c - 17, c + 17, z1 + 9, p.long - 8              # the entrance hall
    p.room(x0, 0, zz0, x1, 8, zz1, CURTAIN_GLASS, TILE, WHITE)
    for x in range(x0, x1 + 1, 6):
        for z in (zz0, zz1):
            p.fill(x, 0, z, x, 8, z, WHITE)
    for z in (zz0, zz1):
        p.clear(c - 2, 0, z, c + 2, 3, z)
        p.fill(c - 3, 0, z, c - 3, 4, z, WHITE)
        p.fill(c + 3, 0, z, c + 3, 4, z, WHITE)
        p.fill(c - 3, 4, z, c + 3, 4, z, WHITE)
    p.set(c - 8, 8, (zz0 + zz1) // 2, 'sea_lantern')
    p.set(c + 8, 8, (zz0 + zz1) // 2, 'sea_lantern')
    p.put('office/desk', c + 9, 0, zz0 + 5, 0)
    p.put('office/bench', c - 9, 0, zz0 + 5, 0)
    p.words('SHIP MUSEUM', c + 0.5, 6.2, zz1 + 1.06, 0, 5, 'dark_blue')
    p.words(f'{name.upper()}\n{w} x {l} blocks\nup to {-f - 2} below the sea line', 8.5, 1.4, p.long - 5.5, 0, 1.2, 'black')
    p.fill(5, 0, p.long - 7, 12, 3, p.long - 7, WHITE)
    for z in range(12, p.long - 16, 14):
        for x in (4, 58):
            p.tree(x, z, 0, 6)
    return p


def cutter_docks(base):
    """Two small docks and a corvette dock in white and red, with a boat hall and a watch room above them. Our own design for a coast guard."""
    p = lot(base, 89, 101)
    p.floor(0, 0, p.wide - 1, p.long - 1, CONCRETE)
    half, z1, f1 = dock(p, 'Corvette', 20, 8, 1)
    plate(p, 'Corvette', 20, z1 + 9, f1)
    for dx in (-3, 3):
        p.fill(37 + dx, -1, 4, 37 + dx, -1, z1 + 4, girder('z'))
    dock_crane(p, 37, 44, RED_PAINT, -1, 12, 17)
    x0, x1, zz0, zz1 = 46, 84, 3, 40                                   # the hall over the small docks
    hall(p, x0, zz0, x1, zz1, 11, 'gable', 5, WHITE, HAZE, RED_ROOF, SHOP_FLOOR, trim=RED_PAINT, waves=2, ribs=9, band=CURTAIN_GLASS, band_y=(4, 7), gap=4)
    for i, c in enumerate((55, 75)):
        seadoor(p, c - 7, c + 7, zz0, 9, RED_PAINT, True, WHITE)
        h2, z2, f2 = dock(p, 'PT boat', c, 10, 0, stairs=())
        plate(p, 'PT boat', c, zz1 + 6, f2)
        p.clear(c - 5, 0, zz1, c + 5, 7, zz1)
        p.fill(c - 6, 8, zz1, c + 6, 8, zz1, RED_PAINT)
    stairwell(p, 64, 31, f2, side=1, wide=2)
    p.clear(61, f2 + 1, 21, 63, f2 + 3, 22)
    top = shops(p, 48, 56, 82, 72, 2, WHITE, RED_PAINT)
    p.room(58, top + 1, 58, 72, top + 5, 70, BRIDGE_GLASS, LINO, RED_PAINT)
    furnish(p, 48, 56, 82, 72, 2)
    p.fill(60, top - 3, 60, 60, top + 1, 60, 'ladder[facing=south]')
    p.fill(60, top - 3, 59, 60, top, 59, WHITE)
    p.put('office/desk_ops', 64, top + 1, 68, 180)
    p.put('office/desk_ops', 68, top + 1, 68, 180)
    tower(p, 76, 76, 80, 80, 0, 20)
    p.floor(75, 75, 81, 81, PLATE, 21)
    p.set(78, 22, 78, RED_LAMP)
    for k in range(5):                                                 # the slanted stripe on the ground, red and blue
        for z in range(76, 101):
            x = 4 + (z - 76) + k * 2
            p.set(x, -1, z, RED_PAINT if k < 4 else BLUE_PAINT)
            p.set(x + 1, -1, z, RED_PAINT if k < 4 else BLUE_PAINT)
    lawn(p, 44, 84, 72, 96, ((50, 90), (58, 90), (66, 90)))
    p.put('hangar/fuel_cart', 40, 0, 70, 0)
    return p


BUILDINGS = [(f.__name__, title, 'yards', f) for f, title in (
    (puget_dock, 'Carrier dock with four cranes'), (pearl_dock, 'Battleship dock under palms'), (island_dock, 'Battleship dock in the cliff'), (twin_build_dock, 'Building dock for two ships at once'), (three_in_a_row, 'Dock for three destroyers'),
    (joined_docks, 'Two docks made into one'), (malta_tandem, 'Two docks end to end'), (brooklyn_dock, 'Granite dock with a round end'), (nelson_dock, 'Stone dock of the sailing navy'), (cross_dock, 'Cross-shaped dock'),
    (star_docks, 'Five Finger docks'), (venice_sheds, 'Arsenal with four sheds'), (cherry_dock, 'Dock under cherry trees'), (refit_sheds, 'Three frigate docks in sheds'), (groton_hall, 'Submarine assembly hall'),
    (northern_hall, 'Northern hall, two submarines'), (hanseatic_docks, 'Brick halls with stepped gables'), (dome_dock, 'Arctic dome with two docks'), (ring_dock, 'Round dock with a winding road'), (gallery_dock, 'Dock with rooms in its walls'),
    (petal_dock, 'Dock with a roof of petals'), (tent_dock, 'Dock under a great tent'), (village_dock, 'Secret docks under a village'), (glass_sea, 'Museum dock with a glass sea'), (cutter_docks, 'Coast guard docks'))]
