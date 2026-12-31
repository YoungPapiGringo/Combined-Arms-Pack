"""Forts, headquarters and radar stations after famous real ones: ideas for spawns, capture points and faction bases.

The ones that stand in the sea start at the floor of the basin, SEA.
"""
import math

from plan import *  # noqa: F401,F403
from plan import Plan, girder, slab, stair
from yard import ball, tower

SEA = -12                                                              # the floor of the harbour basin

BRICK, GRANITE = HULL_RED, QUAY


def flights(p, x, z, y0, levels, rise, wide=2, along='z'):
    """Straight stairs between floors, `rise` up each time, going back and forth in two lanes side by side.

    The shaft is rise + 2 long and 2 * wide across (wide, if there is only one flight). x, z is its north-west corner.
    """
    lanes = wide * min(2, levels)
    at = (lambda a, n: (x + n, z + a)) if along == 'z' else (lambda a, n: (x + a, z + n))
    for k in range(levels):
        y, up = y0 + k * rise, k % 2 == 0
        way = ('south' if up else 'north') if along == 'z' else ('east' if up else 'west')
        for n in range(wide * (k % 2), wide * (k % 2) + wide):
            u, v = at(0 if up else rise + 1, n)
            p.set(u, y + 2, v, 'air')                                  # headroom where it starts
            for i in range(rise):
                u, v = at(i + 1 if up else rise - i, n)
                p.fill(u, y + i + 1, v, u, min(y + i + 3, y + rise + 2), v, 'air')
                p.set(u, y + i, v, stair(PLATE, way))
        for n in range(lanes):                                         # step off onto the floor above
            u, v = at(rise + 1 if up else 0, n)
            p.fill(u, y + rise, v, u, y + rise + 1, v, 'air')
            p.set(u, y + rise - 1, v, PLATE)


