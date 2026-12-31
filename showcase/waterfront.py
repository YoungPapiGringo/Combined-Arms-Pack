"""More ideas for harbours, each after a real one: a dock under a roof, a submarine tunnel, locks, a wartime harbour, a giant crane, an escape tower.

The water is in the north. SEA is the floor of the basin that the free-standing ones stand in.
"""
from classes import plot
from plan import *  # noqa: F401,F403
from plan import Plan, girder, slab, stair
from yard import YELLOW_PAINT, block, board, bore, chamber, gate, hammerhead, hill, keel, marks, roof_lights, sea, shadow, truss

SEA = -12
COPPER = 'waxed_oxidized_copper'


def covered_dock(base):
    """A dock of 17 × 105 inside a hall 40 high, for submarines and frigates. After the Trident Refit Facility, Kings Bay, Georgia. 1:2."""
    w, l, d = plot('Frigate')
    p = Plan(base, 61, 143)
    c, f = 30, -14
    p.floor(0, 0, 60, 142, CONCRETE)
    z0 = 6
    half = chamber(p, c, 2, z0 + l - 1, w, f, 1, CONCRETE, None, False, 3)
    p.fill(c - half - 3, f, 0, c + half + 3, f, 1, CONCRETE)
    sea(p, c, 0, 1, half, f)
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
        p.fill(x, -1, zz0, x, -1, z0 + l + 1, HAZARD)
        p.fill(x, 0, zz0 + 1, x, 0, z0 + l + 1, GUARD)
        for z in range(18, 110, 12):
            p.set(c + s * half, -3, z, LAMP)
        for z in (40, 88):                                             # stairs down beside the dock
            p.set(x, 0, z, 'air')
            for i, y in enumerate(range(f + 1, 0)):
                zz = z + (-1 - f) - 1 - i
                p.fill(x, f + 1, zz, x, 0 if y == -1 else -1, zz, 'air')
                p.set(x, y, zz, stair(PLATE, 'north'))
                if y < -1:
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


