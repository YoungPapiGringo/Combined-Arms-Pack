"""Forts, headquarters and radar stations after famous real ones: ideas for spawns, capture points and faction bases.

The ones that stand in the sea start at the floor of the basin, SEA.
"""
import math

from plan import *  # noqa: F401,F403
from plan import Plan, girder, slab, stair
from waterfront import SEA
from yard import ball, block, bore, hill, octagon, tower

BRICK, GRANITE = HULL_RED, QUAY


def flights(p, x, z, y0, levels, rise, wide=2, along='z'):
    """Straight stairs that go back and forth between floors, `rise` up each time, in a shaft rise + 3 long. x, z is its north-west corner."""
    for k in range(levels):
        y, up = y0 + k * rise, k % 2 == 0
        for i in range(rise):
            a = i + 1 if up else rise - i
            for n in range(wide):
                at = (x + n, z + a) if along == 'z' else (x + a, z + n)
                way = ('south' if up else 'north') if along == 'z' else ('east' if up else 'west')
                p.fill(at[0], y + i + 1, at[1], at[0], min(y + i + 3, y + rise + 2), at[1], 'air')
                p.set(at[0], y + i, at[1], stair(PLATE, way))
        for n in range(wide):                                          # step off onto the floor above
            a = rise + 1 if up else 0
            at = (x + n, z + a) if along == 'z' else (x + a, z + n)
            p.fill(at[0], y + rise, at[1], at[0], y + rise + 2, at[1], 'air')
            p.set(at[0], y + rise - 1, at[1], PLATE)