def concrete_battleship(base):
    """A fort that looks like a warship: walls of concrete, two armoured turrets and guns in the sides. After Fort Drum, Manila Bay (1918), at real size."""
    p = Plan(base, 47, 111)
    c, top = 23, 9
    half = lambda z: min(21, 4 + z * 0.62) if z < 30 else 21 if z < 100 else 21 - (z - 100) * 0.6

    def ring(y, shrink=0, z0=2, z1=108):
        for z in range(z0, z1 + 1):
            h = int(half(z)) - shrink
            if h > 0:
                yield z, h
    for z, h in ring(0):
        p.fill(c - h, SEA, z, c + h, top, z, CONCRETE)
        p.fill(c - h, SEA + 1, z, c + h, -4, z, STONE_LOW)
    for z, h in ring(0, 5, 14, 102):                                   # two decks inside
        p.clear(c - h, 0, z, c + h, 3, z)
        p.fill(c - h, -1, z, c + h, -1, z, PLATE)
        p.clear(c - h, 5, z, c + h, 7, z)
        p.fill(c - h, 4, z, c + h, 4, z, LINO)
    for z in (32, 48, 64, 80):                                         # bulkheads with doorways
        h = int(half(z)) - 5
        p.fill(c - h, 0, z, c + h, 3, z, HAZE)
        p.fill(c - h, 5, z, c + h, 7, z, HAZE)
        for y in (0, 5):
            for x in (c - 7, c + 7):
                p.clear(x, y, z, x + 1, y + 2, z)
    for z in range(20, 100, 8):
        for x in (c - 8, c + 8):
            p.set(x, 8, z, 'sea_lantern')
            p.set(x, 4, z, 'sea_lantern')
    for z in range(6, 106, 6):                                         # a rail and vents on deck
        h = int(half(z))
        p.set(c - h, top + 1, z, GUARD)
        p.set(c + h, top + 1, z, GUARD)
    for z, h in ring(0):
        p.set(c - h, top + 1, z, GUARD)
        p.set(c + h, top + 1, z, GUARD)
        if z % 2 == 0:
            p.set(c, top, z, CONCRETE)
    for z, y in ((26, top + 1), (48, top + 4)):                        # the turrets, one higher than the other
        p.disc(c, z, 7, y - 1, CONCRETE)
        if y > top + 1:
            for yy in range(top + 1, y):
                p.disc(c, z, 7, yy, CONCRETE)
        p.put('naval/twin_turret_15in', c, y, z, 180, 'naval/twin_turret_15in_barrels', 'barrels', 6)
    for s in (-1, 1):                                                  # casemates in the sides, two above two
        for z in (66, 76):
            for y in (0, 5):
                x = c + s * 21
                p.clear(min(x, x - s * 6), y, z - 2, max(x, x - s * 6), y + 2, z + 2)
                p.fill(min(x, x - s * 6), y - 1, z - 2, max(x, x - s * 6), y - 1, z + 2, PLATE)
                p.put('naval/casemate_gun', x - s * 2, y, z, 90 if s < 0 else 270)
    # the cage mast and the fire control top
    tower(p, c - 3, 87, c + 3, 93, top + 1, top + 18, girder('y'), LATTICE, 6)
    p.floor(c - 4, 86, c + 4, 94, PLATE, top + 19)
    p.room(c - 3, top + 20, 87, c + 3, top + 22, 93, HAZE, PLATE, PLATE)
    p.walls(c - 3, top + 21, 87, c + 3, top + 21, 93, BRIDGE_GLASS)
    p.clear(c - 1, top + 1, 87, c + 1, top + 3, 87)
    for y in range(top + 1, top + 21):
        p.set(c, y, 90, 'ladder[facing=north]')
        p.set(c, y, 91, girder('y'))
    p.frame(c - 4, 86, c + 4, 94, top + 20, HANDRAIL)
    p.clear(c - 3, top + 20, 90, c - 3, top + 21, 90)
    p.put('sensor/radar_ww2', c, top + 24, 90, 180)
    for z in (62, 82):                                                 # flak on deck, and the way down
        for s in (-1, 1):
            p.disc(c + s * 13, z, 3, top + 1, SANDBAGS, 2)
            p.put('base/flak_mount', c + s * 13, top + 1, z, 180, 'base/flak_barrel', 'barrel', 35)
            p.set(c + s * 13, top + 1, z + 3, 'air')
    for x in (c - 6, c + 6):
        for y in range(0, top + 1):
            p.set(x, y, 97, 'ladder[facing=north]')
            p.set(x, y, 98, CONCRETE)
        p.set(x, top, 97, 'pale_oak_trapdoor[facing=north,half=top,open=true]')
    p.fill(c - 12, 0, 70, c - 12, 0, 74, 'smoker[facing=east]')
    for z in range(35, 46, 3):
        for x in (c - 14, c - 11, c + 11, c + 14):
            p.bed(x, 5, z, 'white_bed', 'north')
    for x in range(c - 10, c + 11, 5):
        p.fill(x, 0, 52, x + 1, 1, 60, 'chiseled_nether_bricks')
    p.fill(c - 6, 0, 84, c + 6, 0, 85, 'stripped_cherry_log[axis=y]')
    # a boat landing at the stern
    p.fill(c - 6, -3, 107, c + 6, -1, 110, DOCK_WOOD)
    for y in range(0, top + 2):
        p.set(c, y, 109, 'ladder[facing=south]') if y <= top else None
        p.set(c, y, 108, CONCRETE) if y <= top else p.set(c, y, 108, 'air')
    return p


STONE_LOW = 'andesite'


