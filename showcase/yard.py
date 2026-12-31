"""Parts that docks and building halls share: chambers, gates, keel blocks, staging, trusses and the big cranes."""
import math

from classes import DOCK_DEPTH, hull, outline, plot
from references import said
from plan import *  # noqa: F401,F403
from plan import OPPOSITE, girder, slab, stair

BLUE_PAINT, YELLOW_PAINT, RED_PAINT, WHITE_PAINT, GREEN_PAINT, ORANGE_PAINT = (c + '_concrete' for c in ('blue', 'yellow', 'red', 'white', 'green', 'orange'))
STONE, ROCK, COBBLE = 'stone', 'andesite', 'cobblestone'


def dig(name, more=0):
    """The floor block of a dry dock for a class, as deep as a real one (classes.DOCK_DEPTH).
    Ground level is sea level: the topmost block of ground (y = -1) is the topmost block of water."""
    return -(DOCK_DEPTH[name] + 1 + more)


def sea_line(p, c, half, z0, z1):
    """A blue line round the top of a dock. It is the top of the water: anything lower is under water."""
    for x in (c - half - 1, c + half + 1):
        p.fill(x, -1, z0, x, -1, z1, BLUE_PAINT)
    p.fill(c - half - 1, -1, z1 + 1, c + half + 1, -1, z1 + 1, BLUE_PAINT)


