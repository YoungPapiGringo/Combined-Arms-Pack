"""Twenty-five more tank garages, modern first, then older ones and a few of our own. They stand empty, doors to the south.

One bay is 9 × 15: a main battle tank at 1:1 and room to walk round it.
"""
import math

from hangars import YELLOW_X, YELLOW_Z
from halls import WHITE_PAINT, apron, furnish, gate, hall, lawn, link, lot, shops, stripes
from hangars_more import star
from plan import *  # noqa: F401,F403
from plan import girder, stair
from tank_halls import bay, bench
from yard import BLUE_PAINT, ORANGE_PAINT, RED_PAINT, YELLOW_PAINT

SAND = 'sand'


def bays(p, xs, z0, z1, high, state, frame=PRECAST, opened=(1, 0, 1), kind='roll', window=HANGAR_GLASS, front=None, first=1, lamp=None, kit=True, size=3, colour='white', gap=0):
    """A row of bays behind gates in the wall z1, 7 wide: marks, a number, a workbench at the head and a line out to `front`."""
    for i, c in enumerate(xs):
        up = opened[i % len(opened)]
        gate(p, c - 3, c + 3, z1, high, kind, state, up, 7, window, frame)
        if kind == 'roll' and not up:                                  # a small door for the crew
            p.door(c + 2, 0, z1, FIRE_DOOR, 'south')
        bay(p, c, z0 + 2)
        p.fill(c, -1, z0 + 9, c, -1, front if front is not None else p.long - 1, YELLOW_Z)
        p.words(str(first + i), c + 0.5, high + 0.15 + gap, z1 + 1.06, 0, size, colour)
        if lamp:
            for z in (z0 + 6, z0 + 13):
                p.set(c, lamp, z, LAMP)
                if p.get(c, lamp + 1, z) == 'air':
                    p.set(c, lamp + 1, z, girder('y'))
        if kit:
            if i % 3 == 0:
                bench(p, c - 1, z0 + 1)
            elif i % 3 == 1:
                p.put('cargo/drums_olive', c - 3, 0, z0 + 1, 0)
                p.put('hangar/tool_chest', c + 2, 0, z0 + 1, 0)
            else:
                p.put('cargo/ammo_stack', c + 3, 0, z0 + 1, 0)
                p.set(c - 2, 0, z0 + 1, 'smithing_table')


def crane(p, x0, x1, z, y, at=None, drop=4):
    """A bridge crane across a hall."""
    for zz in (z, z + 3):
        p.fill(x0, y, zz, x1, y, zz, YELLOW_PAINT)
    c = (x0 + x1) // 2 if at is None else at
    p.fill(c - 1, y, z + 1, c + 1, y, z + 2, HAZE)
    p.fill(c, y - drop, z + 1, c, y - 1, z + 1, 'copper_chain[axis=y]')
    p.set(c, y - drop - 1, z + 1, HAZARD)


# ---------------------------------------------------------------- today

def maintenance_shop(base):
    """Six repair bays, 47 × 63 clear, that a tank can drive straight through, with a crane strong enough to lift a turret, and a tool room and offices at one end. After the US Army's standard maintenance shop."""
    n = 6
    p = lot(base, n * 10 + 31, 79)
    p.floor(0, 0, p.wide - 1, 78, CONCRETE)
    x0, x1, z0, z1 = 5, 5 + n * 10, 18, 56
    hall(p, x0, z0, x1, z1, 12, 'flat', 0, PRECAST, HULL_RED, LIGHT_GRAY, SHOP_FLOOR, trim=FOREST, parapet=True, ribs=10, band=HANGAR_GLASS, band_y=(8, 10), gap=6)
    stripes(p, x0, z0, x1, z1, 6, FOREST)
    xs = [x0 + 5 + i * 10 for i in range(n)]
    for i, c in enumerate(xs):
        for z, out in ((z0, -1), (z1, 1)):                             # doors front and back
            p.fill(c - 4, 0, z, c + 4, 6, z, FOREST)
            up = (i * 2 + (z == z0)) % 5 != 0
            p.clear(c - 3, 0, z, c + 3, 5, z)
            if not up:
                p.fill(c - 3, 0, z, c + 3, 5, z, HAZE)
                p.fill(c - 2, 3, z, c + 2, 3, z, HANGAR_GLASS)
                p.fill(c - 3, 0, z, c + 3, 0, z, HAZARD)
            else:
                p.fill(c - 3, 5, z, c + 3, 5, z, HAZE)
            p.words(str(i + 1), c + 0.5, 6.4, z + (1.06 if out > 0 else -0.06), 0 if out > 0 else 180, 3)
        for z in (z0 + 3, z0 + 20):
            bay(p, c, z)
        p.fill(c, -1, 0, c, -1, z0 + 3, YELLOW_Z)
        p.fill(c, -1, z1 - 2, c, -1, 78, YELLOW_Z)
        if i in (1, 4):                                                # pits to stand under a tank
            p.clear(c - 1, -3, z0 + 6, c + 1, -1, z0 + 14)
            p.fill(c - 1, -4, z0 + 6, c + 1, -4, z0 + 14, TILE)
            for x in (c - 2, c + 2):
                p.fill(x, -3, z0 + 6, x, -1, z0 + 14, PRECAST)
            for z in (z0 + 5, z0 + 15):
                p.fill(c - 2, -3, z, c + 2, -1, z, PRECAST)
            for k in range(3):
                p.fill(c - 1, -3 + k, z0 + 14 - (2 - k) + 0, c + 1, -3 + k, z0 + 14 - (2 - k), stair(PLATE, 'south'))
        p.put(('hangar/tool_chest', 'hangar/engine_stand', 'hangar/hoist')[i % 3], c + 4, 0, z0 + 19, 0) if i < n - 1 else None
    for z in (z0 + 1, z1 - 1):
        p.fill(x0 + 1, 10, z, x1 - 1, 10, z, girder('x'))
    crane(p, x0 + 1, x1 - 1, z0 + 12, 9, x0 + 25, 3)
    a = x1
    p.fill(a, 0, z0 + 1, a, 11, z1 - 1, PRECAST)
    shops(p, a, z0 + 2, p.wide - 4, z1 - 2, 2, PRECAST, FOREST)
    link(p, a, z0 + 18, 'west')
    furnish(p, a, z0 + 2, p.wide - 4, z1 - 2, 2, mix=('store', 'store', 'office', 'break', 'office'))
    p.words('MAINTENANCE', (x0 + x1) / 2 + 0.5, 10.4, z1 + 1.06, 0, 5, 'black')
    return p


def tank_rebuild_plant(base):
    """An overhaul line of 37 × 97: tanks come in worn out at one end and leave new at the other, under two cranes, with a raised strip of glass along the roof. After the army depot at Anniston, Alabama."""
    p = lot(base, 67, 129)
    p.floor(0, 0, p.wide - 1, 128, CONCRETE)
    x0, x1, z0, z1 = 5, 43, 12, 110
    c = 24

    def monitor(x, z):
        t = abs(x - c)
        return 6 - t * 0.12 if t < 7 else 3 - (t - 7) * 0.25
    hall(p, x0, z0, x1, z1, 13, wall=CORRUGATED, base=HULL_RED, top=HAZE, floor=SHOP_FLOOR, trim=ORANGE_PAINT, ribs=14, shape=monitor, band=HANGAR_GLASS, band_y=(6, 10), gap=5)
    for z in range(z0 + 1, z1):
        for x in (c - 6, c + 6):
            for y in range(15, 20):
                if p.get(x, y, z) == HAZE and p.get(x + (1 if x > c else -1), y, z) == 'air' and p.get(x, y + 1, z) != 'air' and z % 7:
                    p.set(x, y, z, FROSTED)
    for z, out in ((z0, -1), (z1, 1)):
        for s in (-1, 1):
            m = c + s * 9
            p.fill(m - 5, 0, z, m + 5, 8, z, ORANGE_PAINT)
            p.clear(m - 4, 0, z, m + 4, 7, z)
            p.fill(m - 4, 6, z, m + 4, 7, z, HAZE)
            p.words(('IN' if s < 0 else 'PARTS') if out < 0 else ('OUT' if s > 0 else 'TEST'), m + 0.5, 8.4, z + (1.06 if out > 0 else -0.06), 0 if out > 0 else 180, 4)
    for s in (-1, 1):
        for k, z in enumerate(range(z0 + 6, z1 - 14, 17)):
            m = c + s * 9
            bay(p, m, z)
            p.words(('STRIP', 'HULL', 'TURRET', 'ENGINE', 'FINISH')[k], m - 3.5 if s < 0 else m + 4.5, 3, z + 1, 0, 2, 'yellow') if s < 0 else None
            for y in (3,):                                             # platforms over the bays
                p.fill(m - 6, y, z + 2, m - 6, y, z + 12, GRATE)
                p.fill(m + 6, y, z + 2, m + 6, y, z + 12, GRATE)
                p.fill(m - 6, y + 1, z + 2, m - 6, y + 1, z + 12, YELLOW_RAIL) if s < 0 else p.fill(m + 6, y + 1, z + 2, m + 6, y + 1, z + 12, YELLOW_RAIL)
                for zz in (z + 2, z + 12):
                    p.fill(m - 6, 0, zz, m - 6, y - 1, zz, girder('y'))
                    p.fill(m + 6, 0, zz, m + 6, y - 1, zz, girder('y'))
                for i in range(4):
                    p.set(m - 6, i, z + 13 + (3 - i), stair(PLATE, 'north'))
                    p.set(m + 6, i, z + 13 + (3 - i), stair(PLATE, 'north'))
            p.put(('hangar/engine_stand', 'cargo/steel_beams', 'hangar/hoist', 'hangar/tool_chest', 'cargo/pallet_boxes')[k], c, 0, z + 7, 0) if s < 0 else None
    p.fill(c, -1, 0, c, -1, 128, YELLOW_Z)
    crane(p, x0 + 1, x1 - 1, z0 + 30, 11, c - 9)
    crane(p, x0 + 1, x1 - 1, z0 + 72, 11, c + 9)
    p.room(x1, 0, z0 + 10, 61, 6, z1 - 12, HULL_RED, SHOP_FLOOR, DECK_GRAY)       # side shops
    for z in range(z0 + 14, z1 - 18, 9):
        p.fill(61, 2, z, 61, 5, z + 5, HANGAR_GLASS)
        p.fill(59, 0, z, 59, 0, z + 3, 'smithing_table')
        p.put(('hangar/engine_stand', 'cargo/steel_coil', 'hangar/tool_chest', 'cargo/pipe_stack')[z % 4], 48, 0, z + 1, 90)
        p.set(52, 6, z + 2, LAMP)
    for z in (z0 + 24, z0 + 58):
        p.clear(x1, 0, z, x1, 4, z + 6)
        p.fill(x1, 5, z - 1, x1, 5, z + 7, HAZARD)
    return p