def radome_station(base):
    """Three white balls 40 across on square bases, joined by a passage. After the old warning station at RAF Fylingdales, England (1963), at real size."""
    p = Plan(base, 161, 57)
    r = 20
    for i, c in enumerate((26, 80, 134)):
        z = 26
        p.room(c - 17, 0, z - 17, c + 17, 4, z + 17, PRECAST, TILE, HAZE)
        p.walls(c - 17, 0, z - 17, c + 17, 0, z + 17, NAVY)
        for x in range(c - 14, c + 13, 6):
            p.fill(x, 2, z + 17, x + 2, 3, z + 17, CURTAIN_GLASS)
            p.fill(x, 2, z - 17, x + 2, 3, z - 17, CURTAIN_GLASS)
        ball(p, c, 5 + 14, z, r, lambda a, b, d: LIGHT_GRAY if (round(math.degrees(math.atan2(a, d)) / 12) + round(b / 4)) % 5 == 0 else WHITE, 6)
        p.disc(c, z, 14, 5, HAZE)
        # the tracker inside: a turning base, two arms and a dish 25 across that looks up at the sky
        p.disc(c, z, 5, 6, HAZARD, 4)
        p.disc(c, z, 4, 6, PLATE)
        for s in (-1, 1):
            p.fill(c + s * 5, 7, z - 1, c + s * 5, 17, z + 1, HAZE)
        p.fill(c - 4, 7, z - 2, c + 4, 9, z + 2, HAZE)
        for x in range(-12, 13):
            for y in range(-12, 13):
                d = math.hypot(x, y)
                if d <= 12.3:
                    k = round(d * d / 40)                              # a shallow bowl, tipped back
                    yy, zz = 17 + round(y * 0.8) , z + k * -1 + round(-y * 0.5) + 3
                    p.set(c + x, yy, zz, LIGHT_GRAY if d < 11.2 else HAZE)
        for k in range(1, 7):
            p.set(c, 17 + round(k * 0.5), z + 3 - k * 1, girder('z'))
        p.set(c, 21, z - 4, RED_LAMP)
        for x in (c - 10, c, c + 10):
            for zz in (z - 10, z + 10):
                p.set(x, 5, zz, 'sea_lantern')
        for y in range(0, 7):                                          # up into the ball
            p.set(c + 9, y, z + 9, 'ladder[facing=north]')
            p.set(c + 9, y, z + 10, PRECAST) if y < 6 else None
        p.set(c + 9, 6, z + 9, 'air')
        for x in range(c - 14, c + 6, 5):
            p.put('office/desk', x, 0, z - 13, 180)
        p.fill(c - 14, 1, z - 16, c + 4, 2, z - 16, 'lapis_block')
        p.words(str(i + 1), c + 0.5, 1.6, z + 18.05, 0, 5)
    for a, b in ((43, 63), (97, 117)):                                 # passages
        p.room(a, 0, 22, b, 3, 30, PRECAST, TILE, HAZE)
        p.clear(a, 0, 24, a, 2, 28)
        p.clear(b, 0, 24, b, 2, 28)
        for x in range(a + 3, b - 2, 5):
            p.fill(x, 1, 30, x + 2, 2, 30, CURTAIN_GLASS)
            p.set(x + 1, 4, 26, 'sea_lantern')
    c = 80
    p.fill(c - 1, 0, 43, c + 1, 3, 43, PRECAST)
    p.door(c, 0, 43, SECURITY_DOOR, 'south')
    p.fill(0, -1, 47, 160, -1, 53, ASPHALT)
    p.dashes(0, 50, 160, 50, WHITE, 3, 3)
    p.fill(c - 1, -1, 44, c + 1, -1, 46, CONCRETE)
    p.fence_line(0, 56, 70, 56)
    p.fence_line(90, 56, 160, 56)
    p.put('base/guard_booth', 76, 0, 54, 0)
    return p