def submarine_tunnel(base):
    """A canal into a hill with a dry dock, torpedo store and barracks inside, out of sight from the air. After the submarine base at Balaklava, Crimea (1961)."""
    w, l, d = plot('Submarine, modern')
    p = Plan(base, 75, 157)
    c, f, wide = 26, -9, 13
    ground = hill(p, 0, 18, 74, 156, 30, 11, 'north')
    # the canal: open at the mouth, then an arched tunnel with a quay along its east side
    p.fill(0, -11, 0, 74, -2, 17, CONCRETE)
    p.clear(1, -1, 0, 73, 0, 17)
    p.fill(1, -10, 0, 73, -2, 17, 'water')
    p.floor(0, 18, 74, 22, QUAY)
    bore(p, c - 8, 18, c + 14, 138, 12, 5, floor=None)
    p.fill(c - 9, f, 18, c + 15, -2, 140, CONCRETE)
    p.floor(c - 8, 18, c + 14, 138, QUAY)
    long = 18 + l + 6
    p.fill(c - 6, f + 1, 18, c + 6, -2, long, 'water')
    p.clear(c - 6, -1, 18, c + 6, -1, long)
    for x in (c - 7, c + 7):
        p.fill(x, -1, 20, x, -1, long, HAZARD)
        for z in range(26, long, 12):
            p.set(x, 0, z, 'flower_pot')
    p.fill(c - 7, -1, long + 1, c + 7, -1, long + 1, HAZARD)
    # the portal, with a sliding blast gate half across the canal
    p.fill(c - 13, 0, 17, c + 19, 17, 21, CONCRETE)
    p.clear(c - 8, 0, 17, c + 14, 11, 21)
    p.fill(c - 13, 18, 17, c + 19, 18, 21, 'polished_granite_slab[type=bottom]')
    p.fill(c - 7, -8, 19, c - 1, 9, 20, STEEL)
    p.fill(c - 1, -1, 19, c - 1, 9, 20, HAZARD)
    p.fill(c - 8, 11, 18, c + 14, 11, 20, girder('x'))
    for x, high in ((c - 13, 15), (c + 19, 15)):
        for k in range(1, 9):
            p.fill(x, 0, 17 - k, x, max(1, high - k * 2), 17 - k, CONCRETE)
    # a dry dock at the end of the canal, behind its own gate
    g = long - 44
    p.fill(c - 6, f + 1, g, c + 6, -1, g + 2, HULL_RED)
    p.fill(c - 6, -1, g, c + 6, -1, g + 2, PLATE)
    for z in (g, g + 2):
        p.fill(c - 6, 0, z, c + 6, 0, z, YELLOW_RAIL)
    p.clear(c - 6, f + 1, g + 3, c + 6, -1, long)
    for z in range(g + 6, long - 1, 3):
        p.set(c, f + 1, z, DOCK_WOOD)
    for y in range(f + 1, 0):
        p.set(c + 6, y, g + 10, 'ladder[facing=west]')
    for y in range(-4, 0):
        p.set(c + 6, y, 40, 'ladder[facing=west' + (',waterlogged=true]' if y < -1 else ']'))
    for z in range(24, 138, 8):
        for x in (c - 5, c + 10):
            y = next((y for y in range(12, 4, -1) if p.get(x, y, z) == CONCRETE and p.get(x, y - 1, z) == 'air'), None)
            if y:
                p.set(x, y, z, LAMP)
    for x in (c + 9, c + 12):                                          # narrow rails along the quay
        p.fill(x, -1, 22, x, -1, 137, girder('z'))
    # side galleries to the east: torpedo store, power, barracks, joined by a passage
    p.floor(c + 14, 134, c + 18, 138, QUAY)
    rooms = ((34, 'TORPEDOES'), (56, 'POWER'), (78, 'BARRACKS'), (100, 'CONTROL'))
    for i, (z, name) in enumerate(rooms):
        a, b = c + 19, c + 37
        p.fill(a - 1, -1, z - 1, b + 1, 6, z + 11, CONCRETE)
        p.clear(a, 0, z, b, 5, z + 10)
        p.floor(a, z, b, z + 10, (SHOP_FLOOR, PLATE, LINO, TILE)[i])
        p.fill(c + 15, -1, z + 3, a - 1, 4, z + 7, CONCRETE)
        p.clear(c + 14, 0, z + 4, a, 3, z + 6)
        p.fill(c + 16, 0, z + 4, c + 16, 3, z + 4, STEEL)
        p.words(name, c + 14.4, 4.4, z + 5.5, 90, 2.5)
        for x in range(a + 3, b, 6):
            p.set(x, 5, z + 5, 'sea_lantern')
        if i == 0:
            for zz in (z + 2, z + 8):
                for x in (a + 5, a + 12):
                    p.put('submarine/torpedo_rack', x, 0, zz, 90)
        if i == 1:
            for x in range(a + 3, b - 2, 6):
                p.fill(x, 0, z + 7, x + 3, 1, z + 9, 'smoker[facing=north]')
                p.fill(x + 1, 2, z + 8, x + 1, 5, z + 8, 'purpur_pillar[axis=y]')
        if i == 2:
            for x in range(a + 2, b, 3):
                p.bed(x, 0, z + 9, 'white_bed', 'south')
                p.bed(x, 0, z + 1, 'white_bed', 'north')
        if i == 3:
            for x in range(a + 3, b - 1, 4):
                p.put('office/desk', x, 0, z + 8, 180)
            p.fill(a + 3, 1, z, b - 3, 3, z, 'lapis_block')
    for za, zb in ((45, 55), (67, 77), (89, 99)):                      # the passage through them
        p.fill(c + 32, -1, za, c + 36, 3, zb, CONCRETE)
        p.clear(c + 33, 0, za - 1, c + 35, 2, zb + 1)
    p.fill(c + 32, -1, 111, c + 36, 3, 150, CONCRETE)                  # and out of the hill at the back
    p.clear(c + 33, 0, 110, c + 35, 2, 156)
    p.fill(c + 31, 0, 148, c + 37, 4, 152, CONCRETE)
    p.clear(c + 33, 0, 148, c + 35, 2, 156)
    p.fill(c + 33, -1, 111, c + 35, -1, 156, CONCRETE)
    p.set(c + 34, 3, 150, HAZARD)
    for x, z in ((14, 60), (46, 52), (62, 70), (20, 96), (40, 120), (58, 108), (30, 78), (12, 120), (54, 134)):
        h = ground(x, z)
        if h > 15:
            p.tree(x, z, h, 7)
    board(p, 'Submarine, modern', 55, 21, 180)
    return p