def chamber(p, c, z0, z1, wide, floor, altars=2, lining=CONCRETE, tread=None, round_end=False, back=3):
    """A dock dug from z0 (the gate) to z1: `wide` at the floor, one wider on each side at every altar. Returns half its width at the top."""
    half, high = wide // 2, -1 - floor
    for y in range(floor, 0):
        i = 0 if y == floor else min(altars, (y - floor - 1) * (altars + 1) // high)
        for grow, state in ((back, lining), (0, 'air')):
            if y == floor and state == 'air':
                continue
            r = half + i + grow
            p.fill(c - r, y, z0, c + r, y, z1 + (0 if round_end else grow), state)
            if round_end:
                for z in range(z1 + 1, z1 + r + 1):
                    w = int(math.sqrt(max(0, (r + 0.4) ** 2 - (z - z1) ** 2)))
                    p.fill(c - w, y, z, c + w, y, z, state)
        if tread and i and y > floor + 1 and (y - floor - 2) * (altars + 1) // high != i:      # the top of each step
            for x in (c - half - i, c + half + i):
                p.fill(x, y - 1, z0, x, y - 1, z1, tread)
    return half + altars


def gate(p, c, z, half, floor, colour=HULL_RED, wide=3, top=PLATE):
    """A floating gate across a dock, with a railed walkway on top. z is its sea side."""
    p.fill(c - half - 1, floor + 1, z, c + half + 1, -1, z + wide - 1, colour)
    p.fill(c - half, floor + 2, z + wide - 1, c + half, -2, z + wide - 1, 'dead_tube_coral_block')
    for x in range(c - half + 1, c + half, 5):
        p.fill(x, floor + 1, z + wide - 1, x, -2, z + wide - 1, girder('y'))
    p.fill(c - half - 1, -1, z, c + half + 1, -1, z + wide - 1, top)
    for a in (z, z + wide - 1):
        p.fill(c - half, 0, a, c + half, 0, a, YELLOW_RAIL)


def sea(p, c, z0, z1, half, floor):
    """Open water in front of a gate."""
    if z1 >= z0:
        p.fill(c - half, floor + 1, z0, c + half, -1, z1, 'water')


def keel(p, c, z0, z1, floor, side=0, every=3):
    for z in range(z0, z1 + 1, every):
        p.set(c, floor + 1, z, DOCK_WOOD)
        if side and (z - z0) % (every * 3) == 0:
            for x in (c - side, c + side):
                p.set(x, floor + 1, z, DOCK_WOOD)


def marks(p, c, z0, wide, long, y):
    """The plot on the floor: a yellow line at either end, white corners, a dotted centre line."""
    half = wide // 2
    for z in (z0, z0 + long - 1):
        p.fill(c - half, y, z, c + half, y, z, HAZARD)
    p.dashes(c, z0 + 2, c, z0 + long - 3, WHITE, 2, 2, y)


def shadow(p, name, c, z0, y, state=HAZE):
    """The outline of the class's hull painted on a floor, bow toward the sea."""
    b, l = hull(name)
    for i in range(l):
        h = max(0.4, outline((i + 0.5) / l, b, 'carrier' in name))
        for k in range(-(b // 2), b // 2 + 1):
            if abs(k) <= h < abs(k) + 1 or (abs(k) <= h and i in (0, l - 1)):
                p.set(c + k, y, z0 + i, state)


def board(p, name, x, z, yaw=0, note=''):
    """A sign with the plot's size."""
    w, l, d = plot(name)
    for dx in (-3, 3):
        p.fill(x + dx, 0, z, x + dx, 2, z, girder('y'))
    p.fill(x - 3, 3, z, x + 3, 4, z, NAVY)
    s = 1 if yaw == 0 else -1
    p.words(f'{said(name).upper()}\n{w} x {l} blocks, {d} below water{note}', x + 0.5, 3.15, z + 0.5 + s * 0.56, yaw, 1.15)


def staging(p, x, z0, z1, y0, levels, side):
    """Scaffolding along a hull: uprights, planked levels three apart, a rail on the outside. side: -1 west of the ship, 1 east."""
    for z in range(z0, z1 + 1, 6):
        p.fill(x, y0, z, x, y0 + levels * 3, z, girder('y'))
        p.fill(x + side, y0, z, x + side, y0 + levels * 3 - 1, z, girder('y'))
    for k in range(1, levels + 1):
        y = y0 + k * 3 - 1
        for z in range(z0, z1 + 1):
            for dx in (0, side):
                if 'bamboo' not in p.get(x + dx, y, z):
                    p.set(x + dx, y, z, slab(DOCK_WOOD, 'top'))
            if p.get(x + side, y + 1, z) == 'air' or 'bamboo' not in p.get(x + side, y + 1, z):
                p.set(x + side, y + 1, z, HANDRAIL)


def truss(p, x0, x1, y, z, deep=3, fill=LATTICE, axis='x', under=False):
    """A lattice beam: chords top and bottom, bracing between them. under: only where there's a roof above it."""
    at = (lambda a, h: (a, h, z)) if axis == 'x' else (lambda a, h: (z, h, a))

    def put(a, h, state):
        x, yy, zz = at(a, h)
        if not under or (p.blocks.get((x, yy, zz), 'air') == 'air' and any(p.blocks.get((x, k, zz), 'air') != 'air' for k in range(yy + 1, yy + 40))):
            p.set(x, yy, zz, state)
    for a in range(x0, x1 + 1):
        put(a, y, girder(axis))
        put(a, y + deep - 1, girder(axis))
        for h in range(y + 1, y + deep - 1):
            put(a, h, girder('y') if (a - x0) % 6 == 0 else fill)


def tower(p, x0, z0, x1, z1, y0, y1, corner=None, fill=LATTICE, band=6):
    """A square lattice tower: corner posts, cross rings, bracing on every side."""
    corner = corner or girder('y')
    for y in range(y0, y1 + 1):
        ring = (y - y0) % band == 0 or y == y1
        for x in range(x0, x1 + 1):
            for z in range(z0, z1 + 1):
                edge = (x in (x0, x1)) + (z in (z0, z1))
                if edge == 2:
                    p.set(x, y, z, corner)
                elif edge == 1:
                    k = (y - y0) % band
                    a = (x - x0) if z in (z0, z1) else (z - z0)
                    n = (x1 - x0) if z in (z0, z1) else (z1 - z0)
                    if ring:
                        p.set(x, y, z, girder('x' if z in (z0, z1) else 'z'))
                    elif a == round(k * n / band) or a == n - round(k * n / band):
                        p.set(x, y, z, fill)


def goliath(p, x0, x1, z, high, colour, trim=WHITE_PAINT, wide=9, hook=0.35):
    """A gantry crane that straddles a dock: a solid leg at x0, a slim one at x1, a box girder between them."""
    r = wide // 2
    for x, slim in ((x0, False), (x1, True)):
        for s in (-1, 1):                                              # bogies on the rail
            p.fill(x - 1, 0, z + s * r - 2, x + 1, 1, z + s * r + 2, HAZARD)
            p.fill(x - 1, 2, z + s * r - 1, x + 1, 2, z + s * r + 1, colour)
        for y in range(3, high):
            k = y / high
            a = round(r * (1 - k * (0.95 if slim else 0.45)))          # the legs lean together toward the top
            for s in (-1, 1):
                p.fill(x - (0 if slim else 1), y, z + s * a - 1, x + (0 if slim else 1), y, z + s * a, colour)
        p.fill(x - 1, 3, z - r, x + 1, 4, z + r, colour)
        if not slim:
            p.fill(x, high // 2, z - r + 2, x, high // 2 + 1, z + r - 2, colour)
    p.fill(x0 - 4, high, z - 3, x1 + 4, high + 4, z + 3, colour)
    p.fill(x0 - 3, high + 1, z - 2, x1 + 3, high + 3, z + 2, 'air')
    for s in (-3, 3):
        p.fill(x0 - 4, high + 4, z + s, x1 + 4, high + 4, z + s, trim)
        p.fill(x0 - 4, high + 5, z + s, x1 + 4, high + 5, z + s, HANDRAIL)
    x = round(x0 + (x1 - x0) * hook)                                   # trolley, chains, block and the driver's cab
    p.fill(x - 2, high + 5, z - 2, x + 2, high + 7, z + 2, trim)
    for s in (-1, 1):
        p.fill(x, high // 2 + 3, z + s, x, high - 1, z + s, 'copper_chain[axis=y]')
    p.fill(x - 1, high // 2, z - 1, x + 1, high // 2 + 2, z + 1, HAZARD)
    p.fill(x0 + 5, high - 3, z - 1, x0 + 8, high - 1, z + 1, trim)
    p.fill(x0 + 8, high - 2, z - 1, x0 + 8, high - 2, z + 1, BRIDGE_GLASS)
    for xx in (x0 - 4, x1 + 4):
        p.set(xx, high + 6, z, RED_LAMP)


def hammerhead(p, cx, cz, high, front, back, base=7, colour=None, way='x'):
    """A giant cantilever crane: lattice tower, turning ring, long arm with a trolley, machinery on the short one."""
    r = base // 2
    tower(p, cx - r, cz - r, cx + r, cz + r, 0, high - 1, colour)
    p.disc(cx, cz, r + 1, high, PLATE)
    p.disc(cx, cz, r, high + 1, HAZARD)
    put = {'x': lambda a, y, b, s: p.set(cx + a, y, cz + b, s), 'z': lambda a, y, b, s: p.set(cx + b, y, cz + a, s), '-z': lambda a, y, b, s: p.set(cx + b, y, cz - a, s)}[way]
    y = high + 2
    for a in range(-back, front + 1):
        tall = 5 if a < front * 0.45 else 4 if a < front * 0.75 else 3
        for b in (-2, 2):
            put(a, y, b, colour or girder('x' if way == 'x' else 'z'))
            put(a, y + tall, b, colour or girder('x' if way == 'x' else 'z'))
            for h in range(1, tall):
                put(a, y + h, b, girder('y') if a % 5 == 0 else LATTICE)
        for b in (-1, 0, 1):
            if a % 5 == 0:
                put(a, y, b, girder('z' if way == 'x' else 'x'))
                put(a, y + tall, b, girder('z' if way == 'x' else 'x'))
            elif b == 0:
                put(a, y, b, GRATE)
    for a in range(-back, -back + 9):                                  # machine house and counterweight
        for b in range(-3, 4):
            for h in range(1, 6):
                put(a, y + h, b, HAZE if h < 5 else GREEN_ROOF)
        for b in range(-3, 4):
            put(a, y - 1, b, CONCRETE)
    k = round(front * 0.7)
    for h in range(high // 2, y):
        put(k, h, 0, 'copper_chain[axis=y]')
    put(k, high // 2 - 1, 0, 'netherite_block')
    for b in (-1, 0, 1):
        put(k, y - 1, b, HAZARD)
    put(front, y + 4, 2, RED_LAMP)


def stair_tower(p, x, z, y0, levels, rise=6):
    """A zigzag stair in a 5 by 7 frame, open on all sides. Climbs from y0, `rise` to a level; x, z is its north-west corner."""
    for a in (x, x + 4):
        for b in (z, z + 7):
            p.fill(a, y0, b, a, y0 + levels * rise + 1, b, girder('y'))
    for k in range(levels):
        y, up = y0 + k * rise, k % 2 == 0
        lane = x + 1 if up else x + 3
        way = 'north' if up else 'south'
        for i in range(rise):
            b = z + 6 - i if up else z + 1 + i
            p.set(lane, y + i, b, stair(PLATE, way))
            p.set(lane, y + i - 1, b, stair(PLATE, OPPOSITE[way], 'top')) if i else None
        end = z if up else z + 7
        p.fill(x + 1, y + rise - 1, end, x + 3, y + rise - 1, end, GRATE)
        p.clear(x + 1, y + rise, end, x + 3, y + rise + 1, end)


def block(p, x0, z0, x1, z1, floors, wall=PANEL, glass=CURTAIN_GLASS, roof=DECK_GRAY, floor=TILE, y0=0, trim=None, every=4, high=4, door=True):
    """An office block: a band of windows on every floor, a stair in one corner, a flat roof with a parapet."""
    for k in range(floors):
        y = y0 + k * (high + 1)
        p.room(x0, y, z0, x1, y + high - 1, z1, wall, floor)
        for x in range(x0 + 2, x1 - 1):
            if (x - x0) % every:
                for z in (z0, z1):
                    p.fill(x, y + 1, z, x, y + 2, z, glass)
        for z in range(z0 + 2, z1 - 1):
            if (z - z0) % every:
                for x in (x0, x1):
                    p.fill(x, y + 1, z, x, y + 2, z, glass)
        for x in range(x0 + 4, x1 - 2, 7):
            p.set(x, y + high - 1, (z0 + z1) // 2, 'copper_lantern[hanging=true]')
    top = y0 + floors * (high + 1) - 1
    p.floor(x0, z0, x1, z1, roof, top)
    p.frame(x0, z0, x1, z1, top + 1, slab(trim or wall if (trim or wall) != WHITE else PRECAST))
    for k in range(floors - 1):                                        # stairs along the back wall, flights side by side
        y, z = y0 + k * (high + 1), z0 + 1 + k % 2
        for i in range(high + 1):
            a = x1 - 2 - i if k % 2 else x1 - 2 - high + i
            p.set(a, y + i, z, stair(PLATE, 'west' if k % 2 else 'east'))
            p.clear(a, max(y + high, y + i + 1), z, a, y + i + 3, z)
    if door:
        p.fill((x0 + x1) // 2 - 1, y0, z1, (x0 + x1) // 2 + 1, y0 + 2, z1, trim or wall)
        p.door((x0 + x1) // 2, y0, z1, OFFICE_DOOR, 'south')
    return top


def roof_lights(p, xs, zs, y):
    for x in xs:
        for z in zs:
            p.set(x, y, z, LAMP)




def hill(p, x0, z0, x1, z1, high, seed, steep_side='south', core=STONE):
    """A grassy hill with rock where it is steep. Returns its height at x, z. steep_side rises faster, for a portal in it."""
    import random
    rnd = random.Random(seed)
    wide, long = x1 - x0, z1 - z0
    bumps = [(rnd.uniform(x0 + wide * 0.16, x1 - wide * 0.16), rnd.uniform(z0 + long * 0.2, z1 - long * 0.25), rnd.uniform(0.1, 0.24) * wide, rnd.uniform(0.1, 0.33) * high) for _ in range(12)]
    known = {}

    def ground(x, z):
        if (x, z) not in known:
            sides = {'west': x - x0, 'east': x1 - x, 'north': z - z0, 'south': z1 - z}
            sides[steep_side] *= 1.6
            edge = max(0, min(sides.values()))
            h = high * min(1, edge / (high * 0.9)) ** 0.75
            for bx, bz, r, up in bumps:
                h += up * max(0, 1 - math.hypot(x - bx, z - bz) / r) * min(1, edge / (high * 0.5))
            known[(x, z)] = max(0, round(h))
        return known[(x, z)]
    for x in range(x0, x1 + 1):
        for z in range(z0, z1 + 1):
            h = ground(x, z)
            if h:
                near = min(ground(x + 1, z), ground(x - 1, z), ground(x, z + 1), ground(x, z - 1))
                p.fill(x, 0, z, x, h - 1, z, core)
                p.fill(x, max(0, h - 3), z, x, h - 1, z, DIRT)
                if h - near > 3:
                    p.fill(x, max(0, near), z, x, h - 1, z, ROCK)
                else:
                    p.set(x, h - 1, z, GRASS)
    return ground


def bore(p, x0, z0, x1, z1, high, sides=4, y0=0, floor=SHOP_FLOOR, lining=CONCRETE):
    """A straight tunnel with an arched roof, lined with concrete where it runs through ground. high: at its crown."""
    along_z = z1 - z0 > x1 - x0
    a0, a1, b0, b1 = (x0, x1, z0, z1) if along_z else (z0, z1, x0, x1)
    half = (a1 - a0) / 2
    for a in range(a0 - 1, a1 + 2):
        h = y0 + round(high - sides * (abs(a - (a0 + a1) / 2) / (half + 1)) ** 3)
        for b in range(b0, b1 + 1):
            x, z = (a, b) if along_z else (b, a)
            if a0 <= a <= a1:
                if p.blocks.get((x, h, z), 'air') != 'air' or p.blocks.get((x, h + 1, z), 'air') != 'air':
                    p.set(x, h, z, lining)
                p.clear(x, y0, z, x, h - 1, z)
                if floor:
                    p.set(x, y0 - 1, z, floor)
            else:
                for y in range(y0, h + 1):
                    if p.blocks.get((x, y, z), 'air') != 'air':
                        p.set(x, y, z, lining)


def ball(p, cx, cy, cz, r, skin, y0=None):
    """A hollow ball. skin(x, y, z) names the block; nothing below y0."""
    for dx in range(-r, r + 1):
        for dy in range(-r, r + 1):
            if y0 is not None and cy + dy < y0:
                continue
            for dz in range(-r, r + 1):
                d = math.sqrt(dx * dx + dy * dy + dz * dz)
                if r - 0.6 <= d < r + 0.4:
                    p.set(cx + dx, cy + dy, cz + dz, skin(dx, dy, dz))


def octagon(p, cx, cz, r, y, state, hollow=False, cut=None):
    """A filled or hollow octagon of half width r."""
    cut = cut if cut is not None else round(r * 0.59)
    for x in range(-r, r + 1):
        for z in range(-r, r + 1):
            if abs(x) + abs(z) <= r + cut:
                edge = max(abs(x), abs(z)) == r or abs(x) + abs(z) == r + cut
                if edge or not hollow:
                    p.set(cx + x, y, cz + z, state)