def pentagon_hq(base):
    """A five-sided headquarters with three rings of offices, light wells and a garden in the middle. After the Pentagon, Virginia (1943). About 1:3.5; the real one has five rings."""
    p = Plan(base, 133, 131)
    cx, cz, outer, court = 66, 69, 56, 21
    turn = [math.radians(90 + 72 * k + 36) for k in range(5)]          # one flat side faces south

    def reach(x, z):
        """How far out a point is, measured square to the nearest side, and how far along that side."""
        best = max(range(5), key=lambda k: (x - cx) * math.cos(turn[k]) - (z - cz) * math.sin(turn[k]))
        t = turn[best]
        return (x - cx) * math.cos(t) - (z - cz) * math.sin(t), (x - cx) * math.sin(t) + (z - cz) * math.cos(t), best
    turn = [math.radians(-90 + 72 * k) for k in range(5)]
    where = {}
    for x in range(133):
        for z in range(131):
            d, s, k = reach(x, z)
            if d <= outer + 9:
                where[(x, z)] = (d, s, k)
    rings = ((court, court + 8), (court + 13, court + 21), (court + 26, outer))
    high = 9                                                           # two floors of four
    for (x, z), (d, s, k) in where.items():
        if d > outer:
            p.set(x, -1, z, GRASS if d > outer + 4 else CONCRETE)
            continue
        if d < court - 0.5:
            p.set(x, -1, z, GRASS if 5 < math.hypot(x - cx, z - cz) and abs(s) > 1.5 and d < court - 3 else CONCRETE)
            continue
        ring = next((r for r in rings if r[0] - 0.5 <= d <= r[1]), None)
        spoke = abs(s) <= 2.5 or abs(abs(s) - d * math.tan(math.radians(36))) <= 2.4      # corridors that cross all the rings
        if not ring and not spoke:
            p.set(x, -1, z, CONCRETE)
            continue
        p.set(x, -1, z, TILE)
        p.set(x, 4, z, TILE)
        p.set(x, high, z, HAZE if ring else DECK_GRAY)
    built = {q for q in where if p.get(q[0], high, q[1]) in (HAZE, DECK_GRAY)}
    for x, z in built:
        d, s, k = where[(x, z)]
        near = [(x + a, z + b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))]
        if any(q not in built for q in near):                          # an outside wall: stone with a window in every bay
            front = d > outer - 1.6
            wall = 'smooth_quartz' if front else STUCCO
            p.fill(x, 0, z, x, high - 1, z, wall)
            if round(s) % 3 and abs(s) < d * 0.62:
                for y in (1, 6):
                    p.fill(x, y, z, x, y + 1, z, CURTAIN_GLASS)
            p.set(x, high + 1, z, slab(HAZE))
        elif round(s) % 9 == 0 and round(d) % 4 == 0:
            p.set(x, 3, z, 'sea_lantern')
            p.set(x, 8, z, 'sea_lantern')
    for x, z in built:                                                 # office walls along the rings
        d, s, k = where[(x, z)]
        if p.get(x, 0, z) != 'air' or abs(s) <= 3.4 or abs(abs(s) - d * math.tan(math.radians(36))) <= 3.6:
            continue
        ring = next((r for r in rings if r[0] - 0.5 <= d <= r[1]), None)
        if ring and round(s) % 12 == 6 and d < ring[1] - 2.6 and p.get(x, 0, z) == 'air':
            p.fill(x, 0, z, x, 3, z, STUCCO)
            p.fill(x, 5, z, x, 8, z, STUCCO)
    south = cz + outer
    # the river entrance: columns and steps on the south side, and doors through every ring wall
    for z in range(cz + court - 2, south + 2):
        for x in range(cx - 1, cx + 2):
            for y in (0, 1, 2):
                if p.get(x, y, z) not in ('air',):
                    p.set(x, y, z, 'air')
    p.fill(cx - 12, high, south + 1, cx + 12, high, south + 4, 'smooth_quartz')
    p.fill(cx - 12, high + 1, south + 1, cx + 12, high + 1, south + 4, slab(HAZE))
    for x in range(cx - 12, cx + 13, 4):
        p.fill(x, 0, south + 4, x, high - 1, south + 4, 'smooth_quartz')
    p.fill(cx - 12, -1, south, cx + 12, -1, min(130, south + 6), CONCRETE)
    p.door(cx, 0, south, OFFICE_DOOR, 'south')
    for x in (cx - 1, cx + 1):
        p.fill(x, 0, south, x, 2, south, CURTAIN_GLASS)
    for k, t in enumerate(turn):                                       # ways out into the garden and the light wells
        for d in [court - 1 + 0.5 * i for i in range(2 * (outer - court) - 2)]:
            for off in (-1, 0, 1):
                x, z = round(cx + d * math.cos(t) + off * math.sin(t)), round(cz - d * math.sin(t) + off * math.cos(t))
                if d < outer - 2:
                    p.clear(x, 0, z, x, 2, z)
        del k
    for dx in (-8, 8):                                                 # stairs beside the entrance hall
        x = cx + dx
        flights(p, x, south - 9, 0, 1, 5)
    p.disc(cx, cz, 5, -1, CONCRETE)                                    # the garden: a round pavilion, trees, paths
    p.disc(cx, cz, 3, 0, 'polished_granite_slab[type=bottom]')
    for a in range(0, 360, 60):
        p.fill(cx + round(3 * math.cos(math.radians(a))), 0, cz + round(3 * math.sin(math.radians(a))), cx + round(3 * math.cos(math.radians(a))), 3, cz + round(3 * math.sin(math.radians(a))), 'smooth_quartz')
    p.disc(cx, cz, 4, 4, GREEN_ROOF)
    p.disc(cx, cz, 2, 5, GREEN_ROOF)
    for a in range(18, 378, 36):
        x, z = cx + round(12 * math.cos(math.radians(a))), cz + round(12 * math.sin(math.radians(a)))
        if p.get(x, -1, z) == GRASS:
            p.tree(x, z, 0, 5)
    for x in (cx - 20, cx + 20):
        p.fill(x, 0, south + 3, x, 13, south + 3, 'stripped_birch_wood[axis=y]')
    return p