def star_fort(base):
    """A brick fort shaped like a five-pointed star, with a dry ditch, guns on the walls and barracks round a yard. After Fort McHenry, Baltimore (1800)."""
    p = Plan(base, 125, 125)
    c = 62
    inner, tip, neck = 30, 50, 31                                      # curtain walls, bastion points, where the bastions start
    shape = []
    for k in range(5):
        m = math.radians(90 + 72 * k)                                  # one point faces north, so a curtain faces south
        for a, r in ((-0.36, neck), (-0.17, 42), (0, tip), (0.17, 42), (0.36, neck)):
            shape.append((c + r * math.cos(m + a), c - r * math.sin(m + a)))

    def inside(x, z, grow=0.0):
        n, hit = len(shape), False
        for i in range(n):
            (x0, z0), (x1, z1) = shape[i], shape[(i + 1) % n]
            if grow:
                x0, z0 = c + (x0 - c) * grow, c + (z0 - c) * grow
                x1, z1 = c + (x1 - c) * grow, c + (z1 - c) * grow
            if (z0 > z) != (z1 > z) and x < (x1 - x0) * (z - z0) / (z1 - z0) + x0:
                hit = not hit
        return hit
    cells = {(x, z) for x in range(125) for z in range(125) if inside(x, z)}
    ditch = {(x, z) for x in range(125) for z in range(125) if inside(x, z, 1.2)} - cells
    rim = {(x, z) for x, z in cells if any((x + a, z + b) not in cells for a in (-1, 0, 1) for b in (-1, 0, 1))}
    depth = {}
    layer, left, d = set(rim), set(cells), 0
    while left:                                                        # how far every cell is from the wall
        for q in layer:
            depth[q] = d
        left -= layer
        layer = {q for q in left if any((q[0] + a, q[1] + b) in layer for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))}
        d += 1
    for x, z in ditch:
        p.fill(x, -4, z, x, -1, z, 'air')
        p.set(x, -5, z, GRASS)
    for x in range(125):                                               # brick faces the ditch on both sides
        for z in range(125):
            if (x, z) not in cells and (x, z) not in ditch and any((x + a, z + b) in ditch for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                p.fill(x, -5, z, x, -1, z, BRICK)
                p.set(x, 0, z, 'polished_granite_slab[type=bottom]')
    for (x, z), d in depth.items():
        if d == 0:
            p.fill(x, -5, z, x, 6, z, BRICK)
            p.set(x, 7, z, CONCRETE)
        elif d <= 7:
            p.fill(x, -1, z, x, 4 if d > 2 else 5, z, DIRT)
            p.set(x, 5 if d <= 2 else 4, z, GRASS if d <= 2 else GRANITE)
        elif d == 8:
            p.fill(x, 0, z, x, 4, z, BRICK)
            p.set(x, 5, z, HANDRAIL)
        else:
            p.set(x, -1, z, GRASS if d > 16 or (x + z) % 9 else GRASS)
    yard = [q for q, d in depth.items() if d >= 9]
    for x, z in yard:
        if depth[(x, z)] in (9, 10):
            p.set(x, -1, z, GRANITE)
    # gate in the south curtain: a vaulted passage and a bridge
    south = max(z for x, z in cells if x == c)
    north_in = max(z for x, z in yard if x == c)
    p.fill(c - 4, -1, north_in, c + 4, 6, south, BRICK)
    p.fill(c - 4, 7, north_in, c + 4, 7, south, CONCRETE)
    for h, half in ((0, 2), (1, 2), (2, 2), (3, 1)):
        p.clear(c - half, h, north_in, c + half, h, south + 1)
    p.floor(c - 2, north_in, c + 2, south, GRANITE)
    p.fill(c - 3, 0, south, c - 3, 4, south, CONCRETE)
    p.fill(c + 3, 0, south, c + 3, 4, south, CONCRETE)
    p.fill(c - 2, 4, south, c + 2, 4, south, CONCRETE)
    p.floor(c - 3, south + 1, c + 3, south + 16, DOCK_WOOD)
    for z in range(south + 1, south + 16, 5):
        for x in (c - 3, c + 3):
            if (x, z) in ditch:
                p.fill(x, -4, z, x, -2, z, 'stripped_mangrove_log[axis=y]')
    for x in (c - 3, c + 3):
        p.fill(x, 0, south + 1, x, 0, south + 13, 'cherry_fence')
    for x in (c - 2, c + 2):
        p.set(x, 3, (south + north_in) // 2, 'copper_lantern[hanging=true]') if p.get(x, 4, (south + north_in) // 2) != 'air' else None
    # ramps to the walls on both sides of the gate
    for s, way in ((-1, 'west'), (1, 'east')):
        zz = north_in - 1
        for i in range(6):
            x = c + s * (6 + i)
            for k in range(3):
                z = zz - k
                p.fill(x, 0, z, x, i - 1, z, BRICK) if i else None
                p.set(x, i, z, stair(BRICK, way))
                p.fill(x, i + 1, z, x, i + 3, z, 'air')
        for x in range(c + s * 11, c + s * 14, s):
            for z in range(zz - 2, zz + 3):
                if depth.get((x, z), 0) >= 8:
                    p.fill(x, 0, z, x, 4, z, BRICK)
                    p.clear(x, 5, z, x, 6, z)
    # five buildings round the yard, two floors and a porch each
    for k, a in enumerate((90 + 36, 90 + 72 + 36, 90 + 144 + 36 - 72 - 72 - 72, 90 - 36 - 72)):
        x, z = c + round(15 * math.cos(math.radians(a))), c - round(14 * math.sin(math.radians(a)))
        w2, l2 = 6, 4
        x0, x1, z0, z1 = x - w2, x + w2, z - l2, z + l2
        p.room(x0, 0, z0, x1, 7, z1, BRICK, DOCK_WOOD)
        p.floor(x0 + 1, z0 + 1, x1 - 1, z1 - 1, DOCK_WOOD, 3)
        p.gable(x0, z0, x1, z1, 8, DECK_GRAY, 'x', 1, BRICK)
        for y in (1, 5):
            for xx in range(x0 + 2, x1 - 1, 4):
                for zz in (z0, z1):
                    p.fill(xx, y, zz, xx, y + 1, zz, CURTAIN_GLASS)
        p.fill(x, 0, z1, x, 2, z1, BRICK)
        p.door(x, 0, z1, 'warped_door', 'south')
        for i in range(4):
            p.set(x0 + 2 + i, i, z0 + 1, stair(DOCK_WOOD, 'east'))
            p.clear(x0 + 2 + i, max(i + 1, 3), z0 + 1, x0 + 2 + i, i + 3, z0 + 1)
        for xx in (x - 3, x + 3):
            p.set(xx, 2, z, 'copper_lantern[hanging=true]')
        for xx in (x + 1, x + 4):
            p.bed(xx, 4, z + 1, 'red_bed', 'south')
    p.fill(c, 0, c, c, 19, c, 'stripped_birch_wood[axis=y]')           # the flagpole
    p.fill(c - 2, 14, c, c + 2, 14, c, 'stripped_mangrove_log[axis=x]')
    p.fill(c + 1, 15, c, c + 7, 18, c, 'white_wool')
    for y in (15, 17):
        p.fill(c + 1, y, c, c + 7, y, c, 'red_wool')
    p.fill(c + 1, 17, c, c + 3, 18, c, 'blue_wool')
    p.disc(c, c, 2, -1, GRANITE)
    # guns in the points, looking over the wall
    for k in range(5):
        m = math.radians(90 + 72 * k)
        for off, r in ((0, 40), (-0.12, 36), (0.12, 36)):
            x, z = c + round(r * math.cos(m + off)), c - round(r * math.sin(m + off))
            yaw = (270 - (90 + 72 * k + math.degrees(off))) % 360
            p.disc(x, z, 2, 4, GRANITE)
            p.clear(x - 1, 5, z - 1, x + 1, 7, z + 1)
            if off == 0:
                p.put('base/coastal_gun_mount', x, 5, z, yaw, 'base/coastal_gun_barrel', 'barrel', 8)
            else:
                p.put('naval/casemate_gun', x, 5, z, yaw)
    for x, z in ((8, 10), (116, 12), (10, 112), (114, 114), (20, 118)):
        p.tree(x, z, 0, 7)
    return p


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
    flights(p, c - 1, 96 - 6, 0, 0, 5, 2)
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


def flak_tower(base):
    """A concrete tower 57 square and 42 high that is a gun platform, a shelter and a hospital at once. After the Berlin and Hamburg flak towers (1942), at real size."""
    p = Plan(base, 71, 71)
    c, half, rise = 35, 28, 9
    p.floor(0, 0, 70, 70, CONCRETE)
    x0, x1 = c - half, c + half
    high = 4 * rise - 1                                                # four floors under the gun deck
    p.fill(x0, 0, x0, x1, high, x1, CONCRETE)
    for k in range(4):
        y = k * rise
        p.clear(x0 + 3, y, x0 + 3, x1 - 3, y + rise - 3, x1 - 3)
        p.floor(x0 + 3, x0 + 3, x1 - 3, x1 - 3, (SHOP_FLOOR, LINO, TILE, PLATE)[k], y - 1)
        for x in range(x0 + 14, x1 - 8, 14):                           # columns
            for z in range(x0 + 14, x1 - 8, 14):
                p.fill(x - 1, y, z - 1, x + 1, y + rise - 3, z + 1, CONCRETE)
        for x in range(x0 + 8, x1 - 4, 10):
            for z in range(x0 + 8, x1 - 4, 10):
                p.set(x, y + rise - 2, z, 'sea_lantern')
        for a in range(x0 + 8, x1 - 6, 10):                            # small deep windows
            for z in (x0, x1):
                p.fill(a, y + 2, z - (0 if z == x0 else 2), a + 1, y + 3, z + (2 if z == x0 else 0), 'air')
                p.fill(a, y + 2, z + (1 if z == x0 else -1), a + 1, y + 3, z + (1 if z == x0 else -1), ARMOR_GLASS)
            for x in (x0, x1):
                p.fill(x - (0 if x == x0 else 2), y + 2, a, x + (2 if x == x0 else 0), y + 3, a + 1, 'air')
                p.fill(x + (1 if x == x0 else -1), y + 2, a, x + (1 if x == x0 else -1), y + 3, a + 1, ARMOR_GLASS)
    for s, z in ((1, x0 + 5), (-1, x1 - 5 - rise - 2)):                # stair wells in two corners
        x = x0 + 4 if s > 0 else x1 - 6
        flights(p, x, z, 0, 4, rise, 3 if False else 2)
        for k in range(4):
            y = k * rise
            p.fill(x + (2 if s > 0 else -1), y, z, x + (2 if s > 0 else -1), y + rise - 3, z + rise + 1, HAZE)
            for zz in (z, z + rise + 1):
                p.clear(x + (2 if s > 0 else -1), y, zz, x + (2 if s > 0 else -1), y + 2, zz)
        for xx in (x, x + 1):
            p.set(xx, high + 1, z + 1, 'air')
        p.fill(x - 1, high + 1, z - 1, x + 2, high + 3, z - 1, CONCRETE)
        p.fill(x - 1, high + 4, z - 1, x + 2, high + 4, z + rise + 2, CONCRETE)
        for xx in (x - 1, x + 2):
            p.fill(xx, high + 1, z - 1, xx, high + 3, z + rise + 2, CONCRETE)
        p.fill(x - 1, high + 1, z + rise + 2, x + 2, high + 3, z + rise + 2, CONCRETE)
        p.clear(x + (2 if s > 0 else -1), high + 1, z, x + (2 if s > 0 else -1), high + 2, z + 1)
        p.clear(x, high + 1, z, x + 1, high + 3, z + rise + 1)
    # doors: big ones south and north, up two steps of blast wall
    for z, face in ((x1, 'south'), (x0, 'north')):
        a, b = sorted((z, z - 2 if z == x1 else z + 2))
        p.clear(c - 3, 0, a, c + 3, 4, b)
        p.fill(c - 4, 5, z, c + 4, 5, z, HAZARD)
        zz = z + (4 if z == x1 else -4)
        p.fill(c - 5, 0, zz, c + 5, 5, zz, CONCRETE)
        p.fill(c - 3, 0, z - 1 if z == x1 else z + 1, c - 1, 4, z - 1 if z == x1 else z + 1, STEEL)
        del face
    # a balcony all round with light guns, then the gun deck with four corner turrets
    y = high - 5
    p.fill(x0 - 5, y, x0 - 5, x1 + 5, y, x1 + 5, CONCRETE)
    p.fill(x0 - 5, y + 1, x0 - 5, x1 + 5, y + 1, x1 + 5, CONCRETE)
    p.clear(x0 - 4, y + 1, x0 - 4, x1 + 4, y + 1, x1 + 4)
    p.fill(x0, 0, x0, x0 + 2, high, x1, CONCRETE) if False else None
    for yy in (y, y + 1):                                              # put back what the balcony cut through
        for x in range(x0, x1 + 1):
            for z in range(x0, x1 + 1):
                wall = min(x - x0, x1 - x, z - x0, x1 - z) < 3
                if wall:
                    p.set(x, yy, z, CONCRETE)
                elif p.get(x, yy, z) == CONCRETE and yy < 4 * rise - 2 and not ((x - x0) % 14 in (13, 0, 1) and (z - x0) % 14 in (13, 0, 1) and x0 + 12 < x < x1 - 8 and x0 + 12 < z < x1 - 8):
                    p.set(x, yy, z, 'air')
    for k in range(1, 9):                                              # corbels hold it up
        for a in range(x0 + 2, x1, 9):
            if k <= 4:
                for s0, s1 in ((x0 - k, x0), (x1, x1 + k)):
                    p.fill(s0, y - 5 + k, a, s1, y - 1, a + 1, CONCRETE) if k == 1 else None
                    p.fill(s0, y - 5 + k, a, s1, y - 5 + k, a + 1, CONCRETE)
                    p.fill(a, y - 5 + k, s0, a + 1, y - 5 + k, s1, CONCRETE)
    for a in (x0 + 8, c, x1 - 8):
        for x, z, yaw in ((a, x0 - 2, 180), (a, x1 + 2, 0), (x0 - 2, a, 90), (x1 + 2, a, 270)):
            p.put('naval/aa_20mm_quad_mount', x, y + 1, z, yaw, 'naval/aa_20mm_quad_barrels', 'barrels', 30)
    for x, z, dx, dz in ((c - 1, x1, 0, 1), (c - 1, x0, 0, -1)):       # doors to the balcony
        a, b = sorted((z, z - 2 * dz))
        p.clear(x, y + 1, a, x + 2, y + 3, b)
        for i in range(y + 1 - 3 * rise):                              # steps up to it from the top floor
            zz = z - dz * (3 + (y - 3 * rise) - i)
            p.fill(x, 3 * rise + i, zz, x + 2, 3 * rise + i, zz, stair(PLATE, 'south' if dz > 0 else 'north'))
            p.clear(x, 3 * rise + i + 1, zz, x + 2, 3 * rise + i + 3, zz)
            if i:
                p.fill(x, 3 * rise, zz, x + 2, 3 * rise + i - 1, zz, CONCRETE)
    deck = high + 1
    p.frame(x0, x0, x1, x1, deck, CONCRETE)
    p.frame(x0, x0, x1, x1, deck + 1, 'polished_granite_slab[type=bottom]')
    for cx, cz, yaw in ((x0 + 9, x0 + 9 + 14 if False else x1 - 9, 45), (x1 - 9, x0 + 9, 225), (x0 + 9 + 13, x0 + 9, 135), (x1 - 9 - 13, x1 - 9, 315)):
        for h in range(3):
            octagon(p, cx, cz, 6, deck + h, CONCRETE, hollow=h > 0)
            if h:
                p.clear(cx - 1, deck + h, cz - 6, cx + 1, deck + h, cz - 6)
        p.put('base/flak_mount', cx, deck + 1, cz, yaw, 'base/flak_barrel', 'barrel', 45)
        p.set(cx, deck, cz - 7, stair(CONCRETE, 'south'))
        p.set(cx - 1, deck, cz - 7, stair(CONCRETE, 'south'))
        p.set(cx + 1, deck, cz - 7, stair(CONCRETE, 'south'))
    p.room(c - 5, deck, c - 5, c + 5, deck + 4, c + 5, CONCRETE, PLATE, CONCRETE)   # the control post in the middle
    p.walls(c - 5, deck + 2, c - 5, c + 5, deck + 2, c + 5, BRIDGE_GLASS)
    p.door(c, deck, c + 5, SECURITY_DOOR, 'south')
    p.set(c, deck + 4, c, 'sea_lantern')
    p.put('sensor/gun_director_ww2', c, deck + 6, c, 0)
    p.put('sensor/radar_wurzburg', c + 14, deck, c, 90, 'sensor/radar_wurzburg_dish', 'dish', 20)
    # what the floors are for: stores, shelter, hospital, crew
    for x in range(x0 + 6, x1 - 16, 9):
        p.fill(x, 0, x0 + 20, x + 3, 1, x0 + 22, 'chiseled_nether_bricks')
    for x in range(x0 + 20, x1 - 16, 4):
        p.fill(x, rise, x0 + 24, x + 2, rise, x0 + 24, 'dark_oak_slab[type=bottom]') if 'dark_oak_slab' in p.registry else None
        p.put('medical/bed', x, 2 * rise, x0 + 20, 0)
        p.bed(x, 3 * rise, x0 + 24, 'gray_bed', 'north')
    p.put('medical/operating_table', c + 8, 2 * rise, c + 10, 0)
    return p


def sea_forts(base):
    """Seven steel houses on legs in the sea, joined by catwalks: guns, a control tower and a searchlight. After the Maunsell army forts, Thames Estuary (1943)."""
    p = Plan(base, 103, 103)
    floor_y = 15
    c = 51
    spots = [(c, c, 'control'), (c - 38, c + 4, 'gun'), (c - 25, c - 29, 'gun'), (c + 25, c - 29, 'gun'), (c + 38, c + 4, 'gun'), (c - 14, c + 38, 'bofors'), (c + 30, c + 38, 'light')]
    for x, z, kind in spots:
        for a in (-1, 1):                                              # four legs that lean outward, tied together
            for b in (-1, 1):
                for y in range(SEA + 1, floor_y):
                    k = 2 + round((floor_y - y) / (floor_y - SEA) * 5)
                    p.fill(x + a * k, y, z + b * k, x + a * k + (0 if a < 0 else 0), y, z + b * k, CONCRETE)
                    p.set(x + a * k, y, z + b * (k - 1), CONCRETE)
                k = 7
                p.fill(x + a * k - 1, SEA + 1, z + b * k - 1, x + a * k + 1, SEA + 1, z + b * k + 1, CONCRETE)
        k = 2 + round((floor_y - 4) / (floor_y - SEA) * 5)
        p.frame(x - k, z - k, x + k, z + k, 4, girder('x'))
        for y in (floor_y - 1, floor_y + 4, floor_y + 9):
            octagon(p, x, z, 6, y, PLATE if y < floor_y + 9 else CONCRETE)
        for y in (*range(floor_y, floor_y + 4), *range(floor_y + 5, floor_y + 9)):
            octagon(p, x, z, 5, y, 'air')
            octagon(p, x, z, 6, y, 'acacia_wood[axis=y]' if y % 5 else RUST, hollow=True)
        for y in (floor_y + 1, floor_y + 6):                           # windows on every side
            for a in (-1, 0, 1):
                for at in ((x + a, z - 6), (x + a, z + 6), (x - 6, z + a), (x + 6, z + a)):
                    p.set(at[0], y + 1, at[1], CURTAIN_GLASS)
        for y in range(floor_y, floor_y + 10):                         # a ladder through both floors to the roof
            p.set(x + 4, y, z, 'ladder[facing=west]')
            p.set(x + 5, y, z, HAZE)
        octagon(p, x, z, 6, floor_y + 10, GUARD, hollow=True)
        p.set(x - 2, floor_y + 3, z, 'copper_lantern[hanging=true]')
        p.set(x - 2, floor_y + 8, z, 'copper_lantern[hanging=true]')
        roof = floor_y + 10
        if kind == 'gun':
            p.disc(x, z, 3, roof, CONCRETE) if False else None
            p.put('base/flak_mount', x - 1, roof, z, 180, 'base/flak_barrel', 'barrel', 40)
            for zz in (z - 3, z + 2):
                p.bed(x - 3, floor_y + 5, zz, 'gray_bed', 'west')
            p.fill(x - 1, floor_y, z - 4, x + 1, floor_y, z - 4, 'stripped_cherry_log[axis=y]')
        elif kind == 'bofors':
            p.put('naval/aa_40mm_quad_mount', x - 1, roof, z, 180, 'naval/aa_40mm_quad_barrels', 'barrels', 40)
        elif kind == 'light':
            p.put('base/searchlight_ww2', x - 1, roof, z, 180, 'base/searchlight_ww2_lamp', 'lamp', 45)
            p.fill(x - 2, floor_y, z - 4, x + 1, floor_y + 1, z - 3, 'smoker[facing=south]')
        else:
            p.put('sensor/radar_ww2', x - 2, roof, z - 2, 0)
            p.put('sensor/gun_director_ww2', x - 1, roof, z + 3, 180)
            p.put('office/desk', x - 2, floor_y + 5, z - 3, 0)
            p.fill(x - 2, floor_y + 6, z + 5, x + 1, floor_y + 7, z + 5, 'lapis_block')
    for i, (x, z, _) in enumerate(spots[1:]):                          # catwalks from the control tower to all the others
        dx, dz = x - c, z - c
        n = max(abs(dx), abs(dz))
        steps = []
        for k in range(n + 1):
            at = (c + round(dx * k / n), c + round(dz * k / n))
            if steps and at[0] != steps[-1][0] and at[1] != steps[-1][1]:
                steps.append((at[0], steps[-1][1]))
            steps.append(at)
        run = [q for q in steps if max(abs(q[0] - c), abs(q[1] - c)) > 5 and max(abs(q[0] - x), abs(q[1] - z)) > 5]
        deck = {(a + u, b + v) for a, b in run for u in (0, 1) for v in (0, 1)}
        for a, b in deck:
            far = p.get(a, floor_y, b) != 'air' or p.get(a, floor_y + 4, b) != 'air'
            p.set(a, floor_y - 1, b, SAFETY_GRATE)
            if far:
                p.clear(a, floor_y, b, a, floor_y + 2, b)
        for a, b in {(a + u, b + v) for a, b in deck for u in (-1, 0, 1) for v in (-1, 0, 1)} - deck:
            if p.get(a, floor_y, b) == 'air' and p.get(a, floor_y - 1, b) == 'air':
                p.set(a, floor_y, b, HANDRAIL)
                p.set(a, floor_y - 1, b, girder('x'))
        del i
    x, z, _ = spots[5]                                                 # a stair down to a landing stage
    for y in range(-2, floor_y):
        p.set(x, y, z + 7, 'ladder[facing=south]')
        p.set(x, y, z + 6, girder('y'))
    p.set(x, floor_y, z + 6, 'air')
    p.set(x, floor_y + 1, z + 6, 'air')
    p.fill(x - 3, -2, z + 7, x + 3, -1, z + 10, DOCK_WOOD)
    p.set(x, -1, z + 7, 'ladder[facing=south]')
    p.set(x, -2, z + 7, DOCK_WOOD)
    p.set(x, floor_y - 1, z + 6, PLATE)
    return p


def gun_casemates(base):
    """Four naval guns in concrete houses behind the beach and a command post of two storeys at the cliff. After the Longues-sur-Mer battery, Normandy (1944)."""
    p = Plan(base, 127, 71)
    for x in range(127):                                               # rolling grass with paths of duckboard
        for z in range(71):
            p.set(x, -1, z, GRASS)
    for i in range(4):
        c = 16 + i * 32
        z0, z1 = 40, 58
        p.fill(c - 9, 0, z0 + 3, c + 9, 7, z1, CONCRETE)
        for k in range(4):                                             # the front steps back round the gun
            p.fill(c - 9 + k // 2, 0, z0 + 3 - k, c + 9 - k // 2, 7, z0 + 3 - k, CONCRETE)
        p.fill(c - 8, 8, z0 + 2, c + 8, 8, z1 - 1, CONCRETE)
        p.fill(c - 9, 6, z0 - 3, c + 9, 7, z0, CONCRETE)               # the brow over the opening
        for k in range(8):                                             # an opening that widens outward
            half = 3 + (7 - k) * 5 // 8
            p.clear(c - half, 0, z0 + k - 1, c + half, 4 + (1 if k < 3 else 0), z0 + k - 1)
        p.clear(c - 4, 0, z0 + 6, c + 4, 4, z0 + 12)
        p.floor(c - 8, z0 - 1, c + 8, z0 + 12, CONCRETE)
        p.disc(c, z0 + 6, 4, -1, PLATE)
        p.put('base/coastal_gun_mount', c, 0, z0 + 7, 180, 'base/coastal_gun_barrel', 'barrel', 8)
        for s in (-1, 1):                                              # shell rooms and the back door
            p.clear(min(c + s * 2, c + s * 7), 0, z0 + 14, max(c + s * 2, c + s * 7), 3, z0 + 16)
            p.fill(c + s * 6, 0, z0 + 14, c + s * 7, 1, z0 + 16, 'stripped_cherry_log[axis=y]')
            p.set(c + s * 4, 4, z0 + 15, 'sea_lantern')
        p.floor(c - 7, z0 + 13, c + 7, z1, CONCRETE)
        p.clear(c - 1, 0, z0 + 12, c + 1, 2, z1)
        p.set(c, 3, z0 + 15, 'air')
        p.clear(c - 1, 0, z0 + 14, c + 1, 3, z0 + 16)
        p.set(c, 5, z0 + 9, 'copper_lantern[hanging=true]') if p.get(c, 5, z0 + 9) == 'air' else p.set(c, 5, z0 + 9, 'sea_lantern')
        for x in range(c - 12, c + 13):                                # earth heaped against the walls
            for z in range(z0 + 4, z1 + 3):
                d = max(abs(x - c) - 9, z - z1, 0)
                if d and p.get(x, 0, z) == 'air' and abs(x - c) > 1:
                    h = max(0, 5 - d * 2)
                    if h:
                        p.fill(x, 0, z, x, h - 1, z, DIRT)
                        p.set(x, h - 1, z, GRASS)
        for z in range(z0 + 5, z1, 3):                                 # a net over the roof
            p.fill(c - 9, 9, z, c + 9, 9, z, NETTING)
        p.fill(c, -1, z1 + 1, c, -1, 66, DOCK_WOOD)
    p.fill(4, -1, 66, 123, -1, 67, DOCK_WOOD)
    # the command post at the front: a low bunker with an open slot, and a range finder on top
    c, z0, z1 = 63, 4, 22
    p.fill(c - 9, -5, z0, c + 9, 2, z1, CONCRETE)
    p.clear(c - 7, -4, z0 + 2, c + 7, -2, z1 - 2)
    p.fill(c - 7, -5, z0 + 2, c + 7, -5, z1 - 2, TILE)
    p.clear(c - 7, 0, z0 + 2, c + 7, 1, z1 - 7)
    p.fill(c - 8, 0, z0 - 1, c + 8, 0, z0 - 1, 'air')
    p.fill(c - 8, 1, z0, c + 8, 1, z0 + 1, 'air')                      # the observation slot
    p.fill(c - 9, 2, z0 - 1, c + 9, 2, z0 - 1, CONCRETE)
    p.fill(c - 7, 3, z0 + 4, c + 7, 3, z1 - 1, CONCRETE)
    p.fill(c - 6, 4, z0 + 5, c + 6, 5, z0 + 14, CONCRETE)
    p.clear(c - 5, 4, z0 + 6, c + 5, 5, z0 + 13)
    p.fill(c - 6, 5, z0 + 5, c + 6, 5, z0 + 5, 'air')
    p.fill(c - 7, 6, z0 + 4, c + 7, 6, z0 + 15, CONCRETE)
    for x in (c - 6, c + 6):
        p.set(x, 5, z0 + 5, CONCRETE)
    p.put('sensor/gun_director_ww2', c, 4, z0 + 8, 180)
    p.clear(c - 1, 4, z0 + 14, c + 1, 5, z0 + 14)
    for i in range(4):                                                 # in from the back, down to the plotting room
        p.fill(c + 5, -1 - i, z1 - 3 - i, c + 6, -1 - i, z1 - 3 - i, stair(CONCRETE, 'south'))
        p.clear(c + 5, -i, z1 - 3 - i, c + 6, 1 if i < 3 else -1, z1 - 3 - i)
    p.clear(c + 5, 0, z1 - 2, c + 6, 1, z1 + 2)
    p.fill(c + 5, -1, z1 - 2, c + 6, -1, z1 + 2, CONCRETE)
    p.clear(c - 7, 0, z1 - 6, c - 6, 1, z1 + 2)
    p.fill(c - 7, -1, z1 - 7, c - 6, -1, z1 + 2, CONCRETE)
    for i in range(4):                                                 # and up to the range finder
        p.fill(c - 1, i, z1 + 4 - i, c + 1, i, z1 + 4 - i, stair(CONCRETE, 'north'))
        p.fill(c - 1, 0, z1 + 4 - i, c + 1, i - 1, z1 + 4 - i, CONCRETE) if i else None
    p.clear(c - 1, 4, z1 - 2, c + 1, 6, z1 + 1)
    p.fill(c - 1, 3, z1 - 1, c + 1, 3, z1 + 1, CONCRETE)
    p.set(c, -2, z0 + 8, 'sea_lantern') if False else p.set(c, -1, z0 + 8, 'sea_lantern')
    p.fill(c - 4, -4, z0 + 6, c + 1, -4, z0 + 7, 'cartography_table')
    p.fill(c - 7, -4, z0 + 2, c + 3, -3, z0 + 2, 'lapis_block')
    p.fill(c - 1, -1, z1 + 5, c + 1, -1, 66, DOCK_WOOD)
    for x in range(3, 125, 9):                                         # wire and obstacles in front
        if abs(x - c) > 12:
            p.put('base/tank_trap', x, 0, 14 + x % 5, x * 11 % 360)
    p.fill(2, 0, 24, 50, 0, 24, RAZOR)
    p.fill(76, 0, 24, 124, 0, 24, RAZOR)
    for x in (34, 92):
        p.disc(x, 30, 3, 0, SANDBAGS, 2)
        p.put('base/quad_50_mount', x, 0, 30, 180, 'base/quad_50_guns', 'guns', 30)
        p.set(x, 0, 33, 'air')
    return p


def texas_tower(base):
    """A radar island: a three-sided platform on three legs, 61 a side and 20 above the sea, with radomes and a landing pad. After the Texas Towers off New England (1955), at real size."""
    p = Plan(base, 67, 61)
    cx, side, deck = 33, 61, 20
    rise = side * math.sqrt(3) / 2
    inner = lambda z: (z - 3) / rise * side / 2                        # half the width at z: a point in the north, a flat side in the south
    rows = [(z, int(inner(z))) for z in range(3, 57) if inner(z) >= 2]
    for z, h in rows:
        p.fill(cx - h, deck - 7, z, cx + h, deck - 7, z, STEEL)
        p.fill(cx - h, deck - 6, z, cx + h, deck - 1, z, 'air')
        p.fill(cx - h, deck, z, cx + h, deck, z, DECK_GRAY)
        p.fill(cx - h, deck - 3, z, cx + h, deck - 3, z, LINO)
        p.fill(cx - h, deck - 6, z, cx + h, deck - 6, z, LINO) if False else None
        for x in (cx - h, cx - h + 1, cx + h - 1, cx + h):
            p.fill(x, deck - 6, z, x, deck - 1, z, HAZE if z % 5 not in (2, 3) else HAZE)
        if z % 5 in (2, 3) and h > 4:
            for x in (cx - h, cx + h):
                p.set(x, deck - 5, z, CURTAIN_GLASS)
                p.set(x + (1 if x < cx else -1), deck - 5, z, 'air')
                p.set(x, deck - 1, z, CURTAIN_GLASS)
                p.set(x + (1 if x < cx else -1), deck - 1, z, 'air')
        p.set(cx - h, deck + 1, z, HANDRAIL)
        p.set(cx + h, deck + 1, z, HANDRAIL)
    zz, h = rows[-1]
    p.fill(cx - h, deck - 6, zz, cx + h, deck - 1, zz, HAZE)
    for x in range(cx - h + 3, cx + h - 3, 4):
        p.fill(x, deck - 5, zz, x + 1, deck - 5, zz, CURTAIN_GLASS)
        p.fill(x, deck - 1, zz, x + 1, deck - 1, zz, CURTAIN_GLASS)
    p.fill(cx - h, deck + 1, zz, cx + h, deck + 1, zz, HANDRAIL)
    p.fill(cx - 2, deck - 6, rows[0][0], cx + 2, deck - 1, rows[0][0], HAZE)
    legs = ((cx, 12), (cx - 22, 50), (cx + 22, 50))
    for x, z in legs:
        p.tube(x, z, 2, SEA + 1, deck - 8, STEEL, CONCRETE)
        p.disc(x, z, 4, SEA + 1, CONCRETE)
    for y in (-3, 6):                                                  # braces between the legs
        for i in range(3):
            (ax, az), (bx, bz) = legs[i], legs[(i + 1) % 3]
            n = max(abs(bx - ax), abs(bz - az))
            for k in range(3, n - 2):
                p.set(ax + round((bx - ax) * k / n), y, az + round((bz - az) * k / n), girder('x'))
    # three radomes in a row, a pad on the south side, a crane
    for x, z in ((cx, 21), (cx - 12, 36), (cx + 12, 36)):
        p.disc(x, z, 6, deck + 1, HAZE)
        ball(p, x, deck + 7, z, 7, lambda a, b, d: WHITE if (a * 3 + b * 5 + d * 7) % 11 else FROSTED, deck + 2)
        p.disc(x, z, 5, deck + 1, PLATE)
        p.fill(x, deck + 2, z, x, deck + 6, z, girder('y'))
        p.fill(x - 3, deck + 6, z, x + 3, deck + 8, z, LATTICE)
        p.set(x, deck + 7, z - 1, girder('z'))
        for y in range(deck + 1, deck + 4):                            # way in
            p.clear(x, y, z + 5, x, y, z + 8)
        p.set(x, deck + 1, z + 7, stair(PLATE, 'north')) if False else p.set(x, deck + 1, z + 6, stair(PLATE, 'north'))
        p.set(x, deck + 1, z + 5, PLATE)
        p.clear(x, deck + 2, z + 4, x, deck + 3, z + 6)
        p.set(x, deck + 1, z + 7, 'air')
    p.disc(cx, 49, 6, deck, ASPHALT)
    p.disc(cx, 49, 6, deck, WHITE, 5)
    for x in (cx - 2, cx + 2):
        p.fill(x, deck, 47, x, deck, 51, WHITE)
    p.fill(cx - 2, deck, 49, cx + 2, deck, 49, WHITE)
    p.put('naval/crane_mount', cx + 24, deck + 1, 51, 270, 'naval/crane_jib', 'jib', 30)
    # two decks inside: stairs, rooms, lights
    flights(p, cx - 1, 40, deck - 6, 1, 4 - 1, 2)
    flights(p, cx + 3, 40, deck - 2, 1, 3, 2)
    for z in range(18, 55, 7):
        for x in range(cx - int(inner(z)) + 5, cx + int(inner(z)) - 3, 7):
            p.set(x, deck - 3, z, 'sea_lantern')
            p.set(x, deck, z, 'sea_lantern') if p.get(x, deck, z) == DECK_GRAY and p.get(x, deck + 1, z) == 'air' and abs(x - cx) > 8 else None
    for x in range(cx - 18, cx + 19, 6):
        if abs(x - cx) > 4:
            p.bed(x, deck - 6, 52, 'white_bed', 'south')
            p.put('office/desk', x, deck - 2, 52, 0)
    p.fill(cx - 5, deck - 1, 16, cx + 5, deck - 1, 16, 'lapis_block') if False else None
    for y in range(-2, deck - 6):                                      # up from a boat
        p.set(cx - 22, y, 53, 'ladder[facing=south]')
    p.set(cx - 22, deck - 7, 53, 'ladder[facing=south]')
    p.set(cx - 22, deck - 6, 53, 'air')
    p.fill(cx - 25, -2, 53, cx - 19, -1, 57, DOCK_WOOD)
    p.set(cx - 22, -1, 53, 'ladder[facing=south]')
    return p


def phased_radar(base):
    """A building 32 high with two leaning faces full of small antennas, each 22 across. After PAVE PAWS, Cape Cod (1979), at real size."""
    p = Plan(base, 71, 61)
    p.floor(0, 0, 70, 60, CONCRETE)
    c, high = 35, 32
    lean = math.tan(math.radians(20))
    # seen from above: two faces look north-west and north-east, 120 degrees apart; a flat back in the south
    n1, n2 = (-math.sin(math.radians(60)), -math.cos(math.radians(60))), (math.sin(math.radians(60)), -math.cos(math.radians(60)))

    def dist(x, z, n):                                                 # how far in front of the middle of the building
        return (x - c) * n[0] + (z - 34) * n[1]

    def solid(x, y, z):
        back = 6 <= z <= 50 and abs(x - c) <= 28                       # the point between the faces is cut off flat
        return back and all(dist(x, z, n) <= 18 - y * lean for n in (n1, n2))
    for y in range(0, high + 1):
        for x in range(4, 67):
            for z in range(4, 52):
                if not solid(x, y, z):
                    continue
                edge = y == high or not all(solid(x + a, y, z + b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))) or not solid(x, y + 1, z)
                if not edge:
                    p.set(x, y, z, 'air')
                    continue
                state = PRECAST
                for n in (n1, n2):
                    if dist(x, z, n) > 18 - y * lean - 1.6:            # on a face: an array in a round frame
                        side = (x - c) * -n[1] + (z - 34) * n[0]
                        r = math.hypot(side * 1.02, (y - 15) / math.cos(math.radians(20)) * 1.0)
                        state = STEEL if r <= 10.5 and (round(side) + y) % 2 else HAZE if r <= 10.5 else NAVY if r <= 12 else WHITE
                p.set(x, y, z, state)
    p.fill(c - 28, 0, 50, c + 28, 2, 50, NAVY)
    for y in range(5, high - 3, 6):                                    # floors: seven of steel, offices at the back
        for x in range(8, 63):
            for z in range(34, 50):
                if solid(x, y, z) and p.get(x, y, z) == 'air':
                    p.set(x, y, z, TILE)
        for x in range(c - 21, c + 19, 8):
            if solid(x - 1, y + 4, 50) and solid(x + 4, y + 4, 50):
                p.fill(x, y + 2, 50, x + 3, y + 3, 50, CURTAIN_GLASS)
            if solid(x - 2, y + 1, 42) and solid(x + 2, y + 1, 42):
                p.set(x, y, 42, 'sea_lantern')
    for x in range(c - 21, c + 19, 8):
        p.fill(x, 1, 50, x + 3, 2, 50, CURTAIN_GLASS)
    flights(p, c + 6, 38, 0, 5, 6, 2) if high > 30 else None
    for z in (36, 40):
        for x in range(c - 18, c + 2, 4):
            p.put('office/desk', x, 0, z, 180)
    p.fill(c - 16, 1, 33, c - 2, 3, 33, 'lapis_block') if p.get(c - 8, 1, 33) == 'air' else None
    p.fill(c - 3, 0, 50, c + 3, 3, 50, PRECAST)
    p.door(c, 0, 50, SECURITY_DOOR, 'south')
    p.fill(c - 4, 4, 51, c + 4, 4, 53, HAZE)
    for x in (c - 4, c + 4):
        p.fill(x, 0, 53, x, 3, 53, girder('y'))
    p.set(c, high + 1, 40, RED_LAMP)
    p.fence_line(0, 0, 70, 0)
    p.fence_line(0, 0, 0, 60)
    p.fence_line(70, 0, 70, 60)
    p.fence_line(0, 60, 28, 60)
    p.fence_line(42, 60, 70, 60)
    p.put('base/guard_booth', 45, 0, 57, 0)
    p.put('base/barrier_arm', 30, 0, 59, 0)
    for x in (8, 14, 20):                                              # power for it
        p.fill(x, 0, 54, x + 3, 2, 57, LOUVERS)
        p.fill(x + 1, 3, 55, x + 1, 4, 55, 'purpur_pillar[axis=y]')
    return p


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


def mountain_command(base):
    """Steel buildings on springs inside a mountain, behind two blast doors in a road tunnel. After the Cheyenne Mountain Complex, Colorado (1966)."""
    p = Plan(base, 113, 147)                                           # the caverns start 22 in, where the hill is high enough
    p.floor(0, 130, 112, 146, ASPHALT)
    ground = hill(p, 0, 0, 112, 132, 38, 23, 'south')
    c = 56
    # the road tunnel, and a side tunnel to the doors
    bore(p, c - 6, 78, c + 6, 132, 9, 4)
    p.fill(c, -1, 78, c, -1, 146, f'{YELLOW_LINE}[facing=south]')
    p.fill(c - 10, 0, 128, c + 10, 12, 132, CONCRETE)
    p.clear(c - 6, 0, 128, c + 6, 7, 132)
    p.fill(c - 6, 8, 132, c + 6, 8, 132, HAZARD)
    for s in (-1, 1):
        for k in range(8):
            p.fill(c + s * 10, 0, 133 + k, c + s * 10, 11 - k, 133 + k, CONCRETE)
    p.words('COMBAT OPERATIONS CENTER', c + 0.5, 9.6, 133.05, 0, 2.6)
    for z in range(82, 128, 8):
        for x in (c - 3, c + 3):
            p.set(x, 8, z, LAMP)
    # three caverns, 14 wide, joined by three across; a building stands in each crossing
    lanes, rows = (22, 56, 90), (34, 54, 74)
    for x in lanes:
        bore(p, x - 9, 22, x + 9, 88, 19, 6, floor='andesite', lining='andesite')
    for z in rows:
        bore(p, 12, z - 4, 100, z + 4, 11, 4, floor='andesite', lining='andesite')
    for x in lanes:                                                    # open the crossings again
        p.clear(x - 9, 0, 23, x + 9, 12, 87)
        for z in range(26, 88, 8):
            p.set(x - 6, 17, z, LAMP) if p.get(x - 6, 17, z) == 'air' else None
            p.set(x + 6, 17, z, LAMP) if p.get(x + 6, 17, z) == 'air' else None
    # the wall between road and caverns, with two blast doors 15 apart
    p.fill(c - 9, 0, 88, c + 9, 18, 94, CONCRETE)
    p.clear(c - 3, 0, 88, c + 3, 4, 94)
    p.fill(c - 6, 0, 95, c + 6, 9, 95, CONCRETE)
    p.clear(c - 3, 0, 95, c + 3, 4, 95)
    p.fill(c - 6, 0, 110, c + 6, 9, 111, CONCRETE)
    p.clear(c - 3, 0, 110, c + 3, 4, 111)
    for z in (95, 111):                                                 # both doors stand open
        p.fill(c + 4, 0, z + 1, c + 4, 4, z + 6, HAZE)
        p.fill(c + 5, 0, z + 1, c + 5, 4, z + 6, HAZARD)
        for x in (c - 4, c + 4):
            p.fill(x, 0, z, x, 5, z, HAZARD)
        p.fill(c - 4, 5, z, c + 4, 5, z, HAZARD)
    # buildings: three storeys of steel plate on springs
    names = iter(('COMMAND', 'WEATHER', 'MISSILE WARNING', 'POWER', 'BARRACKS', 'MEDICAL'))
    for x in (22, 56, 90):
        for z0, z1 in ((26, 46), (60, 80)):
            if x == 56 and z0 == 60:                                   # room to turn round inside the doors
                z0, z1 = 56, 76
            a, b = x - 6, x + 6
            for xx in range(a, b + 1, 4):
                for zz in range(z0, z1 + 1, 5):
                    p.fill(xx, 0, zz, xx, 0, zz, 'purpur_pillar[axis=y]')
            p.floor(a, z0, b, z1, STEEL, 1)
            top = block(p, a, z0, b, z1, 3, WHITE, CURTAIN_GLASS, STEEL, LINO, 2, HAZE, door=False)
            for xx in (x,):
                p.fill(xx - 1, 2, z1, xx + 1, 4, z1, HAZE)
                p.door(xx, 2, z1, SECURITY_DOOR, 'south')
                p.set(xx, 1, z1 + 1, stair(PLATE, 'north'))
                p.set(xx, 0, z1 + 2, stair(PLATE, 'north'))
                p.set(xx, 0, z1 + 1, PLATE)
            p.words(next(names), x + 0.5, 6.0, z1 + 1.05, 0, 2)
            for k in range(3):
                for zz in range(z0 + 3, z1 - 2, 5):
                    p.put('office/desk', a + 2, 2 + k * 5, zz, 270)
            del top
    for z in range(30, 86, 12):                                        # pipes along the rock
        for x in (14, 98):
            p.set(x, 3, z, 'copper_lantern[hanging=true]') if p.get(x, 4, z) != 'air' and p.get(x, 3, z) == 'air' else None
    for x, z in ((20, 32), (40, 22), (70, 28), (94, 44), (34, 64), (84, 70), (50, 50), (24, 92), (90, 98), (60, 98), (38, 108)):
        h = ground(x, z)
        if h > 16:
            p.tree(x, z, h, 7)
    for x, z in ((56, 40), (72, 56)):                                  # antennas on the summit
        h = ground(x, z)
        p.disc(x, z, 4, h - 1, CONCRETE)
        p.clear(x - 4, h, z - 4, x + 4, h + 3, z + 4)
        if x == 56:
            p.put('sensor/comms_tower', x, h, z, 0)
        else:
            p.put('sensor/sat_dish_ground', x, h, z, 0, 'sensor/sat_dish_ground_dish', 'dish', 40)
    p.put('base/barrier_arm', c - 5, 0, 138, 0)
    p.put('base/guard_booth', c - 9, 0, 138, 0)
    return p


def pentagon_hq(base):
    """A five-sided headquarters with three rings of offices, light wells and a garden in the middle. After the Pentagon, Virginia (1943). About 1:3.5; the real one has five rings."""
    p = Plan(base, 133, 127)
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
        for z in range(127):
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
    p.fill(cx - 12, -1, south, cx + 12, -1, min(126, south + 6), CONCRETE)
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
        flights(p, x, south - 9, 0, 1, 5, 2)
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
        p.fill(x, 0, min(125, south + 1), x, 13, min(125, south + 1), 'stripped_birch_wood[axis=y]')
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
    ('pentagon_hq', 'Five-sided headquarters', 'spawn', pentagon_hq), ('star_fort', 'Star fort', 'spawn', star_fort), ('mountain_command', 'Command center inside a mountain', 'spawn', mountain_command),
    ('ship_memorial', 'Memorial over a sunken ship', 'spawn', ship_memorial), ('concrete_battleship', 'Concrete battleship', 'forts', concrete_battleship), ('flak_tower', 'Flak tower', 'forts', flak_tower),
    ('sea_forts', 'Sea forts on legs', 'forts', sea_forts), ('gun_casemates', 'Coastal gun casemates', 'forts', gun_casemates), ('texas_tower', 'Radar island', 'forts', texas_tower),
    ('phased_radar', 'Two-faced warning radar', 'forts', phased_radar), ('radome_station', 'Three-ball radar station', 'forts', radome_station),
]