def hammerhead_quay(base):
    """A crane 49 high with an arm of 45, at real size, on the quay where ships get their engines and guns. After the Titan, Clydebank, Scotland (1907)."""
    p = Plan(base, 45, 95)
    p.floor(0, 40, 44, 94, QUAY)
    p.fill(0, SEA, 38, 44, -2, 41, CONCRETE)
    p.fill(0, -1, 38, 44, -1, 39, HAZARD)
    for x in range(2, 44, 8):
        p.fill(x, -5, 37, x, -1, 37, 'stripped_poplar_log[axis=y]')
        p.put('port/bollard_big', x + 3, 0, 42, 0)
    cx, cz = 22, 52
    p.fill(cx - 7, 0, cz - 7, cx + 7, 0, cz + 7, CONCRETE)
    hammerhead(p, cx, cz, 38, 45, 27, 11, girder('y'), way='-z')
    for y in range(1, 40):                                             # the way up
        p.set(cx, y, cz + 4, 'ladder[facing=north]')
        p.set(cx, y, cz + 5, girder('y'))
    p.clear(cx, 38, cz + 4, cx, 39, cz + 4)
    p.set(cx, 38, cz + 4, 'ladder[facing=north]')
    p.set(cx, 39, cz + 4, 'ladder[facing=north]')
    # engine works beside the quay: a turret, boilers and shafts waiting to go aboard
    p.put('naval/triple_turret_16in', 9, 0, 60, 180, 'naval/triple_turret_16in_barrels', 'barrels', 0)
    p.put('port/hull_prop', 37, 0, 50, 0)
    for z in (62, 68):
        p.fill(34, 0, z, 41, 3, z + 3, 'chiseled_nether_bricks')
        p.fill(35, 4, z + 1, 40, 4, z + 2, HAZE)
    p.room(4, 0, 74, 40, 8, 92, HULL_RED, SHOP_FLOOR)
    p.gable(4, 74, 40, 92, 9, DECK_GRAY, 'x', 1, HULL_RED, step=2)
    for x in range(8, 38, 6):
        p.fill(x, 3, 74, x + 2, 6, 74, HANGAR_GLASS)
        p.fill(x, 3, 92, x + 2, 6, 92, HANGAR_GLASS)
    p.fill(18, 0, 74, 26, 6, 74, 'air')
    p.fill(18, 6, 74, 26, 7, 74, GARAGE)
    p.door(22, 0, 92, SECURITY_DOOR, 'south')
    p.fill(21, 0, 92, 21, 2, 92, HULL_RED)
    p.fill(23, 0, 92, 23, 2, 92, HULL_RED)
    for x in range(10, 38, 8):
        p.set(x, 8, 83, 'copper_lantern[hanging=true]')
        p.fill(x, 0, 88, x + 3, 0, 89, 'smithing_table')
    p.put('cargo/steel_beams', 12, 0, 80, 0)
    return p


