"""Spawn buildings, headquarters and everything a base needs. Garages and halls stand empty: the vehicles are yours."""
import math

from plan import *  # noqa: F401,F403
from plan import Plan, girder, slab, stair


def _windows(p, xs, y0, y1, z, wide=2, glass=CURTAIN_GLASS):
    for x in xs:
        p.fill(x, y0, z, x + wide - 1, y1, z, glass)


def _windows_side(p, zs, y0, y1, x, wide=2, glass=CURTAIN_GLASS):
    for z in zs:
        p.fill(x, y0, z, x, y1, z + wide - 1, glass)


def _camo(p, pattern, box):
    from gallery import camo_mix
    camo_mix(p, pattern, *box)


# ---------------------------------------------------------------- spawn and headquarters

def naval_headquarters(base):
    """Main spawn building: a domed hall with six kiosks for choosing a class, a gallery, a briefing room and offices in two wings."""
    p = Plan(base, 89, 49)
    c = 44
    p.floor(0, 0, 88, 48, QUAY)
    # wings, two floors
    for a, b in ((2, 28), (60, 86)):
        p.room(a, 0, 8, b, 10, 32, PRECAST, TILE, HAZE)
        p.floor(a + 1, 9, b - 1, 31, TILE, 5)
        p.fill(a, 5, 8, b, 5, 8, NAVY)
        p.fill(a, 5, 32, b, 5, 32, NAVY)
        for x in (a, b):
            p.fill(x, 5, 8, x, 5, 32, NAVY)
        p.frame(a, 8, b, 32, 12, slab(PRECAST))
        xs = range(a + 3, b - 2, 5)
        for y in (1, 7):
            _windows(p, xs, y, y + 2, 32)
            _windows(p, xs, y, y + 2, 8)
            _windows_side(p, range(11, 30, 5), y, y + 2, a if a < c else b)
        for x in range(a + 1, b, 5):                                   # pilasters
            p.fill(x, 0, 33, x, 10, 33, PRECAST)
            p.set(x, 11, 33, stair(PRECAST, 'north'))
        for y in (4, 10):
            for x in (a + 7, b - 7):
                for z in (14, 26):
                    p.set(x, y, z, LAMP)
        p.fill(a + 1, 0, 20, b - 1, 4, 20, PANEL)
        p.fill(a + 1, 6, 20, b - 1, 10, 20, PANEL)
        for y in (0, 6):
            p.door((a + b) // 2, y, 20, OFFICE_DOOR, 'south')
    # the hall
    x0, x1, z0, z1, top = 28, 60, 4, 34, 13
    p.room(x0, 0, z0, x1, top, z1, PRECAST, 'polished_diorite', PRECAST)
    p.frame(x0, z0, x1, z1, top + 2, PRECAST)
    p.fill(x0 + 3, 1, z0, x1 - 3, 10, z0, CURTAIN_GLASS)
    for x in range(x0 + 3, x1 - 2, 5):
        p.fill(x, 0, z0, x, 11, z0, PRECAST)
    for x in (x0, x1):                                                 # doors to the wings
        p.clear(x, 0, 22, x, 3, 25)
        p.clear(x, 6, 22, x, 8, 25)
    # portico: columns, steps, a pediment
    p.fill(x0 + 3, -1, 35, x1 - 3, 0, 41, PRECAST)
    p.floor(x0 + 1, 5, x1 - 1, 33, 'polished_diorite', 0)
    p.clear(x0 + 1, 0, z0 + 1, x1 - 1, top, z1 - 1)
    p.floor(x0, z0, x1, z1, 'polished_diorite')
    p.fill(x0 + 3, -1, 35, x1 - 3, -1, 41, PRECAST)
    p.clear(x0 + 3, 0, 35, x1 - 3, 0, 41)
    for x in range(x0 + 4, x1 - 3, 6):
        p.fill(x, 0, 40, x, 11, 40, PRECAST)
        p.set(x, 0, 41, stair(PRECAST, 'north'))
        p.set(x, 11, 41, stair(PRECAST, 'north', 'top'))
    p.fill(x0 + 2, 12, 35, x1 - 2, 13, 41, PRECAST)
    for i in range(7):
        p.fill(x0 + 2 + i * 2, 14 + i, 35, x1 - 2 - i * 2, 14 + i, 41, PRECAST)
        for s, d in ((x0 + 2 + i * 2, 'east'), (x1 - 2 - i * 2, 'west')):
            p.fill(s, 14 + i, 35, s, 14 + i, 41, stair(PRECAST, d))
    p.fill(c - 4, 15, 41, c + 4, 16, 41, NAVY)
    p.put('naval/anchor', c, 14.2, 41.6, 0)
    p.words('NAVAL HEADQUARTERS', c + 0.5, 12.45, 42.05, 0, 5, 'dark_blue')
    for i in range(3):                                                 # broad steps
        p.fill(x0 + 3, -1, 42 + i, x1 - 3, -1, 42 + i, QUAY)
    # glass front and doors
    p.fill(x0 + 5, 1, z1, x1 - 5, 10, z1, CURTAIN_GLASS)
    for x in range(x0 + 9, x1 - 8, 5):
        p.fill(x, 0, z1, x, 11, z1, PRECAST)
    p.clear(c - 2, 0, z1, c + 2, 4, z1)
    for x in (c - 3, c + 3):
        p.fill(x, 0, z1, x, 5, z1, NAVY)
    p.fill(c - 3, 5, z1, c + 3, 5, z1, NAVY)
    # dome over the hall
    p.tube(c, 19, 10, top + 1, top + 4, PRECAST)
    for k in range(0, 360, 30):
        x, z = round(c + 10 * math.cos(math.radians(k))), round(19 + 10 * math.sin(math.radians(k)))
        p.fill(x, top + 2, z, x, top + 3, z, CURTAIN_GLASS)
    p.dome(c, 19, 10, top + 5, 'oxidized_copper')
    p.disc(c, 19, 9, top + 1, 'air')
    p.disc(c, 19, 9, top + 5, 'air')
    p.fill(c, top + 15, 19, c, top + 16, 19, PRECAST)
    p.set(c, top + 17, 19, 'waxed_exposed_lightning_rod[facing=up]')
    # floor compass, kiosks round it, the desk at the back
    for r, s in ((9, NAVY), (8, 'polished_diorite'), (6, HAZARD), (5, 'polished_diorite')):
        p.disc(c, 20, r, -1, s)
    for k in range(1, 8):
        for dx, dz in ((k, 0), (-k, 0), (0, k), (0, -k)):
            p.set(c + dx, -1, 20 + dz, NAVY)
    p.set(c, 0, 20, 'lodestone')
    for i, (x, z) in enumerate(((32, 12), (32, 19), (32, 29), (56, 12), (56, 19), (56, 29))):
        s = 1 if x < c else -1
        p.fill(x - s * 2, 0, z - 2, x - s * 2, 4, z + 2, NAVY)
        p.fill(x - s * 1, 0, z - 2, x + s, 0, z - 2, LIGHT_GRAY)
        p.fill(x - s * 1, 0, z + 2, x + s, 0, z + 2, LIGHT_GRAY)
        p.set(x + s, 0, z - 1, LIGHT_GRAY)
        p.set(x + s, 0, z + 1, LIGHT_GRAY)
        p.set(x + s, 0, z, 'target')
        p.fill(x - s * 2, 4, z - 2, x, 4, z + 2, slab(NAVY, 'top'))
        p.set(x - s, 3, z, 'copper_lantern[hanging=true]')
        p.words(('BATTLESHIP', 'CARRIER', 'SUBMARINE', 'AIRCRAFT', 'TANK', 'PATROL BOAT')[i], x + s * 1.05 + 0.5 - s * 0.5, 4.15, z + 0.5, 270 if s > 0 else 90, 1.8)
        p.person(('officer_1', 'pilot_2', 'submariner_3', 'pilot_1', 'tanker_1', 'gunner_2')[i], x - s, 0, z, 270 if s > 0 else 90)
    p.fill(c - 6, 0, 8, c + 6, 0, 8, NAVY)
    p.fill(c - 6, 1, 8, c + 6, 1, 8, slab(PRECAST))
    p.screens(c - 6, 5, c + 6, 4)
    p.person('officer_3', c - 2, 0, 7, 0)
    p.person('officer_4', c + 2, 0, 7, 0)
    # gallery along both sides of the hall, joined by the wings' upper floors
    for x, s in ((x0 + 1, 1), (x1 - 1, -1)):
        a, b = sorted((x, x + s * 2))
        for z in range(z0 + 1, z1):
            for xx in range(a, b + 1):
                p.set(xx, 5, z, 'polished_diorite')
            p.set(x + s * 2, 6, z, HANDRAIL)
        for z in (8, 15, 24, 32):
            p.fill(x + s * 2, 0, z, x + s * 2, 4, z, PRECAST)
    for k in range(0, 24, 6):
        p.set(x0 + 5, top + 1, 7 + k, LAMP)
        p.set(x1 - 5, top + 1, 7 + k, LAMP)
    # stairs in each wing
    for a, s in ((24, -1), (64, 1)):
        for i in range(6):
            p.set(a + s * i, i, 30, stair(PRECAST, 'west' if s < 0 else 'east'))
            p.set(a + s * i, i, 31, stair(PRECAST, 'west' if s < 0 else 'east'))
            p.clear(a + s * i, max(5, i + 1), 30, a + s * i, 8, 31)
            if i:
                p.fill(a + s * i, 0, 30, a + s * i, i - 1, 31, PRECAST)
        p.fill(min(a, a + s * 4), 6, 29, max(a, a + s * 4), 6, 29, HANDRAIL)
    # west wing: briefing room and mess; east wing: operations and staff offices
    p.put('office/lectern_flag', 6, 0, 14, 270)
    p.set(3, 2, 14, 'raw_gold_block')
    for x in (11, 14, 17, 20):
        for z in (11, 13, 15, 17):
            p.put('hangar/ready_room_chair', x, 0, z, 90)
    p.put('office/map_table', 15, 6, 14, 0)
    for z in (11, 17):
        p.put('office/desk_ops', 8, 6, z, 270)
        p.put('office/desk_ops', 22, 6, z, 90)
    for y in (0, 6):
        for x in (65, 71, 77, 83):
            p.put('office/desk', x, y, 12, 0)
            p.put('office/chair_office', x, y, 14, 180)
        p.put('office/filing_cabinets', 72, y, 18, 180)
        p.put('office/filing_cabinets', 80, y, 18, 180)
    for x in (6, 10, 14):
        p.put('office/bench', x, 0, 25, 0)
    p.put('office/vending_machine', 4, 0, 30, 180)
    p.put('office/vending_machine', 6, 0, 30, 180)
    for x in (66, 72, 78):
        p.put('office/bench', x, 0, 23, 0)
    # outside: flags, hedges, lamps
    for x, flag in ((18, 'waxed_exposed_lightning_rod'), (22, 'waxed_weathered_lightning_rod'), (66, 'waxed_weathered_lightning_rod'), (70, 'waxed_exposed_lightning_rod')):
        p.fill(x, 0, 42, x, 7, 42, 'polished_tuff_wall')
        p.set(x, 8, 42, f'{flag}[facing=up]')
    for a, b in ((3, 14), (74, 85)):
        p.fill(a, -1, 36, b, -1, 40, GRASS)
        p.frame(a, 36, b, 40, 0, LEAVES)
        p.tree((a + b) // 2, 38)
    for x in (16, 28, 60, 72):
        p.lamp_post(x, 46)
    return p


def parade_plaza(base):
    """Open spawn square: a pool and anchor monument in the middle, eight flagpoles, benches, trees and four ways out."""
    p = Plan(base, 73, 73)
    c = 36
    p.floor(0, 0, 72, 72, GRASS)
    p.disc(c, c, 34, -1, PRECAST)
    p.disc(c, c, 32, -1, QUAY)
    p.disc(c, c, 25, -1, NAVY)
    p.disc(c, c, 24, -1, QUAY)
    p.disc(c, c, 14, -1, PRECAST)
    for a, b, d, e in ((c - 5, 0, c + 5, 72), (0, c - 5, 72, c + 5)):
        for x in range(a, d + 1):
            for z in range(b, e + 1):
                if (x - c) ** 2 + (z - c) ** 2 > 190:
                    edge = abs(x - c) == 5 if a == c - 5 else abs(z - c) == 5
                    p.set(x, -1, z, PRECAST if edge else QUAY)
    # the pool and the monument
    p.disc(c, c, 11, 0, PRECAST)
    p.disc(c, c, 10, 0, 'water')
    p.disc(c, c, 10, -1, NAVY)
    for k in range(8):
        x, z = round(c + 8 * math.cos(math.pi / 4 * k)), round(c + 8 * math.sin(math.pi / 4 * k))
        p.set(x, -1, z, LAMP)
    p.disc(c, c, 4, 0, PRECAST)
    p.disc(c, c, 3, 1, PRECAST)
    p.disc(c, c, 2, 2, NAVY)
    p.put('base/statue_anchor', c, 3, c, 0)
    for dx, dz, yaw in ((0, 12.6, 0), (0, -12.6, 180), (12.6, 0, 270), (-12.6, 0, 90)):
        p.words('FAIR WINDS AND FOLLOWING SEAS', c + dx * 0.265 + 0.5, 1.4, c + dz * 0.265 + 0.5, yaw, 0.8) if dx == 0 and dz > 0 else None
    # flags, benches, lamps and trees in rings
    flags = ('waxed_exposed_lightning_rod', 'waxed_weathered_lightning_rod', 'waxed_oxidized_lightning_rod')
    for k in range(8):
        t = math.pi / 4 * k + math.pi / 8
        x, z = round(c + 21 * math.cos(t)), round(c + 21 * math.sin(t))
        p.set(x, 0, z, PRECAST)
        p.fill(x, 1, z, x, 9, z, 'polished_tuff_wall')
        p.set(x, 10, z, f'{flags[k % 3]}[facing=up]')
        t = math.pi / 4 * k + math.pi / 4
        if k % 2 == 0:
            x, z = round(c + 27 * math.cos(t)), round(c + 27 * math.sin(t))
            p.put('office/bench', x, 0, z, 0 if z < c else 180)
            for d in (-3, 3):
                p.lamp_post(x + d, z)
    for x, z in ((6, 6), (13, 5), (5, 13), (66, 6), (59, 5), (67, 13), (6, 66), (5, 59), (13, 67), (66, 66), (67, 59), (59, 67)):
        p.tree(x, z, 0, 6 if (x + z) % 2 else 5)
    for x, z in ((8, 20), (64, 20), (8, 52), (64, 52)):
        p.disc(x, z, 2, 0, LEAVES)
    return p


# ---------------------------------------------------------------- base

def main_gate(base):
    """Base entrance with two lanes in and one out, guard booths, blast walls and an arch."""
    p = Plan(base, 57, 27)
    p.floor(0, 0, 56, 26, GRASS)
    p.floor(16, 0, 40, 26, ASPHALT)
    c = 28
    for x in (22, 28, 34):
        p.dashes(x, 0, x, 26, WHITE, 3, 2)
    for a, b in ((0, 14), (42, 56)):
        p.fill(a, 0, 12, b, 3, 12, BLAST)
        p.fill(a, 4, 12, b, 4, 12, RAZOR)
        for x in range(a, b + 1, 7):
            p.fill(x, 0, 12, x, 4, 12, CONCRETE)
            p.set(x, 5, 12, LAMP)
    for x in (15, 41):
        p.fill(x - 1, 0, 11, x + 1, 8, 13, PRECAST)
    p.fill(14, 7, 11, 42, 9, 13, PRECAST)
    p.fill(14, 10, 11, 42, 10, 13, slab(NAVY))
    p.fill(15, 7, 13, 41, 9, 13, NAVY)
    p.words('NAVAL BASE', c + 0.5, 7.4, 14.05, 0, 6)
    p.set(17, 8, 13, 'white_glazed_terracotta[facing=south]')
    p.set(39, 8, 13, 'white_glazed_terracotta[facing=south]')
    for x in range(18, 40, 5):
        p.set(x, 7, 12, LAMP)
    for x, bar in ((22, 19), (34, 37)):
        p.fill(x - 1, -1, 7, x + 1, -1, 18, QUAY)
        p.put('base/guard_booth', x, 0, 16, 0)
        p.put('base/barrier_arm', bar, 0, 9, 0)
        p.fill(x, 0, 20, x, 0, 23, 'jungle_fence')
        p.fill(x, 0, 4, x, 0, 6, 'jungle_fence')
    p.put('base/barrier_arm', 28, 0, 9, 0)
    for x in (12, 44):
        p.put('base/camera_pole', x, 0, 15, 0)
    p.put('base/road_sign', 43, 0, 24, 0)
    p.put('base/sentry_gun', 12, 0, 18, 0)
    p.disc(12, 18, 2, 0, SANDBAGS, 1)
    for i, x in enumerate((46, 50, 54)):
        p.fill(x, 0, 20, x, 7, 20, 'polished_tuff_wall')
        p.set(x, 8, 20, ('waxed_exposed_lightning_rod', 'waxed_weathered_lightning_rod', 'waxed_oxidized_lightning_rod')[i] + '[facing=up]')
    p.person('soldier_2', 20, 0, 17, 0)
    return p


def ammo_bunker(base):
    """Earth-covered magazine with a steel door and blast walls in front. Ammunition stacked inside."""
    p = Plan(base, 33, 39)
    p.floor(0, 0, 32, 38, GRASS)
    c = 16
    for y in range(0, 9):                                              # the mound
        k = [0, 0, 1, 2, 3, 4, 6, 8, 10][y]
        p.fill(2 + k, y, 1 + k, 30 - k, y, 26, GRASS)
    p.vault(8, 24, 12, 26, 0, 7, CONCRETE, 2)
    p.floor(8, 12, 24, 38, CONCRETE)
    p.fill(9, 0, 11, 23, 5, 11, CONCRETE)
    # headwall and wing walls
    p.fill(6, 0, 27, 26, 8, 27, CONCRETE)
    p.fill(4, 0, 27, 5, 5, 27, CONCRETE)
    p.fill(27, 0, 27, 28, 5, 27, CONCRETE)
    p.fill(6, 9, 27, 26, 9, 27, slab(CONCRETE))
    p.clear(c - 3, 0, 26, c + 3, 4, 27)
    p.fill(c - 4, 0, 28, c - 4, 5, 28, HAZARD)
    p.fill(c + 4, 0, 28, c + 4, 5, 28, HAZARD)
    p.fill(c - 4, 5, 28, c + 4, 5, 28, HAZARD)
    p.fill(c - 3, 0, 27, c - 2, 4, 27, STEEL)
    p.fill(c + 2, 0, 27, c + 3, 4, 27, STEEL)
    p.words('MAGAZINE 7\nNO OPEN FLAMES', c + 0.5, 6.0, 28.05, 0, 2)
    p.set(c - 6, 2, 28, 'crimson_button[face=wall,facing=south]')
    for z in (15, 22):
        p.set(c, 5, z, LAMP)
        p.set(c, 6, z, CONCRETE)
    p.crates(11, 0, 13, 'fletching_table', ((2, 2), (2, 1)))
    p.crates(11, 0, 17, 'fletching_table', ((2, 2), (1, 2)))
    p.crates(11, 0, 21, 'hay_block[axis=y]', ((2, 2), (2, 0)))
    p.put('cargo/missile_crates', 20, 0, 15, 0)
    p.put('cargo/missile_crates', 20, 0, 20, 0)
    p.put('cargo/ammo_stack', 21, 0, 24, 90)
    p.put('base/ammo_pallet', c, 0, 13, 0)
    p.put('base/ammo_pallet', c, 0, 15, 0)
    p.put('hangar/bomb_rack_cart', c, 0, 19, 0)
    p.fill(c - 6, 0, 35, c + 6, 3, 35, BLAST)                          # wall opposite the door
    p.fill(c - 6, 0, 36, c + 6, 0, 36, HESCO)
    for x in (2, 30):
        p.lamp_post(x, 34)
    p.put('hangar/forklift', c - 6, 0, 31, 90)
    return p


def fuel_depot(base):
    """Four storage tanks inside a low wall, with pipes, a pump house and a filling point."""
    p = Plan(base, 57, 57)
    p.floor(0, 0, 56, 56, CONCRETE)
    p.walls(2, 0, 2, 54, 1, 42, CONCRETE)
    p.fill(2, 2, 2, 54, 2, 2, slab(CONCRETE))
    for x in (2, 54):
        p.fill(x, 2, 2, x, 2, 42, slab(CONCRETE))
    p.floor(3, 3, 53, 41, 'cracked_stone_bricks')
    for i, (x, z) in enumerate(((15, 13), (41, 13), (15, 31), (41, 31))):
        high = 9 if i % 2 == 0 else 7
        p.tube(x, z, 8, 0, high, PANEL, None)
        p.tube(x, z, 8, high - 1, high - 1, HULL_RED if i < 2 else NAVY, None)
        p.disc(x, z, 8, high + 1, HAZE)
        p.disc(x, z, 5, high + 2, slab(HAZE))
        p.disc(x, z, 8, high + 2, GUARD, 7)
        p.ladder(x, 0, high + 1, z + 9, 'south')
        p.set(x, high + 2, z + 8, 'air')
        p.set(x, high + 2, z, 'chiseled_tuff_bricks')
        p.fill(x + (9 if x < 28 else -9), 0, z, 28, 0, z, 'purpur_pillar[axis=x]')
        p.set(x + (10 if x < 28 else -10), 1, z, 'pale_oak_button[face=floor,facing=north]')
        p.words(f'TANK {i + 1}', x + 0.5, 4, z + 9.2 if z > 20 else z + 9.2, 0, 3, 'dark_blue')
    p.fill(28, 0, 13, 28, 0, 46, 'purpur_pillar[axis=z]')
    p.set(28, 0, 42, 'purpur_pillar[axis=z]')
    p.set(28, 1, 42, CONCRETE)
    p.room(23, 0, 45, 33, 4, 51, HAZE, SHOP_FLOOR, DECK_GRAY)
    p.door(28, 0, 51, FIRE_DOOR, 'south')
    for x in (25, 31):
        p.set(x, 2, 51, CURTAIN_GLASS)
        p.set(x, 0, 47, 'smoker[facing=south]')
    p.set(28, 4, 48, LAMP)
    for x in (8, 14, 42, 48):                                          # filling point
        p.fill(x, -1, 46, x + 3, -1, 54, ASPHALT)
        p.put('airfield/fuel_pump', x - 1, 0, 50, 270)
    for a, b in ((5, 19), (39, 53)):
        p.fill(a, 5, 47, b, 5, 53, HAZE)
        for x, z in ((a, 47), (b, 47), (a, 53), (b, 53)):
            p.fill(x, 0, z, x, 4, z, girder('y'))
        p.fill(a, 5, 53, b, 5, 53, HULL_RED)
        for x in (a + 4, b - 4):
            p.set(x, 5, 50, LAMP)
    for x in (4, 52):
        p.set(x, 0, 44, 'red_candle[candles=4]')
        p.put('naval/fire_monitor', x, 0, 45, 180)
    return p


def operations_center(base):
    """Modern command building: glass entrance, big-screen floor, server room, offices upstairs, aerials on the roof."""
    p = Plan(base, 47, 37)
    p.floor(0, 0, 46, 36, QUAY)
    p.room(3, 0, 3, 43, 10, 29, PRECAST, EPOXY, DECK_GRAY)
    p.floor(4, 4, 42, 28, TILE, 5)
    p.walls(3, 1, 3, 43, 3, 29, ARMOR_GLASS)
    p.walls(3, 7, 3, 43, 9, 29, ONE_WAY)
    for x in range(3, 44, 5):
        for z in (3, 29):
            p.fill(x, 0, z, x, 11, z, PRECAST)
    for z in range(3, 30, 5):
        for x in (3, 43):
            p.fill(x, 0, z, x, 11, z, PRECAST)
    p.fill(3, 0, 28, 3, 11, 29, PRECAST)
    p.fill(43, 0, 28, 43, 11, 29, PRECAST)
    p.frame(3, 3, 43, 29, 12, slab(HAZE))
    # ground floor: hall, watch floor two storeys high, server room
    p.fill(4, 0, 19, 42, 4, 19, PANEL)
    p.fill(30, 0, 4, 30, 4, 18, PANEL)
    p.clear(8, 5, 6, 26, 5, 16)
    p.frame(7, 5, 27, 17, 6, HANDRAIL)
    p.door(17, 0, 19, SECURITY_DOOR, 'south')
    p.door(36, 0, 19, SECURITY_DOOR, 'south')
    p.fill(8, 1, 4, 26, 4, 4, NAVY)
    for x in (11, 17, 23):
        p.screens(x - 2, 2, x + 2, 4)
    for x in (10, 14, 20, 24):
        for z in (10, 14):
            p.put('office/desk_ops', x, 0, z, 180)
            p.put('office/chair_office', x, 0, z + 1, 180)
    p.person('officer_2', 17, 0, 16, 180)
    for x in (32, 35, 38, 41):
        p.fill(x, 0, 6, x, 2, 15, 'birch_wood[axis=y]')
    p.fill(42, 0, 4, 42, 1, 5, 'stripped_birch_wood[axis=y]')
    # hall
    p.fill(20, 0, 29, 26, 3, 29, ARMOR_GLASS)
    p.fill(23, 0, 29, 23, 3, 29, HAZE)
    for x in (22, 24):
        p.door(x, 0, 29, OFFICE_DOOR, 'south', 'left' if x == 22 else 'right')
        p.set(x, 2, 29, HAZE)
    p.fill(26, 0, 22, 31, 0, 22, NAVY)
    p.fill(26, 1, 22, 31, 1, 22, slab(PRECAST))
    p.person('officer_4', 29, 0, 21, 0)
    p.put('office/bench', 13, 0, 27, 180)
    for i in range(6):
        p.fill(35 + i, i, 26, 35 + i, i, 27, stair(PRECAST, 'east'))
        if i:
            p.fill(35 + i, 0, 26, 35 + i, i - 1, 27, PRECAST)
        p.clear(35 + i, max(5, i + 1), 26, 35 + i, 9, 27)
    p.fill(35, 6, 25, 39, 6, 25, HANDRAIL)
    # upstairs
    for x in (8, 14, 20, 26):
        p.put('office/desk', x, 6, 22, 0)
        p.put('office/chair_office', x, 6, 24, 180)
    p.put('office/map_table', 36, 6, 11, 0)
    p.fill(30, 6, 4, 30, 10, 18, FROSTED)
    p.door(30, 6, 11, OFFICE_DOOR, 'west')
    for x in (12, 22, 36):
        for z in (11, 24):
            p.set(x, 11, z, LAMP)
    for x in (12, 22):
        p.set(x, 5, 24, LAMP)
    p.set(36, 5, 11, LAMP)
    # roof and front
    p.put('sensor/comms_tower', 36, 12, 10, 0)
    p.put('sensor/sat_dish_ground', 12, 12, 11, 0, 'sensor/sat_dish_ground_dish', 'dish', 35)
    p.put('naval/satcom_dome_large', 22, 12, 9, 0)
    for x in (18, 20, 22):
        p.fill(x, 12, 22, x, 12, 23, 'stripped_birch_wood[axis=y]')
    p.fill(18, 4, 30, 28, 4, 33, slab(PRECAST, 'top'))
    for x in (18, 28):
        p.fill(x, 0, 33, x, 3, 33, 'smooth_quartz')
    p.words('OPERATIONS CENTER', 23.5, 4.55, 34.05, 0, 3, 'dark_blue')
    p.fill(4, 0, 32, 14, 0, 32, LEAVES)
    p.fill(32, 0, 32, 42, 0, 32, LEAVES)
    for x in range(1, 46, 4):
        if not 17 < x < 29:
            p.set(x, 0, 35, 'acacia_fence')
    return p


def motor_pool(base):
    """Vehicle yard: six garage bays 9 wide and 15 deep, a workshop with a pit, a wash bay and marked parking."""
    p = Plan(base, 73, 57)
    p.floor(0, 0, 72, 56, ASPHALT)
    p.room(2, 0, 2, 70, 8, 20, CORRUGATED, SHOP_FLOOR)
    p.walls(2, 0, 2, 70, 1, 20, OLIVE)
    p.gable(2, 2, 70, 20, 9, GREEN_ROOF, 'x', 1, CORRUGATED, step=3)
    for i in range(6):
        a = 4 + i * 11
        p.clear(a, 0, 20, a + 8, 6, 20)
        p.fill(a, 6 if i != 2 else 1, 20, a + 8, 6, 20, GARAGE)
        p.fill(a - 1, 0, 21, a - 1, 1, 21, HAZARD)
        p.fill(a, 7, 20, a + 8, 7, 20, HAZE)
        if i:
            p.fill(a - 2, 0, 3, a - 2, 5, 19, PANEL) if i in (3,) else p.fill(a - 2, 0, 14, a - 2, 7, 14, girder('y'))
        p.words(str(i + 1), a + 4.5, 6.9, 21.05, 0, 3)
        for z in (7, 14):
            p.set(a + 4, 8, z, LAMP)
        p.fill(a + 1, 8, 3, a + 1, 8, 19, girder('z'))
        _windows(p, (a + 2, a + 5), 4, 5, 2, 2, HANGAR_GLASS)
        p.dashes(a + 4, 22, a + 4, 28, WHITE, 2, 2)
    p.fill(39, -3, 6, 43, -1, 17, 'air')                               # inspection pit
    p.fill(38, -4, 5, 44, -4, 18, CONCRETE)
    p.walls(38, -4, 5, 44, -1, 18, CONCRETE)
    p.fill(40, -1, 5, 42, -1, 5, CONCRETE)
    p.ladder(41, -3, -1, 6, 'south')
    p.fill(41, -1, 7, 41, -1, 17, SAFETY_GRATE)
    p.fill(39, -1, 6, 39, -1, 17, SAFETY_GRATE)
    for z, x in ((5, 3), (8, 3), (12, 3)):
        p.set(x, 0, z, 'smithing_table')
    p.put('hangar/tool_chest', 6, 0, 4, 0)
    p.put('hangar/tool_chest', 50, 0, 4, 0)
    p.put('hangar/hoist', 62, 0, 7, 0)
    p.put('hangar/engine_stand', 67, 0, 8, 0)
    p.fill(68, 0, 13, 69, 1, 16, 'stripped_cherry_log[axis=y]')
    # yard: parking for eight, wash bay, fuel
    for i in range(9):
        p.fill(6 + i * 6, -1, 40, 6 + i * 6, -1, 52, WHITE)
    p.fill(6, -1, 52, 54, -1, 52, WHITE)
    p.fill(60, -1, 40, 68, -1, 52, 'cut_sandstone')
    p.fill(64, -1, 40, 64, -1, 52, GRATE)
    for x in (59, 69):
        p.fill(x, 0, 40, x, 4, 52, FROSTED)
        for z in (40, 46, 52):
            p.fill(x, 0, z, x, 5, z, HAZE)
    p.fill(59, 6, 40, 69, 6, 40, girder('x'))
    p.fill(59, 6, 52, 69, 6, 52, girder('x'))
    p.fill(59, 5, 40, 69, 5, 40, 'purpur_pillar[axis=x]')
    p.words('WASH', 64.5, 6.1, 53.05, 0, 2)
    p.put('airfield/fuel_pump', 56, 0, 34, 180)
    p.put('airfield/fuel_pump', 58, 0, 34, 180)
    p.put('cargo/jerrycan_rack', 2, 0, 30, 90)
    p.put('base/light_tower', 3, 0, 46, 90)
    p.fence_line(0, 56, 26, 56)
    p.fence_line(46, 56, 72, 56)
    for x in (27, 45):
        p.fill(x, 0, 56, x, 3, 56, CONCRETE)
        p.set(x, 4, 56, LAMP)
    p.put('base/barrier_arm', 31, 0, 55, 0)
    p.put('base/barrier_arm', 41, 0, 55, 180)
    return p


def warehouse(base):
    """Supply warehouse with loading docks, tall shelves of crates and an office."""
    p = Plan(base, 57, 49)
    p.floor(0, 0, 56, 48, ASPHALT)
    p.floor(2, 2, 54, 38, CONCRETE)
    p.room(2, 0, 2, 54, 11, 36, PANEL, SHOP_FLOOR)
    p.walls(2, 0, 2, 54, 2, 36, HAZE)
    p.walls(2, 10, 2, 54, 11, 36, NAVY)
    p.gable(2, 2, 54, 36, 12, CORRUGATED, 'x', 1, PANEL, step=6)
    for z in (10, 19, 28):
        for x in range(6, 53, 9):
            p.set(x, 11, z, LAMP)
    for i in range(5):                                                 # loading doors with rubber buffers
        a = 6 + i * 10
        p.clear(a, 0, 36, a + 4, 4, 36)
        p.fill(a, 4 if i % 2 else 0, 36, a + 4, 4, 36, GARAGE)
        for x in (a - 1, a + 5):
            p.fill(x, 0, 37, x, 0, 37, 'stripped_poplar_log[axis=y]')
            p.fill(x, 1, 37, x, 4, 37, HAZARD)
        p.fill(a - 1, 5, 37, a + 5, 5, 38, slab(NAVY, 'top'))
        p.words(str(i + 1), a + 2.5, 6.2, 37.05, 0, 3, 'dark_blue')
        for x in (a, a + 4):
            p.fill(x, -1, 38, x, -1, 47, WHITE)
    import random
    r = random.Random(7)
    goods = ('stripped_spruce_wood[axis=y]', 'hay_block[axis=y]', 'stripped_spruce_wood[axis=y]', 'fletching_table', 'barrel[facing=up]', 'stripped_cherry_log[axis=y]')
    for z in (6, 13, 20, 27):                                          # shelves
        for x in range(6, 43):
            for lvl in range(3):
                y = lvl * 3
                if (x - 6) % 6 == 0:
                    p.fill(x, y, z, x, y + 2, z + 1, girder('y'))
                else:
                    p.fill(x, y + 2, z, x, y + 2, z + 1, SAFETY_GRATE)
                    if r.random() < 0.72:
                        s = r.choice(goods)
                        for dz in (0, 1):
                            p.set(x, y, z + dz, s)
                            if r.random() < 0.5:
                                p.set(x, y + 1, z + dz, s)
    # office in the corner
    p.room(44, 0, 3, 53, 3, 12, PANEL, TILE, HAZE)
    p.fill(44, 1, 5, 44, 2, 7, CURTAIN_GLASS)
    p.fill(46, 1, 12, 48, 2, 12, CURTAIN_GLASS)
    p.door(51, 0, 12, OFFICE_DOOR, 'south')
    p.put('office/desk', 48, 0, 6, 0)
    p.put('office/filing_cabinets', 52, 0, 7, 90)
    p.set(48, 3, 8, LAMP)
    p.put('hangar/forklift', 48, 0, 20, 90)
    p.put('hangar/forklift', 10, 0, 32, 90)
    p.put('cargo/pallet_boxes', 30, 0, 32, 0)
    p.put('cargo/pallet_boxes', 33, 0, 32, 0)
    p.put('cargo/pallet_sacks', 40, 0, 32, 0)
    p.put('cargo/crate_large', 50, 0, 28, 0)
    p.put('cargo/cable_drum', 48, 0, 16, 0)
    return p


def coastal_battery(base):
    """Two armoured guns in concrete pits facing the sea, joined by a trench to a fire-control post and a magazine."""
    p = Plan(base, 61, 39)
    p.floor(0, 0, 60, 38, GRASS)
    for x in (13, 47):
        p.fill(x - 10, 0, 4, x + 10, 1, 24, GRASS)
        p.disc(x, 13, 9, 0, CONCRETE)
        p.disc(x, 13, 9, 1, CONCRETE)
        p.disc(x, 13, 7, 0, 'air')
        p.disc(x, 13, 7, 1, 'air')
        p.disc(x, 13, 8, -1, CONCRETE)
        p.disc(x, 13, 9, 2, SANDBAGS, 8)
        for z in range(1, 11):                                         # an open field of fire
            for xx in range(x - 5, x + 6):
                p.set(xx, 2, z, 'air')
        p.put('base/coastal_gun_mount', x, 0, 13, 180, 'base/coastal_gun_barrel', 'barrel', 10)
        p.crates(x - 5, 0, 16, 'fletching_table', ((1, 1),))
        p.put('base/ammo_pallet', x + 4, 0, 17, 0)
        p.clear(x - 1, 0, 20, x + 1, 1, 24)
        for y, z in ((0, 21), (0, 24)):
            p.fill(x - 1, -1, z, x + 1, -1, z, CONCRETE)
    # trench along the back
    p.fill(6, -4, 25, 54, -1, 29, CONCRETE)
    p.clear(7, -3, 26, 53, -1, 28)
    for x in range(8, 54, 9):
        p.set(x, -2, 25, LAMP)
    for x in (13, 47):
        for i in range(3):
            p.clear(x - 1, -1 - i, 24 + i, x + 1, -1, 24 + i)
            p.fill(x - 1, -2 - i, 24 + i, x + 1, -2 - i, 24 + i, CONCRETE)
            p.fill(x - 1, -1 - i, 24 + i, x + 1, -1 - i, 24 + i, stair(CONCRETE, 'north'))
    # fire-control post in the middle, half sunk
    p.room(24, -3, 8, 36, 3, 24, CONCRETE, CONCRETE, CONCRETE)
    p.fill(23, 4, 7, 37, 4, 25, CONCRETE)
    p.fill(25, 1, 8, 35, 1, 8, 'air')
    p.fill(24, 1, 9, 24, 1, 13, 'air')
    p.fill(36, 1, 9, 36, 1, 13, 'air')
    p.floor(25, 9, 35, 14, TILE, -1)
    p.clear(25, 0, 9, 35, 3, 14)
    p.ladder(30, -3, 0, 15, 'south')
    p.fill(30, -3, 14, 30, -1, 14, CONCRETE)
    p.set(30, 0, 14, 'air')
    p.set(30, 0, 15, 'air')
    p.clear(28, -3, 24, 32, -1, 25)
    p.door(30, -3, 24, 'waxed_copper_door', 'south')
    for x in (28, 29, 31, 32):
        p.fill(x, -3, 24, x, -1, 24, CONCRETE)
    p.set(30, -1, 24, CONCRETE)
    p.put('naval/big_eyes', 27, 0, 10, 180)
    p.put('naval/big_eyes', 33, 0, 10, 180)
    p.set(30, 0, 11, 'cartography_table')
    p.set(30, 3, 11, 'copper_lantern[hanging=true]')
    for x in (26, 34):
        p.set(x, -3, 22, 'jukebox')
        p.bed(x, -3, 19, 'green_bed', 'north')
    p.set(30, 3, 20, LAMP)
    p.put('sensor/gun_director_ww2', 30, 5, 15, 180)
    for x in (6, 54):
        p.put('base/bunker_gun', x, 0, 32, 0)
    p.put('base/tank_trap', 22, 0, 2, 20)
    for x in range(3, 60, 6):
        if abs(x - 13) > 6 and abs(x - 47) > 6:
            p.put('base/tank_trap', x, 0, 1, x * 17 % 90)
    p.fill(0, 0, 0, 60, 0, 0, 'cobweb')
    return p


def desert_outpost(base):
    """Forward base walled with HESCO: tents, a mortar pit, corner posts, a landing pad and a command tent."""
    p = Plan(base, 61, 61)
    p.floor(0, 0, 60, 60, 'cut_red_sandstone')
    p.floor(3, 3, 57, 57, 'smooth_red_sandstone')
    r = p.r
    for x in range(61):
        for z in range(61):
            p.set(x, -1, z, 'coarse_dirt' if r.random() < 0.08 else 'sand' if r.random() < 0.5 else 'sandstone' if r.random() < 0.05 else 'sand')
    p.walls(3, 0, 3, 57, 2, 57, HESCO)
    p.walls(4, 0, 4, 56, 0, 56, HESCO)
    p.walls(3, 3, 3, 57, 3, 57, RAZOR)
    p.clear(27, 0, 56, 33, 3, 57)
    for x in (26, 34):
        p.fill(x, 0, 56, x, 3, 58, HESCO)
    p.fill(24, 0, 53, 29, 1, 53, HESCO)                                # a bend behind the gate
    p.put('base/barrier_arm', 29, 0, 58, 0)
    for x, z in ((6, 6), (54, 6), (6, 54), (54, 54)):                  # corner posts
        p.fill(x - 3, 0, z - 3, x + 3, 2, z + 3, HESCO)
        p.fill(x - 3, 3, z - 3, x + 3, 3, z + 3, SANDBAGS)
        p.clear(x - 2, 3, z - 2, x + 2, 3, z + 2)
        for dx, dz in ((-3, -3), (3, -3), (-3, 3), (3, 3)):
            p.fill(x + dx, 4, z + dz, x + dx, 5, z + dz, 'cherry_fence')
        p.fill(x - 3, 6, z - 3, x + 3, 6, z + 3, NETTING)
        yaw = {(6, 6): 135, (54, 6): 225, (6, 54): 45, (54, 54): 315}[(x, z)]
        p.put('base/machine_gun_tripod', x, 3, z, yaw)
        s = 1 if x < 30 else -1
        for i in range(3):
            p.fill(x + s * (6 - i), i, z, x + s * (6 - i), i, z, stair(SANDBAGS, 'west' if s > 0 else 'east'))
            if i:
                p.fill(x + s * (6 - i), 0, z, x + s * (6 - i), i - 1, z, SANDBAGS)
        p.set(x + s * 3, 3, z, 'air')
    for i in range(3):
        p.tent(11, 12 + i * 9, 5, 7, TAN, 'x')
    p.tent(26, 8, 9, 9, OLIVE)
    p.put('base/field_kitchen', 41, 0, 11, 180)
    p.put('cargo/water_trailer', 45, 0, 13, 180)
    p.put('cargo/generator', 23, 0, 11, 0)
    p.put('sensor/sat_dish_ground', 30, 0, 21, 200, 'sensor/sat_dish_ground_dish', 'dish', 40)
    for x, z in ((25, 28), (30, 30)):                                  # mortar pits
        p.disc(x + 1, z + 4, 3, 0, SANDBAGS, 2)
        p.put('base/mortar_heavy', x + 1, 0, z + 4, 180, 'base/mortar_heavy_tube', 'tube', 60)
    p.disc(45, 36, 9, -1, MAT)
    p.disc(45, 36, 9, -1, HAZARD, 8)
    for dx in (-2, 2):
        p.fill(45 + dx, -1, 33, 45 + dx, -1, 39, WHITE)
    p.fill(44, -1, 36, 46, -1, 36, WHITE)
    p.put('cargo/airdrop', 15, 0, 44, 0)
    p.put('cargo/fuel_bladder', 17, 0, 50, 90)
    p.put('cargo/ammo_stack', 36, 0, 46, 0)
    p.put('cargo/medical_crates', 23, 0, 20, 0)
    p.crates(36, 0, 49, 'hay_block[axis=y]')
    p.put('base/toilet', 52, 0, 22, 90)
    p.put('base/toilet', 52, 0, 24, 90)
    p.fill(22, 0, 49, 22, 6, 49, 'polished_tuff_wall')
    p.set(22, 7, 49, 'waxed_exposed_lightning_rod[facing=up]')
    return p


BUILDINGS = [
    ('naval_headquarters', 'Naval headquarters', 'spawn', naval_headquarters), ('parade_plaza', 'Parade plaza', 'spawn', parade_plaza),
    ('main_gate', 'Main gate', 'base', main_gate), ('operations_center', 'Operations center', 'base', operations_center),
    ('motor_pool', 'Motor pool', 'base', motor_pool), ('warehouse', 'Warehouse', 'base', warehouse), ('fuel_depot', 'Fuel depot', 'base', fuel_depot), ('ammo_bunker', 'Ammunition bunker', 'base', ammo_bunker), ('desert_outpost', 'Desert outpost', 'base', desert_outpost),
    ('coastal_battery', 'Coastal battery', 'base', coastal_battery),
]