def ship_memorial(base):
    """A white bridge over a sunken warship, high at both ends and low in the middle. After the USS Arizona Memorial, Pearl Harbor (1962), at real size."""
    p = Plan(base, 75, 59)
    c, cz = 37, 29
    # the wreck lies across it, just under the water
    for z in range(0, 59):
        t = abs(z - 29) / 30
        h = round(9 - 2.5 * t * t)
        for x in range(c - h, c + h + 1):
            p.fill(x, SEA + 1, z, x, -5 if abs(x - c) < h - 1 else -4, z, RUST if (x * 7 + z * 13) % 11 > 2 else 'acacia_wood[axis=z]')
            if abs(x - c) < h - 2 and -7 > SEA:
                p.set(x, -5, z, 'acacia_wood[axis=z]' if (x + z) % 5 else RUST)
    for z in (9, 49):                                                  # a turret ring that still breaks the surface
        p.tube(c, z, 5, -7, 0 if z == 49 else -3, 'acacia_wood[axis=y]', 'water')
    p.fill(c - 1, -4, 14, c + 1, -3, 20, RUST)
    # the bridge: 57 long, resting on both sides of the hull
    x0, x1 = c - 28, c + 28
    for x in range(x0, x1 + 1):
        t = abs(x - c) / 28
        w = 5
        roof = 5 + round(4 * t ** 1.6)
        p.fill(x, 1, cz - w, x, 1, cz + w, 'smooth_quartz')
        p.fill(x, 0, cz - w + 1, x, 0, cz + w - 1, 'smooth_quartz')
        for z in (cz - w, cz + w):
            p.fill(x, 2, z, x, roof, z, WHITE)
        p.fill(x, roof + 1, cz - w, x, roof + 1, cz + w, WHITE)
        p.clear(x, 2, cz - w + 1, x, roof, cz + w - 1)
        if abs(x - c) <= 14 and abs(x - c) % 4 != 2:                   # seven openings in either side and in the roof
            for z in (cz - w, cz + w):
                p.fill(x, 3, z, x, roof - 1, z, 'air')
            p.fill(x, roof + 1, cz - 2, x, roof + 1, cz + 2, 'air')
    p.fill(x0, 2, cz - 5, x0, 9, cz + 5, WHITE)                        # the shrine at one end, the way in at the other
    for z in range(cz - 3, cz + 4, 2):
        p.fill(x0, 4, z, x0, 7, z, FROSTED)
    p.fill(x0 + 6, 2, cz - 4, x0 + 6, 5, cz + 4, 'smooth_quartz')
    p.clear(x0 + 6, 2, cz - 1, x0 + 6, 4, cz + 1)
    p.words('IN MEMORY OF THE CREW', x0 + 1.05, 7.2, cz + 0.5, 270, 1.6)
    p.fill(c - 2, 1, cz - 2, c + 2, 1, cz + 2, 'cyan_stained_glass')   # look straight down at the ship
    p.clear(c - 2, 0, cz - 2, c + 2, 0, cz + 2)
    p.frame(c - 3, cz - 3, c + 3, cz + 3, 2, 'pale_oak_fence')
    for x in (c - 20, c + 20):
        for z in (cz - 4, cz + 4):
            p.fill(x - 1, SEA + 1, z - 1, x + 1, 0, z + 1, CONCRETE)
    for x in range(x0 + 9, x1, 8):
        p.set(x, 5 + round(4 * (abs(x - c) / 28) ** 1.6), cz - 4, 'sea_lantern')
    p.clear(x1, 2, cz - 2, x1, 6, cz + 2)                              # steps down to the boat landing
    for i in range(3):
        p.fill(x1 + 1 + i, 1 - i, cz - 2, x1 + 1 + i, 1 - i, cz + 2, stair(CONCRETE, 'west'))
    p.fill(x1 + 1, -2, cz - 6, 74, -1, cz + 14, DOCK_WOOD)
    p.fill(x1 + 1, -1, cz - 2, x1 + 1, 0, cz + 2, CONCRETE)
    p.set(x1 + 2, -1, cz, CONCRETE)
    p.fill(74, 0, cz + 4, 74, 0, cz + 14, HANDRAIL)
    p.fill(c, 6, cz, c, 6, cz, 'air')
    p.fill(c + 10, -3, 49, c + 10, 14, 49, 'stripped_birch_wood[axis=y]')
    p.fill(c + 11, 11, 49, c + 16, 13, 49, 'white_wool')
    p.fill(c + 11, 12, 49, c + 16, 12, 49, 'red_wool')
    p.fill(c + 11, 13, 49, c + 13, 13, 49, 'blue_wool')
    return p


BUILDINGS = [
    ('pentagon_hq', 'Five-sided headquarters', 'spawn', pentagon_hq),
    ('ship_memorial', 'Memorial over a sunken ship', 'spawn', ship_memorial), ('concrete_battleship', 'Concrete battleship', 'forts', concrete_battleship), ('radome_station', 'Three-ball radar station', 'forts', radome_station),
]