def canal_lock(base):
    """Two locks one above the other, 13 × 65 each, with folding gates, a control house and towing engines. After Miraflores, Panama Canal."""
    w, l, d = plot('Corvette')
    p = Plan(base, 53, 187)
    c, half, f = 26, w // 2, -8
    step, gates = 5, []
    p.floor(0, 0, 52, 186, CONCRETE)
    p.fill(c - half - 4, f, 0, c + half + 4, -1, 186, CONCRETE)
    p.clear(c - half, f + 1, 0, c + half, -1, 14)
    p.fill(c - half, f + 1, 0, c + half, -2, 14, 'water')
    levels = (-2, -2 + step, -2 + 2 * step)                            # top of the water below, between and above
    z = 14
    for k in range(2):                                                 # two chambers, each with a gate at either end
        a, b = z + 5, z + 4 + l
        top = levels[k + 1]
        p.fill(c - half - 5, 0, z - 4, c + half + 5, top + 2, b + 6, CONCRETE)
        p.fill(c - half - 5, f, z - 4, c + half + 5, -1, b + 6, CONCRETE)
        low = f + k * step                                             # the floor steps up as well
        p.clear(c - half, low + 1, z - 4, c + half, top + 2, b + 6)
        p.fill(c - half, low + 1, z - 4, c + half, levels[k], z, 'water')
        p.fill(c - half, low + 1, z + 1, c + half, top, b + 6, 'water')
        gates.append((z, low, top + 2))
        z = b
    gates.append((z, f + 2 * step, levels[2] + 2))
    # the canal above, held between banks
    end, top = 186, levels[2]
    p.fill(c - half - 5, 0, z + 1, c + half + 5, top + 2, end, CONCRETE)
    p.clear(c - half, f + 2 * step + 1, z + 1, c + half, top + 2, end - 3)
    p.fill(c - half, f + 2 * step + 1, z + 1, c + half, top, end - 3, 'water')
    for k in range(top + 2):                                           # grass banks on both sides of it
        for s in (-1, 1):
            x = c + s * (half + 6 + k)
            p.fill(x, 0, z - 20, x, top + 1 - k, end, DIRT)
            p.fill(x, top + 1 - k, z - 20, x, top + 1 - k, end, GRASS)
    for i, (z, low, high) in enumerate(gates):                         # gates of two leaves that meet in a point upstream
        for s in (-1, 1):
            for n in range(half + 1):
                x, zz = c + s * (half - n), z + n // 2
                p.fill(x, low + 1, zz, x, high - 1, zz + 1, NAVY)
                p.fill(x, high, zz, x, high, zz + 1, PLATE)
                p.set(x, high + 1, zz, HANDRAIL)
        for s in (-1, 1):
            p.set(c + s * (half + 1), high + 1, z, HAZARD)
    for k in range(2):                                                 # walls: stairs up, rails and engines
        za, zb = gates[k][0], gates[k + 1][0]
        top = levels[k + 1] + 3
        for s in (-1, 1):
            p.fill(c + s * (half + 3), top - 1, za - 3, c + s * (half + 3), top - 1, zb + 2, girder('z'))
            for z in range(za + 6, zb - 2, 14):
                p.lamp_post(c + s * (half + 5), z, top)
            zz = za + 20 + k * 6
            p.fill(c + s * (half + 3) - 1, top, zz, c + s * (half + 3) + 1, top + 1, zz + 6, HAZE)
            p.fill(c + s * (half + 3) - 1, top + 1, zz + 1, c + s * (half + 3) + 1, top + 1, zz + 5, BRIDGE_GLASS)
            p.fill(c + s * (half + 3) - 1, top + 2, zz, c + s * (half + 3) + 1, top + 2, zz + 6, slab(HAZE))
            p.fill(c + s * (half + 1), top, za + 9, c + s * (half + 1), top, zb - 3, HANDRAIL)
            for i in range(top - (0 if k == 0 else levels[1] + 3)):    # steps on top of the walls between levels
                y = (0 if k == 0 else levels[1] + 3) + i
                zz = gates[k][0] - 4 - (top - y)
                for x in (c + s * (half + 4), c + s * (half + 5)):
                    p.fill(x, 0, zz, x, y - 1, zz, CONCRETE) if y else None
                    p.set(x, y, zz, stair(CONCRETE, 'south'))
                    p.clear(x, y + 1, zz, x, y + 3, zz)
    # the control house stands on the wall at the middle gate
    z, y = gates[1][0] - 20, levels[1] + 3
    x0, x1 = c + half + 7, c + half + 17
    p.room(x0, 0, z, x1, y - 2, z + 22, STUCCO, TILE)
    p.room(x0, y, z, x1, y + 4, z + 22, STUCCO, TILE)
    p.gable(x0, z, x1, z + 22, y + 5, RED_ROOF, 'z', 1, STUCCO)
    for zz in range(z + 2, z + 20, 4):
        for x in (x0, x1):
            p.fill(x, y + 1, zz, x, y + 3, zz + 2, CURTAIN_GLASS)
            p.fill(x, 1, zz, x, 2, zz + 2, CURTAIN_GLASS) if x == x1 else None
    p.fill(c + half + 6, y - 1, z + 9, x0, y - 1, z + 13, CONCRETE)
    p.door(x0, y, z + 11, OFFICE_DOOR, 'west')
    p.fill(x0, y, z + 10, x0, y + 2, z + 10, STUCCO)
    p.fill(x0, y, z + 12, x0, y + 2, z + 12, STUCCO)
    p.door(x1, 0, z + 11, OFFICE_DOOR, 'east')
    p.fill(x1, 0, z + 10, x1, 2, z + 10, STUCCO)
    p.fill(x1, 0, z + 12, x1, 2, z + 12, STUCCO)
    for i in range(y):
        p.set(x1 - 2, i, z + 3 + i, stair(PLATE, 'south'))
        p.clear(x1 - 2, max(i + 1, y - 1), z + 3 + i, x1 - 2, i + 3, z + 3 + i)
    p.fill(x0 + 2, y, z + 16, x1 - 3, y, z + 17, 'cartography_table')
    for zz in (z + 5, z + 17):
        p.set((x0 + x1) // 2, y - 2, zz, 'sea_lantern')
        p.set((x0 + x1) // 2, y + 4, zz, 'copper_lantern[hanging=true]')
    x = c - half - 14
    board(p, 'Corvette', x, 12, 180, ' (each lock)')
    return p


def mulberry_harbour(base):
    """A harbour that arrives with the invasion: hollow concrete boxes sunk in a line, a pierhead on four legs, and a floating road to the beach. After Mulberry, Normandy (1944)."""
    p = Plan(base, 121, 109)
    p.floor(0, 96, 120, 108, 'sand' if 'sand' in p.registry else MAT)
    p.fill(0, SEA, 92, 120, -2, 95, 'sandstone' if 'sandstone' in p.registry else CONCRETE)
    p.fill(0, -1, 92, 120, -1, 95, 'sand')
    for i, x in enumerate(range(1, 120, 20)):                          # six caissons, 19 × 11, open on top, with a gun on some
        a, b, high = x, x + 18, 3 + (i % 3)
        p.fill(a, SEA + 1, 2, b, high, 12, CONCRETE)
        p.clear(a + 1, SEA + 3, 3, b - 1, high, 11)
        for k in (a + 6, a + 12):
            p.fill(k, SEA + 2, 3, k, high, 11, CONCRETE)
        p.fill(a + 1, SEA + 2, 7, b - 1, high, 7, CONCRETE)
        p.fill(a + 1, SEA + 3, 3, b - 1, -3, 11, 'water')
        for k in (a + 6, a + 12):
            p.fill(k, SEA + 3, 3, k, -3, 11, CONCRETE)
        p.fill(a + 1, SEA + 3, 7, b - 1, -3, 7, CONCRETE)
        p.floor(a - 1 if i else a, 6, b + 1 if i < 5 else b, 8, GRATE, 4)
        for z in (2, 12):
            p.set(a + 9, high + 1, z, 'daylight_detector')
        if i % 2:
            p.fill(a + 6, high + 1 if high > 3 else 4, 5, a + 12, high + 1 if high > 3 else 4, 9, PLATE)
            y = max(high, 4) + 1 if high > 3 else 5
            p.put('naval/aa_40mm_quad_mount', a + 9, y, 7, 180, 'naval/aa_40mm_quad_barrels', 'barrels', 30)
            for zz in (4, 10):
                p.fill(a + 6, y, zz, a + 12, y, zz, SANDBAGS)
    # the pierhead: a pontoon that rides up and down four legs
    cx, z0, z1 = 60, 32, 50
    p.fill(cx - 26, -4, z0, cx + 26, -2, z1, HAZE)
    p.floor(cx - 26, z0, cx + 26, z1, DOCK_WOOD)
    p.frame(cx - 26, z0, cx + 26, z1, -1, PLATE)
    for x in (cx - 23, cx + 23):
        for z in (z0 + 3, z1 - 3):
            p.fill(x - 1, SEA + 1, z - 1, x + 1, 18, z + 1, girder('y'))
            p.fill(x, SEA + 1, z, x, 18, z, STEEL)
            p.fill(x - 2, 0, z - 2, x + 2, 3, z + 2, HAZE)
            p.fill(x - 1, 0, z - 1, x + 1, 3, z + 1, girder('y'))
            p.set(x, 19, z, RED_LAMP)
    p.room(cx - 8, 0, z0 + 2, cx + 2, 3, z0 + 7, HAZE, DOCK_WOOD, PLATE)
    p.fill(cx - 6, 1, z0 + 7, cx - 1, 2, z0 + 7, BRIDGE_GLASS)
    p.door(cx + 1, 0, z0 + 7, WHITE_DOOR, 'south')
    p.set(cx - 3, 3, z0 + 4, 'copper_lantern[hanging=true]')
    for x in range(cx - 18, cx + 19, 12):
        p.put('port/bollard_big', x, 0, z0 + 1, 180)
        p.set(x, -1, z0, 'stripped_poplar_log[axis=y]')
    p.put('naval/crane_mount', cx + 12, 0, z0 + 8, 180, 'naval/crane_jib', 'jib', 40)
    p.put('cargo/drums_olive', cx + 17, 0, z0 + 12, 0)
    p.put('cargo/ammo_stack', cx - 14, 0, z0 + 12, 0)
    p.put('cargo/crate_stack', cx - 17, 0, z0 + 6, 0)
    # the floating road: bridge spans of ten on concrete floats, twice
    for x in (cx - 14, cx + 14):
        for z in range(z1 + 1, 92):
            y = -1
            p.fill(x - 3, y, z, x + 3, y, z, PLATE)
            for s in (-3, 3):
                p.set(x + s, 0, z, LATTICE)                            # humped girders at both sides
                if 2 <= (z - z1 - 1) % 10 <= 8:
                    p.set(x + s, 1, z, girder('z'))
        for z in range(z1 + 5, 92, 10):
            p.fill(x - 4, -4, z - 2, x + 4, -2, z + 2, CONCRETE)
            p.fill(x - 3, -3, z - 1, x + 3, -3, z + 1, 'air')
        p.fill(x - 3, -1, 92, x + 3, -1, 108, PLATE)
    for x, z in ((14, 28), (104, 60), (20, 70)):                       # block ships and buoys
        p.put('port/buoy_mooring', x, -2, z, 0)
    for x in range(6, 118, 14):
        if abs(x - 46) > 6 and abs(x - 74) > 6:
            p.put('base/tank_trap', x, 0, 98, x * 7 % 360)
    p.put('port/workboat', 24, -2, 40, 90)
    p.put('base/tent', 100, 0, 102, 0)
    p.put('cargo/fuel_bladder', 12, 0, 103, 0)
    return p


def escape_tower(base):
    """A column of water 30 deep where crews learn to leave a sunken submarine, with airlocks at three depths. After the Submarine Escape Training Tank, Gosport, England."""
    p = Plan(base, 39, 41)
    p.floor(0, 0, 38, 40, CONCRETE)
    cx, cz, high = 13, 14, 31
    # the tower: a tank 7 across inside a square stair well
    p.room(cx - 7, 0, cz - 7, cx + 7, high + 8, cz + 7, WHITE, TILE)
    p.fill(cx - 7, 0, cz - 7, cx + 7, 1, cz + 7, NAVY)
    p.clear(cx - 6, 0, cz - 6, cx + 6, high + 7, cz + 6)
    for y in range(0, high + 1):
        p.disc(cx, cz, 3, y, 'water')
        p.disc(cx, cz, 4, y, COPPER if y % 8 else HAZE, 3)
    p.disc(cx, cz, 4, 0, COPPER)
    for y in range(3, high - 1, 8):                                    # windows into the tank
        for a, b in ((4, 0), (-4, 0), (0, 4), (0, -4)):
            for k in (-1, 0, 1):
                p.fill(cx + a + (k if b else 0), y, cz + b + (k if a else 0), cx + a + (k if b else 0), y + 2, cz + b + (k if a else 0), ARMOR_GLASS)
    # stairs wind up between the tank and the wall
    y = 0
    lanes = [((-5, -5), (1, 0), 'east'), ((5, -5), (0, 1), 'south'), ((5, 5), (-1, 0), 'west'), ((-5, 5), (0, -1), 'north')]
    k = 0
    while y <= high:
        (a, b), (dx, dz), way = lanes[k % 4]
        for n in range(1, 10):
            if y > high:
                break
            for out in (0, 1):
                x = cx + a + dx * n + (abs(dz) * (1 if a > 0 else -1) * out)
                z = cz + b + dz * n + (abs(dx) * (1 if b > 0 else -1) * out)
                p.set(x, y, z, stair(PLATE, way))
                p.set(x, y - 1, z, stair(PLATE, {'east': 'west', 'west': 'east', 'north': 'south', 'south': 'north'}[way], 'top')) if y and p.get(x, y - 1, z) == 'air' else None
            y += 1
        (a2, b2), _, _ = lanes[(k + 1) % 4]                            # a landing at the corner
        if y <= high + 1:
            for ox in (0, 1):
                for oz in (0, 1):
                    p.set(cx + a2 + (1 if a2 > 0 else -1) * ox, y - 1, cz + b2 + (1 if b2 > 0 else -1) * oz, PLATE)
        k += 1
    # the top: a pool deck with a glass room
    p.floor(cx - 6, cz - 6, cx + 6, cz + 6, TILE, high)
    p.disc(cx, cz, 3, high, 'water')
    p.disc(cx, cz, 4, high, HAZARD, 3)
    (a, b), (dx, dz), way = lanes[(k - 1) % 4]
    for n in range(-1, 10):                                            # the stair comes up through the deck
        for out in (0, 1):
            x = cx + a + dx * n + (abs(dz) * (1 if a > 0 else -1) * out)
            z = cz + b + dz * n + (abs(dx) * (1 if b > 0 else -1) * out)
            if p.get(x, high, z) == TILE and p.get(x, high - 1, z) != 'air' and 'stairs' in p.get(x, high - 1, z) or p.get(x, high - 2, z) != 'air' and 'stairs' in p.get(x, high - 2, z) and 'half=bottom' in p.get(x, high - 2, z):
                p.set(x, high, z, 'air')
    p.walls(cx - 7, high + 2, cz - 7, cx + 7, high + 6, cz + 7, CURTAIN_GLASS)
    for x, z in ((-7, -7), (7, -7), (-7, 7), (7, 7)):
        p.fill(cx + x, high, cz + z, cx + x, high + 7, cz + z, WHITE)
    p.floor(cx - 8, cz - 8, cx + 8, cz + 8, NAVY, high + 8)
    for x in (cx - 5, cx + 5):
        p.set(x, high + 7, cz - 5, 'sea_lantern')
        p.set(x, high + 7, cz + 5, 'sea_lantern')
    for y in range(6, high, 8):
        for x, z in ((cx - 6, cz - 6), (cx + 6, cz + 6)):
            p.set(x, y, z, 'sea_lantern') if p.get(x, y, z) == 'air' and p.get(x, y - 1, z) == 'air' and p.get(x, y - 2, z) == 'air' else None
    for y in range(5, high, 7):                                        # narrow windows up the tower
        for z in (cz - 7, cz + 7):
            p.fill(cx - 1, y, z, cx + 1, y + 3, z, CURTAIN_GLASS)
        for x in (cx - 7, cx + 7):
            p.fill(x, y, cz - 1, x, y + 3, cz + 1, CURTAIN_GLASS)
    # the school beside it
    a, b = 24, 36
    p.room(cx + 7, 0, 6, b, 4, 34, STUCCO, TILE, DECK_GRAY)
    p.room(6, 0, cz + 7, cx + 7, 4, 34, STUCCO, TILE, DECK_GRAY)
    p.clear(cx + 7, 0, cz + 8, cx + 7, 3, 33)
    p.clear(cx - 1, 0, cz + 7, cx + 1, 2, cz + 7)
    p.fill(cx + 7, 0, 6, cx + 7, 4, cz + 7, WHITE)
    for z in range(9, 32, 5):
        p.fill(b, 1, z, b, 2, z + 2, CURTAIN_GLASS)
    for x in range(9, 34, 5):
        p.fill(x, 1, 34, x + 2, 2, 34, CURTAIN_GLASS)
        p.set(x, 4, 28, 'sea_lantern')
    p.fill(20, 0, 34, 22, 2, 34, STUCCO)
    p.door(21, 0, 34, WHITE_DOOR, 'south')
    for z in (10, 14, 18):
        p.set(30, 4, z, 'sea_lantern')
        for x in (27, 29, 31):
            p.put('hangar/ready_room_chair', x, 0, z, 180)
    p.fill(26, 1, 7, 33, 3, 7, 'lapis_block')
    p.words('ESCAPE TANK', 21.5, 5.2, 35.05, 0, 3)
    p.words('30 M', cx + 0.5, high + 7.1, cz + 8.05, 0, 5)
    return p


BUILDINGS = [
    ('covered_dock', 'Covered refit dock', 'docks', covered_dock), ('submarine_tunnel', 'Submarine tunnel', 'docks', submarine_tunnel), ('hammerhead_quay', 'Hammerhead crane quay', 'docks', hammerhead_quay),
    ('canal_lock', 'Canal locks', 'docks', canal_lock), ('mulberry_harbour', 'Invasion harbour', 'docks', mulberry_harbour), ('escape_tower', 'Submarine escape tower', 'docks', escape_tower),
]
