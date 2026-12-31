"""More hangars: NATO and Russian, modern and old, and two that nobody has built yet. Doors face south and they stand empty.

The clear floor of each is one of the owner's hangar plots or an aircraft's parking space at 1:1 (classes.py).
"""
import math

from classes import HANGARS, air_plot
from hangars import YELLOW_X, YELLOW_Z, curve, end_wall, leaves, shell, shop_floor, spot
from plan import *  # noqa: F401,F403
from plan import Plan, girder, slab, stair
from yard import BLUE_PAINT, RED_PAINT, STONE, WHITE_PAINT, YELLOW_PAINT, block, roof_lights, truss


def star(p, cx, y, z, r=2, state=RED_PAINT):
    """A five-pointed star on a wall that faces south."""
    rows = {2: ('..#..', '#####', '.###.', '##.##'), 3: ('...#...', '...#...', '#######', '.#####.', '..###..', '.##.##.', '##...##')}[r]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch == '#':
                p.set(cx - len(row) // 2 + i, y + len(rows) - 1 - j, z, state)


# ---------------------------------------------------------------- NATO, modern

def sunshade_line(base):
    """Five open bays of 17 × 23 under white fabric vaults, for fighters on a hot flight line."""
    w, l = air_plot('Jet fighter')
    p = Plan(base, 113, 43)
    p.floor(0, 0, 112, 42, CONCRETE)
    p.floor(0, 34, 112, 42, ASPHALT)
    z0, z1 = 5, 5 + l + 3
    top = curve(10, 11, 2.0, 7)
    for i in range(5):
        c = 14 + i * 21
        shell(p, c - 10, top, z0, z1, lambda a, z: girder('x') if (z - z0) % 13 == 0 else WHITE)
        spot(p, 'Jet fighter', c, z0 + 2)
        p.fill(c, -1, z0 + 2, c, -1, 36, YELLOW_Z)
        p.words(str(i + 1), c + 0.5, 7.6, z1 + 1.05, 0, 4)
        p.fill(c - 10, 7, z1, c + 10, 7, z1, girder('x'))
        for z in (z0 + 6, z0 + 19):
            p.set(c, 9, z, LAMP)
            p.set(c, 10, z, girder('y'))
        p.put('hangar/power_cart', c - 8, 0, z0 + 21, 0)
        p.put('hangar/chock', c + 3, 0, z0 + 16, 0)
    for i in range(6):                                                 # columns between the bays
        x = 4 + i * 21
        for z in range(z0, z1 + 1, 13):
            p.fill(x, 0, z, x, 7, z, girder('y'))
            p.fill(x - (1 if i else 0), -1, z - 1, x + 1, -1, z + 1, PRECAST)
            for k in (1, 2):
                p.set(x + k, 7 - k, z, girder('x')) if i < 5 else None
                p.set(x - k, 7 - k, z, girder('x')) if i else None
        p.fill(x, 7, z0, x, 7, z1, girder('z'))
    for x in range(4, 109):                                            # a jet blast fence behind
        p.set(x, 0, 2, stair(HAZE, 'north'))
        p.set(x, 1, 1, stair(HAZE, 'north'))
        p.set(x, 2, 0, stair(HAZE, 'north'))
        if x % 7 == 4:
            p.fill(x, 0, 0, x, 1, 0, girder('y'))
            p.set(x, 0, 1, girder('z'))
    p.fill(0, -1, 38, 112, -1, 38, YELLOW_X)
    return p


def stealth_hangar(base):
    """Four bays of 23 × 25 behind one folded front, for the newest fighters. Our own design."""
    p = Plan(base, 113, 53)
    p.floor(0, 0, 112, 52, CONCRETE)
    z0, z1 = 9, 38
    p.floor(4, z0, 108, z1 + 2, EPOXY)
    for z in range(z0, z1 + 1):                                        # the outer skin: folded planes, lower toward the back
        back = min(1.0, (z - z0 + 4) / 14)
        for x in range(4, 109):
            k = (x - 4) % 26
            fold = min(k, 26 - k)
            y = round(9 + min(fold, 7) * 0.7 * back + back * 1.5)
            edge = min(x - 4, 108 - x)
            y = min(y, 4 + edge * 2)
            p.fill(x, y, z, x, y + 1, z, DECK_GRAY if (k + z) % 13 else BLACK)
            if edge == 0 or z == z0:
                p.fill(x, 0, z, x, y, z, DECK_GRAY)
            elif edge < 3:
                p.fill(x, max(0, y - 2), z, x, y, z, DECK_GRAY)
    for z in range(z1 + 1, z1 + 5):                                    # the brow over the doors
        for x in range(5, 108):
            k = (x - 4) % 26
            fold = min(k, 26 - k)
            y = round(9 + min(fold, 7) * 0.7 + 1.5) - (z - z1)
            if min(x - 4, 108 - x) * 2 + 4 >= y and fold > 1:
                p.set(x, y, z, HAZARD if z == z1 + 4 else DECK_GRAY)
    for i in range(5):                                                 # walls between the bays
        x = 4 + i * 26
        p.fill(x, 0, z0, x, 9, z1 + 2, BLACK)
        p.fill(x, 0, z1 + 1, x, 10, z1 + 2, HAZE)
    for i in range(4):
        c = 17 + i * 26
        spot(p, 'Large jet fighter', c, z0 + 4)
        p.fill(c, -1, z0 + 4, c, -1, 52, YELLOW_Z)
        for z in range(z0 + 4, z1, 6):                                 # a six-sided pattern of lights
            for x in ((c - 6, c + 6) if (z // 6) % 2 else (c - 9, c, c + 9)):
                for y in range(18, 4, -1):
                    if p.get(x, y, z) == 'air' and p.get(x, y + 1, z) != 'air':
                        p.set(x, y, z, LAMP)
                        break
        p.fill(c - 11, 8, z1, c + 11, 9, z1, WHITE)                    # the doors are rolled up
        p.fill(c - 11, 7, z1, c + 11, 7, z1, HAZARD)
        p.words(f'BAY {i + 1}', c + 0.5, 8.0, z1 + 1.06, 0, 2.5)
        p.put('hangar/tool_chest', c - 10, 0, z0 + 5, 270)
        p.put('hangar/missile_rack', c + 9, 0, z0 + 8, 0)
        p.put('hangar/power_cart', c + 9, 0, z0 + 16, 0)
        p.fill(c - 10, 0, z0 + 1, c - 6, 0, z0 + 1, 'smithing_table')
    p.room(43, 0, 1, 69, 3, z0 - 1, PRECAST, TILE, DECK_GRAY)          # crew rooms behind
    for x in range(45, 68, 5):
        p.fill(x, 1, 1, x + 2, 2, 1, CURTAIN_GLASS)
        p.set(x + 1, 3, 5, 'sea_lantern')
        p.put('hangar/ready_room_chair', x + 1, 0, 5, 0)
    p.door(56, 0, 1, SECURITY_DOOR, 'north') if p.get(56, 1, 1) != CURTAIN_GLASS else p.door(58, 0, 1, SECURITY_DOOR, 'north')
    for x in (49, 63):
        p.clear(x, 0, z0 - 1, x, 1, z0)
        p.door(x, 0, z0, SECURITY_DOOR, 'south')
        p.clear(x, 0, z0 - 1, x, 1, z0 - 1)
    return p


def tail_hangar(base):
    """HANGAR2, 69 × 81 clear, with a tower over the middle for the tail of a transport. The doors have a slot for it."""
    w, l = HANGARS['HANGAR2']
    p = Plan(base, w + 14, l + 20)
    c, high, tall = 41, 17, 27
    z0, z1 = 5, 5 + l - 1
    x0, x1 = c - w // 2 - 1, c + w // 2 + 1
    p.floor(0, 0, p.wide - 1, p.long - 1, CONCRETE)
    p.room(x0, 0, z0 - 1, x1, high, z1 + 1, CORRUGATED, EPOXY, HAZE)
    p.walls(x0, 0, z0 - 1, x1, 3, z1 + 1, PRECAST)
    p.walls(x0, 12, z0 - 1, x1, 14, z1 + 1, CURTAIN_GLASS)
    p.frame(x0, z0 - 1, x1, z1 + 1, high + 2, NAVY)
    a, b, zz = c - 8, c + 8, z1 - 34                                   # the tail tower
    p.clear(a, high - 1, zz, b, high + 1, z1)
    p.room(a - 1, high + 1, zz - 1, b + 1, tall, z1 + 1, NAVY, None, HAZE)
    p.clear(a, high, zz, b, tall - 1, z1)
    p.fill(a, high + 1, zz - 1, b, high + 1, zz - 1, NAVY)
    p.walls(a - 1, tall - 3, zz - 1, b + 1, tall - 2, z1 + 1, CURTAIN_GLASS)
    for z in range(z0 + 5, z1, 10):
        for x in (x0, x1):
            p.fill(x, 0, z, x, high, z, girder('y'))
        if z < zz - 1:
            truss(p, x0 + 1, x1 - 1, high - 2, z, 3)
            roof_lights(p, range(x0 + 8, x1 - 4, 13), (z,), high - 3)
        else:
            truss(p, x0 + 1, a - 2, high - 2, z, 3)
            truss(p, b + 2, x1 - 1, high - 2, z, 3)
            roof_lights(p, (x0 + 8, x0 + 18, x1 - 18, x1 - 8), (z,), high - 3)
            p.fill(a, tall - 1, z, b, tall - 1, z, girder('x'))
            p.set(c, tall - 2, z, LAMP)
    z = z1 + 1                                                         # doors: the outer leaves shut, the middle open up to the top
    p.clear(x0 + 1, 0, z, x1 - 1, high - 2, z)
    leaves(p, x0 + 1, x1 - 1, z, high - 1, 9, HAZE, HANGAR_GLASS, 0.72)
    p.clear(c - 3, high - 2, z, c + 3, tall - 5, z)
    for x in (c - 4, c + 4):
        p.fill(x, high - 1, z, x, tall - 4, z, HAZARD)
    p.fill(c - 4, tall - 4, z, c + 4, tall - 4, z, HAZARD)
    for x in (a + 1, b - 1):
        p.fill(x, high + 3, z, x, tall - 5, z, WHITE)
    p.fill(c, -1, z0 + 6, c, -1, p.long - 1, YELLOW_Z)
    spot(p, 'Heavy transport', c, z0 + 11)
    shop_floor(p, x0 + 3, z0 + 8, z1 - 4, 1)
    shop_floor(p, x1 - 3, z0 + 8, z1 - 4, -1)
    p.words('HANGAR 2   69 x 81', c + 0.5, high + 3.4, z1 + 2.05, 0, 3)
    p.door(c, 0, z0 - 1, 'poplar_door', 'north')
    p.put('hangar/work_stand', c - 14, 0, z0 + 6, 0)
    return p


# ---------------------------------------------------------------- NATO, old

def belfast_hangar(base):
    """Two bays of 29 × 51 side by side under bowed timber roofs, in brick, open at both ends. After the General Service Sheds at Duxford, England (1917), at their real size."""
    p = Plan(base, 77, 67)
    p.floor(0, 0, 76, 66, 'cracked_stone_bricks')
    z0, z1, foot = 7, 57, 7
    top = curve(15, 12, 2.2, foot)
    for i, c in enumerate((23, 53)):
        x0, x1 = c - 15, c + 15
        p.floor(x0, z0 - 1, x1, z1 + 1, SHOP_FLOOR)
        shell(p, x0, top, z0 - 1, z1 + 1, lambda a, z: BLACK if z % 9 else DECK_GRAY)
        for z in range(z0 + 1, z1, 4):                                 # the bowed trusses: a flat chord below, a net of laths above
            p.fill(x0 + 1, foot, z, x1 - 1, foot, z, DOCK_WOOD)
            for x in range(x0 + 1, x1):
                for y in range(foot + 1, top[x - x0]):
                    if (x + y) % 3 == 0 or (x - y) % 3 == 0:
                        p.set(x, y, z, 'dark_oak_fence' if 'dark_oak_fence' in p.registry else HANDRAIL)
        for z in (z0 - 1, z1 + 1):
            end_wall(p, x0, top, z, HULL_RED, foot + 1)
            p.fill(x0, foot, z, x1, foot, z, CONCRETE)
        for z in range(z0 + 8, z1, 12):
            p.set(c, foot - 1, z - (z - z0 - 1) % 4, 'copper_lantern[hanging=true]')
        spot(p, 'Medium bomber, WW2', c, z0 + 1)
        spot(p, 'Medium bomber, WW2', c, z0 + 26)
        p.fill(c, -1, z1 + 1, c, -1, 66, YELLOW_Z)
        for z in (z1 + 2, z0 - 2):                                     # wooden doors, folded back
            for x in (x0 - (0 if i else 5), x1 + 1 if i else x1 - 4):
                p.fill(x, 0, z, x + 4, foot - 1, z, FOREST)
                p.fill(x + 1, 4, z, x + 3, 5, z, HANGAR_GLASS)
    for x, s in ((8, -1), (68, 1)):                                    # outer walls between brick piers
        p.fill(x, 0, z0 - 1, x, foot, z1 + 1, HULL_RED)
        for z in range(z0 + 1, z1, 4):
            p.fill(x + s, 0, z, x + s, foot - 1, z, HULL_RED)
            p.set(x + s, foot, z, slab(HULL_RED))
            p.fill(x, 3, z + 1, x, 5, z + 2, HANGAR_GLASS)
    for z in range(z0 - 1, z1 + 2, 4):                                 # and a row of piers down the middle, with room to push a plane through
        p.fill(38, 0, z, 38, foot, z, HULL_RED)
        p.set(38, 0, z, CONCRETE)
    p.fill(38, foot, z0 - 1, 38, foot, z1 + 1, CONCRETE)
    for a in (2, 70):                                                  # low lean-to workshops
        p.room(a, 0, 20, a + 4, 3, 44, HULL_RED, TILE)
        for i in range(5):
            p.fill(a + i, 4 + (i if a < 30 else 4 - i) // 2, 19, a + i, 4 + (i if a < 30 else 4 - i) // 2, 45, DECK_GRAY)
        for z in range(22, 43, 5):
            p.fill(a if a < 30 else a + 4, 1, z, a if a < 30 else a + 4, 2, z + 2, CURTAIN_GLASS)
            p.set(a + 2, 3, z + 1, 'copper_lantern[hanging=true]')
        x = 7 if a < 30 else 69
        p.clear(min(x, 8 if a < 30 else 68), 0, 32, max(x, 8 if a < 30 else 68), 1, 32)
        p.door(8 if a < 30 else 68, 0, 32, 'poplar_door', 'east' if a < 30 else 'west')
        p.clear(6 if a < 30 else 70, 0, 32, 6 if a < 30 else 70, 1, 32)
        p.fill(a + (1 if a < 30 else 3), 0, 24, a + (1 if a < 30 else 3), 0, 29, 'smithing_table')
    p.put('hangar/engine_stand', 12, 0, 14, 0)
    p.put('hangar/tool_chest', 65, 0, 20, 90)
    p.put('cargo/barrels', 65, 0, 12, 0)
    return p


def blue_glass_hangar(base):
    """HANGAR2, 69 × 81 clear, with a raised middle and doors of light blue glass at both ends, some panes still broken. After Hangar 79 on Ford Island, Pearl Harbor (1941)."""
    w, l = HANGARS['HANGAR2']
    p = Plan(base, w + 14, l + 18)
    c, z0, z1 = 41, 9, 9 + l - 1
    x0, x1, low, high = c - w // 2 - 1, c + w // 2 + 1, 12, 19
    p.floor(0, 0, p.wide - 1, p.long - 1, CONCRETE)
    p.floor(x0, z0 - 1, x1, z1 + 1, SHOP_FLOOR)
    for x, s in ((x0, -1), (x1, 1)):
        p.fill(x, 0, z0 - 1, x, low, z1 + 1, STUCCO)
        p.fill(x, 0, z0 - 1, x, 1, z1 + 1, PRECAST)
        for z in range(z0 + 1, z1, 10):
            p.fill(x, 4, z + 2, x, 9, z + 7, CURTAIN_GLASS)
            p.fill(x, 0, z, x, low, z, girder('y'))
    a, b = c - 17, c + 17                                              # the raised middle, with windows down both sides
    for x in range(x0, x1 + 1):
        inside = a <= x <= b
        y = high + 1 + (17 - abs(x - c)) // 6 if inside else low + 1 + (min(x - x0, x1 - x)) // 6
        p.fill(x, y, z0 - 1, x, y, z1 + 1, GREEN_ROOF if inside else HAZE)
    for x in (a, b):
        p.fill(x, low + 3, z0 - 1, x, high, z1 + 1, CORRUGATED)
        for z in range(z0 + 1, z1, 5):
            p.fill(x, low + 5, z, x, high - 1, z + 3, HANGAR_GLASS)
    for z in range(z0 + 1, z1, 10):
        truss(p, x0 + 1, a, low - 1, z, 3)
        truss(p, b, x1 - 1, low - 1, z, 3)
        truss(p, a, b, high - 2, z, 4)
        for x in (a, b):
            p.fill(x, 0, z, x, high, z, girder('y'))
        roof_lights(p, (c - 9, c, c + 9), (z,), high - 3)
        roof_lights(p, (x0 + 9, x1 - 9), (z,), low - 2)
    for z, out in ((z0 - 1, -1), (z1 + 1, 1)):                         # doors: steel frames full of blue panes
        for x in range(x0, x1 + 1):
            inside = a <= x <= b
            t = (high if inside else low)
            p.fill(x, t - 2, z, x, high + 1 + (17 - abs(x - c)) // 6 if inside else low + 1 + min(x - x0, x1 - x) // 6, z, STUCCO)
        for x in range(a + 1, b):
            for y in range(0, high - 2):
                k = (x - a - 1) % 11
                frame = k == 0 or y % 4 == 0 or k == 6
                p.set(x, y, z, girder('y') if k == 0 else HAZE if frame else CURTAIN_GLASS)
        for x in list(range(x0 + 1, a)) + list(range(b + 1, x1)):
            for y in range(0, low - 2):
                k = (x - x0) % 8
                p.set(x, y, z, girder('y') if k == 0 else HAZE if y % 4 == 0 else CURTAIN_GLASS)
        for x, y in ((a + 4, 6), (a + 9, 9), (c + 3, 5), (c + 8, 10), (b - 4, 7), (b - 5, 11), (x0 + 5, 6), (x1 - 6, 7)):
            if p.get(x, y, z) == CURTAIN_GLASS:                        # bullet holes
                p.set(x, y, z, 'air')
    for x in range(a + 12, b - 10):                                    # two leaves of the south door are pushed aside
        p.clear(x, 0, z1 + 1, x, high - 3, z1 + 1)
    for x in range(a + 1, a + 12):
        for y in range(0, high - 2):
            p.set(x, y, z1 + 2, HAZE if (x - a) % 6 == 1 or y % 4 == 0 else CURTAIN_GLASS)
    p.fill(x0 - 2, -1, z1 + 2, x1 + 2, -1, z1 + 2, girder('x'))
    p.fill(c, -1, z0, c, -1, p.long - 1, YELLOW_Z)
    spot(p, 'Heavy bomber, WW2', c, z0 + 6)
    spot(p, 'Heavy bomber, WW2', c, z0 + 42)
    shop_floor(p, x0 + 3, z0 + 8, z1 - 4, 1)
    shop_floor(p, x1 - 3, z0 + 8, z1 - 4, -1)
    p.words('HANGAR 2   69 x 81', c + 0.5, high - 1.0, z1 + 2.05, 0, 3)
    p.words('79', x1 - 8, low - 1.6, z1 + 2.05, 0, 5)
    return p


def arch_hangar(base):
    """HANGAR3, 77 × 81 clear, under one great concrete arch with ribs outside. After the arch hangar at Loring, Maine, built for the B-36 bomber."""
    w, l = HANGARS['HANGAR3']
    p = Plan(base, w + 26, l + 18)
    c, z0, z1 = 51, 9, 9 + l - 1
    half, high = w // 2 + 2, 29
    p.floor(0, 0, p.wide - 1, p.long - 1, CONCRETE)
    p.floor(c - half, z0 - 1, c + half, z1 + 1, SHOP_FLOOR)
    outer = curve(half + 2, high + 2, 2.3, 0)
    inner = curve(half, high, 2.3, 0)
    for z in range(z0 - 1, z1 + 2, 10):                                # ribs first, then the shell inside them
        shell(p, c - half - 2, outer, z, z + 1, lambda a, z: PRECAST, 2, ground=True)
    shell(p, c - half, inner, z0 - 1, z1 + 1, lambda a, z: CONCRETE, 2, ground=True)
    for x in (c - half - 3, c + half + 3):                             # footings
        p.fill(x - 1, 0, z0 - 1, x + 1, 2, z1 + 1, PRECAST)
    p.clear(c - w // 2, 0, z0, c + w // 2, 4, z1)
    for z in range(z0 + 4, z1, 10):
        for d in (0, 13, 26):
            for s in ((-1, 1) if d else (1,)):
                x = c + s * d
                y = inner[x - (c - half)] - 2
                p.set(x, y, z, LAMP)
    for z in (z0 - 1, z1 + 1):                                         # ends: glass and steel above, doors below
        end_wall(p, c - half, inner, z, HAZE, 17, HANGAR_GLASS, 6)
        p.fill(c - half + 3, 15, z, c + half - 3, 16, z, PRECAST)
        for x in range(c - half, c + half + 1):
            if inner[x - (c - half)] >= 14:
                p.clear(x, 0, z, x, 14, z)
            else:
                p.fill(x, 0, z, x, min(16, inner[x - (c - half)]), z, HAZE)
    a, b = c - 36, c + 36
    p.fill(a, 0, z0 - 1, b, 14, z0 - 1, NAVY)                          # the back doors are shut
    for x in range(a, b + 1, 8):
        p.fill(x, 0, z0 - 1, x, 14, z0 - 1, girder('y'))
        p.fill(x + 2, 9, z0 - 1, min(x + 5, b), 11, z0 - 1, HANGAR_GLASS) if x < b else None
    leaves(p, a, b, z1 + 1, 15, 9, NAVY, HANGAR_GLASS, 0.76)
    p.fill(c, -1, z0, c, -1, p.long - 1, YELLOW_Z)
    spot(p, 'Strategic bomber', c, z0 + 12)
    for x in (2, p.wide - 11):                                         # low shops along both sides
        p.room(x, 0, 24, x + 8, 5, 74, PRECAST, TILE, DECK_GRAY)
        side = x if x < c else x + 8
        for z in range(27, 72, 6):
            p.fill(side, 2, z, side, 3, z + 3, CURTAIN_GLASS)
            p.set(x + 4, 5, z + 1, 'sea_lantern')
        p.door(side, 0, 50, OFFICE_DOOR, 'west' if x < c else 'east')
        p.put('hangar/work_stand', x + 4, 0, 32, 0)
        p.put('hangar/engine_stand', x + 4, 0, 60, 0)
    p.words('HANGAR 3   77 x 81', c + 0.5, 15.1, z1 + 2.05, 0, 3.4)
    shop_floor(p, c - w // 2 + 1, z0 + 8, z1 - 4, 1)
    shop_floor(p, c + w // 2 - 1, z0 + 8, z1 - 4, -1)
    return p


# ---------------------------------------------------------------- Russian, modern

def bomber_hall(base):
    """63 × 63 clear, walls 7 high and the ridge at 17, behind concrete blast blocks. After the bomber shelters going up at Engels, Russia (2026), at their real size."""
    p = Plan(base, 85, 87)
    c, z0, z1 = 42, 9, 71
    x0, x1, eave = c - 32, c + 32, 7
    p.floor(0, 0, 84, 86, CONCRETE)
    p.floor(x0, z0 - 1, x1, z1 + 1, SHOP_FLOOR)
    for x in range(x0, x1 + 1):
        y = eave + 1 + round((32 - abs(x - c)) * 9 / 32)
        k = x - x0
        p.fill(x, y, z0 - 1, x, y, z1 + 1, LIGHT_GRAY if k % 8 else HAZE)
        p.fill(x, eave + 1, z0 - 1, x, y - 1, z0 - 1, FOREST)
    for x in (x0, x1):
        p.fill(x, 0, z0 - 1, x, eave, z1 + 1, FOREST)
        p.fill(x, 4, z0 + 1, x, 5, z1 - 1, FROSTED)
    p.fill(x0, 0, z0 - 1, x1, eave, z0 - 1, FOREST)
    for z in range(z0 + 2, z1 + 1, 6):                                 # steel frames
        for x in (x0 + 1, x1 - 1):
            p.fill(x, 0, z, x, eave, z, girder('y'))
        for x in range(x0 + 1, x1):
            y = eave + 1 + round((32 - abs(x - c)) * 9 / 32)
            p.set(x, y - 1, z, girder('x'))
            p.set(x, y - 3, z, girder('x') if abs(x - c) < 26 else LATTICE) if y - 3 > eave - 2 else None
            if (x - c) % 4 == 0 and y - 2 > eave - 1:
                p.set(x, y - 2, z, girder('y'))
        for x in (c - 20, c, c + 20):
            y = eave + 1 + round((32 - abs(x - c)) * 9 / 32)
            p.set(x, y - 4, z, LAMP)
    for x in range(x0, x1 + 1):                                        # the front: a curtain rolled up under the ridge
        y = eave + 1 + round((32 - abs(x - c)) * 9 / 32)
        if y > 13:
            p.fill(x, 13, z1 + 1, x, y - 1, z1 + 1, OLIVE)
        if abs(x - c) == 28:
            p.fill(x, 0, z1 + 1, x, y, z1 + 1, girder('y'))
        elif abs(x - c) > 28:
            p.fill(x, 0, z1 + 1, x, y - 1, z1 + 1, FOREST)
        elif y > 11:
            p.set(x, 12, z1 + 1, HAZARD)
    for z in range(z0 - 3, z1 + 5, 3):                                 # blast blocks along the sides and back
        for x in (x0 - 5, x1 + 5):
            p.fill(x - 1, 0, z, x + 1, 0, z + 1, PRECAST)
            p.fill(x, 1, z, x, 4, z + 1, PRECAST)
    for x in range(x0 - 3, x1 + 4, 3):
        p.fill(x, 0, 3, x + 1, 0, 5, PRECAST)
        p.fill(x, 1, 4, x + 1, 4, 4, PRECAST)
    z = z1 + 4
    for s in (-1, 1):                                                  # nets on poles beside the door
        a, b = sorted((c + s * 31, c + s * 39))
        p.fill(a, 3, z, b, 8, z, NETTING)
        for x in (a, a + 4, b):
            p.fill(x, 0, z, x, 8, z, girder('y'))
    p.words('1', c + 0.5, 13.4, z1 + 2.05, 0, 5)
    spot(p, 'Strategic bomber', c, z0 + 4)
    p.fill(c, -1, z0 + 4, c, -1, 86, YELLOW_Z)
    shop_floor(p, x0 + 3, z0 + 8, z1 - 8, 1)
    p.put('hangar/fuel_cart', x1 - 5, 0, 60, 0)
    p.put('cargo/generator', 6, 0, 78, 0)
    return p


def arctic_hangar(base):
    """HANGAR1, 47 × 47 clear, heated and rounded against the wind, in white, blue and red, with a crew hut joined by a tube. After Russia's Arctic Trefoil base on Franz Josef Land."""
    w, l = HANGARS['HANGAR1']
    p = Plan(base, 93, 67)
    c, z0, z1 = 32, 7, 7 + l - 1
    half = w // 2 + 1
    p.floor(0, 0, 92, 66, 'snow_block')
    p.floor(c - half - 1, z0 - 2, c + half + 1, 66, CONCRETE)
    top = curve(half, 17, 2.8, 0)

    def skin(a, z):
        return HAZE if (z - z0 + 1) % 8 == 0 else None
    shell(p, c - half, top, z0 - 1, z1 + 1, lambda a, z: skin(a, z) or WHITE_PAINT, 2, ground=True)
    for i, h in enumerate(top):                                        # the flag: white above, a blue band, a red foot
        x = c - half + i
        for z in range(z0 - 1, z1 + 2):
            for y in range(0, h + 1):
                if p.get(x, y, z) == WHITE_PAINT:
                    if y < 5:
                        p.set(x, y, z, RED_PAINT)
                    elif y < 10:
                        p.set(x, y, z, BLUE_PAINT)
    p.clear(c - w // 2, 0, z0, c + w // 2, 3, z1)
    p.floor(c - w // 2, z0, c + w // 2, z1, EPOXY)
    for z in (z0 - 1, z1 + 1):
        for i, h in enumerate(top):
            for y in range(0, h):
                x = c - half + i
                if p.get(x, y, z) == 'air':
                    p.set(x, y, z, RED_PAINT if y < 5 else BLUE_PAINT if y < 10 else WHITE_PAINT)
    p.clear(c - 20, 0, z1 + 1, c + 20, 9, z1 + 1)                      # the door, in insulated leaves
    leaves(p, c - 20, c + 20, z1 + 1, 10, 7, ORANGE, HANGAR_GLASS, 0.7)
    p.fill(c - 21, 10, z1 + 1, c + 21, 10, z1 + 1, HAZARD)
    for z in range(z0 + 3, z1, 8):
        for x in (c - 13, c, c + 13):
            y = top[x - (c - half)] - 2
            p.set(x, y, z, LAMP)
        for x in (c - w // 2, c + w // 2):                             # warm air ducts along the walls
            p.fill(x, 2, z - 2, x, 2, z + 2, 'purpur_pillar[axis=z]') if p.get(x, 2, z) == 'air' else None
    spot(p, 'Large jet fighter', c - 11, z0 + 3)
    spot(p, 'Large jet fighter', c + 11, z0 + 3)
    p.fill(c, -1, z1 - 12, c, -1, 66, YELLOW_Z)
    p.words('HANGAR 1   47 x 47', c + 0.5, 11.2, z1 + 2.05, 0, 3)
    shop_floor(p, c - w // 2 + 2, z0 + 6, z1 - 4, 1)
    # the crew hut: a round house on short legs
    hx, hz, r = 79, 22, 10
    p.disc(hx, hz, r, 1, HAZE)
    for y in range(2, 9):
        p.disc(hx, hz, r, y, RED_PAINT if y < 4 else BLUE_PAINT if y < 6 else WHITE_PAINT, r - 1)
    for a in range(0, 360, 30):
        x, z = hx + round(r * math.cos(math.radians(a))), hz + round(r * math.sin(math.radians(a)))
        p.fill(x, 4, z, x, 5, z, HANGAR_GLASS)
        p.set(x, 0, z, girder('y'))
    p.disc(hx, hz, r, 9, WHITE_PAINT)
    p.disc(hx, hz, r - 3, 10, WHITE_PAINT)
    p.disc(hx, hz, 2, 11, FROSTED)
    p.disc(hx, hz, r - 1, 1, TEAK)
    for x, z in ((hx - 4, hz - 4), (hx + 4, hz - 4), (hx - 4, hz + 4), (hx + 4, hz + 4)):
        p.set(x, 8, z, 'sea_lantern')
        p.put('office/desk', x, 2, z, 0)
    for x in range(c + half + 1, hx - r + 2):                          # the tube between them
        p.fill(x, 1, hz - 2, x, 5, hz + 2, WHITE_PAINT if x % 4 else HAZE)
        p.fill(x, 2, hz - 1, x, 4, hz + 1, 'air')
        p.fill(x, 1, hz - 1, x, 1, hz + 1, TEAK)
        if x % 4 == 2:
            p.fill(x, 3, hz - 2, x, 3, hz - 2, HANGAR_GLASS)
            p.fill(x, 3, hz + 2, x, 3, hz + 2, HANGAR_GLASS)
    for x in (c + w // 2 + 1, c + w // 2):
        p.clear(x, 0 if x == c + w // 2 else 2, hz - 1, x, 3, hz + 1)
    p.fill(c + w // 2 + 1, 0, hz - 1, c + w // 2 + 1, 1, hz + 1, WHITE_PAINT)
    p.fill(c + w // 2, 0, hz - 1, c + w // 2, 0, hz + 1, stair(PLATE, 'east'))
    p.clear(c + w // 2 + 1, 1, hz - 1, c + w // 2 + 1, 3, hz + 1)
    p.fill(c + w // 2 + 1, 1, hz - 1, c + w // 2 + 1, 1, hz + 1, stair(PLATE, 'east'))
    p.clear(c + half + 1, 2, hz - 1, c + half + 1, 4, hz + 1)
    p.clear(hx - r, 2, hz - 1, hx - r + 1, 4, hz + 1)
    p.put('airfield/windsock', 86, 0, 50, 0)
    p.put('cargo/fuel_bladder', 74, 0, 50, 0)
    p.put('cargo/drums_olive', 66, 0, 58, 0)
    p.put('base/light_tower', 60, 0, 40, 0)
    return p


ORANGE = 'orange_concrete'


# ---------------------------------------------------------------- Russian, old

def soviet_shelters(base):
    """Two concrete arches 17 wide and 29 long, buried in grass, with steel doors on rails. After the Soviet AU-13 shelter of the 1970s, a little wider."""
    p = Plan(base, 75, 49)
    p.floor(0, 0, 74, 48, GRASS)
    p.floor(8, 34, 66, 48, 'cracked_stone_bricks')
    z0, z1 = 5, 33
    mound = curve(17, 13, 1.7, 0)
    for z in range(1, z1 + 1):                                         # the earth over both, sloping down to the back
        k = min(1.0, z / 8)
        for x in range(2, 73):
            h = max(mound[x - (20 - 17)] if 3 <= x <= 37 else 0, mound[x - (54 - 17)] if 37 <= x <= 71 else 0)
            h = max(h, 5 if 20 <= x <= 54 else 0)
            h = round(h * k)
            if h:
                p.fill(x, 0, z, x, h - 1, z, DIRT)
                p.set(x, h - 1, z, GRASS)
    for c in (20, 54):
        inner = curve(8, 9, 2.0, 0)
        shell(p, c - 8, curve(9, 11, 2.0, 0)[1:-1], z0, z1 + 1, lambda a, z: CONCRETE, 3, ground=True)
        for i, h in enumerate(inner):
            p.clear(c - 8 + i, 0, z0, c - 8 + i, h - 1, z1 + 1) if h else None
        p.floor(c - 8, z0, c + 8, z1 + 1, SHOP_FLOOR)
        p.fill(c - 8, 0, z0 - 2, c + 8, 9, z0 - 1, CONCRETE)           # the back wall, with a slot for the jet's exhaust
        p.clear(c - 2, 0, z0 - 1, c + 2, 3, z0 - 1)
        p.fill(c - 2, 0, z0 - 2, c + 2, 3, z0 - 2, LOUVERS)
        p.clear(c - 2, 0, 0, c + 2, 4, z0 - 3)
        p.floor(c - 2, 0, c + 2, z0 - 3, CONCRETE)
        for z in range(z0 + 3, z1, 6):
            p.set(c, 8, z, LAMP)
        for x in range(c - 10, c + 11):                                # the front wall round the arch
            h = 12 - abs(x - c) // 3
            for y in range(0, h):
                if p.get(x, y, z1 + 1) == 'air' and (abs(x - c) > 7 or y >= inner[x - c + 8]) or p.get(x, y, z1 + 1) in (GRASS, DIRT):
                    p.set(x, y, z1 + 1, CONCRETE)
        for s in (-1, 1):                                              # two thick leaves, pushed halfway open
            a = c + s * 4 if s > 0 else c - 12
            p.fill(a, 0, z1 + 2, a + 8, 9, z1 + 3, FOREST)
            p.fill(a, 0, z1 + 3, a + 8, 0, z1 + 3, HAZARD)
            for x in range(a, a + 9, 4):
                p.fill(x, 1, z1 + 3, x, 9, z1 + 3, girder('y'))
        p.fill(c - 13, -1, z1 + 2, c + 13, -1, z1 + 2, girder('x'))
        p.fill(c - 13, -1, z1 + 3, c + 13, -1, z1 + 3, girder('x'))
        p.words(str(1 if c == 20 else 2), c + 0.5, 9.6, z1 + 2.1, 0, 3)
        p.fill(c, -1, z0 + 2, c, -1, 48, YELLOW_Z)
        p.put('hangar/tool_chest', c - 6, 0, z0 + 6, 270)
        p.put('hangar/power_cart', c + 5, 0, z0 + 4, 0)
    p.fill(35, 0, 30, 39, 2, 33, SANDBAGS)                             # a dugout between them
    p.clear(36, 0, 31, 38, 1, 33)
    p.put('cargo/ammo_stack', 37, 0, 38, 0)
    p.put('hangar/fuel_cart', 32, 0, 40, 0)
    return p


def shukhov_hangar(base):
    """37 × 73 clear under a net of steel that curves two ways, between brick walls. After Shukhov's hall at Vyksa, Russia (1897), at its real size."""
    p = Plan(base, 53, 91)
    c, z0, z1, foot = 26, 9, 81, 7
    half = 19
    p.floor(0, 0, 52, 90, 'cracked_stone_bricks')
    p.floor(c - half, z0 - 1, c + half, z1 + 1, SHOP_FLOOR)
    bay = 15
    for z in range(z0 - 1, z1 + 2):
        t = ((z - z0 + 1) % bay) / bay
        rise = 10 + 3.2 * math.sin(math.pi * t)                        # every bay bulges between two arches
        row = [foot + round(rise * math.sqrt(max(0.0, 1 - ((x - c) / (half + 0.4)) ** 2))) for x in range(c - half, c + half + 1)]
        for i, h in enumerate(row):
            x = c - half + i
            near = min(row[max(0, i - 1)], row[min(len(row) - 1, i + 1)])
            for y in range(min(h, near + 1), h + 1):
                a, b = i - half, z - z0 + 1
                net = (a + b) % 15 == 0 or (a - b) % 15 == 0
                p.set(x, y, z, girder('x') if b % bay == 0 else DECK_GRAY if net else FROSTED if abs(a) < 3 else LIGHT_GRAY)
            if (z - z0 + 1) % bay == 0 and h > foot + 2:
                p.set(x, h - 1, z, LATTICE)
                p.set(x, h - 2, z, girder('x')) if abs(x - c) < 15 else None
        if (z - z0 + 1) % bay == 7:
            for x in (c - 10, c, c + 10):
                p.set(x, foot - 1 + 2, z, 'copper_lantern[hanging=true]')
                p.fill(x, foot + 2, z, x, row[x - c + half] - 1, z, 'copper_chain[axis=y]')
    for x, s in ((c - half, -1), (c + half, 1)):                       # brick walls with arched windows and piers
        p.fill(x, 0, z0 - 1, x, foot, z1 + 1, HULL_RED)
        p.fill(x, foot, z0 - 1, x, foot, z1 + 1, CONCRETE)
        for z in range(z0 + 2, z1 - 2, 5):
            p.fill(x, 2, z, x, 5, z + 2, HANGAR_GLASS)
            p.set(x, 6, z + 1, HANGAR_GLASS)
            p.fill(x + s, 0, z - 1, x + s, foot, z - 1, HULL_RED)
            p.set(x + s, foot + 1, z - 1, slab(HULL_RED))
    for z in (z0 - 1, z1 + 1):                                         # brick ends with a rounded gable and a round window
        for x in range(c - half, c + half + 1):
            h = foot + round(10 * math.sqrt(max(0.0, 1 - ((x - c) / (half + 0.4)) ** 2)))
            for y in range(0, h):
                p.set(x, y, z, HULL_RED)
            p.set(x, h, z, CONCRETE)
        for dx in range(-3, 4):
            for dy in range(-3, 4):
                if dx * dx + dy * dy <= 10:
                    p.set(c + dx, 13 + dy, z, HANGAR_GLASS if dx * dx + dy * dy < 9 else CONCRETE)
        p.clear(c - 14, 0, z, c + 14, 7, z)
        p.fill(c - 15, 8, z, c + 15, 8, z, CONCRETE)
    leaves(p, c - 14, c + 14, z1 + 1, 8, 6, BROWN, HANGAR_GLASS, 0.72)
    p.fill(c - 14, 0, z0 - 2, c + 14, 7, z0 - 2, BROWN)
    for x in range(c - 14, c + 15, 7):
        p.fill(x, 0, z0 - 2, x, 7, z0 - 2, girder('y'))
        p.fill(x + 2, 4, z0 - 2, min(x + 5, c + 14), 5, z0 - 2, HANGAR_GLASS) if x < c + 14 else None
    p.fill(c, -1, z0, c, -1, 90, YELLOW_Z)
    spot(p, 'Medium bomber, WW2', c, z0 + 4)
    spot(p, 'Medium bomber, WW2', c, z0 + 42)
    shop_floor(p, c - half + 2, z0 + 6, z1 - 6, 1)
    for x, z in ((4, 6), (48, 6), (4, 84), (48, 84)):
        p.tree(x, z, 0, 6)
    return p


def mig_workshop(base):
    """HANGAR1, 47 × 47 clear and 11 high, in concrete panels with a four-floor block on its side. The workshop hall every Soviet air regiment had."""
    w, l = HANGARS['HANGAR1']
    p = Plan(base, 73, 63)
    c, z0, z1, high = 27, 6, 6 + l - 1, 13
    x0, x1 = c - w // 2 - 1, c + w // 2 + 1
    p.floor(0, 0, 72, 62, 'cracked_stone_bricks')
    p.room(x0, 0, z0 - 1, x1, high, z1 + 1, PRECAST, SHOP_FLOOR, DECK_GRAY)
    for z in range(z0 - 1, z1 + 2, 6):                                 # joints between the panels
        for x in (x0,):
            p.fill(x, 0, z, x, high, z, CONCRETE)
    for y in (4, 9):
        p.fill(x0, y, z0 - 1, x0, y, z1 + 1, CONCRETE)
        p.fill(x0, y, z0 - 1, x1, y, z0 - 1, CONCRETE)
    p.fill(x0, 6, z0, x0, 8, z1, HANGAR_GLASS)
    for z in range(z0 - 1, z1 + 2, 6):
        p.fill(x0, 6, z, x0, 8, z, CONCRETE)
    for z in range(z0 + 3, z1 - 3, 11):                                # glass lanterns on the roof
        p.fill(c - 14, high + 1, z, c + 14, high + 1, z + 4, 'air')
        p.walls(c - 14, high + 2, z, c + 14, high + 2, z + 4, HANGAR_GLASS)
        p.fill(c - 14, high + 3, z, c + 14, high + 3, z + 4, FROSTED)
        p.walls(c - 15, high + 1, z - 1, c + 15, high + 1, z + 5, CONCRETE)
        truss(p, x0 + 1, x1 - 1, high - 1, z + 6 if z + 6 < z1 else z1 - 1, 2)
        roof_lights(p, (c - 18, c - 6, c + 6, c + 18), (min(z + 6, z1 - 1),), high - 2)
    p.clear(x0 + 2, 0, z1 + 1, x1 - 2, 10, z1 + 1)                     # gates of steel with small doors in them
    leaves(p, x0 + 2, x1 - 2, z1 + 1, 11, 8, FOREST, HANGAR_GLASS, 0.72)
    p.fill(x0, 11, z1 + 1, x1, 11, z1 + 1, CONCRETE)
    p.words('ТЭЧ', c + 0.5, high - 1.4, z1 + 2.05, 0, 7, 'red')
    a = x1                                                             # the block at the side
    roof = block(p, a, z0 + 6, a + 14, z1 - 4, 4, PRECAST, CURTAIN_GLASS, trim=CONCRETE, floor=LINO, high=3, door=False)
    p.fill(a + 6, 0, z1 - 4, a + 8, 2, z1 - 4, CONCRETE)
    p.door(a + 7, 0, z1 - 4, OFFICE_DOOR, 'south')
    p.door(a, 0, z0 + 20, FIRE_DOOR, 'west')
    p.fill(a + 5, roof + 1, 24, a + 5, roof + 9, 24, girder('y'))      # an antenna and a red star on the roof
    star(p, a + 7, roof + 3, z1 - 5, 3)
    p.fill(a + 7, roof + 1, z1 - 5, a + 7, roof + 2, z1 - 5, girder('y'))
    for y in (0, 4, 8, 12):
        for z in (z0 + 14, z0 + 28):
            p.put('office/desk', a + 7, y, z, 90)
    p.fill(c, -1, z0 + 2, c, -1, 62, YELLOW_Z)
    spot(p, 'Jet fighter', c - 12, z0 + 2)
    spot(p, 'Jet fighter', c + 11, z0 + 2)
    shop_floor(p, x0 + 2, z0 + 6, z1 - 6, 1)
    for x, z in ((66, 58), (58, 58)):
        p.tree(x, z, 0, 6)
    p.put('hangar/hoist', c, 0, z0 + 30, 0)
    return p


def shuttle_hall(base):
    """A hall 37 × 71 and 33 high with doors as tall as a house, for a space shuttle. After the Buran fuelling hall at Baikonur, at half its size."""
    p = Plan(base, 63, 95)
    c, z0, z1, high = 31, 9, 79, 33
    x0, x1 = c - 19, c + 19
    p.floor(0, 0, 62, 94, CONCRETE)
    p.room(x0, 0, z0 - 1, x1, high, z1 + 1, HAZE, SHOP_FLOOR, DECK_GRAY)
    p.walls(x0 - 1, 0, z0 - 2, x1 + 1, 8, z1 + 1, PRECAST)
    p.clear(x0, 0, z1 + 1, x1, 8, z1 + 1)
    for z in range(z0 + 2, z1, 9):                                     # buttresses, with strips of blue between them
        for x, s in ((x0, -1), (x1, 1)):
            p.fill(x + s * 2, 0, z, x + s * 2, high - 4, z + 1, PRECAST)
            p.fill(x + s, 0, z, x + s, high, z + 1, PRECAST)
            p.fill(x, 12, z + 4, x, high - 4, z + 6, BLUE_PAINT)
            p.fill(x, 20, z + 5, x, 26, z + 5, CURTAIN_GLASS)
    p.frame(x0, z0 - 1, x1, z1 + 1, high + 2, PRECAST)
    p.fill(x0 + 6, high + 2, z0 + 4, x1 - 6, high + 5, z0 + 22, HAZE)  # plant rooms on the roof
    p.fill(x0 + 6, high + 6, z0 + 4, x1 - 6, high + 6, z0 + 22, DECK_GRAY)
    for z in range(z0 + 6, z1, 9):
        truss(p, x0 + 1, x1 - 1, high - 4, z, 5)
        for x in (c - 12, c, c + 12):
            p.set(x, high - 5, z, LAMP)
    p.clear(c - 13, 0, z1 + 1, c + 13, 23, z1 + 1)                     # the doors: four leaves, one side open
    for z in (z1 + 1,):
        p.fill(c - 14, 24, z, c + 14, 25, z, HAZARD)
        for i, a in enumerate((c - 21, c + 7)):
            p.fill(a, 0, z + 1 + i, a + 13, 23, z + 1 + i, LIGHT_GRAY)
            for y in range(5, 23, 6):
                p.fill(a, y, z + 1 + i, a + 13, y, z + 1 + i, HAZE)
            p.fill(a, 0, z + 1 + i, a + 13, 0, z + 1 + i, HAZARD)
        p.fill(c - 23, -1, z + 1, c + 23, -1, z + 2, girder('x'))
        p.fill(c - 22, 24, z + 1, c + 22, 25, z + 2, PRECAST)
    for s in (-1, 1):                                                  # service decks up both sides, with a rail and stairs
        x = c + s * 17
        for k, y in enumerate((6, 12, 18)):
            p.fill(min(x, x + s), y, z0 + 8, max(x, x + s), y, z1 - 12, GRATE)
            p.fill(x - s, y, z0 + 8, x - s, y, z1 - 12, GRATE)
            p.fill(x - s, y + 1, z0 + 8, x - s, y + 1, z1 - 12, YELLOW_RAIL)
            for z in range(z0 + 8, z1 - 11, 9):
                p.fill(x - s, 0 if k == 0 else y - 5, z, x - s, y - 1, z, girder('y'))
            under = (-1, 6, 12)[k]                                     # each flight runs along the wall
            for i in range(1, y - under + 1):
                zz, h = (z0 + 12 + i, under + i) if k % 2 else (z1 - 14 - i, under + i)
                p.clear(x + s, h + 1, zz, x + s, h + 3, zz)
                p.set(x + s, h, zz, stair(PLATE, 'south' if k % 2 else 'north'))
    for x in (x0 + 1, x1 - 1):                                         # the crane
        p.fill(x, 25, z0, x, 25, z1, girder('z'))
    p.fill(x0 + 1, 26, 40, x1 - 1, 28, 41, YELLOW_PAINT)
    p.fill(x0 + 1, 26, 45, x1 - 1, 28, 46, YELLOW_PAINT)
    p.fill(c - 2, 27, 42, c + 2, 28, 44, HAZE)
    p.fill(c, 14, 43, c, 26, 43, 'copper_chain[axis=y]')
    p.fill(c - 1, 13, 42, c + 1, 13, 44, HAZARD)
    for x in (c - 4, c + 4):                                           # the rails the shuttle came in on
        p.fill(x, -1, z0 + 4, x, -1, 94, girder('z'))
    p.frame(c - 12, z0 + 12, c + 12, z0 + 50, -1, HAZARD)
    p.words('SHUTTLE HALL', c + 0.5, 27.2, z1 + 2.05, 0, 6)
    p.put('hangar/work_stand', c - 8, 0, z0 + 6, 0)
    p.put('hangar/tool_chest', c + 8, 0, z0 + 3, 0)
    return p


# ---------------------------------------------------------------- not built yet

def lift_hangar(base):
    """A hangar of 57 × 57 under the ground: aircraft go down on a lift 25 blocks square. Our own design."""
    p = Plan(base, 73, 73)
    c, f, r = 36, -13, 28
    p.floor(0, 0, 72, 72, CONCRETE)
    p.fill(c - r - 2, f - 1, c - r - 2, c + r + 2, -2, c + r + 2, CONCRETE)
    p.clear(c - r, f + 1, c - r, c + r, -4, c + r)
    p.floor(c - r, c - r, c + r, c + r, EPOXY, f)
    for x in (c - 14, c + 14):                                         # pillars round the lift
        for z in (c - 14, c + 14):
            p.fill(x - 1, f + 1, z - 1, x + 1, -4, z + 1, PRECAST)
            p.walls(x - 1, f + 1, z - 1, x + 1, f + 2, z + 1, HAZARD)
    for k in (c - r, c + r):
        p.fill(k, f + 1, c - r, k, f + 2, c + r, HAZE)
        p.fill(c - r, f + 1, k, c + r, f + 2, k, HAZE)
    for x in range(c - r + 4, c + r, 8):                               # lights in the ceiling
        for z in range(c - r + 4, c + r, 8):
            if max(abs(x - c), abs(z - c)) > 13:
                p.set(x, -4, z, LAMP)
    a, b = c - 12, c + 12                                              # the shaft and the platform, on its way up
    p.clear(a, f + 1, a, b, -1, b)
    p.walls(a - 1, -4, a - 1, b + 1, -1, b + 1, PRECAST)
    p.clear(a, -4, a, b, -1, b)
    p.frame(a - 1, a - 1, b + 1, b + 1, -1, HAZARD)
    p.floor(a, a, b, b, FLIGHT, -7)
    p.frame(a, a, b, b, -7, HAZARD)
    p.fill(c, -7, a + 2, c, -7, b - 2, YELLOW_Z)
    for x in (a + 1, b - 1):
        for z in (a + 1, b - 1):
            p.fill(x, f + 1, z, x, -8, z, girder('y'))
    for x in range(a - 1, b + 2):                                      # a rail round the hole, open on the south side
        p.set(x, 0, a - 2, YELLOW_RAIL)
    for z in range(a - 2, b + 2):
        p.set(a - 2, 0, z, YELLOW_RAIL)
        p.set(b + 2, 0, z, YELLOW_RAIL)
    for x in (a - 2, b + 2):
        p.fill(x, 0, b + 2, x, 3, b + 2, HAZARD)
        p.set(x, 4, b + 2, RED_LAMP)
    for s in (-1, 1):                                                  # parking on both sides below
        spot(p, 'Jet fighter', c + s * 20, c - r + 2, f)
        spot(p, 'Jet fighter', c + s * 20, c + 4, f)
    for z in (c - 26, c + 14):
        p.frame(c - 8, z, c + 8, z + 11, f, WHITE)
    # stairs down, under a small house
    x, z = 4, 58
    p.room(x, 0, z - 10, x + 6, 3, z + 4, PRECAST, None, DECK_GRAY)
    p.door(x + 3, 0, z + 4, SECURITY_DOOR, 'south')
    p.fill(x + 2, 1, z - 10, x + 4, 2, z - 10, CURTAIN_GLASS)
    n = -1 - f
    p.fill(x + 1, f, z - n - 3, x + 5, -1, z + 1, CONCRETE)
    for i in range(n):
        p.fill(x + 2, -1 - i, z - i, x + 4, -1 - i, z - i, stair(PLATE, 'south'))
        p.clear(x + 2, -i, z - i, x + 4, 2 if i < 9 else min(-1, 3 - i), z - i)
    e = z - n
    p.clear(x + 2, f + 1, e - 2, x + 4, f + 4, e)
    p.floor(x + 2, e - 2, x + 4, e, PLATE, f)
    p.clear(x + 5, f + 1, e - 2, c - r, f + 3, e)
    p.set(x + 3, f + 4, e - 1, LAMP)
    # the control cabin above, and the crew's things below
    p.room(56, 0, 40, 66, 4, 50, PRECAST, TILE, DECK_GRAY)
    p.fill(56, 1, 42, 56, 3, 48, BRIDGE_GLASS)
    p.fill(58, 1, 40, 64, 3, 40, BRIDGE_GLASS)
    p.door(61, 0, 50, SECURITY_DOOR, 'south')
    p.put('office/desk_ops', 58, 0, 45, 270)
    p.set(61, 4, 45, LAMP)
    p.put('hangar/tool_chest', c - r + 1, f + 1, c, 270)
    p.put('hangar/missile_rack', c, f + 1, c - r + 3, 0)
    p.put('hangar/tow_tractor', c + 4, f + 1, c + 20, 0)
    p.put('hangar/power_cart', c - 6, f + 1, c + 22, 0)
    p.words('KEEP CLEAR OF THE LIFT', c + 0.5, -2.8, a + 0.04, 0, 2, 'yellow')
    p.fill(c, -1, b + 2, c, -1, 72, YELLOW_Z)
    return p


def turntable_hangar(base):
    """A round hangar: ten pockets for fighters round a turntable, one of them the way in. Our own design, after the engine sheds of railways."""
    p = Plan(base, 91, 91)
    c, r, hub, n = 45, 42, 14, 10
    p.disc(c, c, 45, -1, CONCRETE)
    p.disc(c, c, r, -1, EPOXY)
    p.disc(c, c, hub, -1, PLATE)
    p.disc(c, c, hub, -1, HAZARD, hub - 1)
    p.fill(c - 2, -1, c - hub + 1, c + 2, -1, c + hub - 1, FLIGHT)
    p.fill(c, -1, c - hub + 1, c, -1, c + hub - 1, YELLOW_Z)
    for x in range(c - r, c + r + 1):
        for z in range(c - r, c + r + 1):
            d = math.hypot(x - c, z - c)
            if d > r + 0.3:
                continue
            y = 9 if d > r - 3 else 10 if d > r - 10 else 11 if d > r - 17 else 12 if d > hub + 2 else 0
            if y:
                p.set(x, y, z, HAZE if (round(d) % 7) else DECK_GRAY)
                p.set(x, y + 1, z, HAZE) if round(d) in (r - 3, r - 10, r - 17) else None
            if d > r - 0.7:
                p.fill(x, 0, z, x, 9, z, CORRUGATED)
                p.fill(x, 0, z, x, 1, z, PRECAST)
                p.fill(x, 4, z, x, 6, z, HANGAR_GLASS) if (round(math.degrees(math.atan2(z - c, x - c))) % 12) > 3 else None
    p.tube(c, c, hub + 3, 12, 16, HANGAR_GLASS, None)                  # a glass drum and a dome over the turntable
    p.tube(c, c, hub + 3, 16, 16, HAZE, None)
    for y, k in ((17, hub + 3), (18, hub), (19, hub - 4), (20, hub - 9)):
        p.disc(c, c, k, y, WHITE, k - 5 if k > 6 else None)
    for i in range(n):                                                 # walls between the pockets, thin toward the middle
        t = math.radians(90 + 18 + i * 36)
        for k in range(hub + 5, r):
            x, z = c + round(k * math.cos(t)), c + round(k * math.sin(t))
            p.fill(x, 0, z, x, 10 if k > r - 10 else 11 if k > r - 17 else 12, z, PANEL)
            p.fill(x, 0, z, x, 1, z, NAVY)
        x, z = c + round((hub + 4) * math.cos(t)), c + round((hub + 4) * math.sin(t))
        p.fill(x, 0, z, x, 15, z, girder('y'))
        m = t + math.radians(18)
        for k in (hub + 9, hub + 17, hub + 24):
            x, z = c + round(k * math.cos(m)), c + round(k * math.sin(m))
            for y in range(13, 6, -1):
                if p.get(x, y, z) == 'air' and p.get(x, y + 1, z) != 'air':
                    p.set(x, y, z, LAMP)
                    break
        if i != n - 1:                                                 # a yellow line into every pocket, and its number
            for k in range(hub + 1, r - 4):
                x, z = c + round(k * math.cos(m)), c + round(k * math.sin(m))
                p.set(x, -1, z, HAZARD if k % 3 else WHITE)
            k = r - 1.5
            p.words(str(i + 1), c + 0.5 + k * math.cos(m), 6.4, c + 0.5 + k * math.sin(m), math.degrees(m) + 90 - 0, 5)
    p.clear(c - 10, 0, c + r - 4, c + 10, 8, 90)                       # the way in, on the south side
    for x in (c - 11, c + 11):
        p.fill(x, 0, c + r - 6, x, 10, c + r + 1, PRECAST)
    p.fill(c - 11, 9, c + r - 5, c + 11, 10, c + r + 1, PRECAST)
    p.fill(c - 10, 8, c + r + 1, c + 10, 8, c + r + 1, HAZARD)
    p.floor(c - 11, c + r - 4, c + 11, 90, CONCRETE)
    p.fill(c, -1, c + hub + 1, c, -1, 90, YELLOW_Z)
    p.words('TURNTABLE HANGAR', c + 0.5, 9.2, c + r + 2.05, 0, 3)
    p.set(c - 11, 11, c + r + 1, GREEN_LAMP)
    p.set(c + 11, 11, c + r + 1, RED_LAMP)
    return p


NATO_MODERN = [('sunshade_line', 'Fighter sunshades, five bays', 'hangars', sunshade_line), ('stealth_hangar', 'Stealth fighter hangar, four bays', 'hangars', stealth_hangar), ('tail_hangar', 'Transport hangar with a tail tower', 'hangars', tail_hangar)]
NATO_OLD = [('belfast_hangar', 'Twin hangar with timber roofs', 'hangars', belfast_hangar), ('blue_glass_hangar', 'Navy hangar with blue glass', 'hangars', blue_glass_hangar), ('arch_hangar', 'Great concrete arch hangar', 'hangars', arch_hangar)]
RUSSIAN_MODERN = [('bomber_hall', 'Strategic bomber shelter', 'hangars', bomber_hall), ('arctic_hangar', 'Arctic hangar', 'hangars', arctic_hangar)]
RUSSIAN_OLD = [('soviet_shelters', 'Soviet jet shelters under grass', 'hangars', soviet_shelters), ('shukhov_hangar', 'Hangar under a steel net', 'hangars', shukhov_hangar), ('mig_workshop', 'Soviet air regiment workshop', 'hangars', mig_workshop),
               ('shuttle_hall', 'Space shuttle hall', 'hangars', shuttle_hall)]
FICTION = [('lift_hangar', 'Underground hangar with a lift', 'hangars', lift_hangar), ('turntable_hangar', 'Round hangar with a turntable', 'hangars', turntable_hangar)]
BUILDINGS = NATO_MODERN + NATO_OLD + RUSSIAN_MODERN + RUSSIAN_OLD + FICTION
del STONE
