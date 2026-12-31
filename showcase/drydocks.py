"""Dry docks sunk into the ground. Ground level is sea level: the blue line round every dock is the top of the water, so
whatever is built below it is under water. There is ground (or a hall) all the way round, nothing stands in the space for
the ship, and stairs lead down to the floor. Laid out like the owner's old NBZ shipyard; the plot sizes are in classes.py.

STANDARD is one plain dock for every class, all alike, to stand in rows. The others are designs to choose from.
"""
import math
import random

from airfields import digit
from classes import plot
from plan import *  # noqa: F401,F403
from plan import OPPOSITE, Plan, girder, slab, stair
from references import said
from shipyard import carrier_dock, goliath_dock, stepped_dock
from waterfront import covered_dock
from yard import BLUE_PAINT, COBBLE, RED_PAINT, ROCK, STONE, WHITE_PAINT, YELLOW_PAINT, block, chamber, dig, gate, keel, marks, roof_lights, sea_line, shadow, truss


def pit(p, name, c, z0, f, altars=1, lining=CONCRETE, tread=None, paint=DECK_GRAY, gates=True, side=None, line=True):
    """The hole itself: chamber, floor markings, keel blocks, gate at the north end and the sea line. z0: north end of the plot. Returns (half width at the top, last row)."""
    w, l, _ = plot(name)
    z1 = z0 + l - 1
    half = chamber(p, c, z0 - 4, z1 + 1, w, f, altars, lining, tread, False, 2)
    if gates:
        gate(p, c, z0 - 4, half, f, HULL_RED, 3)
        p.fill(c - half - 2, f, z0 - 6, c + half + 2, -2, z0 - 5, lining)                      # solid ground behind the gate
    for s in (-1, 1):                                                  # rows of lamps higher up, for the deep ones
        wall_lamps(p, c, z0 + 4, z1 - 2, f + 6, s)
    marks(p, c, z0, w, l, f)
    keel(p, c, z0 + 3, z1 - 3, f, side if side is not None else max(2, w // 4))
    shadow(p, name, c, z0 + 2, f, paint)
    if line:
        sea_line(p, c, half, z0 - 1, z1 + 1)
    return half, z1


def wall_lamps(p, c, z0, z1, f, side, every=12):
    """Lamps let into the wall of a dock, in rows six apart from the floor up."""
    for z in range(z0, z1, every):
        for y in range(f + 2, -3, 6):
            x = c
            while p.blocks.get((x + side, y, z), 'air') == 'air' and abs(x - c) < 60:
                x += side
            p.set(x + side, y, z, LAMP)


def stairwell(p, x, z, f, lining=CONCRETE, side=1, wide=2):
    """Stairs beside a dock, behind its wall: down from ground level at z, northward, to a doorway onto the floor.
    x: the column just outside the wall; side: 1 the dock is to the west of it, -1 to the east."""
    n = -1 - f
    xs = [x + side * k for k in range(wide)]
    a, b = min(xs), max(xs)
    edge = {zz: p.get(x - side, -1, zz) for zz in range(z - n - 2, z + 2)}                      # the sea line stays whole
    p.fill(a - 1, f, z - n - 2, b + 1, -1, z + 1, lining)
    for zz, state in edge.items():
        if state == BLUE_PAINT:
            p.set(x - side, -1, zz, state)
    for i in range(n):
        y, zz = -1 - i, z - i
        p.fill(a, y, zz, b, y, zz, stair(PLATE, 'south'))
        p.clear(a, y + 1, zz, b, -1, zz)
    end = z - n
    p.clear(a, f + 1, end - 1, b, -1, end)
    p.floor(a, end - 1, b, end, PLATE, f)
    wall = x - side                                                    # the doorway through the dock's wall
    p.clear(wall, f + 1, end - 1, wall, f + 3, end)
    k = 1
    while k < 12 and p.blocks.get((wall - side * k, f + 1, end), 'air') != 'air':
        p.clear(wall - side * k, f + 1, end - 1, wall - side * k, f + 3, end)
        k += 1
    for zz in range(end - 2, z + 1):                                   # a rail round the opening, open at the top of the stairs
        for xx in (a - 1, b + 1):
            p.set(xx, 0, zz, HANDRAIL)
    p.fill(a, 0, end - 2, b, 0, end - 2, HANDRAIL)
    p.set(b if side > 0 else a, f + 3, end, LAMP) if p.get(b if side > 0 else a, f + 3, end) != 'air' else None


def plate(p, name, x, z, f, number=None, yaw=0):
    """The plot's board: class, size and how much of the hull may lie below the sea line."""
    w, l, _ = plot(name)
    for dx in (-4, 4):
        p.fill(x + dx, 0, z, x + dx, 3, z, girder('y'))
    p.fill(x - 4, 3, z, x + 4, 5, z, NAVY)
    s = 1 if yaw == 0 else -1
    p.words(f'{said(name).upper()}{f" DOCK {number}" if number else ""}\n{w} x {l} blocks\nup to {-f - 2} below the sea line', x + 0.5, 3.2, z + 0.5 + s * 0.56, yaw, 1.15)


# ---------------------------------------------------------------- one plain dock for every class

ORDER = ['PT boat', 'Submarine, WW2', 'Submarine, modern', 'Corvette', 'Destroyer, WW2', 'Frigate', 'Destroyer, modern', 'Cruiser', 'Amphibious ship', 'Battleship', 'Aircraft carrier']


def standard(name):
    number = ORDER.index(name) + 1

    def make(base):
        w, l, d = plot(name)
        f = dig(name)
        altars = 1 if f > -13 else 2                                   # ledges down the walls
        r = w // 2 + altars + 9                                        # the dock, its ledges, and nine blocks of quay on either side
        p = Plan(base, 2 * r + 1, l + 24)
        c, z0 = r, 8
        p.floor(0, 0, 2 * r, l + 23, CONCRETE)
        for z in range(4, l + 20, 9):                                  # joints between the slabs
            p.fill(0, -1, z, 2 * r, -1, z, PRECAST)
        half, z1 = pit(p, name, c, z0, f, altars)
        for s in (-1, 1):
            wall_lamps(p, c, z0 + 4, z1 - 2, f, s)
            stairwell(p, c + s * (half + 2), z1 - 2 if s > 0 else z0 + (-1 - f) + 6, f, side=s)
            for z in range(z0 + 2, z1 + 2, 16):
                p.lamp_post(c + s * (r - 1), z, 0, 5)
            for z in range(z0 + 6, z1 - 2, 12):
                if p.get(c + s * (half + 2), 0, z) == 'air' and p.get(c + s * (half + 2), -1, z) != 'air':
                    p.set(c + s * (half + 2), 0, z, 'flower_pot')      # a mooring bollard
        ladders = [z0 + l // 3, z0 + 2 * l // 3]
        for z in ladders:                                              # quick ways out
            x = c - half
            for y in range(f + 1, 0):
                xx = c - w // 2 if p.get(c - w // 2 - 1, y, z) != 'air' else x
                p.set(xx, y, z, 'ladder[facing=east]')
        zz = z1 + 3                                                    # the land end: number, board and a place for the plot sign
        p.floor(0, zz + 2, 2 * r, zz + 2, ASPHALT)
        p.floor(0, zz + 3, 2 * r, l + 23, ASPHALT)
        text = str(number)
        for i, ch in enumerate(text):
            digit(p, ch, c - 8 - (len(text) - 1) * 6 + i * 6 if r > 14 else 1, l + 23 - 9, WHITE)
        plate(p, name, c + 4 if r > 14 else c + 3, zz, f, number)
        p.fill(c - 5, 0, zz, c - 5, 1, zz, 'polished_tuff')
        p.sign(c - 5, 1, zz + 1, 'south', [('Open plot', 'dark_green'), (said(name), 'black'), (f'{w} x {l}', 'black'), ('Claim here', 'dark_blue')], True)
        return p
    make.__doc__ = f'Plain dock for a {said(name)}: the hole, keel blocks, two stairs, ladders and lights. The same for every class.'
    return make


# ---------------------------------------------------------------- open docks

def dock_crane(p, x, z, colour, way=1, high=11, reach=17):
    """A crane on rails beside a dock, its jib out over the ship. way: 1 the dock is to the east, -1 to the west."""
    for a in (-3, 3):
        for b in (-3, 3):
            p.fill(x + a, 0, z + b, x + a, high - 1, z + b, colour)
            p.set(x + a, 0, z + b, HAZARD)
    for b in (-3, 3):
        p.fill(x - 3, high - 1, z + b, x + 3, high - 1, z + b, colour)
        p.fill(x - 3, high // 2, z + b, x + 3, high // 2, z + b, girder('x'))
    for a in (-3, 3):
        p.fill(x + a, high - 1, z - 3, x + a, high - 1, z + 3, colour)
    p.fill(x - 3, high, z - 3, x + 3, high, z + 3, PLATE)
    p.walls(x - 3, high + 1, z - 3, x + 3, high + 1, z + 3, YELLOW_RAIL)
    p.fill(x - 2, high + 1, z - 2, x + 2, high + 4, z + 2, colour)
    p.fill(x + way * 2, high + 2, z - 1, x + way * 2, high + 3, z + 1, BRIDGE_GLASS)
    p.fill(x - 2, high + 5, z - 2, x + 2, high + 5, z + 2, DECK_GRAY)
    p.ladder(x, 0, high, z + 2, 'south') if False else None
    top = high + 5
    p.fill(x - way, top + 1, z, x - way, top + 5, z, girder('y'))
    for i in range(reach):                                             # the jib climbs outward
        a, y = x + way * (3 + i), high + 4 + round(i * 0.75)
        for b in (-1, 1):
            p.set(a, y, z + b, colour)
        p.set(a, y, z, LATTICE if i % 3 else girder('z'))
        if i % 3 == 0:
            p.set(a, y + 1, z, colour)
    tip = (x + way * (2 + reach), high + 4 + round((reach - 1) * 0.75))
    p.set(tip[0], tip[1] + 1, z, RED_LAMP)
    p.fill(tip[0], 5, z, tip[0], tip[1] - 1, z, 'copper_chain[axis=y]')
    p.set(tip[0], 4, z, 'netherite_block')


def shed(p, x0, z0, x1, z1, high, wall, roof, axis='z', glass=HANGAR_GLASS, floor=SHOP_FLOOR, big='south', step=2, trim=CONCRETE):
    """A workshop with a pitched roof, a row of windows and one big door."""
    p.room(x0, 0, z0, x1, high, z1, wall, floor)
    p.walls(x0, 0, z0, x1, 0, z1, trim)
    for z in range(z0 + 2, z1 - 2, 5):
        for x in (x0, x1):
            p.fill(x, 2, z, x, high - 2, z + 2, glass)
    for x in range(x0 + 2, x1 - 2, 5):
        for z in (z0, z1):
            p.fill(x, 2, z, x + 2, high - 2, z, glass)
    p.gable(x0, z0, x1, z1, high + 1, roof, axis, 1, wall, step=step)
    cx, cz = (x0 + x1) // 2, (z0 + z1) // 2
    if big in ('south', 'north'):
        z = z1 if big == 'south' else z0
        p.fill(cx - 3, 0, z, cx + 3, high - 1, z, trim)
        p.clear(cx - 2, 0, z, cx + 2, high - 2, z)
    else:
        x = x1 if big == 'east' else x0
        p.fill(x, 0, cz - 3, x, high - 1, cz + 3, trim)
        p.clear(x, 0, cz - 2, x, high - 2, cz + 2)
    for z in range(z0 + 4, z1 - 2, 8):
        p.set(cx, high, z, 'copper_lantern[hanging=true]') if p.get(cx, high + 1, z) != 'air' else p.set(cx, high, z, LAMP)


def twin_docks(base):
    """Two docks of 13 × 81 side by side for wartime destroyers, with a crane on rails between them and brick workshops behind."""
    name = 'Destroyer, WW2'
    w, l, d = plot(name)
    f = dig(name)
    p = Plan(base, 83, 117)
    c = (22, 60)
    p.floor(0, 0, 82, 116, 'cracked_stone_bricks')
    z0 = 8
    for i, x in enumerate(c):
        half, z1 = pit(p, name, x, z0, f, 2, CONCRETE, DOCK_WOOD)
        s = -1 if i == 0 else 1
        stairwell(p, x + s * (half + 2), z1 - 1, f, side=s)
        stairwell(p, x + s * (half + 2), z0 + 22, f, side=s)
        for z in range(z0 + 4, z1, 11):
            for t in (-1, 1):
                p.set(x + t * (w // 2 + 1), f + 2, z, LAMP)
        plate(p, name, x, z1 + 4, f)
    for x in (37, 45):                                                 # crane rails down the middle
        p.fill(x - 1, -1, 4, x + 1, -1, z1 + 2, DECK_GRAY)
        p.fill(x, -1, 4, x, -1, z1 + 2, girder('z'))
    dock_crane(p, 41, 34, HAZE, -1, 11, 19)
    dock_crane(p, 41, 66, HAZE, 1, 11, 19)
    for z in range(12, z1, 18):
        for x in (3, 79):
            p.lamp_post(x, z, 0, 6)
    p.floor(0, 96, 82, 116, ASPHALT)
    for a, b in ((4, 26), (30, 52), (56, 78)):                         # three brick shops in a row
        shed(p, a, 99, b, 113, 6, HULL_RED, DECK_GRAY, 'x', step=2)
        p.fill(a + 4, 0, 101, a + 6, 1, 101, 'smithing_table')
    p.tube(28, 106, 2, 0, 19, HULL_RED, None)
    p.tube(28, 106, 2, 18, 19, BLACK, None)
    for x, z in ((12, 95), (70, 95)):
        p.put('cargo/steel_beams' if x < 40 else 'cargo/pipe_stack', x, 0, z - 1, 90)
    return p


def rock_dock(base):
    """A dock of 13 × 65 cut into bare rock, with a timber crane and a pump tower. After the Polhem dock in Karlskrona, Sweden (1724)."""
    name = 'Corvette'
    w, l, d = plot(name)
    f = dig('Corvette')
    p = Plan(base, 55, 93)
    c, z0, z1 = 25, 9, 9 + l - 1
    rnd = random.Random(1724)
    p.floor(0, 0, 54, 92, GRASS)
    half = w // 2
    wave = [rnd.uniform(0, 6.28) for _ in range(6)]

    def edge(s, y, z):
        """How far the rock reaches out at this height: ragged, wider toward the top."""
        t = (y - f) / -f
        return half + 1 + t * 3.2 + 1.1 * math.sin(z / 5.0 + wave[0] + s) * t + 0.9 * math.sin(z / 2.3 + wave[1] * s + y) * t
    for z in range(z0 - 5, z1 + 6):
        for y in range(f, 0):
            for s in (-1, 1):
                e = round(edge(s, y, z))
                for k in range(e, e + 4):
                    p.set(c + s * k, y, z, (STONE, ROCK, 'tuff', COBBLE)[(z * 7 + y * 13 + k * 5 + (z * k) % 11) % 9 % 4])
                if y > f:
                    p.fill(c, y, z, c + s * (e - 1), y, z, 'air')
        p.fill(c - half - 2, f, z, c + half + 2, f, z, ROCK if (z * 5) % 7 else STONE)
        e = [round(edge(s, -1, z)) for s in (-1, 1)]                  # a strip of paving along the edge, and the sea line
        for s, k in zip((-1, 1), e):
            p.set(c + s * k, -1, z, BLUE_PAINT)
            p.fill(c + s * (k + 1), -1, z, c + s * (k + 4), -1, z, COBBLE)
    for y in range(f, 0):                                              # the land end, in rough steps
        z = z1 + 6 - max(0, (y - f) // 3 - 2)
        for zz in range(z1 + 2 + (y - f + 1) // 3, z1 + 10):
            p.fill(c - 11, y, zz, c + 11, y, zz, (STONE, ROCK, COBBLE)[(y * 3 + zz) % 3])
        del z
    p.fill(c - 11, -1, z1 + 5, c + 11, -1, z1 + 5, BLUE_PAINT)
    p.fill(c - 15, -1, z1 + 6, c + 15, -1, z1 + 9, COBBLE)
    marks(p, c, z0, w, l, f)
    keel(p, c, z0 + 3, z1 - 3, f, 3)
    shadow(p, name, c, z0 + 2, f, DECK_GRAY)
    gate(p, c, z0 - 4, half + 1, f, BLACK, 3, TEAK)
    p.fill(c - half - 6, f, z0 - 6, c + half + 6, -2, z0 - 5, STONE)
    for y in range(f + 1, 0):                                          # rock closes in on the gate
        for s in (-1, 1):
            for z in range(z0 - 5, z0 - 1):
                for k in range(half + 2, round(edge(s, y, z)) + 1):
                    p.set(c + s * k, y, z, ROCK if (k + y) % 2 else STONE)
    stairwell(p, c + 13, z1 - 4, f, COBBLE, 1)
    stairwell(p, c - 13, z0 + 20, f, COBBLE, -1)
    # pump tower: eight sides, white plaster, green copper top
    x, z = 45, 18
    for y in range(0, 15):
        for a in range(-5, 6):
            for b in range(-5, 6):
                n = abs(a) + abs(b)
                if n <= 7:
                    ring = max(abs(a), abs(b)) == 5 or n == 7
                    p.set(x + a, y, z + b, (STONE if y < 2 else STUCCO) if ring else 'air')
    for y0 in (4, 9):
        for a, b in ((5, 0), (-5, 0), (0, 5), (0, -5)):
            p.fill(x + a, y0, z + b, x + a, y0 + 2, z + b, CURTAIN_GLASS)
    p.floor(x - 4, z - 4, x + 4, z + 4, TEAK) if False else None
    for y, r in ((15, 6), (16, 5), (17, 4), (18, 3), (19, 2), (20, 1)):
        for a in range(-r, r + 1):
            for b in range(-r, r + 1):
                if abs(a) + abs(b) <= r + 2:
                    p.set(x + a, y, z + b, GREEN_ROOF)
    p.fill(x, 21, z, x, 23, z, 'lightning_rod[facing=up]')
    p.floor(x - 3, z - 3, x + 3, z + 3, DOCK_WOOD)
    p.door(x, 0, z + 5, 'spruce_door' if 'spruce_door' in p.registry else 'warped_door', 'south')
    p.set(x, 6, z, 'copper_lantern[hanging=true]') if False else p.set(x, 0, z - 3, 'copper_lantern[hanging=false]')
    # a timber crane
    x, z = 43, 48
    for a in (-2, 2):
        for b in (-2, 2):
            p.fill(x + a, 0, z + b, x + a, 9, z + b, 'oak_log[axis=y]')
    p.floor(x - 2, z - 2, x + 2, z + 2, DOCK_WOOD, 10)
    p.fill(x, 11, z, x, 14, z, 'oak_log[axis=y]')
    for i in range(15):
        p.set(x - i, 11 + i // 2, z, 'oak_log[axis=x]')
    p.fill(x - 14, 6, z, x - 14, 17, z, 'copper_chain[axis=y]')
    p.set(x - 14, 5, z, 'barrel[facing=up]')
    p.fill(0, -1, 84, 54, -1, 90, COBBLE)
    for a, b in ((5, 14), (6, 40), (4, 66), (49, 72), (50, 34)):
        p.tree(a, b, 0, 6)
    p.put('cargo/timber_stack', 47, 0, 62, 0)
    p.put('cargo/barrels', 41, 0, 78, 0)
    plate(p, name, 12, 82, f)
    return p


def canopy_dock(base):
    """A dock of 25 × 185 with a great roof over its landward end and screens along its sides, to keep a secret. After the building dock of the battleship Yamato, Kure, Japan (1937)."""
    name = 'Battleship'
    w, l, d = plot(name)
    f = dig(name)
    p = Plan(base, 79, 219)
    c, z0 = 39, 9
    p.floor(0, 0, 78, 218, 'cracked_stone_bricks')
    half, z1 = pit(p, name, c, z0, f, 2, CONCRETE, PRECAST)
    for s in (-1, 1):
        for z in (z0 + 30, z0 + 100, z1 - 1):
            stairwell(p, c + s * (half + 2), z, f, side=s)
        for z in range(z0 + 4, z1, 12):
            p.set(c + s * (w // 2 + 1), f + 2, z, LAMP)
        # screens of matting on tall frames, set back so nobody bumps into them
        x = c + s * 34
        for z in range(6, 132, 6):
            p.fill(x, 0, z, x, 11, z, girder('y'))
            p.fill(x + s, 0, z, x + s, 3, z, girder('y'))
        p.fill(x, 11, 6, x, 11, 126, girder('z'))
        for z in range(6, 126):
            if z % 6:
                p.fill(x, 2, z, x, 10, z, MAT if (z // 6) % 4 else NETTING)
    # the roof over the last quarter: lattice columns, trusses, a stepped ridge
    a, b, zz0, zz1, eave = c - 27, c + 27, 138, 210, 30
    for z in range(zz0, zz1 + 1, 12):
        for x in (a, a + 4, b - 4, b):
            p.fill(x, 0, z, x, eave, z, girder('y'))
        for x0 in (a, b - 4):
            for y in range(3, eave, 4):
                p.fill(x0 + 1, y, z, x0 + 3, y, z, girder('x'))
                for k in range(1, 4):
                    p.set(x0 + k, y + (k if (y // 4) % 2 else 4 - k), z, LATTICE)
        truss(p, a, b, eave - 3, z, 4)
    for x in (a, b):
        p.fill(x, eave, zz0, x, eave, zz1, girder('z'))
        for z in range(zz0, zz1):
            if (z - zz0) % 12:
                p.fill(x, 12, z, x, eave - 1, z, CORRUGATED if z % 2 else HAZE)
                p.fill(x, 20, z, x, 22, z, HANGAR_GLASS)
    p.gable(a, zz0, b, zz1, eave + 1, DECK_GRAY, 'z', 1, CORRUGATED, step=3)
    for z in range(zz0 + 6, zz1, 12):
        roof_lights(p, (c - 14, c, c + 14), (z,), eave - 4) if False else p.fill(c - 14, eave - 2, z, c + 14, eave - 2, z, girder('x'))
        for x in (c - 14, c, c + 14):
            p.set(x, eave - 3, z, LAMP)
    p.words('BUILDING No. 1', c + 0.5, eave + 0.2, zz0 - 0.6, 180, 6)
    for x in (c - 24, c + 24):                                         # crane rails run under the roof
        p.fill(x, -1, 4, x, -1, 208, girder('z'))
        p.fill(x - 1, -1, 4, x - 1, -1, 208, DECK_GRAY)
        p.fill(x + 1, -1, 4, x + 1, -1, 208, DECK_GRAY)
    for s in (-1, 1):
        dock_crane(p, c + s * 27, 60 if s < 0 else 100, HAZE, -s, 14, 21)
    shed(p, 8, 212, 30, 217, 5, HULL_RED, DECK_GRAY, 'x', big='north', step=2) if False else None
    for x, z in ((c - 24, 200), (c + 24, 188)):
        p.put('cargo/steel_beams', x + (3 if x < c else -3), 0, z, 0)
    plate(p, name, c - 14, 214, f)
    return p


# ---------------------------------------------------------------- docks inside halls

def boat_dock_hall(base):
    """Three small docks of 9 × 21 side by side under one saw-tooth roof, open to the front, for PT boats and patrol craft."""
    name = 'PT boat'
    w, l, d = plot(name)
    f = dig('PT boat')
    p = Plan(base, 63, 47)
    p.floor(0, 0, 62, 46, CONCRETE)
    z0 = 10
    for i, c in enumerate((13, 31, 49)):
        half, z1 = pit(p, name, c, z0, f, 0)
        p.set(c - half - 1, f + 2, z0 + 5, LAMP)
        p.set(c + half + 1, f + 2, z1 - 5, LAMP)
        for z in (z0 + 7,):
            for y in range(f + 1, 0):
                p.set(c - half, y, z, 'ladder[facing=east]')
        p.words(f'{i + 1}', c + 0.5, 6.3, 38.6, 0, 5)
    for c in (22, 40):                                                 # stairs between the docks, one block of wall on either side
        stairwell(p, c, z1, f, side=1, wide=1)
    x0, x1, zz0, zz1, high = 2, 60, 3, 37, 9
    p.walls(x0, 0, zz0, x1, high, zz1, CORRUGATED)
    p.walls(x0, 0, zz0, x1, 1, zz1, HULL_RED)
    for z in range(zz0 + 3, zz1 - 3, 5):
        for x in (x0, x1):
            p.fill(x, 3, z, x, 6, z + 3, HANGAR_GLASS)
    p.clear(x0 + 1, 0, zz1, x1 - 1, 7, zz1)                            # the front is open
    for x in (x0, 22, 40, x1):
        p.fill(x, 0, zz1, x, high, zz1, girder('y'))
    p.fill(x0, 8, zz1, x1, high, zz1, NAVY)
    for c in (13, 31, 49):
        p.fill(c - 6, 2, zz0, c + 6, 6, zz0, HANGAR_GLASS)
    for k in range(5):                                                 # saw-tooth roof: glass to the north, slopes to the south
        a = zz0 + k * 7
        for i in range(7):
            if a + i > zz1:
                break
            y = high + 1 + (6 - i) // 2 + (0 if i else 1)
            p.fill(x0, y, a + i, x1, y, a + i, GREEN_ROOF)
            for x in (x0, x1):
                p.fill(x, high + 1, a + i, x, y, a + i, CORRUGATED)
        p.fill(x0 + 1, high + 1, a, x1 - 1, high + 3, a, HANGAR_GLASS)
        for x in range(x0, x1 + 1, 6):
            p.fill(x, high + 1, a, x, high + 4, a, girder('y'))
        truss(p, x0 + 1, x1 - 1, high - 1, a, 2) if k else None
        for x in (13, 31, 49):
            p.set(x, high - 1, min(a + 4, zz1 - 1), LAMP)
            p.set(x, high, min(a + 4, zz1 - 1), girder('y'))
    for c in (13, 31, 49):
        plate(p, name, c, 42, f)
    p.put('hangar/tool_chest', 4, 0, 14, 270)
    p.put('hangar/engine_stand', 4, 0, 22, 270)
    p.put('hangar/hoist', 58, 0, 20, 90)
    return p


def brick_dock_hall(base):
    """A dock of 9 × 49 inside a brick hall with tall windows and a bridge crane, for wartime submarines."""
    name = 'Submarine, WW2'
    w, l, d = plot(name)
    f = dig(name)
    p = Plan(base, 45, 77)
    c, z0 = 22, 11
    p.floor(0, 0, 44, 76, 'cracked_stone_bricks')
    x0, x1, zz0, zz1, high = 5, 39, 4, 66, 17
    p.room(x0, 0, zz0, x1, high, zz1, HULL_RED, SHOP_FLOOR)
    half, z1 = pit(p, name, c, z0, f, 1)
    for s in (-1, 1):
        stairwell(p, c + s * (half + 2), z1 - 1, f, side=s)
        for z in range(z0 + 4, z1, 10):
            p.set(c + s * (w // 2 + 1), f + 2, z, LAMP)
        x = x0 if s < 0 else x1
        for z in range(zz0 + 3, zz1 - 4, 8):                           # piers and arched windows
            p.fill(x + s, 0, z - 2, x + s, high, z - 1, HULL_RED)
            p.fill(x, 3, z + 1, x, 12, z + 4, HANGAR_GLASS)
            p.fill(x, 13, z + 2, x, 13, z + 3, HANGAR_GLASS)
            p.fill(x, 2, z + 1, x, 2, z + 4, CONCRETE)
        for z in range(zz0 + 5, zz1, 8):                               # crane rail on brackets
            p.fill(x - s * 1, 11, z, x - s * 1, 11, z, girder('y'))
        p.fill(x - s, 12, zz0 + 1, x - s, 12, zz1 - 1, girder('z'))
    p.walls(x0, high, zz0, x1, high, zz1, CONCRETE)
    p.gable(x0, zz0, x1, zz1, high + 1, DECK_GRAY, 'z', 1, HULL_RED, step=2)
    for z in range(zz0 + 5, zz1, 8):
        truss(p, x0 + 1, x1 - 1, high, z, 3, under=True)
        roof_lights(p, (c - 9, c, c + 9), (z,), high - 1)
    p.fill(c - 1, high + 9, zz0 + 6, c + 1, high + 10, zz1 - 6, HANGAR_GLASS)          # glass along the ridge
    for z in (28,):                                                    # the bridge crane
        p.fill(x0 + 1, 13, z, x1 - 1, 14, z, YELLOW_PAINT)
        p.fill(x0 + 1, 13, z + 3, x1 - 1, 14, z + 3, YELLOW_PAINT)
        p.fill(c - 6, 14, z + 1, c - 4, 15, z + 2, HAZE)
        p.fill(c - 5, 6, z + 1, c - 5, 13, z + 1, 'copper_chain[axis=y]')
        p.set(c - 5, 5, z + 1, 'netherite_block')
    for z, state in ((zz0, NAVY), (zz1, NAVY)):                        # tall doors: the sea end is shut, the land end stands open
        p.fill(c - 8, 0, z, c + 8, 14, z, CONCRETE)
        p.fill(c - 7, 0, z, c + 7, 13, z, state)
        p.fill(c - 6, 9, z, c + 6, 11, z, HANGAR_GLASS)
        for x in range(c - 7, c + 8, 7):
            p.fill(x, 0, z, x, 13, z, girder('y'))
    p.clear(c - 6, 0, zz1, c + 6, 12, zz1)
    p.words('SUBMARINE DOCK', c + 0.5, 15.3, zz1 + 1.05, 0, 4)
    plate(p, name, c - 13, 71, f)
    for z in (20, 36, 52):
        p.put('hangar/tool_chest', x0 + 2, 0, z, 270)
        p.fill(x1 - 1, 0, z, x1 - 1, 0, z + 2, 'smithing_table')
    p.put('submarine/torpedo_rack', x1 - 4, 0, 60, 0)
    return p


def glass_dock_hall(base):
    """A dock of 17 × 107 in a bright modern hall with a glass wall and doors as high as the roof. After dock hall 2 of Meyer Werft, Papenburg, Germany."""
    name = 'Destroyer, modern'
    w, l, d = plot(name)
    f = dig(name)
    p = Plan(base, 73, 141)
    c, z0 = 28, 12
    p.floor(0, 0, 72, 140, CONCRETE)
    x0, x1, zz0, zz1, high = 6, 66, 4, 126, 34
    p.room(x0, 0, zz0, x1, high, zz1, WHITE, EPOXY)
    half, z1 = pit(p, name, c, z0, f, 1, CONCRETE)
    p.walls(x0, 0, zz0, x1, 2, zz1, PRECAST)
    p.walls(x0, high - 5, zz0, x1, high - 1, zz1, BLUE_PAINT)
    p.floor(x0, zz0, x1, zz1, HAZE, high + 1)
    p.frame(x0, zz0, x1, zz1, high + 2, WHITE)
    for z in range(zz0 + 1, zz1):                                      # the east wall is glass, the west one has bands of windows
        if (z - zz0) % 8:
            p.fill(x1, 3, z, x1, high - 7, z, CURTAIN_GLASS)
            for y in (8, 18):
                p.fill(x0, y, z, x0, y + 3, z, CURTAIN_GLASS)
        else:
            p.fill(x1, 0, z, x1, high, z, HAZE)
            p.fill(x0, 0, z, x0, high, z, HAZE)
    for y in (12, 20):
        p.fill(x1, y, zz0 + 1, x1, y, zz1 - 1, HAZE)
    for z in range(zz0 + 8, zz1, 16):
        truss(p, x0 + 1, x1 - 1, high - 4, z, 5)
        roof_lights(p, range(x0 + 6, x1, 12), (z + 1,), high - 4)
        for x in range(x0 + 6, x1, 12):
            p.fill(x, high - 3, z + 1, x, high, z + 1, girder('y'))
    for s in (-1, 1):
        for z in (z0 + 24, z1 - 1):
            stairwell(p, c + s * (half + 2), z, f, side=s)
        for z in range(z0 + 4, z1, 12):
            p.set(c + s * (w // 2 + 1), f + 2, z, LAMP)
    for z, shut in ((zz0, True), (zz1, False)):                        # doors in five tall leaves
        p.fill(c - 16, 0, z, c + 16, high - 6, z, HAZE)
        for i in range(5):
            a = c - 15 + i * 6 + (i > 0) * 0
            p.fill(a, 0, z, a + 5, high - 7, z, WHITE if i % 2 else PANEL)
            p.fill(a, 16, z, a + 5, 20, z, CURTAIN_GLASS)
            p.fill(a, 0, z, a + 5, 0, z, HAZARD)
        if not shut:
            p.clear(c - 9, 0, z, c + 8, high - 7, z)
    p.words('DOCK HALL', c + 0.5, high - 4.4, zz1 + 1.05, 0, 12)
    for x in (x0 + 2, x1 - 2):                                         # the big bridge crane
        p.fill(x, 23, zz0 + 1, x, 23, zz1 - 1, girder('z'))
        for z in range(zz0 + 8, zz1, 8):
            p.set(x + (-1 if x < c else 1), 23, z, girder('x'))
    p.fill(x0 + 2, 24, 60, x1 - 2, 26, 60, YELLOW_PAINT)
    p.fill(x0 + 2, 24, 65, x1 - 2, 26, 65, YELLOW_PAINT)
    p.fill(c - 2, 25, 61, c + 2, 27, 64, HAZE)
    p.fill(c, 12, 62, c, 24, 62, 'copper_chain[axis=y]')
    p.fill(c - 1, 11, 62, c + 1, 11, 62, HAZARD)
    # the wide floor beside the dock, where sections are put together
    p.frame(46, 20, 62, 48, -1, HAZARD)
    p.frame(46, 56, 62, 84, -1, HAZARD)
    for z in (24, 34, 44, 60, 70, 80):
        for x in (49, 59):
            p.set(x, 0, z, DOCK_WOOD)
    p.put('port/welding_set', 48, 0, 52, 90)
    p.put('cargo/steel_beams', 57, 0, 94, 0)
    p.put('hangar/forklift', 50, 0, 98, 90)
    p.put('port/scaffold', 61, 0, 104, 90)
    block(p, 46, 108, 65, 125, 4, PRECAST, CURTAIN_GLASS, trim=NAVY, door=False)
    p.door(55, 0, 108, OFFICE_DOOR, 'north')
    p.door(50, 0, 126, SECURITY_DOOR, 'south')
    p.fill(49, 0, 126, 49, 1, 126, NAVY)
    plate(p, name, c - 12, 134, f)
    return p


def arched_dock(base):
    """A dock of 15 × 119 under white steel arches, open at the sides, in the colours of the Russian fleet. Our own design."""
    from hangars import curve, end_wall, shell
    name = 'Cruiser'
    w, l, d = plot(name)
    f = dig(name)
    p = Plan(base, 61, 151)
    c, z0 = 30, 11
    p.floor(0, 0, 60, 150, CONCRETE)
    for z in range(5, 146, 10):
        p.fill(0, -1, z, 60, -1, z, PRECAST)
    half, z1 = pit(p, name, c, z0, f, 1)
    for s in (-1, 1):
        for z in (z0 + 26, z1 - 1):
            stairwell(p, c + s * (half + 2), z, f, side=s)
        for z in range(z0 + 4, z1, 12):
            p.set(c + s * (w // 2 + 1), f + 2, z, LAMP)
    zz0, zz1, r = 3, z1 + 4, 24
    top = curve(r, 32, 2.2, 0)

    def skin(a, z):
        k = (z - zz0) % 12
        if k in (0, 1):
            return LIGHT_GRAY
        return None
    shell(p, c - r, top, zz0, zz1, skin, 2, ground=True)
    for i, h in enumerate(top):                                        # panels between the arches start well above the ground
        x = c - r + i
        near = min(top[max(0, i - 1)], top[min(len(top) - 1, i + 1)])
        for z in range(zz0, zz1 + 1):
            if (z - zz0) % 12 in (0, 1):
                continue
            for y in range(min(h, near + 1), h + 1):
                if y >= 9:
                    p.set(x, y, z, RED_PAINT if y in (9, 10) else BLUE_PAINT if y in (11, 12, 13) else WHITE_PAINT if y < 17 else FROSTED if abs(x - c) < 14 and x % 5 else LIGHT_GRAY)
    for x in range(c - r + 3, c + r - 2):                              # the sea end is closed with glass
        i = x - (c - r)
        for y in range(9, top[i] - 1):
            p.set(x, y, zz0, LIGHT_GRAY if x % 6 == 0 or y % 6 == 0 else CURTAIN_GLASS)
    del end_wall
    for z in range(zz0 + 6, zz1, 12):
        for x in (c - 10, c, c + 10):
            y = top[x - (c - r)] - 3
            p.set(x, y, z, LAMP)
            p.fill(x, y + 1, z, x, top[x - (c - r)] - 1, z, girder('y'))
    for x in (c - 18, c + 18):                                         # rails for a crane that hangs from the arches
        p.fill(x, 16, zz0, x, 16, zz1, girder('z'))
    p.fill(c - 18, 17, 70, c + 18, 18, 70, YELLOW_PAINT)
    p.fill(c - 18, 17, 74, c + 18, 18, 74, YELLOW_PAINT)
    p.fill(c - 1, 18, 71, c + 1, 19, 73, HAZE)
    p.fill(c, 8, 72, c, 17, 72, 'copper_chain[axis=y]')
    p.set(c, 7, 72, 'netherite_block')
    p.words('NORTHERN YARD', c + 0.5, 20.2, zz1 + 1.1, 0, 7)
    truss(p, c - 21, c + 21, 18, zz1, 6, NETTING) if False else p.fill(c - 21, 19, zz1, c + 21, 19, zz1, girder('x'))
    for z in range(20, 130, 22):
        for x in (3, 57):
            p.lamp_post(x, z, 0, 6)
    p.put('port/shore_power', 7, 0, 40, 270) if False else None
    plate(p, name, c, 144, f)
    return p


def sliding_roof_dock(base):
    """A dock of 11 × 81 for submarines under a low roof on rails. The sections slide back over each other, so the dock is half open. Our own design."""
    from hangars import curve, shell
    name = 'Submarine, modern'
    w, l, d = plot(name)
    f = dig(name)
    p = Plan(base, 47, 109)
    c, z0 = 23, 10
    p.floor(0, 0, 46, 108, CONCRETE)
    half, z1 = pit(p, name, c, z0, f, 1)
    for s in (-1, 1):
        for z in (z0 + 24, z1 - 1):
            stairwell(p, c + s * (half + 2), z, f, side=s)
        for z in range(z0 + 4, z1, 10):
            p.set(c + s * (w // 2 + 1), f + 2, z, LAMP)
        for x in (c + s * 17, c + s * 19, c + s * 21):                 # three pairs of rails, one for each size of roof section
            p.fill(x, -1, 2, x, -1, z1 + 8, girder('z'))
    for k, (r, high, a, colour) in enumerate(((17, 11, 5, NAVY), (19, 13, 25, HAZE), (21, 15, 45, NAVY))):
        top = curve(r, high, 2.4, 1)
        b = a + 19
        shell(p, c - r, top, a, b, lambda s, z, a=a, b=b, colour=colour: HAZARD if z in (a, b) else HANGAR_GLASS if 4 < (z - a) % 10 < 8 and s % 9 in (4, 5, 6) else colour, ground=True)
        for x in (c - r, c + r):
            p.fill(x, 0, a, x, 1, b, DECK_GRAY)
        for z in range(a + 4, b, 6):
            p.set(c, high - 1, z, LAMP)
        p.words(f'ROOF {k + 1}', c + 0.5, high - 3.2, b + 1.05, 0, 3) if k == 2 else None
    p.lamp_post(4, 80, 0, 6)
    p.lamp_post(42, 80, 0, 6)
    p.room(37, 0, 92, 45, 3, 100, PRECAST, TILE, DECK_GRAY)            # the control cabin
    p.fill(37, 1, 94, 37, 2, 98, BRIDGE_GLASS)
    p.fill(39, 1, 92, 43, 2, 92, BRIDGE_GLASS)
    p.door(41, 0, 100, 'warped_door', 'south')
    p.put('office/desk_ops', 39, 0, 95, 270)
    p.set(41, 3, 96, LAMP)
    plate(p, name, 12, 102, f)
    return p


STANDARD = [('dock_' + n.lower().replace(', ', '_').replace(' ', '_'), f'Dock {i + 1}: {said(n)[0].lower() + said(n)[1:] if said(n)[:2] not in ("PT", "WW") else said(n)}', 'standard', standard(n)) for i, n in enumerate(ORDER)]
DESIGNS = [
    ('boat_dock_hall', 'Three boat docks under one roof', 'docks', boat_dock_hall), ('rock_dock', 'Dock cut in the rock', 'docks', rock_dock), ('brick_dock_hall', 'Submarine dock in a brick hall', 'docks', brick_dock_hall),
    ('sliding_roof_dock', 'Submarine dock with a sliding roof', 'docks', sliding_roof_dock), ('twin_docks', 'Twin wartime docks', 'docks', twin_docks), ('stepped_dock', 'Stepped granite dock', 'docks', stepped_dock),
    ('covered_dock', 'Covered refit dock', 'docks', covered_dock), ('glass_dock_hall', 'Modern dock hall', 'docks', glass_dock_hall), ('arched_dock', 'Dock under steel arches', 'docks', arched_dock),
    ('goliath_dock', 'Building dock with goliath cranes', 'docks', goliath_dock), ('canopy_dock', 'Battleship dock with a secret roof', 'docks', canopy_dock), ('carrier_dock', 'Carrier dock', 'docks', carrier_dock),
]
BUILDINGS = STANDARD + DESIGNS
del OPPOSITE, slab