def tank_factory(base):
    """The last hall of a tank plant: 45 × 61 clear under rows of roof lights, a painted line on the floor, and outside a steep concrete hill where every new tank has to climb. After the plant at Lima, Ohio."""
    p = lot(base, 107, 97)
    p.floor(0, 0, 106, 96, CONCRETE)
    x0, x1, z0, z1 = 5, 51, 9, 71
    c = 28
    hall(p, x0, z0, x1, z1, 11, 'north', 3, PANEL, NAVY, HAZE, SHOP_FLOOR, trim=RED_PAINT, waves=5, ribs=12, band=HANGAR_GLASS, band_y=(5, 8), gap=5)
    for x in range(x0 + 1, x1):                                        # glass in the upright side of every wave
        for z in range(z0 + 1, z1):
            for y in (13, 14, 15):
                if p.get(x, y, z) == HAZE and p.get(x, y, z + 1) == 'air' and p.get(x, y - 1, z + 1) in ('air', HAZE) and p.get(x, y + 1, z) != 'air' and x % 6:
                    p.set(x, y, z, FROSTED)
    for m, up in ((c - 14, 1), (c, 1), (c + 14, 0)):
        gate(p, m - 4, m + 4, z1, 7, 'roll', NAVY, up, 9, HANGAR_GLASS, PRECAST)
        p.fill(m, -1, z0 + 4, m, -1, z1 + 8, YELLOW_Z)
        for k in range(3):
            bay(p, m, z0 + 4 + k * 19)
        p.put('hangar/hoist', m + 7, 0, z0 + 12, 0)
        p.put('hangar/tool_chest', m - 6, 0, z0 + 30, 90)
        p.put('hangar/engine_stand', m + 6, 0, z0 + 48, 0)
    p.words('BUILT HERE', c + 0.5, 9.4, z1 + 1.06, 0, 5, 'black')
    crane(p, x0 + 1, x1 - 1, z0 + 24, 9, c, 3)
    hx0, hx1 = 74, 88                                                  # the test hill: up at 1 in 2, down at 1 in 1
    for z in range(14, 76):
        h = min(12, (75 - z) // 2 + 0) if z > 38 else 12 if z > 27 else max(0, 12 - (27 - z))
        if h > 0:
            p.fill(hx0, 0, z, hx1, h - 1, z, CONCRETE if h < 12 else PRECAST)
            for x in (hx0, hx1):
                p.set(x, h, z, HAZARD)
    p.fill((hx0 + hx1) // 2, -1, 76, (hx0 + hx1) // 2, -1, 96, YELLOW_Z)
    p.words('60 %', hx0 + 7.5, 3, 76.2, 0, 4, 'yellow')
    p.fill(0, -1, 84, 106, -1, 84, YELLOW_X)
    p.put('base/light_tower', hx0 - 4, 0, 34, 90)
    p.put('base/light_tower', hx1 + 4, 0, 34, 270)
    shops(p, 56, z0 + 4, 68, z1 - 12, 2, PANEL, RED_PAINT)
    furnish(p, 56, z0 + 4, 68, z1 - 12, 2)
    return p


def green_roof_garage(base):
    """Ten bays, five on each side of a middle lane, dug in a little and covered with a meadow you can walk up onto. After today's German armoured barracks."""
    p = lot(base, 85, 79)
    p.floor(0, 0, 84, 78, GRASS)
    x0, x1, z0, z1 = 12, 72, 8, 58
    p.floor(8, z1 + 1, 76, 78, ASPHALT)
    c = 42
    p.floor(x0, z0, x1, z1, EPOXY)
    for x in range(0, 85):                                             # the meadow: a low hill over a flat hall
        for z in range(0, z1 + 1):
            out = max(x0 - x, x - x1, z0 - z, 0)
            h = 8 + round(1.6 * math.sin(math.pi * max(0, min(1, (x - x0) / (x1 - x0))))) if out == 0 else max(0, round(9 - out * 0.95))
            if out == 0:
                p.fill(x, 7, z, x, h, z, CONCRETE)
                p.set(x, h + 1, z, GRASS)
            elif h > 0:
                p.fill(x, 0, z, x, h - 1, z, DIRT)
                p.set(x, h, z, GRASS)
    p.walls(x0, 0, z0, x1, 7, z1, PRECAST)
    p.clear(x0 + 1, 0, z0 + 1, x1 - 1, 6, z1 - 1)
    p.fill(x0, 0, z1, x1, 9, z1, TEAK)
    for x in range(x0, x1 + 1, 2):
        p.fill(x, 0, z1, x, 9, z1, BROWN)
    p.fill(x0 - 1, 10, z1, x1 + 1, 10, z1, HAZE)
    for m, up in ((x0 + 8, 1), (c, 1), (x1 - 8, 0)):
        gate(p, m - 4, m + 4, z1, 6, 'roll', HAZE, up, 9, HANGAR_GLASS, PRECAST)
        p.fill(m, -1, z1 - 4, m, -1, 78, YELLOW_Z)
    p.door(x1 - 2, 0, z1, OFFICE_DOOR, 'south')
    for i in range(5):
        z = z0 + 5 + i * 9 + (i > 0) * 0
        for s in (-1, 1):
            bay(p, c + s * 20, z - 4, turned=True)
            wall = x0 if s < 0 else x1
            p.words(str(i + 1 + (5 if s > 0 else 0)), wall - s * 1.06 + 0.5, 3.4, z + 0.5, 90 if s > 0 else 270, 3, 'yellow')
            p.set(wall - s, 0, z - 2, 'smithing_table')
            p.put('hangar/tool_chest', wall - s * 2, 0, z + 2, 90 if s > 0 else 270)
            p.set(c + s * 20, 6, z, LAMP)
            p.set(c + s * 8, 6, z, LAMP)
    for z in range(z0 + 5, z1 - 2, 9):
        for s in (-1, 1):
            p.fill(c + s * 11, 0, z + 4, c + s * 11, 6, z + 4, PRECAST)
    for z in range(z0 + 6, z1 - 6, 12):                                # round roof lights in the grass
        for x in (c - 10, c + 10):
            p.disc(x, z, 2, 10, FROSTED)
            p.disc(x, z, 1, 9, 'air')
            p.disc(x, z, 1, 8, 'air')
            p.disc(x, z, 1, 7, 'air')
    for x, z in ((20, 20), (62, 34), (30, 46), (66, 14)):
        p.tree(x, z, 11, 4)
    return p


def village_garages(base):
    """Three Swiss farmhouses with flower boxes and stacked wood. The barn doors are steel, and there are tanks behind them. After the army's bunkers dressed up as chalets in the Alps."""
    p = lot(base, 95, 65)
    p.floor(0, 0, 94, 64, GRASS)
    p.floor(0, 44, 94, 50, 'coarse_dirt')
    for i, (x0, wide, z0, z1, high) in enumerate(((5, 24, 14, 36, 8), (36, 26, 8, 34, 9), (69, 22, 16, 38, 8))):
        x1 = x0 + wide
        c = (x0 + x1) // 2
        p.floor(x0, z0, x1, z1, CONCRETE)
        over = hall(p, x0, z0, x1, z1, high, 'gable', 9, TEAK, 'cobblestone', BROWN, CONCRETE, ribs=40, lamps=0, foot=5)
        for x in range(x0 - 2, x1 + 3):                                # wide eaves
            for z in (z0 - 2, z0 - 1, z1 + 1, z1 + 2):
                p.set(x, over(min(x1, max(x0, x)), z0) - max(0, x0 - x, x - x1), z, BROWN)
        for z in range(z0 - 2, z1 + 3):
            for k in (1, 2):
                p.set(x0 - k, high + 1 - k, z, BROWN)
                p.set(x1 + k, high + 1 - k, z, BROWN)
        p.fill(x0, high, z1, x1, high, z1, WHITE)                      # an upper floor with a balcony and shutters
        p.floor(x0 + 1, z0 + 1, x1 - 1, z1 - 1, TEAK, high)
        for x in range(x0 + 4, x1 - 3, 5):
            for z in (z0, z1):
                p.fill(x, high + 2, z, x + 1, high + 3, z, CURTAIN_GLASS)
                p.set(x - 1, high + 2, z, RED_PAINT)
                p.set(x - 1, high + 3, z, RED_PAINT)
                p.set(x + 2, high + 2, z, RED_PAINT)
                p.set(x + 2, high + 3, z, RED_PAINT)
        p.fill(x0 + 1, high, z1 + 1, x1 - 1, high, z1 + 1, TEAK)
        p.fill(x0 + 1, high + 1, z1 + 1, x1 - 1, high + 1, z1 + 1, 'oak_fence')
        n = 2
        for k in range(n):
            m = c + (-6 if k == 0 else 6)
            gate(p, m - 3, m + 3, z1, 5, 'roll', 'dark_oak_planks', (1, 0, 1, 1, 0, 1)[i * 2 + k], 7, None, 'cobblestone')
            if not (1, 0, 1, 1, 0, 1)[i * 2 + k]:
                p.door(m + 2, 0, z1, OFFICE_DOOR, 'south')
            bay(p, m, z0 + 3)
            p.set(m, high - 1, z0 + 8, LAMP)
            p.set(m, high - 1, z0 + 15, LAMP)
            p.fill(m - 2, -1, z1 + 1, m + 2, -1, 44, 'coarse_dirt')
        p.fill(c, 0, z0 + 1, c, high - 1, z0 + 8, 'cobblestone')
        p.fill(x0 + 6, 0, z0 + 1, x0 + 6, high + 1, z0 + 1, 'ladder[facing=south]')
        p.fill(x0 + 4, 6 + high, z0 + 6, x0 + 5, 9 + high, z0 + 7, 'cobblestone')
        for zz in range(z0 + 3, z0 + 11):                              # firewood
            p.fill(x1 + 1, 0, zz, x1 + 1, 1, zz, 'spruce_log[axis=x]')
        p.put('cargo/ammo_stack', c + 1, 0, z1 - 4, 90)
    for x, z in ((33, 40), (66, 42), (4, 42), (90, 44), (33, 10), (66, 8)):
        p.tree(x, z, 0, 6)
    p.fill(0, 0, 54, 94, 0, 54, HANDRAIL)
    p.clear(40, 0, 54, 54, 0, 54)
    return p


def brick_quadrangle(base):
    """Fourteen garages in yellow brick round a square, with an arched way in under a clock. After the cavalry barracks at Tidworth, England, where horses made way for tanks."""
    p = lot(base, 99, 91)
    p.floor(0, 0, 98, 90, 'cobblestone')
    brick = STUCCO
    z0, z1, zs = 4, 22, 68
    # the back range: eight bays looking south
    over = hall(p, 5, z0, 93, z1, 8, 'long', 6, brick, HULL_RED, DECK_GRAY, SHOP_FLOOR, trim=WHITE, ribs=60, lamps=0)
    xs = [13 + i * 10 for i in range(8)]
    xs = [x + (1 if i > 3 else 0) for i, x in enumerate(xs)]
    bays(p, xs, z0, z1, 6, FOREST, WHITE, (1, 1, 0), front=60, lamp=7)
    for x in range(9, 92, 10):
        p.fill(x, over(x, 13) - 1, 12, x + 1, over(x, 13) + 3, 14, HULL_RED)       # chimneys
    # the side ranges, looking inward
    for side in (0, 1):
        a, b = (4, 22) if side == 0 else (76, 94)
        front = b if side == 0 else a
        back = a if side == 0 else b
        for x in range(a, b + 1):
            y = 9 + round(5 * (1 - abs(2 * (x - a) / (b - a) - 1)))
            p.fill(x, y, z1 + 8, x, y, zs - 2, DECK_GRAY)
            for z in (z1 + 8, zs - 2):
                p.fill(x, 0, z, x, y - 1, z, brick)
                p.fill(x, 0, z, x, 1, z, HULL_RED)
        p.floor(a, z1 + 8, b, zs - 2, SHOP_FLOOR)
        for x in (front, back):
            p.fill(x, 0, z1 + 8, x, 8, zs - 2, brick)
            p.fill(x, 0, z1 + 8, x, 1, zs - 2, HULL_RED)
            p.fill(x, 8, z1 + 8, x, 8, zs - 2, WHITE)
        for k in range(3):
            c = z1 + 15 + k * 11
            up = (k + side) % 3 != 1
            p.clear(front, 0, c - 3, front, 5, c + 3)
            p.fill(front, 6, c - 4, front, 6, c + 4, WHITE)
            for zz in (c - 4, c + 4):
                p.fill(front, 0, zz, front, 5, zz, WHITE)
            if not up:
                p.fill(front, 0, c - 3, front, 5, c + 3, FOREST)
                p.fill(front, 0, c - 3, front, 0, c + 3, HAZARD)
            else:
                p.fill(front, 5, c - 3, front, 5, c + 3, FOREST)
            bay(p, (a + b) // 2 + (-1 if side == 0 else 1) * 0, c - 4, turned=True)
            p.fill(min(front, 49), -1, c, max(front, 49), -1, c, YELLOW_X) if up else None
            p.words(str(9 + k + side * 4), front + (1.06 if side == 0 else -0.06), 6.0, c + 0.5, 270 if side == 0 else 90, 3)
            p.set((a + b) // 2, 8, c, LAMP)
            p.set((a + b) // 2, 9, c, girder('y'))
            p.put('hangar/tool_chest', back + (2 if side == 0 else -2), 0, c + 3, 270 if side == 0 else 90)
    # the gatehouse
    p.room(38, 0, zs, 60, 8, zs + 10, brick, 'cobblestone', DECK_GRAY)
    p.fill(38, 0, zs, 60, 1, zs + 10, HULL_RED)
    p.clear(39, 0, zs + 1, 59, 8, zs + 9)
    for z in (zs, zs + 10):
        for x in range(44, 55):
            h = 5 + round(2.4 * math.sqrt(max(0, 1 - ((x - 49) / 5.6) ** 2)))
            p.fill(x, 0, z, x, h, z, 'air')
        p.fill(43, 0, z, 43, 5, z, WHITE)
        p.fill(55, 0, z, 55, 5, z, WHITE)
    for x in (43, 55):
        p.fill(x, 0, zs + 1, x, 8, zs + 9, brick)
        p.door(x, 0, zs + 5, OFFICE_DOOR, 'east' if x == 43 else 'west')
    p.room(44, 10, zs + 1, 54, 19, zs + 9, brick, TEAK, WHITE)
    p.gable(44, zs + 1, 54, zs + 9, 20, 'acacia_planks', 'z', 1, brick)
    for dx in range(-3, 4):                                            # the clock
        for dy in range(-3, 4):
            if dx * dx + dy * dy < 11:
                p.set(49 + dx, 15 + dy, zs + 9, WHITE_PAINT if dx * dx + dy * dy < 7 else 'gold_block')
    p.fill(49, 15, zs + 9, 49, 16, zs + 9, BLACK)
    p.set(50, 15, zs + 9, BLACK)
    for a, b in ((5, 37), (61, 93)):                                   # walls to both sides
        p.fill(a, 0, zs + 5, b, 3, zs + 5, brick)
        p.fill(a, 4, zs + 5, b, 4, zs + 5, WHITE)
    p.fill(5, 0, zs - 2, 5, 3, zs + 5, brick)
    p.fill(93, 0, zs - 2, 93, 3, zs + 5, brick)
    p.fill(49, -1, 60, 49, -1, 90, YELLOW_Z)
    return p


def wave_garage(base):
    """Eight bays under one long roof that rolls like a wave from end to end, with glass between roof and gates. After the newest French armoured barracks."""
    n = 8
    p = lot(base, n * 10 + 13, 55)
    apron(p, CONCRETE)
    x0, x1, z0, z1 = 6, 6 + n * 10, 8, 30

    def wave(x, z):
        return 4.5 + 3.2 * math.sin((x - x0) / (x1 - x0) * 4 * math.pi) - (z1 - z) * 0.12
    hall(p, x0, z0, x1, z1, 7, wall=WHITE, base=PRECAST, top=DOCK_WOOD, floor=EPOXY, trim=None, ribs=60, lamps=0, shape=wave)
    for x in range(x0 + 1, x1):
        for y in range(8, 18):
            if p.get(x, y, z1) == WHITE:
                p.set(x, y, z1, CURTAIN_GLASS if (x - x0) % 5 else WHITE)
        for k in (1, 2, 3):                                            # the roof reaches out over the gates
            y = 8 + round(wave(x, z1))
            p.set(x, y, z1 + k, DOCK_WOOD)
    bays(p, [x0 + 5 + i * 10 for i in range(n)], z0 + 2, z1, 6, HAZE, WHITE, (1, 1, 1, 0), 'roll', None, lamp=7, colour='blue')
    for i in range(1, n):
        x = x0 + i * 10
        p.fill(x, 0, z0 + 1, x, 6, z0 + 4, PRECAST)
        p.fill(x, 0, z1 - 1, x, 7, z1 - 1, PRECAST)
    for i, x in enumerate((x0 - 4, x0 - 3, x0 - 2)):
        p.fill(x, 0, z1 - 6, x, 14, z1 - 6, (RED_PAINT, WHITE_PAINT, BLUE_PAINT)[i])
    p.fill(0, -1, 46, p.wide - 1, -1, 46, YELLOW_X)
    return p


def shade_yard(base):
    """Fourteen open bays under white sails on slanted masts, for tanks that must be ready in an hour in the desert. After the tank yards of the Negev."""
    p = lot(base, 95, 71)
    p.floor(0, 0, 94, 70, SAND)
    p.floor(4, 26, 90, 44, CONCRETE)
    for row, z0 in ((0, 6), (1, 48)):
        for i in range(7):
            c = 11 + i * 12
            p.floor(c - 5, z0, c + 5, z0 + 16, CONCRETE)
            bay(p, c, z0 + 1)
            for x in range(c - 6, c + 7):                              # a sail: high at two corners, low at the others
                for z in range(z0 - 1, z0 + 18):
                    u, v = (x - c) / 6, (z - z0 - 8) / 9
                    p.set(x, 7 + round(2.2 * u * v * (1 if i % 2 else -1)), z, WHITE_PAINT if (x + z) % 7 else TAN)
            for x in (c - 6, c + 6):
                for z in (z0 - 1, z0 + 17):
                    u, v = (x - c) / 6, (z - z0 - 8) / 9
                    p.fill(x, 0, z, x, 9 + round(2.2 * u * v * (1 if i % 2 else -1)), z, girder('y'))
            p.set(c, 6, z0 + 8, LAMP)
            p.words(str(row * 7 + i + 1), c + 0.5, 5.4, z0 + 17.6 if row == 0 else z0 - 0.6, 0 if row == 0 else 180, 3, 'black')
            p.fill(c, -1, z0 + 9 if row == 0 else 35, c, -1, 35 if row == 0 else z0 + 8, YELLOW_Z)
            if i % 2:
                p.put('cargo/ammo_stack', c + 4, 0, z0 + (1 if row == 0 else 15), 0)
            else:
                p.put('cargo/water_trailer' if i == 2 else 'cargo/drums_olive', c - 4, 0, z0 + (1 if row == 0 else 15), 0)
    p.fill(4, -1, 35, 90, -1, 35, YELLOW_X)
    for x in (2, 92):
        p.fill(x, 0, 4, x, 2, 24, HESCO)
        p.fill(x, 0, 46, x, 2, 66, HESCO)
    return p


def hanok_garage(base):
    """Six bays under a black tiled roof with corners that sweep up, red posts and green beams: a tank garage built like a palace gate. Our own design for a Korean base."""
    p = lot(base, 83, 57)
    p.floor(0, 0, 82, 56, 'polished_andesite')
    x0, x1, z0, z1 = 9, 73, 8, 30
    c = 41
    hall(p, x0, z0, x1, z1, 8, 'long', 8, WHITE, 'cobblestone', DECK_GRAY, SHOP_FLOOR, trim=FOREST, ribs=60, lamps=0)
    for z in range(z0 - 4, z1 + 5):                                    # the eaves, lifted at the ends
        for x in range(x0 - 5, x1 + 6):
            out = max(z0 - z, z - z1, 0)
            side = max(x0 - x, x - x1, 0)
            if out or side:
                lift = max(0, (abs(x - c) - 24) / 13) ** 2 * 4
                v = 1 - abs(2 * (min(max(z, z0), z1) - z0) / (z1 - z0) - 1)
                y = round(9 + 8 * v * (side > 0) - out * 0.35 + lift * (0.4 + 0.6 * (1 - v)))
                p.set(x, y, z, DECK_GRAY)
                if side == 0 and out in (1, 2):
                    p.set(x, y - 1, z, FOREST if x % 3 else RED_PAINT)
    p.fill(x0 - 4, 18, 19, x1 + 4, 18, 19, BLACK)
    for x in (x0 - 4, x1 + 4):
        p.fill(x, 18, 19, x, 20, 19, BLACK)
    xs = [x0 + 7 + i * 10 for i in range(6)]
    bays(p, xs, z0 + 2, z1, 6, FOREST, RED_PAINT, (1, 0, 1), 'roll', None, lamp=7, colour='yellow')
    for x in [x0 + 2 + i * 10 for i in range(7)]:
        p.fill(x, 0, z1 + 2, x, 7, z1 + 2, RED_PAINT)
        p.set(x, 0, z1 + 2, 'cobblestone')
        p.set(x, 8, z1 + 2, FOREST)
    for x in (4, 78):
        p.tree(x, 44, 0, 6)
        p.set(x, 0, 38, 'cobblestone')
        p.set(x, 1, 38, 'copper_lantern[hanging=false]')
    return p


def snow_country_garage(base):
    """Six bays under three steep roofs that touch the ground, so four meters of snow slide straight off. After Hokkaido, Japan, where most of the country's tanks are kept."""
    p = lot(base, 85, 55)
    p.floor(0, 0, 84, 54, 'snow_block')
    p.floor(4, 32, 80, 54, CONCRETE)
    for i in range(3):
        x0 = 3 + i * 27
        x1 = x0 + 24
        c = x0 + 12
        z0, z1 = 8, 31
        p.floor(x0, z0, x1, z1, SHOP_FLOOR)
        for x in range(x0, x1 + 1):
            t = 12 - abs(x - c)
            y = round(t * 1.45)
            y2 = max(0, round((t - 1) * 1.45))
            for z in range(z0, z1 + 1):
                p.fill(x, y2 if t else 0, z, x, y, z, BLUE_PAINT if (z - z0) % 8 else HAZE)
            if 1 < t < 7:
                for z in range(z0 + 1, z1):
                    if (x * 7 + z * 3) % 5:
                        p.set(x, y + 1, z, 'snow[layers=3]')
            for z in (z0, z1 - 1):                                     # ends set back a little
                p.fill(x, 0, z, x, max(0, y - 1), z, WHITE if t > 1 else HAZE)
        for x in range(c - 4, c + 5):                                  # windows high in the gable
            for y in range(9, 14):
                if abs(x - c) < 13 - y:
                    p.set(x, y, z1 - 1, CURTAIN_GLASS if (x - c) % 3 and y != 11 else WHITE)
        for k, s in enumerate((-1, 1)):
            m = c + s * c + s * 4
            del m
        # one wide gate for two bays: the roof leaves 17 clear at the floor
        p.clear(c - 8, 0, z1 - 1, c + 8, 5, z1 - 1)
        for x in range(c - 9, c + 10):
            p.set(x, 6 if abs(x - c) < 8 else 5, z1 - 1, ORANGE_PAINT)
        for x in (c - 8, c + 8):
            p.fill(x, 0, z1 - 1, x, 5, z1 - 1, ORANGE_PAINT)
        p.fill(c, 0, z1 - 1, c, 5, z1 - 1, ORANGE_PAINT)
        if i == 1:
            p.fill(c + 1, 0, z1 - 1, c + 7, 5, z1 - 1, HAZE)
            p.fill(c + 1, 0, z1 - 1, c + 7, 0, z1 - 1, HAZARD)
        for s in (-1, 1):
            bay(p, c + s * 4, z0 + 5)
            p.fill(c + s * 4, -1, z1 - 4, c + s * 4, -1, 54, YELLOW_Z)
            p.set(c + s * 3, 11, z0 + 9, LAMP)
            p.set(c + s * 3, 12, z0 + 9, girder('y'))
        for z in range(z0 + 6, z1 - 2, 6):                             # collar beams
            p.fill(c - 5, 10, z, c + 5, 10, z, girder('x'))
        bench(p, c - 3, z0 + 1)
        p.put('hangar/power_cart', c + 4, 0, z0 + 2, 0)
        p.words(f'{i * 2 + 1}  {i * 2 + 2}', c + 0.5, 6.9, z1 + 0.06, 0, 4, 'black')
    return p


def dome_garages(base):
    """Nine white domes in a square, three tanks deep, cool inside without any machines, joined by arches. Our own design for a base on the Gulf."""
    p = lot(base, 75, 85)
    p.floor(0, 0, 74, 84, SAND)
    p.floor(3, 61, 71, 84, CONCRETE)
    size = 22
    for i in range(3):
        for k in range(3):
            x0, z0 = 4 + i * size, 6 + k * 18
            cx, cz = x0 + 11, z0 + 9
            p.floor(x0, z0, x0 + size, z0 + 18, TILE)
            p.fill(x0, 8, z0, x0 + size, 8, z0 + 18, WHITE)
            for x in range(x0, x0 + size + 1):
                for z in range(z0, z0 + 19):
                    q = 1 - ((x - cx) / 9.5) ** 2 - ((z - cz) / 8.5) ** 2
                    if q > 0:
                        y = 8 + round(7.5 * math.sqrt(q))
                        low = min(8 + round(7.5 * math.sqrt(max(0, 1 - ((x + dx - cx) / 9.5) ** 2 - ((z + dz - cz) / 8.5) ** 2))) for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)))
                        p.fill(x, 8, z, x, max(8, y - 1), z, 'air')
                        p.fill(x, min(y, low + 1), z, x, y, z, WHITE)
            p.set(cx, 16, cz, 'gold_block')
            p.set(cx, 14, cz, LAMP)
            for x in (x0, x0 + size):                                  # corner piers
                for z in (z0, z0 + 18):
                    p.fill(max(0, x - 1), 0, max(0, z - 1), x + 1, 8, z + 1, WHITE)
    for i in range(4):                                                 # arches between the piers
        x = 4 + i * size
        for k in range(3):
            z0 = 6 + k * 18
            for z in range(z0 + 2, z0 + 17):
                h = 4 + round(3 * math.sqrt(max(0, 1 - ((z - z0 - 9) / 7.6) ** 2)))
                p.fill(x, h + 1, z, x, 8, z, WHITE)
                if i in (0, 3):
                    p.fill(x, 0, z, x, 1, z, WHITE)
                    if z % 2:
                        p.fill(x, 2, z, x, h, z, STUCCO)
    for k in range(4):
        z = 6 + k * 18
        for i in range(3):
            x0 = 4 + i * size
            for x in range(x0 + 2, x0 + size - 1):
                h = 5 + round(2.4 * math.sqrt(max(0, 1 - ((x - x0 - 11) / 9.6) ** 2)))
                p.fill(x, h + 1, z, x, 8, z, WHITE)
                if k == 0:
                    p.fill(x, 0, z, x, h, z, WHITE)
                    if (x - x0) % 4 == 1:
                        p.fill(x, 3, z, x, 5, z, STUCCO)
    p.walls(3, 9, 5, 71, 9, 61, WHITE)
    for i in range(3):
        for s in (-1, 1):
            c = 15 + i * size + s * 5
            for k in range(3):
                bay(p, c, 8 + k * 18)
            p.fill(c, -1, 56, c, -1, 84, YELLOW_Z)
        p.put('cargo/drums_olive', 15 + i * size, 0, 8, 0)
        p.put('hangar/tool_chest', 15 + i * size, 0, 28, 90)
    for x in (12, 37, 62):
        p.put('base/street_light', x, 0, 74, 0)
    return p


def red_barns(base):
    """Two red timber barns with white corners, four bays each, on stone feet, with a heated crew cabin between them. After northern Sweden, where the armour of the Boden garrison sleeps."""
    p = lot(base, 111, 57)
    p.floor(0, 0, 110, 56, GRASS)
    p.floor(4, 33, 106, 56, CONCRETE)
    red = HULL_RED
    for i, x0 in enumerate((5, 63)):
        x1 = x0 + 42
        z0, z1 = 9, 32
        over = hall(p, x0, z0, x1, z1, 8, 'long', 8, red, 'cobblestone', DECK_GRAY, SHOP_FLOOR, trim=WHITE, ribs=60, lamps=0, foot=1)
        for x in (x0, x1):
            for z in (z0, z1):
                p.fill(x, 1, z, x, 8, z, WHITE)
        for x in (x0, x1):                                             # white frames round windows in the gables
            for z in (z0 + 7, z0 + 15):
                p.fill(x, 3, z - 1, x, 6, z + 2, WHITE)
                p.fill(x, 4, z, x, 5, z + 1, CURTAIN_GLASS)
            p.fill(x, 11, z0 + 10, x, 13, z0 + 13, WHITE)
            p.fill(x, 12, z0 + 11, x, 12, z0 + 12, CURTAIN_GLASS)
        bays(p, [x0 + 6 + k * 10 for k in range(4)], z0 + 2, z1, 6, WHITE, WHITE, (1, 1, 0) if i else (0, 1, 1), 'roll', CURTAIN_GLASS, first=1 + i * 4, lamp=7)
        p.fill(x0 + 20, over(x0 + 20, 20), 19, x0 + 22, over(x0 + 20, 20) + 3, 21, red)          # a small ventilation turret
        p.fill(x0 + 19, over(x0 + 20, 20) + 4, 18, x0 + 23, over(x0 + 20, 20) + 4, 22, DECK_GRAY)
        p.set(x0 + 21, over(x0 + 20, 20) + 5, 20, 'gold_block')
    p.room(49, 0, 14, 61, 4, 26, red, LINO)
    p.fill(49, 0, 14, 61, 0, 26, 'cobblestone')
    p.clear(50, 0, 15, 60, 4, 25)
    p.gable(49, 14, 61, 26, 5, 'acacia_planks', 'z', 1, red)
    for x in (51, 57):
        p.fill(x, 1, 26, x + 2, 2, 26, CURTAIN_GLASS)
    p.door(55, 0, 26, OFFICE_DOOR, 'south')
    p.put('office/bench', 52, 0, 17, 0)
    p.put('office/map_table', 57, 0, 18, 0)
    p.set(55, 4, 20, 'copper_lantern[hanging=true]')
    for x, z in ((3, 4), (30, 4), (52, 6), (80, 4), (107, 5)):
        p.fill(x, 0, z, x, 5, z, 'birch_log[axis=y]')
        for y, r in ((5, 2), (6, 2), (7, 1), (8, 1)):
            p.disc(x, z, r, y, LEAVES)
        p.fill(x, 0, z, x, 5, z, 'birch_log[axis=y]')
    return p


def viaduct_garages(base):
    """A railway runs over nine brick arches, and under each arch stands a tank behind an iron gate. Our own design, after the workshops under London's railways."""
    n = 9
    p = lot(base, n * 11 + 5, 49)
    p.floor(0, 0, p.wide - 1, 48, 'cobblestone')
    z0, z1 = 7, 27
    brick = 'cracked_stone_bricks'
    x1 = 2 + n * 11
    p.floor(2, z0, x1, z1, SHOP_FLOOR)
    for i in range(n + 1):
        x = 2 + i * 11
        p.fill(x, 0, z0, x, 13, z1, brick)
        for z in (z0 - 1, z1 + 1):
            p.fill(x, 0, z, x, 11, z, HULL_RED)
            p.set(x, 12, z, WHITE)
    for i in range(n):
        x0 = 2 + i * 11
        c = x0 + 5.5
        for x in range(x0 + 1, x0 + 11):
            h = 4.6 + 4.6 * math.sqrt(max(0, 1 - ((x - c) / 5.3) ** 2))
            p.fill(x, round(h), z0, x, 13, z1, brick)
            for z in (z0, z1):
                p.set(x, round(h), z, WHITE if x % 2 else HULL_RED)
        for x in range(x0 + 1, x0 + 11):                               # the back wall, with a half-round window
            for y in range(0, 10):
                if p.get(x, y, z0) == 'air':
                    p.set(x, y, z0, brick if y < 5 else CURTAIN_GLASS if (x - x0) % 3 else BLACK)
        up = i % 4 != 2
        for x in range(x0 + 1, x0 + 11):                               # an iron fan over the gate
            for y in range(6, 10):
                if p.get(x, y, z1) == 'air':
                    p.set(x, y, z1, GUARD)
        if not up:
            p.fill(x0 + 1, 0, z1, x0 + 10, 5, z1, FOREST)
            p.fill(x0 + 1, 0, z1, x0 + 10, 0, z1, HAZARD)
            p.door(x0 + 8, 0, z1, FIRE_DOOR, 'south')
        else:
            p.fill(x0 + 1, 5, z1, x0 + 10, 5, z1, FOREST)
        bay(p, x0 + 5, z0 + 3)
        p.fill(x0 + 5, -1, z1 - 4, x0 + 5, -1, 48, YELLOW_Z)
        p.set(x0 + 5, 8, z0 + 9, LAMP)
        p.words(str(i + 1), x0 + 6, 11.0, z1 + 1.06, 0, 3)
        if i % 2:
            bench(p, x0 + 4, z0 + 1)
        else:
            p.put('cargo/drums_olive', x0 + 3, 0, z0 + 1, 0)
    p.fill(2, 13, z0 - 1, x1, 13, z1 + 1, brick)                       # the railway on top
    p.fill(2, 13, z0 + 1, x1, 13, z1 - 1, 'cobblestone')
    for z in (z0 - 1, z1 + 1):
        p.fill(2, 14, z, x1, 14, z, HULL_RED)
        p.fill(2, 15, z, x1, 15, z, WHITE)
    for zc in (12, 22):
        for x in range(2, x1 + 1, 2):
            p.fill(x, 13, zc - 2, x, 13, zc + 2, DOCK_WOOD)
        for z in (zc - 1, zc + 1):
            p.fill(2, 13, z, x1, 13, z, girder('x'))
    for x in range(12, x1, 22):                                        # signal masts
        p.fill(x, 14, 17, x, 20, 17, girder('y'))
        p.set(x, 21, 17, GREEN_LAMP if x % 4 else RED_LAMP)
    # a stair up to the line, at the east end
    p.fill(x1 + 1, 0, z0, x1 + 1, 14, z0, 'air')
    return p


def tank_tower(base):
    """A glass tower that parks sixteen tanks, two to a floor on eight floors, round a lift in the middle. Our own design, after the car towers of Wolfsburg, Germany."""
    p = lot(base, 51, 55)
    p.floor(0, 0, 50, 54, CONCRETE)
    x0, x1, z0, z1 = 7, 43, 9, 29
    c = 25
    floors, step = 8, 6
    top = floors * step
    p.floor(x0, z0, x1, z1, EPOXY)
    p.walls(x0, 0, z0, x1, top, z1, CURTAIN_GLASS)
    for k in range(floors + 1):
        y = k * step - 1
        if k:
            p.floor(x0, z0, x1, z1, PRECAST, y)
            p.clear(c - 5, y, z0 + 1, c + 5, y, z1 - 1)                # the shaft
        p.frame(x0, z0, x1, z1, y, ORANGE_PAINT if k in (0, floors) else WHITE)
        if k < floors:
            for s in (-1, 1):
                m = c + s * 12
                bay(p, m, z0 + 3, y)
                p.set(m, y + step - 1, z0 + 7, LAMP)
                p.words(str(k * 2 + (1 if s < 0 else 2)), m + 0.5, y + 3, z0 + 1.06, 0, 4, 'yellow')
                for z in range(z0 + 1, z1):                            # a rail at the shaft, open where the tank drives off
                    if k and not z0 + 4 < z < z0 + 16:
                        p.set(c + s * 6, y + 1, z, YELLOW_RAIL)
    for x in (x0, c - 6, c + 6, x1):
        for z in (z0, z1):
            p.fill(x, 0, z, x, top, z, WHITE)
    for x in (c - 5, c + 5):                                           # guide rails and the lift, at the ground
        for z in (z0 + 1, z1 - 1):
            p.fill(x, 0, z, x, top + 2, z, girder('y'))
    p.floor(c - 4, z0 + 2, c + 4, z1 - 2, PLATE)
    p.frame(c - 4, z0 + 2, c + 4, z1 - 2, -1, HAZARD)
    p.room(c - 7, top, z0 + 3, c + 7, top + 5, z1 - 3, HAZE, PLATE, ORANGE_PAINT)   # the winches
    p.fill(c - 5, top + 2, z1 - 3, c + 5, top + 3, z1 - 3, LOUVERS)
    p.clear(c - 5, 0, z1, c + 5, 5, z1)
    p.fill(c - 6, 6, z1, c + 6, 7, z1, ORANGE_PAINT)
    p.words('P', c + 0.5, top - 5.5, z1 + 1.06, 0, 14, 'white')
    p.fill(c, -1, z0 + 6, c, -1, 54, YELLOW_Z)
    # a stair behind: ladders from floor to floor
    p.fill(x0 + 2, 0, z0 + 1, x0 + 2, top, z0 + 1, 'ladder[facing=south]')
    p.fill(x0 + 2, 0, z0, x0 + 2, top, z0, WHITE)
    p.door(c - 7, top, z0 + 10, FIRE_DOOR, 'west')
    p.fill(x1 - 2, 0, z0 + 1, x1 - 2, top - 1, z0 + 1, 'ladder[facing=south]')
    p.fill(x1 - 2, 0, z0, x1 - 2, top - 1, z0, WHITE)
    p.room(x1 + 1, 0, z1 - 6, x1 + 6, 3, z1 + 1, PANEL, LINO, ORANGE_PAINT)
    p.fill(x1 + 2, 1, z1 + 1, x1 + 3, 2, z1 + 1, CURTAIN_GLASS)
    p.door(x1 + 5, 0, z1 + 1, OFFICE_DOOR, 'south')
    p.put('office/desk_ops', x1 + 3, 0, z1 - 1, 180)
    lawn(p, 2, 40, 14, 50, ((6, 45), (11, 45)))
    lawn(p, 36, 40, 48, 50, ((40, 45), (45, 45)))
    return p


def round_museum(base):
    """A round hall for twelve tanks standing like the hours on a clock, under a shallow glass dome, with a gallery all round to look down from. Our own design for a tank museum."""
    p = lot(base, 97, 105)
    p.floor(0, 0, 96, 104, GRASS)
    c, z = 48, 46
    p.floor(40, 86, 56, 104, TILE)
    r = 42
    p.disc(c, z, r, -1, WHITE)
    p.disc(c, z, 26, -1, TILE)
    p.disc(c, z, 10, -1, 'gold_block', 9)
    for x in range(c - r, c + r + 1):
        for zz in range(z - r, z + r + 1):
            d = math.hypot(x - c, zz - z)
            if d >= r + 0.5:
                continue
            y = 12 + round(9 * math.sqrt(max(0, 1 - (d / (r + 0.5)) ** 2)))
            low = 12 + round(9 * math.sqrt(max(0, 1 - ((d + 1) / (r + 0.5)) ** 2)))
            a = math.degrees(math.atan2(zz - z, x - c)) % 30
            rib = min(a, 30 - a) * math.pi / 180 * d < 0.8 or round(d) % 14 == 0
            p.fill(x, min(y, low + 1) if d < r - 0.6 else 12, zz, x, y, zz, WHITE if rib or d < 3 else CURTAIN_GLASS if d < r - 6 else HAZE)
            if d >= r - 0.6:
                p.fill(x, 0, zz, x, 11, zz, TEAK if a % 5 < 2.5 else DOCK_WOOD)
                p.fill(x, 9, zz, x, 10, zz, CURTAIN_GLASS)
            elif d >= r - 7:                                           # the gallery
                p.set(x, 5, zz, WHITE)
                if d < r - 6:
                    p.set(x, 6, zz, HANDRAIL)
    for k in range(12):                                                # the places, at the hours
        t = math.radians(k * 30 + 15)
        x, zz = c + round(26 * math.cos(t)), z + round(26 * math.sin(t))
        long_x = abs(math.cos(t)) > abs(math.sin(t))
        w, l = (15, 9) if long_x else (9, 15)
        if k in (2, 3):
            continue                                                   # the way in
        for dx in range(-(w // 2), w // 2 + 1):
            for dz in range(-(l // 2), l // 2 + 1):
                if abs(dx) == w // 2 or abs(dz) == l // 2:
                    p.set(x + dx, -1, zz + dz, BLACK)
        p.set(x, -1, zz, PANEL_LAMP)
        sx, sz = c + round(17 * math.cos(t)), z + round(17 * math.sin(t))
        p.put('base/road_sign', sx, 0, sz, (math.degrees(math.atan2(-(c - sx), z - sz))) % 360)
        lx, lz = c + round(33 * math.cos(t)), z + round(33 * math.sin(t))
        p.set(lx, 4, lz, LAMP) if math.hypot(lx - c, lz - z) > r - 7 else None
    for t in range(0, 360, 30):                                        # columns under the gallery's edge
        x, zz = c + round((r - 7.4) * math.cos(math.radians(t))), z + round((r - 7.4) * math.sin(math.radians(t)))
        p.fill(x, 0, zz, x, 5, zz, WHITE)
    for s in (-1, 1):                                                  # two stairs up to the gallery beside the way in
        for i in range(6):
            x = c + s * (13 + i)
            for w in range(3):
                zz = z + 32 - w
                p.fill(x, 0, zz, x, i - 1, zz, WHITE) if i else None
                p.set(x, i, zz, stair(PLATE, 'east' if s > 0 else 'west'))
                p.clear(x, i + 1, zz, x, i + 3, zz)
        for w in range(3):
            p.fill(min(c + s * 19, c + s * 21), 5, z + 30 + w, max(c + s * 19, c + s * 21), 5, z + 30 + w, WHITE)
            p.clear(min(c + s * 19, c + s * 21), 6, z + 30 + w, max(c + s * 19, c + s * 21), 8, z + 30 + w)
    p.room(c - 9, 0, z + 38, c + 9, 8, z + 50, CURTAIN_GLASS, TILE, WHITE)          # the entrance
    for x in range(c - 9, c + 10, 6):
        p.fill(x, 0, z + 50, x, 8, z + 50, WHITE)
    p.clear(c - 8, 0, z + 38, c + 8, 7, z + 43)
    for x in range(c - 8, c + 9):
        for zz in range(z + 36, z + 44):
            if math.hypot(x - c, zz - z) >= r - 7:
                p.clear(x, 0, zz, x, 4, zz)
                p.set(x, 5, zz, WHITE)
    p.fill(c - 2, 0, z + 50, c + 2, 3, z + 50, WHITE)
    p.clear(c - 1, 0, z + 50, c + 1, 2, z + 50)
    p.words('TANK MUSEUM', c + 0.5, 9.4, z + 51.06 - 0.0, 0, 5, 'black')
    for x in (c - 5, c + 5):
        p.set(x, 8, z + 46, LAMP)
        p.put('office/bench', x, 0, z + 47, 0)
    for x, zz in ((8, 92), (20, 96), (30, 92), (66, 92), (76, 96), (88, 92)):
        p.tree(x, zz, 0, 6)
    return p


def modern_ural_line(base):
    """A bright new assembly hall of 41 × 99 with a red front, two rows of six tanks moving toward the door, and a rail track beside it. After the tank works at Nizhny Tagil."""
    p = lot(base, 79, 123)
    p.floor(0, 0, 78, 122, CONCRETE)
    x0, x1, z0, z1 = 5, 47, 6, 106
    c = 26
    hall(p, x0, z0, x1, z1, 14, 'mansard', 4, LIGHT_GRAY, NAVY, HAZE, 'white_concrete', trim=RED_PAINT, ribs=12, sky=12, band=HANGAR_GLASS, band_y=(5, 11), gap=4)
    for x in range(x0, x1 + 1):                                        # the front, stepping up in red
        for y in range(2, 20):
            if p.get(x, y, z1) in (LIGHT_GRAY, HANGAR_GLASS, RED_PAINT, NAVY):
                p.set(x, y, z1, RED_PAINT if (x - x0 + y) % 14 < 9 else WHITE_PAINT)
    for s in (-1, 1):
        m = c + s * 10
        gate(p, m - 4, m + 4, z1, 7, 'roll', LIGHT_GRAY, 1, 9, None, HAZE)
        for k in range(6):
            bay(p, m, z0 + 3 + k * 16)
            p.put(('hangar/hoist', 'hangar/tool_chest', 'hangar/engine_stand')[k % 3], m + s * 7, 0, z0 + 9 + k * 16, 90 if s > 0 else 270)
        p.fill(m - 2, -1, z0 + 2, m - 2, -1, z1 + 4, girder('z'))
        p.fill(m + 2, -1, z0 + 2, m + 2, -1, z1 + 4, girder('z'))
        p.fill(m, -1, z1 + 1, m, -1, 122, YELLOW_Z)
    star(p, c, 9, z1 + 1, 3, YELLOW_PAINT)
    p.words('УРАЛ', c + 0.5, 17.0, z1 + 1.06, 0, 5)
    crane(p, x0 + 1, x1 - 1, z0 + 28, 12, c - 10)
    crane(p, x0 + 1, x1 - 1, z0 + 74, 12, c + 10)
    for z in range(0, 123, 2):                                         # the railway that takes them away
        p.fill(58, -1, z, 62, -1, z, DOCK_WOOD)
    for x in (59, 61):
        p.fill(x, -1, 0, x, -1, 122, girder('z'))
    p.fill(50, 0, 10, 55, 1, 96, CONCRETE)                             # a loading platform
    p.fill(55, 2, 10, 55, 2, 96, 'air')
    p.fill(55, 1, 10, 55, 1, 96, HAZARD)
    for i in range(4):
        p.fill(50, 0, 97 + i, 55, max(0, 1 - i // 2), 97 + i, CONCRETE) if i < 4 and 1 - i // 2 >= 0 else None
    p.fill(50, 1, 97, 55, 1, 98, 'air')
    p.fill(50, 1, 97, 55, 1, 97, stair(PLATE, 'north'))
    p.fill(50, 0, 98, 55, 0, 98, stair(PLATE, 'north'))
    p.clear(50, 0, 99, 55, 1, 101)
    for z in range(16, 96, 20):
        p.fill(66, 0, z, 67, 11, z + 1, YELLOW_PAINT)
        p.fill(52, 0, z, 52, 11, z, 'air')
    for x in (52, 67):                                                 # a gantry over the track
        for z in (40, 48):
            p.fill(x, 0 if x == 67 else 2, z, x, 13, z, YELLOW_PAINT)
        p.fill(x, 13, 40, x, 13, 48, YELLOW_PAINT)
    for z in range(16, 96, 20):
        if z != 36:
            p.fill(66, 0, z, 67, 11, z + 1, 'air')
        else:
            p.fill(66, 0, z, 67, 11, z + 1, 'air')
    p.fill(52, 14, 43, 67, 15, 45, YELLOW_PAINT)
    p.fill(59, 9, 44, 59, 13, 44, 'copper_chain[axis=y]')
    p.set(59, 8, 44, HAZARD)
    lawn(p, 71, 4, 76, 118, [(74, z, 6) for z in range(10, 116, 12)])
    return p


def timber_museum(base):
    """Two long sheds with curved roofs and walls of silver timber where a museum keeps the tanks it is still repairing, one glazed at the end. After the conservation center at Bovington, England."""
    p = lot(base, 81, 79)
    p.floor(0, 0, 80, 78, GRASS)
    p.floor(4, 56, 76, 78, CONCRETE)
    for i, x0 in enumerate((6, 43)):
        x1 = x0 + 32
        z0, z1 = 7 + (1 - i) * 4, 55
        c = (x0 + x1) // 2
        hall(p, x0, z0, x1, z1, 8, 'east' if i == 0 else 'west', 5, DOCK_WOOD, PRECAST, HAZE, CONCRETE, trim=None, ribs=9, sky=9, lamps=11)
        for z in range(z0, z1 + 1, 2):
            for x in (x0, x1):
                for y in range(2, 9):
                    if p.get(x, y, z) == DOCK_WOOD:
                        p.set(x, y, z, TEAK)
        for x in range(x0, x1 + 1):
            for y in range(1, 15):
                if p.get(x, y, z1) == DOCK_WOOD or p.get(x, y, z1) == PRECAST:
                    p.set(x, y, z1, CURTAIN_GLASS if i and (x - x0) % 4 and y % 5 else TEAK if (x - x0) % 2 else DOCK_WOOD) if not i else p.set(x, y, z1, HAZE if (x - x0) % 4 == 0 or y % 5 == 0 else CURTAIN_GLASS)
        for k in (-1, 1):
            m = c + k * 8
            gate(p, m - 3, m + 3, z1, 6, 'roll', HAZE, 1 if (k > 0) == bool(i) else 0, 7, HANGAR_GLASS, HAZE)
            for q in range(2):
                bay(p, m, z0 + 5 + q * 19)
            p.fill(m, -1, z1 - 5, m, -1, 78, YELLOW_Z)
        p.fill(c, 3, z0 + 1, c, 3, z1 - 8, GRATE)                      # a walkway for visitors down the middle
        p.fill(c - 1, 3, z0 + 1, c + 1, 3, z1 - 8, GRATE)
        for x in (c - 1, c + 1):
            p.fill(x, 4, z0 + 1, x, 4, z1 - 8, HANDRAIL)
            for z in range(z0 + 1, z1 - 7, 9):
                p.fill(x, 0, z, x, 2, z, girder('y'))
        for k in range(4):
            p.fill(c, k, z1 - 7 + (3 - k), c, k, z1 - 7 + (3 - k), stair(PLATE, 'north'))
        p.put('hangar/tool_chest', x0 + 3, 0, z0 + 6, 270)
        p.put('hangar/engine_stand', x1 - 4, 0, z0 + 28, 90)
        p.put('hangar/hoist', x0 + 4, 0, z0 + 30, 270)
        p.door(c, 0, z1, OFFICE_DOOR, 'south')
        p.fill(c - 1, 0, z1, c - 1, 2, z1, HAZE)
        p.fill(c + 1, 0, z1, c + 1, 2, z1, HAZE)
        p.set(c, 2, z1, HAZE)
    p.words('CONSERVATION', 59.5, 9.8, 56.06, 0, 4)
    return p


def simulator_center(base):
    """A training center: a cube of orange glass with four tank simulators on legs that move, a briefing hall, and six bays for the real thing. After the gunnery schools of today's armies."""
    p = lot(base, 101, 65)
    p.floor(0, 0, 100, 64, CONCRETE)
    x0, x1, z0, z1 = 5, 65, 10, 32
    hall(p, x0, z0, x1, z1, 8, 'flat', 0, HAZE, PRECAST, LIGHT_GRAY, SHOP_FLOOR, trim=ORANGE_PAINT, parapet=True, ribs=60, lamps=0)
    bays(p, [x0 + 5 + i * 10 for i in range(6)], z0 + 2, z1, 6, ORANGE_PAINT, HAZE, (1, 0, 1), lamp=7)
    a, b, y1 = 66, 96, 17
    p.room(a, 0, 6, b, y1, 40, 'orange_stained_glass', TILE, WHITE)
    for x in range(a, b + 1, 5):
        for z in (6, 40):
            p.fill(x, 0, z, x, y1, z, WHITE)
    for z in range(6, 41, 5):
        for x in (a, b):
            p.fill(x, 0, z, x, y1, z, WHITE)
    for y in (8, 13):
        p.frame(a, 6, b, 40, y, WHITE)
    p.fill(a, 0, 6, a, 8, 32, HAZE)
    p.floor(a + 1, 24, b - 1, 39, WHITE, 8)                            # an upper floor over the entrance
    p.fill(a + 1, 9, 24, b - 1, 9, 24, HANDRAIL)
    for i in range(4):                                                 # the simulators: white boxes on six legs each
        x = a + 5 + (i % 2) * 15
        z = 9 + (i // 2) * 7
        p.room(x, 3, z, x + 6, 5, z + 4, WHITE_PAINT, PLATE, WHITE_PAINT)
        for dx in (0, 3, 6):
            for dz in (0, 4):
                p.fill(x + dx, 0, z + dz, x + dx, 1, z + dz, girder('y'))
        p.fill(x + 7, 0, z + 2, x + 7, 2, z + 2, 'ladder[facing=east]')
        p.fill(x + 6, 0, z + 2, x + 6, 2, z + 2, girder('y'))
        p.fill(x + 6, 3, z + 2, x + 6, 4, z + 2, 'air')
        p.fill(x + 7, 2, z + 2, x + 7, 2, z + 2, 'ladder[facing=east]')
        p.set(x + 3, 5, z + 2, LAMP)
        p.set(x + 1, 3, z + 2, 'target')
    for i in range(9):
        p.fill(b - 4, i, 25 + i, b - 2, i, 25 + i, stair(PLATE, 'south'))
        p.clear(b - 4, 8 if i > 3 else 9, 25 + i, b - 2, 11, 25 + i) if i < 8 else None
    for x in range(a + 4, b - 8, 4):
        for z in (29, 32, 35):
            p.put('hangar/ready_room_chair', x, 9, z, 180)
    p.fill(a + 6, 10, 25, a + 14, 12, 25, 'black_stained_glass')
    cx = (a + b) // 2
    p.fill(cx - 2, 0, 40, cx + 2, 3, 40, WHITE)
    p.clear(cx - 1, 0, 40, cx + 1, 2, 40)
    p.put('office/desk', cx + 5, 0, 34, 0)
    for x, z in ((cx - 8, 32), (cx + 6, 32), (cx - 8, 14), (cx + 6, 14)):
        p.set(x, 7 if z > 24 else 16, z, LAMP)
        p.set(x, 8 if z > 24 else 17, z, WHITE)
    link(p, a, 20, 'west')
    p.fill(x1, 0, 19, x1, 2, 21, HAZE)
    p.fill(x1, 0, 20, x1, 1, 20, 'air')
    p.words('TRAINING CENTER', cx + 0.5, 14.4, 41.06, 0, 4)
    lawn(p, 68, 46, 94, 58, ((74, 52), (82, 52), (90, 52)))
    return p


def wash_hall(base):
    """Three lanes where tanks drive through walls of water, with a pond that catches the mud and a pump house. Every tank base has one, and nobody builds it."""
    p = lot(base, 63, 77)
    p.floor(0, 0, 62, 76, CONCRETE)
    x0, x1, z0, z1 = 5, 43, 12, 54
    p.floor(x0, z0, x1, z1, TILE)
    for i in range(4):                                                 # walls between the lanes
        x = x0 + i * 12 + (i > 0) * 0 + (i == 3) * 2
        x = (x0, x0 + 13, x0 + 25, x1)[i]
        p.fill(x, 0, z0, x, 2, z1, PRECAST)
        for z in range(z0, z1 + 1, 6):
            p.fill(x, 0, z, x, 9, z, BLUE_PAINT)
        p.fill(x, 9, z0, x, 9, z1, BLUE_PAINT)
        for z in range(z0 + 1, z1):
            if (z - z0) % 6:
                p.fill(x, 3, z, x, 7, z, CLEAR if (z - z0) % 6 != 3 else HAZE)
    for x in range(x0, x1 + 1):
        t = (x - x0) / (x1 - x0)
        y = 10 + round(2.2 * abs(math.sin(t * 3 * math.pi)))
        for z in range(z0 - 2, z1 + 3):
            p.set(x, y, z, WHITE if (z - z0) % 9 else BLUE_PAINT)
            if y > 10:
                p.set(x, 10, z, girder('x')) if (z - z0) % 9 == 0 else None
    for i, c in enumerate((x0 + 6, x0 + 19, x0 + 31)):
        for z in range(z0 + 5, z1 - 3, 8):                             # arches of pipe with nozzles
            for x in (c - 5, c + 5):
                p.fill(x, 0, z, x, 7, z, ORANGE_PAINT if z % 16 == 1 else HAZE)
            p.fill(c - 5, 8, z, c + 5, 8, z, ORANGE_PAINT if z % 16 == 1 else HAZE)
            for x in (c - 3, c, c + 3):
                p.set(x, 7, z, 'end_rod[facing=down]')
            p.fill(c - 4, -1, z, c + 4, -1, z, SAFETY_GRATE)
        for x in (c - 4, c + 4):
            p.fill(x, -1, z0, x, -1, z1, YELLOW_PAINT)
        p.fill(c, -1, 0, c, -1, z0 - 1, YELLOW_Z)
        p.fill(c, -1, z1 + 1, c, -1, 76, YELLOW_Z)
        p.set(c, 9, z0, LAMP)
        p.set(c, 9, z1, LAMP)
        p.words(('WASH 1', 'WASH 2', 'RINSE')[i], c + 0.5, 8.4, z1 + 0.6, 0, 3, 'blue')
        p.set(c - 5, 3, z1 + 1, GREEN_LAMP if i else RED_LAMP)
    p.fill(48, -3, 14, 59, -1, 38, PRECAST)                            # the settling pond
    p.fill(49, -2, 15, 58, -1, 37, 'water')
    p.fill(49, -2, 26, 58, -1, 26, PRECAST)
    p.frame(48, 14, 59, 38, 0, HANDRAIL)
    p.room(48, 0, 43, 59, 4, 54, BLUE_PAINT, PLATE, WHITE)
    p.door(53, 0, 54, FIRE_DOOR, 'south')
    p.set(53, 4, 48, LAMP)
    for x in (50, 56):
        p.tube(x, 47, 1, 0, 2, HAZE, None)
    p.fill(44, 1, 46, 47, 1, 46, girder('x'))
    p.put('cargo/tank_container', 53, 0, 60, 90)
    return p


def range_line(base):
    """Six firing points on a tank range: concrete stands with a roof and thick side walls, and behind them a tower with glass on every side. After the gunnery range at Grafenwöhr, Germany."""
    p = lot(base, 101, 71)
    p.floor(0, 0, 100, 70, GRASS)
    p.floor(0, 34, 100, 46, CONCRETE)
    for i in range(6):
        x0 = 4 + i * 16
        x1 = x0 + 12
        c = x0 + 6
        p.floor(x0, 12, x1, 34, CONCRETE)
        for x in (x0, x1):
            p.fill(x, 0, 14, x, 6, 32, PRECAST)
            for z in range(14, 33, 6):
                p.fill(x, 0, z, x, 6, z, CONCRETE)
        for z in range(13, 34):                                        # a slab that rises toward the targets
            p.fill(x0 - 1, 7 + (33 - z) // 9, z, x1 + 1, 7 + (33 - z) // 9, z, CONCRETE if z % 5 else HAZE)
            for x in (x0, x1):
                p.fill(x, 7, z, x, 7 + (33 - z) // 9, z, PRECAST)
        for z in range(5, 12):                                         # a bank in front, open in the middle
            h = 2 - abs(z - 8) // 2
            for x in (*range(x0 - 1, c - 3), *range(c + 4, x1 + 2)):
                if h > 0 and 0 <= x <= 100:
                    p.fill(x, 0, z, x, h - 1, z, DIRT)
                    p.set(x, h - 1, z, GRASS)
        bay(p, c, 16)
        p.fill(c, -1, 32, c, -1, 45, YELLOW_Z)
        p.set(c, 7, 24, LAMP)
        p.words(str(i + 1), c + 0.5, 7.2, 34.06, 0, 5)
        p.words(str(i + 1), c + 0.5, 9.2, 12.94, 180, 5)
        p.put('cargo/ammo_stack', x0 + 2, 0, 31, 0)
        p.set(x1, 4, 33, GREEN_LAMP if i % 2 else RED_LAMP)
        p.put('base/shooting_target', c, 0, 1, 180)
    cx, cz = 50, 57                                                    # the tower
    p.walls(cx - 5, 0, cz - 5, cx + 5, 16, cz + 5, PRECAST)
    for y in (4, 10):
        p.floor(cx - 4, cz - 4, cx + 4, cz + 4, PLATE, y)
        for x in (cx - 5, cx + 5):
            p.fill(x, y + 2, cz - 1, x, y + 3, cz + 1, CURTAIN_GLASS)
    p.floor(cx - 4, cz - 4, cx + 4, cz + 4, LINO)
    p.room(cx - 7, 17, cz - 7, cx + 7, 21, cz + 7, BRIDGE_GLASS, LINO, FOREST)
    p.frame(cx - 7, cz - 7, cx + 7, cz + 7, 17, PRECAST)
    p.fill(cx + 3, 0, cz + 4, cx + 3, 17, cz + 4, 'ladder[facing=north]')
    p.door(cx, 0, cz + 5, OFFICE_DOOR, 'south')
    for x in (cx - 4, cx, cx + 4):
        p.put('office/desk_ops', x, 17, cz - 5, 0)
    p.set(cx, 21, cz, 'copper_lantern[hanging=true]')
    p.fill(cx, 23, cz, cx, 29, cz, HANDRAIL)
    for i in range(3):
        p.fill(cx + 1, 29 - i, cz, cx + 4, 29 - i, cz, RED_PAINT)      # the red flag: firing
    p.floor(cx - 1, cz + 6, cx + 1, 70, PRECAST)
    p.room(12, 0, 52, 34, 4, 64, FOREST, LINO, DECK_GRAY)              # a classroom and a store
    p.fill(15, 1, 52, 31, 3, 52, CURTAIN_GLASS)
    p.door(23, 0, 64, OFFICE_DOOR, 'south')
    for x in range(16, 32, 4):
        for z in (56, 59):
            p.put('hangar/ready_room_chair', x, 0, z, 0)
    p.set(23, 4, 58, 'copper_lantern[hanging=true]')
    p.room(66, 0, 52, 88, 4, 64, FOREST, SHOP_FLOOR, DECK_GRAY)
    p.clear(74, 0, 52, 80, 3, 52)
    p.put('cargo/ammo_stack', 70, 0, 58, 0)
    p.put('cargo/missile_crates', 84, 0, 58, 0)
    p.put('cargo/crate_stack', 77, 0, 61, 0)
    p.set(77, 4, 58, LAMP)
    return p


def rail_hall(base):
    """A loading hall with two tracks sunk between platforms, so a tank can drive straight onto a flat wagon, under a glazed station roof. After the loading ramps at Fort Cavazos and Grafenwöhr."""
    p = lot(base, 61, 101)
    p.floor(0, 0, 60, 100, CONCRETE)
    x0, x1, z0, z1 = 5, 55, 6, 80
    c = 30

    def roof(x, z):
        return 5 * math.sqrt(max(0, 1 - ((x - c) / 25.5) ** 2))
    hall(p, x0, z0, x1, z1, 10, wall=HULL_RED, base=PRECAST, top=HAZE, floor=CONCRETE, trim=FOREST, ribs=8, shape=roof, lamps=12)
    for z in range(z0 + 1, z1):                                        # glass along the crown
        for x in range(c - 8, c + 9):
            for y in (15, 16):
                if p.get(x, y, z) == HAZE and z % 8 and (x - c) % 4:
                    p.set(x, y, z, FROSTED)
    for x in range(x0 + 1, x1):
        p.fill(x, 0, z1, x, 9, z1, 'air')
        p.fill(x, 0, z0, x, 9, z0, 'air') if abs(abs(x - c) - 11) < 4 else None
    for x in range(x0 + 6, x1 - 4):
        for y in range(11, 16):
            if p.get(x, y, z1) == HULL_RED:
                p.set(x, y, z1, CURTAIN_GLASS if (x - c) % 4 else FOREST)
    for t in (c - 11, c + 11):                                         # the tracks, two blocks down
        p.clear(t - 3, -2, 0, t + 3, -1, 100)
        p.fill(t - 3, -3, 0, t + 3, -3, 100, 'cobblestone')
        for z in range(0, 101, 2):
            p.fill(t - 2, -3, z, t + 2, -3, z, DOCK_WOOD)
        for x in (t - 1, t + 1):
            p.fill(x, -3, 0, x, -3, 100, girder('z'))
        for x in (t - 4, t + 4):
            p.fill(x, -2, 0, x, -2, 100, PRECAST)
            p.fill(x, -1, 0, x, -1, 100, HAZARD)
        for z in (30, 60):                                             # steps out of the track bed
            p.fill(t - 3, -2, z, t - 3, -1, z, 'ladder[facing=east]')
        p.fill(t - 3, -2, 94, t + 3, -1, 97, PRECAST)                  # buffers and the end ramp: tanks drive on from here
        p.fill(t - 3, -1, 94, t + 3, -1, 94, HAZARD)
        p.fill(t - 3, -2, 98, t + 3, -1, 100, PRECAST)
        for x in (t - 2, t + 2):
            p.fill(x, -2, 93, x, -1, 93, ORANGE_PAINT)
        p.words(('TRACK 1', 'TRACK 2')[t > c], t + 0.5, 10.4, z1 + 1.06, 0, 4)
    for k in range(3):                                                 # waiting places on the middle platform
        bay(p, c, z0 + 8 + k * 21)
    p.fill(c, -1, z1 - 8, c, -1, 100, YELLOW_Z)
    for z in range(z0 + 6, z1 - 3, 16):
        p.put('cargo/crate_large' if z % 32 else 'cargo/drums_pallet', x0 + 4, 0, z, 0)
        p.put('hangar/forklift' if z % 32 else 'cargo/pallet_boxes', x1 - 4, 0, z, 0)
    for t in (c - 11, c + 11):                                         # a loading gauge: what fits through a tunnel
        for x in (t - 5, t + 5):
            p.fill(x, 0, 86, x, 6, 86, HAZE)
        p.fill(t - 5, 7, 86, t + 5, 7, 86, HAZE)
        for x in (t - 3, t, t + 3):
            p.set(x, 6, 86, 'copper_chain[axis=y]')
    return p


def splash_shed(base):
    """Six bays for tanks that swim, with a ramp down into the sea in front of them and fresh-water showers for the salt. After the Marines' boat basin at Camp Pendleton, California."""
    p = lot(base, 73, 85)
    p.floor(0, 0, 72, 84, CONCRETE)
    x0, x1, z0, z1 = 5, 67, 6, 30
    over = hall(p, x0, z0, x1, z1, 9, 'butterfly', 4, TAN, PRECAST, GREEN_ROOF, SHOP_FLOOR, trim=BROWN, ribs=60, lamps=0, band=None)
    del over
    xs = [x0 + 6 + i * 10 for i in range(6)]
    bays(p, xs, z0 + 3, z1, 7, FOREST, BROWN, (1, 1, 0), front=48, lamp=8)
    for i, c in enumerate(xs):                                         # showers on the way in
        for x in (c - 4, c + 4):
            p.fill(x, 0, z1 + 9, x, 6, z1 + 9, BLUE_PAINT)
        p.fill(c - 4, 7, z1 + 9, c + 4, 7, z1 + 9, BLUE_PAINT)
        for x in (c - 2, c, c + 2):
            p.set(x, 6, z1 + 9, 'end_rod[facing=down]')
        p.fill(c - 3, -1, z1 + 8, c + 3, -1, z1 + 10, SAFETY_GRATE)
    for z in range(50, 83):                                            # the ramp
        d = min(6, (z - 50) // 4)
        y = -2 - d
        p.fill(4, y, z, 68, y, z, CONCRETE if z % 3 else PRECAST)
        p.fill(4, y - 1, z, 68, y - 1, z, CONCRETE)
        if d:
            p.fill(4, y + 1, z, 68, -1, z, 'water')
        else:
            p.clear(4, -1, z, 68, -1, z)
        for x in (3, 69):
            p.fill(x, y - 1, z, x, -1, z, QUAY)
    p.fill(3, -9, 83, 69, -1, 83, QUAY)
    for x in range(4, 69, 13):
        for z in range(56, 82, 6):
            p.set(x, -1, z, 'water')
    for x in (3, 69):
        for z in range(54, 83, 7):
            p.set(x, 0, z, BOLLARDS)
        p.set(x, 0, 82, RED_LAMP if x < 30 else GREEN_LAMP)
    p.words('AMPHIBIOUS', 36.5, 10.0, z1 + 1.06, 0, 4, 'yellow')
    p.put('base/light_tower', 1, 0, 44, 0)
    p.put('base/light_tower', 71, 0, 44, 0)
    return p


# ---------------------------------------------------------------- older

def clapboard_shops(base):
    """Four long white wooden tank shops in a row, with a strip of windows along the ridge, put up in months when America needed an armoured force. After Fort Knox, Kentucky (1940)."""
    p = lot(base, 107, 61)
    p.floor(0, 0, 106, 60, GRASS)
    p.floor(3, 41, 103, 60, 'coarse_dirt')
    for i in range(4):
        x0 = 5 + i * 25
        x1 = x0 + 20
        c = x0 + 10
        z0, z1 = 6, 40

        def lantern(x, z, c=c):
            t = abs(x - c)
            return 6 - t * 0.5 if t < 4 else 3 - (t - 4) * 0.5
        hall(p, x0, z0, x1, z1, 7, wall=PANEL, base='cobblestone', top=FOREST if i % 2 else DECK_GRAY, floor=CONCRETE, trim=FOREST, ribs=60, shape=lantern, lamps=0, foot=1, band=CURTAIN_GLASS, band_y=(3, 5), gap=3)
        top = FOREST if i % 2 else DECK_GRAY
        for z in range(z0 + 1, z1):
            for x in (c - 3, c + 3):
                for y in range(10, 13):
                    if p.get(x, y, z) == top and p.get(x + (1 if x > c else -1), y, z) == 'air' and z % 3:
                        p.set(x, y, z, CURTAIN_GLASS)
        for z in (z0, z1):
            gate(p, c - 4, c + 4, z, 6, 'roll', TEAK, 1, 9, None, FOREST) if z == z1 else None
        p.clear(c - 4, 0, z0, c + 4, 5, z0) if i % 2 else p.fill(c - 4, 0, z0, c + 4, 5, z0, TEAK)
        for k in range(2):
            bay(p, c, z0 + 2 + k * 16)
        for z in range(z0 + 8, z1 - 2, 8):                             # wooden trusses
            p.fill(x0 + 1, 7, z, x1 - 1, 7, z, 'stripped_oak_log[axis=x]')
        for z in (z0 + 12, z0 + 24):
            p.set(c, 6, z, 'copper_lantern[hanging=true]')
        bench(p, x0 + 3, z0 + 1)
        p.put('cargo/drums_olive', x1 - 3, 0, z0 + 14, 0)
        p.put('hangar/tool_chest', x0 + 2, 0, z0 + 24, 270)
        p.words(f'SHOP {i + 1}', c + 0.5, 6.8, z1 + 1.06, 0, 3, 'dark_green')
    return p


def timbered_workshop(base):
    """A half-timbered hall with a tall tiled roof and dormers, a crane beam sticking out of the gable, and three bays for heavy tanks. Our own design, for a town in wartime Germany."""
    p = lot(base, 57, 61)
    p.floor(0, 0, 56, 60, 'cobblestone')
    x0, x1, z0, z1 = 8, 48, 8, 36
    c = 28
    over = hall(p, x0, z0, x1, z1, 9, 'gable', 16, WHITE, 'cobblestone', RED_ROOF, 'cobblestone', ribs=60, lamps=0, foot=3)
    beam = 'dark_oak_planks'
    for z in (z0, z1):                                                 # the timber frame
        for x in range(x0, x1 + 1):
            for y in range(3, over(x, z)):
                if (x - c) % 7 == 0 or y in (3, 9, 14, 19) or (3 < y < 9 and abs((x - c) % 7 - (y - 3)) < 1 and x < c) or (3 < y < 9 and abs((c - x) % 7 - (y - 3)) < 1 and x > c):
                    p.set(x, y, z, beam)
    for x in (x0, x1):
        for z in range(z0, z1 + 1):
            for y in range(3, 10):
                if (z - z0) % 7 == 0 or y in (3, 9) or abs((z - z0) % 7 - (y - 3)) < 1:
                    p.set(x, y, z, beam)
    for y in (11, 12, 16, 17):
        for x in (c - 5, c - 4, c + 4, c + 5):
            if y < over(x, z1) - 2:
                p.set(x, y, z1, CURTAIN_GLASS)
                p.set(x, y, z0, CURTAIN_GLASS)
    for m, up in ((c - 13, 1), (c, 1), (c + 13, 0)):
        gate(p, m - 4, m + 4, z1, 6, 'roll', beam, up, 9, None, 'cobblestone')
        if not up:
            p.door(m + 3, 0, z1, OFFICE_DOOR, 'south')
        bay(p, m, z0 + 5)
        p.set(m, 7, z0 + 10, 'copper_lantern[hanging=true]')
        p.set(m, 8, z0 + 10, 'copper_chain[axis=y]')
    p.floor(x0 + 1, z0 + 1, x1 - 1, z1 - 1, TEAK, 9)                   # a loft, open over the middle bay
    p.clear(c - 6, 9, z0 + 6, c + 6, 9, z1 - 4)
    p.frame(c - 7, z0 + 5, c + 7, z1 - 3, 10, HANDRAIL)
    for m in (c - 13, c, c + 13):
        p.set(m, 8, z0 + 10, 'air') if p.get(m, 9, z0 + 10) == 'air' else None
        p.set(m, 7, z0 + 10, 'air') if p.get(m, 9, z0 + 10) == 'air' else None
    p.fill(x0 + 2, 0, z0 + 1, x0 + 2, 9, z0 + 1, 'ladder[facing=south]')
    for k in range(3):                                                 # a crane beam over the middle bay and out of the gable
        p.fill(c, 20, z0 + 6, c, 20, z1 + 4, beam)
    p.fill(c, 14, z1 + 4, c, 19, z1 + 4, 'copper_chain[axis=y]')
    p.set(c, 13, z1 + 4, HAZARD)
    for s in (-1, 1):                                                  # dormers
        for z in (z0 + 8, z0 + 19):
            x = c + s * 12
            y = over(x, z)
            p.room(min(x, x + s * 3), y, z - 1, max(x, x + s * 3), y + 2, z + 2, WHITE, None, RED_ROOF)
            p.fill(x + s * 3, y + 1, z, x + s * 3, y + 2, z + 1, CURTAIN_GLASS)
    p.fill(x1 - 4, over(x1 - 4, z0 + 4), z0 + 3, x1 - 2, 24, z0 + 5, HULL_RED)       # the chimney of the forge
    bench(p, c - 12, z0 + 1)
    p.put('hangar/hoist', c + 7, 0, z0 + 8, 90)
    p.put('cargo/engine_can', c + 6, 0, z1 - 5, 0)
    p.put('cargo/timber_stack', 4, 0, 46, 0)
    p.put('cargo/drums_olive', 52, 0, 44, 0)
    p.tree(4, 54, 0, 7)
    p.tree(52, 54, 0, 7)
    return p


def romney_huts(base):
    """Three great half-round huts of bent steel, 23 wide, set up in a week on a farmer's field, two tanks side by side and two deep. After the British Romney hut (1941)."""
    p = lot(base, 91, 65)
    p.floor(0, 0, 90, 64, GRASS)
    p.floor(3, 45, 87, 64, MAT)
    for i in range(3):
        x0 = 6 + i * 28
        x1 = x0 + 24
        c, r = x0 + 12, 12.6
        z0, z1 = 6 + (i % 2) * 2, 44
        p.floor(x0, z0, x1, z1, CONCRETE)
        for x in range(x0, x1 + 1):
            y = round(12 * math.sqrt(max(0, 1 - ((x - c) / r) ** 2)))
            y2 = round(12 * math.sqrt(max(0, 1 - ((abs(x - c) + 1) / r) ** 2))) if abs(x - c) < 12 else 0
            for z in range(z0, z1 + 1):
                p.fill(x, min(y, y2 + 1) if abs(x - c) < 12 else 0, z, x, y, z, FROSTED if abs(x - c) in (4, 5) and (z - z0) % 8 in (3, 4) else FOREST if i != 1 else CORRUGATED)
                if (z - z0) % 8 == 0 and 0 < z - z0 < z1 - z0:
                    p.set(x, max(0, min(y, y2 + 1) - 1), z, girder('x' if abs(x - c) < 8 else 'y'))
            for z in (z0, z1):
                p.fill(x, 0, z, x, max(0, y - 1), z, CORRUGATED)
        p.fill(c - 4, 7, z1, c + 4, 8, z1, CURTAIN_GLASS)
        for s in (-1, 1):
            m = c + s * 5
            p.fill(m - 4, 0, z1, m + 4, 6, z1, HAZE)
            p.clear(m - 3, 0, z1, m + 3, 5, z1)
            if (i + s) % 3 == 0:
                p.fill(m - 3, 0, z1, m + 3, 5, z1, FOREST)
                p.door(m, 0, z1, FIRE_DOOR, 'south')
            for k in range(2):
                bay(p, m, z0 + 3 + k * 17)
        for z in (z0 + 10, z0 + 26):
            p.set(c, 11, z, LAMP)
        p.fill(c - 8, 4, z0, c - 4, 6, z0, CURTAIN_GLASS)
        p.fill(c + 4, 4, z0, c + 8, 6, z0, CURTAIN_GLASS)
        bench(p, c - 1, z0 + 1)
        p.words('ABC'[i], c + 0.5, 9.4, z1 + 1.06, 0, 4)
    p.put('cargo/jerrycan_rack', 32, 0, 50, 0)
    p.put('cargo/drums_olive', 60, 0, 50, 0)
    p.put('base/field_kitchen', 45, 0, 58, 0)
    return p


BUILDINGS = [(f.__name__, title, 'tanks', f) for f, title in (
    (maintenance_shop, 'Drive-through repair shop'), (green_roof_garage, 'Garage under a meadow'), (wave_garage, 'Garage with a wave roof'), (brick_quadrangle, 'Barracks square with 14 garages'), (shade_yard, 'Desert shade yard, 14 bays'),
    (dome_garages, 'Nine domes on the Gulf'), (hanok_garage, 'Palace-gate garage'), (snow_country_garage, 'Snow-country garages'), (red_barns, 'Red barns of the north'), (village_garages, 'Chalets with tanks inside'),
    (simulator_center, 'Tank training center'), (range_line, 'Firing line with tower'), (wash_hall, 'Tank wash'), (rail_hall, 'Rail loading hall'), (splash_shed, 'Garage for swimming tanks'),
    (tank_tower, 'Tank parking tower'), (viaduct_garages, 'Garages under a railway'), (round_museum, 'Round tank museum'), (timber_museum, 'Tank conservation sheds'), (tank_rebuild_plant, 'Tank overhaul depot'),
    (tank_factory, 'Tank plant with a test hill'), (modern_ural_line, 'Modern Russian tank works'), (clapboard_shops, 'Wooden tank shops, 1940'), (romney_huts, 'Wartime steel huts, 1941'), (timbered_workshop, 'Half-timbered tank workshop'))]
