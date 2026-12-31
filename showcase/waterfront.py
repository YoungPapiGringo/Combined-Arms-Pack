"""A dry dock inside a hall, after a real one."""
from classes import plot
from plan import *  # noqa: F401,F403
from plan import Plan, girder, stair
from yard import BLUE_PAINT, YELLOW_PAINT, block, board, chamber, dig, gate, keel, marks, roof_lights, shadow, truss


def covered_dock(base):
    """A dock of 17 × 105 inside a hall 40 high, for submarines and frigates. After the Trident Refit Facility, Kings Bay, Georgia. 1:2."""
    w, l, d = plot('Frigate')
    p = Plan(base, 61, 143)
    c, f = 30, dig('Submarine, modern')
    p.floor(0, 0, 60, 142, CONCRETE)
    z0 = 6
    half = chamber(p, c, 2, z0 + l - 1, w, f, 1, CONCRETE, None, False, 3)
    p.fill(c - half - 3, f, 0, c + half + 3, f, 1, CONCRETE)
    gate(p, c, 2, half, f, HULL_RED, 4)
    marks(p, c, z0, w, l, f)
    keel(p, c, z0 + 5, z0 + l - 6, f, 4)
    shadow(p, 'Submarine, modern', c, z0 + 12, f, DECK_GRAY)
    x0, x1, zz0, zz1, low, high = 5, 55, 12, 130, 24, 36                # low roof, then a high bay in the middle
    for y0, y1, a, b in ((0, low, x0, x1),):
        p.walls(a, y0, zz0, b, y1, zz1, PANEL)
    p.walls(x0, 0, zz0, x1, 2, zz1, PRECAST)
    p.walls(x0, 16, zz0, x1, 18, zz1, CURTAIN_GLASS)
    p.walls(x0, 21, zz0, x1, 22, zz1, NAVY)
    p.floor(x0, zz0, x1, zz1, HAZE, low + 1)
    p.frame(x0, zz0, x1, zz1, low + 2, PANEL)
    a, b = 46, 100
    p.fill(x0 + 6, low + 1, a, x1 - 6, high, b, PANEL)
    p.clear(x0 + 7, low, a + 1, x1 - 7, high - 1, b - 1)
    p.floor(x0 + 6, a, x1 - 6, b, HAZE, high + 1)
    p.walls(x0 + 6, high - 4, a, x1 - 6, high - 2, b, CURTAIN_GLASS)
    p.walls(x0 + 6, low + 2, a, x1 - 6, low + 3, b, NAVY)
    p.clear(c - half - 3, 0, zz0, c + half + 3, 15, zz0)               # sea door, rolled up above the gate
    p.fill(c - half - 3, 12, zz0, c + half + 3, 15, zz0, GARAGE)
    p.fill(c - half - 3, 11, zz0, c + half + 3, 11, zz0, HAZARD)
    for z in range(zz0 + 6, zz1, 12):
        for x in (x0, x1):
            p.fill(x, 0, z, x, low, z, girder('y'))
        if not a - 1 <= z <= b + 1:
            truss(p, x0 + 1, x1 - 1, low - 3, z, 4)
            roof_lights(p, (c - 12, c, c + 12), (z,), low - 4)
        else:
            truss(p, x0 + 7, x1 - 7, high - 3, z, 4)
            roof_lights(p, (c - 12, c, c + 12), (z,), high - 4)
    for x in (x0 + 2, x1 - 2):                                         # two bridge cranes on one track
        p.fill(x, 14, zz0 + 1, x, 14, zz1 - 1, girder('z'))
        for z in range(zz0 + 6, zz1, 12):
            p.fill(x, 0, z, x, 13, z, girder('y'))
    for z in (40, 92):
        p.fill(x0 + 2, 15, z, x1 - 2, 16, z, YELLOW_PAINT)
        p.fill(x0 + 2, 15, z + 3, x1 - 2, 16, z + 3, YELLOW_PAINT)
        p.fill(c - 1, 15, z + 1, c + 1, 16, z + 2, HAZE)
        p.fill(c, 6, z + 1, c, 14, z + 1, 'copper_chain[axis=y]')
        p.set(c, 5, z + 1, 'netherite_block')
    for s in (-1, 1):
        x = c + s * (half + 1)
        p.fill(x, -1, zz0, x, -1, z0 + l, BLUE_PAINT)
        p.fill(x, 0, zz0 + 1, x, 0, z0 + l + 1, GUARD)
        for z in range(18, 110, 12):
            p.set(c + s * half, -3, z, LAMP)
        for z in (40, 88):                                             # stairs down beside the dock
            p.set(x, 0, z, 'air')
            for i, y in enumerate(range(f + 1, 0)):
                zz = z + (-1 - f) - 1 - i
                p.fill(x, f + 1, zz, x, 0 if y > -4 else -1, zz, 'air')
                p.set(x, y, zz, stair(PLATE, 'north'))
                if y < -3:
                    p.set(x, 0, zz, GUARD)
            e = z + (-1 - f)
            p.fill(x, f + 1, e, x, f + 3, e, 'air')
            p.fill(*sorted((c + s * (w // 2 + 1), x))[:1], f + 1, e, sorted((c + s * (w // 2 + 1), x))[1], f + 3, e, 'air')
    p.fill(c - half - 1, 0, z0 + l + 1, c + half + 1, 0, z0 + l + 1, GUARD)
    for z in (24, 60, 76, 112):                                        # workshops along the walls
        for s in (-1, 1):
            x = x0 + 5 if s < 0 else x1 - 5
            p.put('hangar/tool_chest' if z % 24 else 'port/welding_set', x, 0, z, 270 if s < 0 else 90)
    p.put('submarine/torpedo_rack', x1 - 6, 0, 100, 0)
    # offices across the land end
    block(p, 10, 122, 50, 138, 3, PRECAST, CURTAIN_GLASS, trim=NAVY)
    p.door(30, 0, 122, SECURITY_DOOR, 'north')
    p.words('REFIT DOCK', c + 0.5, 17.6 + 1.5, zz0 - 0.05, 180, 6)
    board(p, 'Frigate', 12, 141, 0, ', 1:2')
    return p
