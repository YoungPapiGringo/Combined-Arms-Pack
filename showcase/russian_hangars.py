"""Twenty-five modern Russian hangars: fighters, bombers, helicopters, the far north and the factories. They stand empty, doors to the south.

The clear floor of each is made of the parking spaces of its aircraft at 1:1 (classes.py), so the real thing fits.
"""
import math

from classes import air_plot
from hangars import YELLOW_X, YELLOW_Z, spot
from halls import WHITE_PAINT, apron, furnish, gate, gear, hall, lawn, link, lot, places, shops, snow, stripes, tail_slot
from hangars_more import star
from plan import *  # noqa: F401,F403
from plan import girder, stair
from yard import BLUE_PAINT, ORANGE_PAINT, RED_PAINT, YELLOW_PAINT, tower

FIGHTER, MIG31, KAMOV, MI8 = 'Heavy fighter', 'Interceptor', 'Attack helicopter', 'Transport helicopter'
PALE, TEAL, SAND = 'light_blue_concrete', 'cyan_terracotta', 'sand'


def shell(p, x0, x1, z0, z1, high, thick, state, lining=PRECAST, floor=EPOXY):
    """A thick arch of concrete from z0 to z1, clear inside from x0 to x1 and up to `high`."""
    c, r = (x0 + x1) / 2, (x1 - x0) / 2 + 0.6
    p.floor(x0, z0, x1, z1, floor)
    for x in range(x0 - thick, x1 + thick + 1):
        t = abs(x - c)
        inner = (high + 0.6) * math.sqrt(max(0, 1 - (t / r) ** 2)) if t < r else -1
        outer = (high + thick + 0.6) * math.sqrt(max(0, 1 - (t / (r + thick)) ** 2))
        for y in range(0, high + thick + 2):
            if inner <= y < outer:
                p.fill(x, y, z0, x, y, z1, lining if y < inner + 1 or x in (x0 - 1, x1 + 1) and y < 3 else state)


def tricolour(p, x0, x1, y, z):
    """White, blue and red bands across a front."""
    for i, paint in enumerate((RED_PAINT, BLUE_PAINT, WHITE_PAINT)):
        p.fill(x0, y + i, z, x1, y + i, z, paint)


def felon_hall(base):
    """Three bays of 19 × 25 for stealth fighters behind a front of splintered blue, gray and white panels. After the new hangar at the Akhtubinsk test center."""
    w, l = air_plot(FIGHTER)
    p = lot(base, 3 * w + 27, l + 41)
    apron(p)
    x0, x1, z0, z1 = 5, 5 + 3 * w + 5, 8, 8 + l + 6
    c = (x0 + x1) // 2

    def ridge(x, z):
        return 5 - abs((x - x0) % 21 - 10) * 0.5
    hall(p, x0, z0, x1, z1, 11, wall=PANEL, base=HAZE, top=LIGHT_GRAY, trim=NAVY, ribs=8, shape=ridge, lamps=11)
    for x in range(x0, x1 + 1):                                        # the splinter pattern
        for y in range(2, 20):
            for z in (z0, z1):
                if p.get(x, y, z) == PANEL:
                    k = (x * 2 + y * 3) // 9 + (x - y * 2) // 7
                    p.set(x, y, z, (PANEL, PALE, HAZE, NAVY, PANEL)[k % 5])
    for z in range(z0 + 1, z1):
        for y in range(2, 14):
            for x in (x0, x1):
                if p.get(x, y, z) == PANEL:
                    p.set(x, y, z, (PANEL, PALE, HAZE, NAVY, PANEL)[((z * 2 + y * 3) // 9 + (z - y * 2) // 7) % 5])
    for k in (-1, 0, 1):
        m = c + k * (w + 2)
        gate(p, m - w // 2 + 1, m + w // 2 - 1, z1, 9, 'slide', NAVY, (0.9, 0.0, 0.9)[k + 1], 4, None, DECK_GRAY)
        places(p, FIGHTER, (m,), z0 + 3, p.long - 1)
        p.words(f'{k + 2}', m + 0.5, 11.2, z1 + 1.06, 0, 4)
    gear(p, x0, x1, z0, z1)
    shops(p, x1, z0 + 3, p.wide - 3, z1 - 3, 3, PANEL, NAVY)
    link(p, x1, z0 + 16, 'west')
    p.fill(0, -1, p.long - 4, p.wide - 1, -1, p.long - 4, YELLOW_X)
    furnish(p, x1, z0 + 3, p.wide - 3, z1 - 3, 3)
    return p


def concrete_row(base):
    """Four thick concrete arches, 21 × 29 clear, with steel gates on rails and a hole behind for the engines' blast. After the shelters built at Russia's southern air bases since 2023."""
    w, l = air_plot(FIGHTER)
    pitch = w + 2 + 8
    p = lot(base, 4 * pitch + 21, l + 41)
    p.floor(0, 0, p.wide - 1, p.long - 1, CONCRETE)
    z0, z1 = 10, 10 + l + 3
    for i in range(4):
        a = 14 + i * pitch
        b = a + w + 1
        c = (a + b) // 2
        shell(p, a, b, z0, z1, 10, 3, CONCRETE if i % 2 else 'andesite')
        for z in (z0, (z0 + z1) // 2, z1):                             # ribs over the outside
            for x in range(a - 3, b + 4):
                y = max((y for y in range(16) if p.get(x, y, z) != 'air'), default=0)
                p.set(x, y, z, PRECAST)
        for x in range(a, b + 1):                                      # the back wall with its blast hole
            for y in range(0, 12):
                if p.get(x, y, z0) == 'air':
                    p.set(x, y, z0, CONCRETE if not (abs(x - c) < 5 and 1 < y < 7) else 'air')
        p.fill(c - 4, 2, z0, c + 4, 2, z0, GUARD)
        p.fill(c - 8, 0, z0 - 6, c + 8, 0, z0 - 5, PRECAST)            # a wall that turns the blast up
        for y in range(1, 6):
            p.fill(c - 8, y, z0 - 6 - y // 3, c + 8, y, z0 - 6 - y // 3, PRECAST)
        for side, x in ((-1, a - 1), (1, b + 1)):                      # the gates: slabs of steel on a rail across the front
            m = c + side * (6 if i != 2 else 6)
            shift = side * (0 if i == 2 else 9)
            for xx in range(m - 6 + shift, m + 7 + shift):
                t = abs(xx - shift - c) / (w / 2 + 2)
                p.fill(xx, 0, z1 + 1, xx, round(9 * math.sqrt(max(0, 1 - min(1, t) ** 2))) + 1, z1 + 1, HAZE if (xx - m) % 4 else LIGHT_GRAY)
            del x
        p.fill(a - 7, -1, z1 + 1, b + 7, -1, z1 + 1, girder('x'))
        if i == 2:
            p.door(c + 3, 0, z1 + 1, HANGAR_DOOR, 'south')
        spot(p, FIGHTER, c, z0 + 3)
        p.fill(c, -1, z0 + 3, c, -1, p.long - 1, YELLOW_Z)
        p.words(str(41 + i), c + 0.5, 10.6, z1 + 1.06, 0, 5)
        for z in (z0 + 7, z0 + 18):
            p.set(c, 9, z, LAMP)
        p.put('hangar/power_cart', a + 2, 0, z0 + 8, 90)
        p.put('hangar/missile_rack', b - 2, 0, z0 + 12, 0)
        p.put('hangar/tool_chest', a + 1, 0, z0 + 4, 270)
    p.fill(0, -1, p.long - 5, p.wide - 1, -1, p.long - 5, YELLOW_X)
    return p


def caponiers(base):
    """Four earth pens shaped like horseshoes, open to the sky, with steel roofs and camouflage nets set over them. Russia's oldest answer to air raids, brought up to date."""
    w, l = air_plot(FIGHTER)
    pitch = w + 16
    p = lot(base, 4 * pitch + 9, l + 37)
    p.floor(0, 0, p.wide - 1, p.long - 1, GRASS)
    p.floor(0, l + 18, p.wide - 1, p.long - 1, CONCRETE)
    z0 = 12
    for i in range(4):
        c = 5 + pitch // 2 + i * pitch
        a, b, z1 = c - w // 2 - 1, c + w // 2 + 1, z0 + l + 2
        for x in range(max(0, a - 8), min(p.wide - 1, b + 8) + 1):     # the bank
            for z in range(z0 - 9, z1 + 1):
                out = max(a - x, x - b, z0 - z)
                if out > 0:
                    h = round(6 - abs(out - 3) * (1.6 if out > 3 else 0.8))
                    h = min(h, round((z1 + 1 - z) * 1.2) + 1)
                    if h > 0:
                        p.fill(x, 0, z, x, h - 1, z, DIRT)
                        p.set(x, h - 1, z, GRASS)
        p.floor(a, z0, b, p.long - 1, CONCRETE)
        for z in range(z0, z1 + 1):                                    # inside faced with slabs
            for x in (a - 1, b + 1):
                p.fill(x, 0, z, x, 4 if z < z1 - 2 else 2, z, PRECAST if z % 5 else CONCRETE)
        p.fill(a - 1, 0, z0 - 1, b + 1, 4, z0 - 1, PRECAST)
        for z in range(z0 - 1, z1 + 1):                                # the roof: a light steel bow in half of them, a net in the others
            for x in range(a - 1, b + 2):
                t = abs(x - c) / (w / 2 + 2)
                y = 7 + round(3 * (1 - t * t))
                if i % 2 == 0:
                    p.set(x, y, z, (FOREST, OLIVE, BROWN)[((x // 4) * 3 + z // 5) % 3])
                    if (z - z0) % 8 == 0:
                        p.set(x, y - 1, z, girder('x'))
                elif (x * 3 + z * 5) % 11 > 1:
                    p.set(x, y, z, NETTING if (x + z) % 7 else LEAVES)
        for z in range(z0, z1 + 1, 8):
            for x in (a - 1, b + 1):
                p.fill(x, 3, z, x, 7, z, girder('y'))
        spot(p, FIGHTER, c, z0 + 2)
        p.fill(c, -1, z0 + 2, c, -1, p.long - 1, YELLOW_Z)
        p.set(c, 8, z0 + 8, LAMP) if i % 2 == 0 else None
        p.put('hangar/bomb_cart', a + 2, 0, z0 + 6, 0)
        p.put('hangar/fuel_cart', b - 2, 0, z0 + 16, 0)
        p.put('cargo/drums_olive', a + 1, 0, z0 + 2, 0)
        p.words(str(i + 1), a - 0.5, 1.6, z1 + 1.06, 0, 4)
    return p


def light_shelters(base):
    """Eight light steel arches in two rows across a taxiway, each with a curtain of steel mesh against drones. After the shelters going up at Russian airfields since 2024."""
    w, l = air_plot(FIGHTER)
    pitch = w + 8
    p = lot(base, 4 * pitch + 3, 2 * l + 51)
    p.floor(0, 0, p.wide - 1, p.long - 1, CONCRETE)
    colours = (GREEN_ROOF, HAZE, FOREST, PALE)
    for row in (0, 1):
        z0 = 4 if row == 0 else l + 35
        z1 = z0 + l + 3
        front = z1 if row == 0 else z0
        for i in range(4):
            a = 5 + i * pitch
            b = a + w + 1
            c = (a + b) // 2
            p.floor(a, z0, b, z1, EPOXY)
            for x in range(a, b + 1):
                y = round(11 * math.sqrt(max(0, 1 - ((x - c) / (w / 2 + 1.2)) ** 2)))
                y2 = round(11 * math.sqrt(max(0, 1 - ((abs(x - c) + 1) / (w / 2 + 1.2)) ** 2))) if abs(x - c) <= w // 2 else 0
                for z in range(z0, z1 + 1):
                    p.fill(x, min(y, y2 + 1), z, x, y, z, girder('x') if (z - z0) % 7 == 0 else colours[(i + row) % 4])
                back = z0 if row == 0 else z1
                p.fill(x, 0, back, x, y - 1, back, CORRUGATED)
                if y > 7:                                              # the mesh, drawn half way up in some
                    low = 7 if (i + row) % 3 else 3
                    p.fill(x, low, front, x, y - 1, front, CHAINLINK)
                elif abs(x - c) > w // 2 - 2:
                    p.fill(x, 0, front, x, y - 1, front, CORRUGATED)
            p.clear(c - 1, 0, z0 if row == 0 else z1, c + 1, 2, z0 if row == 0 else z1)
            for z in (z0 + 8, z0 + 19):
                p.set(c, 10, z, LAMP)
            spot(p, FIGHTER, c, z0 + (1 if row == 0 else 2))
            p.fill(c, -1, z0 + 2 if row == 0 else l + 17, c, -1, l + 17 if row == 0 else z1 - 3, YELLOW_Z)
            p.words(f'{row * 4 + i + 1:02d}', c + 0.5, 11.6, z1 + 1.06 if row == 0 else z0 - 0.06, 0 if row == 0 else 180, 4)
            for x in (a - 2, b + 2):                                   # blocks between them
                p.fill(x, 0, z0 + 4, x, 2, z1 - 4, PRECAST if (i + row) % 2 else HESCO)
            p.put('hangar/chock', c - 3, 0, z0 + 12, 0)
            p.put('hangar/power_cart', b - 2, 0, z0 + 14, 0)
    p.fill(0, -1, l + 17, p.wide - 1, -1, l + 17, YELLOW_X)
    return p


def swan_hall(base):
    """63 × 61 clear for the biggest bomber in the world, white, under a roof like two raised wings. After the home of the “White Swans” at Engels."""
    w, l = air_plot('Supersonic bomber')
    p = lot(base, w + 25, l + 41)
    apron(p)
    x0, x1, z0, z1 = 6, 6 + w + 1, 8, 8 + l + 4
    c = (x0 + x1) // 2

    def wings(x, z):
        t = abs(x - c) / (w / 2)
        return 3 + 9 * t ** 1.4 * (0.45 + 0.55 * (z - z0) / (z1 - z0)) + (4 if t < 0.09 else 0)
    hall(p, x0, z0, x1, z1, 15, wall=WHITE, base=PRECAST, top=WHITE, floor=EPOXY, trim=BLUE_PAINT, ribs=10, shape=wings, band=CURTAIN_GLASS, band_y=(8, 11), gap=6)
    for x in range(x0 + 1, x1):                                        # glass between door and roof
        for y in range(17, 28):
            if p.get(x, y, z1) == WHITE and (x - c) % 5:
                p.set(x, y, z1, CURTAIN_GLASS)
    gate(p, x0 + 3, x1 - 3, z1, 15, 'slide', LIGHT_GRAY, 0.75, 8, HANGAR_GLASS, BLUE_PAINT)
    tricolour(p, x0 + 2, x0 + 16, 16, z1 + 1)
    p.clear(x0 + 2, 16, z1 + 1, x0 + 16, 18, z1 + 1)
    places(p, 'Supersonic bomber', (c,), z0 + 2, p.long - 1)
    gear(p, x0, x1, z0, z1)
    star(p, c, 18, z1 + 1, 3)
    for s in (-1, 1):                                                  # platforms along the walls
        x = c + s * (w // 2 - 3)
        p.fill(x, 6, z0 + 14, x, 6, z0 + 40, GRATE)
        p.fill(x + s, 6, z0 + 14, x + s, 6, z0 + 40, GRATE)
        p.fill(x, 7, z0 + 14, x, 7, z0 + 40, YELLOW_RAIL)
        for z in range(z0 + 14, z0 + 41, 13):
            p.fill(x, 0, z, x, 5, z, girder('y'))
        for i in range(7):
            p.fill(x + s, i, z0 + 7 + i, x + s, i, z0 + 7 + i, stair(PLATE, 'south'))
    p.fill(0, -1, p.long - 4, p.wide - 1, -1, p.long - 4, YELLOW_X)
    return p


def backfire_docks(base):
    """Two halls of 39 × 47 for swing-wing bombers, joined by a five-floor workshop block in white brick, with slots over the doors for the tails. After the long-range aviation bases at Shaykovka and Olenya."""
    w, l = air_plot('Swing-wing bomber')
    p = lot(base, 2 * w + 31, l + 39)
    apron(p)
    z0, z1 = 7, 7 + l + 4
    xs = (3, 3 + w + 2 + 19)
    for i, x0 in enumerate(xs):
        x1 = x0 + w + 1
        c = (x0 + x1) // 2
        hall(p, x0, z0, x1, z1, 11, 'gable', 6, PRECAST, HULL_RED, GREEN_ROOF, trim=HAZE, ribs=8, piers=8, pier=CONCRETE, band=HANGAR_GLASS, band_y=(5, 8), gap=5, sky=14)
        gate(p, x0 + 2, x1 - 2, z1, 10, 'slide', FOREST, (0.75, 0.4)[i], 6, HANGAR_GLASS, CONCRETE)
        tail_slot(p, c, z1, 10, 14, 2, FOREST)
        places(p, 'Swing-wing bomber', (c,), z0 + 3, p.long - 1)
        gear(p, x0, x1, z0, z1)
        star(p, c - 12, 12, z1 + 1, 2)
        star(p, c + 12, 12, z1 + 1, 2)
    a, b = xs[0] + w + 1, xs[1]
    top = shops(p, a, z0 + 5, b, z1 + 3, 5, WHITE, HULL_RED)
    link(p, a, z0 + 26, 'west')
    link(p, b, z0 + 26, 'east')
    p.words('ДАЛЬНЯЯ\nАВИАЦИЯ', (a + b) / 2 + 0.5, top - 1.0, z1 + 4.06, 0, 3, 'red')
    lawn(p, a + 2, z1 + 6, b - 2, z1 + 12, ((a + 5, z1 + 9), (b - 5, z1 + 9)))
    furnish(p, a, z0 + 5, b, z1 + 3, 5)
    return p


def foxhound_alert(base):
    """Four pockets for interceptors, two facing south and two facing north, round a brick house where the crews wait. They can leave both ways at once. After the MiG-31 regiments of the Arctic and the Pacific."""
    w, l = air_plot(MIG31)
    p = lot(base, 2 * w + 35, 2 * l + 41)
    apron(p)
    m = p.long // 2
    for side in (0, 1):
        x0 = 5 if side == 0 else 5 + w + 3 + 19
        x1 = x0 + w + 3
        c = (x0 + x1) // 2
        za, zb = m - l - 4, m + l + 4
        hall(p, x0, za, x1, zb, 9, 'arch', 6, TEAL, CONCRETE, HAZE, trim=ORANGE_PAINT, ribs=9, lamps=0)
        p.fill(x0 + 1, 0, m - 1, x1 - 1, 12, m + 1, CONCRETE)          # a blast wall between the two
        for y in range(0, 17):
            for x in range(x0 + 1, x1):
                if p.get(x, y, m) == 'air' and p.get(x, y, m + 3) != 'air':
                    p.fill(x, y, m - 1, x, y, m + 1, CONCRETE)
        gate(p, x0 + 2, x1 - 2, zb, 9, 'slide', ORANGE_PAINT, 0.9 if side else 0.0, 5, None, HAZE)
        for x in range(x0 + 2, x1 - 1):                                # the gate on the north side
            p.fill(x, 0, za, x, 8, za, 'air')
        p.fill(x0 + 1, 9, za, x1 - 1, 10, za, HAZE)
        for k in range(x0 + 2, x1 - 1):
            if abs(k - c) > 5:
                p.fill(k, 0, za - 1, k, 8, za - 1, ORANGE_PAINT)
                p.set(k, 0, za - 1, HAZARD)
        spot(p, MIG31, c, za + 2)
        spot(p, MIG31, c, m + 3)
        p.fill(c, -1, 0, c, -1, m - 3, YELLOW_Z)
        p.fill(c, -1, m + 3, c, -1, p.long - 1, YELLOW_Z)
        for z in (za + 7, za + 19, m + 9, m + 21):
            p.set(c, 13, z, LAMP)
            p.set(c, 14, z, girder('y'))
        for z in (m - 8, m + 8):
            p.put('hangar/missile_rack', x0 + 3, 0, z, 0)
            p.put('hangar/power_cart', x1 - 3, 0, z, 0)
        p.words(('1  2', '3  4')[side], c + 0.5, 11.0, zb + 1.06, 0, 4)
    a, b = 5 + w + 3, 5 + w + 3 + 19
    top = shops(p, a, m - 14, b, m + 14, 2, HULL_RED, WHITE)
    for z in (m - 8, m + 8):
        link(p, a, z, 'west')
        link(p, b, z, 'east')
    p.room(a + 4, top + 1, m - 5, b - 4, top + 4, m + 5, BRIDGE_GLASS, LINO, WHITE)
    p.put('base/siren', (a + b) // 2, top + 6, m, 0)
    lx = (a + b) // 2
    p.fill(lx, top - 3, m - 6, lx, top + 1, m - 6, 'ladder[facing=south]')
    p.fill(lx, top - 3, m - 7, lx, top, m - 7, HULL_RED)
    p.fill(lx - 1, top + 1, m - 5, lx + 1, top + 3, m - 5, WHITE)
    p.door(lx, top + 1, m - 5, OFFICE_DOOR, 'north')
    furnish(p, a, m - 14, b, m + 14, 2, first=0)
    p.fill(lx, top - 3, m - 6, lx, top + 1, m - 6, 'ladder[facing=south]')
    return p


def nose_dock(base):
    """A dock that closes round the nose and wings of a big transport and leaves the tail outside: a low wide wing hall with a deep bay in the middle. Our own design for the Il-76 and the A-50."""
    w, l = air_plot('Airborne radar')
    p = lot(base, w + 27, l + 41)
    apron(p)
    x0, x1 = 6, 6 + w + 1
    c = (x0 + x1) // 2
    za, zb, zc = 5, 24, 24 + 26                                        # nose bay, wing hall, front
    hall(p, c - 12, za, c + 12, zb, 15, 'long', 4, CORRUGATED, PRECAST, NAVY, SHOP_FLOOR, trim=ORANGE_PAINT, ribs=7, lamps=9)
    hall(p, x0, zb, x1, zc, 11, 'gable', 8, CORRUGATED, PRECAST, HAZE, SHOP_FLOOR, trim=ORANGE_PAINT, ribs=8, sky=9)
    p.clear(c - 11, 0, zb, c + 11, 14, zb)
    p.fill(c - 11, 15, zb, c + 11, 15, zb, HAZARD)
    gate(p, x0 + 3, x1 - 3, zc, 11, 'slide', HAZE, 0.75, 7, HANGAR_GLASS, ORANGE_PAINT)
    tail_slot(p, c, zc, 11, 17, 4, ORANGE_PAINT)
    spot(p, 'Airborne radar', c, za + 4)
    p.fill(c, -1, za + 4, c, -1, p.long - 1, YELLOW_Z)
    for s in (-1, 1):                                                  # a platform round the nose, and one over each wing
        x = c + s * 9
        for y in (4, 8):
            p.fill(min(x, x + s), y, za + 2, max(x, x + s), y, zb - 1, GRATE)
            p.fill(x, y + 1, za + 2, x, y + 1, zb - 1, YELLOW_RAIL)
        for z in (za + 2, za + 10, zb - 1):
            p.fill(x, 0, z, x, 7, z, girder('y'))
        p.fill(x + s, 0, za + 1, x + s, 8, za + 1, 'ladder[facing=south]')
        p.fill(x + s, 4, za + 2, x + s, 4, za + 2, GRATE)
        y = 7
        a, b = sorted((c + s * 14, c + s * 24))
        p.fill(a, y, zb + 5, b, y, zb + 6, GRATE)
        p.fill(a, y + 1, zb + 7, b, y + 1, zb + 7, YELLOW_RAIL)
        p.fill(a, y, zb + 7, b, y, zb + 7, GRATE)
        for xx in (a, b):
            p.fill(xx, 0, zb + 7, xx, y - 1, zb + 7, girder('y'))
        for i in range(8):
            xx = (a - 8 + i if s > 0 else b + 8 - i)
            p.set(xx, i, zb + 5, stair(PLATE, 'east' if s > 0 else 'west'))
    p.clear(c - 10, 5, za + 2, c - 10, 6, za + 2)
    gear(p, x0, x1, zb, zc)
    for k, x0b in enumerate((3, c + 13)):                              # workshops on both sides of the nose
        x1b = c - 13 if k == 0 else p.wide - 4
        p.room(x0b, 0, za + 3, x1b, 4, zb - 1, HULL_RED, SHOP_FLOOR, DECK_GRAY)
        for x in range(x0b + 2, x1b - 2, 5):
            p.fill(x, 1, za + 3, x + 2, 3, za + 3, HANGAR_GLASS)
            p.put(('hangar/engine_stand', 'hangar/tool_chest', 'cargo/pallet_boxes')[x % 3], x + 1, 0, za + 8, 0)
            p.set(x + 1, 4, za + 9, LAMP)
        p.fill(x0b + 9, 0, zb - 1, x0b + 11, 2, zb, PRECAST)
        p.fill(x0b + 10, 0, zb - 1, x0b + 10, 1, zb, 'air')
        p.door(x0b + 10, 0, zb, FIRE_DOOR, 'south')
    p.words('АВИАРЕМОНТ', c - 17, 12.2, zc + 1.06, 0, 4)
    return p


def ruslan_hall(base):
    """79 × 75 clear and 25 high for the heaviest transport ever built in numbers. The roof hangs under three red frames that stand outside. After the home of the An-124 at Ulyanovsk."""
    w, l = air_plot('Giant transport')
    p = lot(base, w + 25, l + 33)
    apron(p)
    x0, x1, z0, z1 = 8, 8 + w + 1, 6, 6 + l + 4
    c, high = (x0 + x1) // 2, 25
    hall(p, x0, z0, x1, z1, high, 'flat', 0, CORRUGATED, PRECAST, LIGHT_GRAY, trim=RED_PAINT, ribs=13, band=HANGAR_GLASS, band_y=(12, 19), gap=6, parapet=True)
    for z in (z0 + 8, (z0 + z1) // 2, z1 - 8):                         # the frames
        for x in (x0 - 4, x1 + 4):
            p.fill(x - 1, 0, z - 1, x + 1, high + 8, z + 1, RED_PAINT)
            p.fill(x - 1, 0, z - 1, x + 1, 1, z + 1, PRECAST)
        for y in (high + 6, high + 9):
            p.fill(x0 - 5, y, z - 1, x1 + 5, y, z + 1, RED_PAINT)
        for x in range(x0 - 3, x1 + 4):
            k = (x - x0) % 6
            for h in (high + 7, high + 8):
                if k == 0 or k in (2, 4) and h == high + 7 or k == 3 and h == high + 8:
                    p.fill(x, h, z - 1, x, h, z - 1, girder('y') if k == 0 else RED_PAINT)
                    p.set(x, h, z + 1, girder('y') if k == 0 else RED_PAINT)
        for x in range(x0 + 5, x1 - 3, 10):
            p.fill(x, high + 2, z, x, high + 5, z, girder('y'))
    gate(p, x0 + 3, x1 - 3, z1, 22, 'slide', PALE, 0.75, 10, HANGAR_GLASS, RED_PAINT)
    places(p, 'Giant transport', (c,), z0 + 2, p.long - 1)
    gear(p, x0, x1, z0, z1)
    p.words('РУСЛАН', c + 0.5, 23.6, z1 + 1.06, 0, 7)
    return p


def bear_dock(base):
    """A hall for the long-range patrol bomber with the tall propellers: the roof is raised in a cross over its body and wings and low over the corners. After Kipelovo, home of the Tu-142."""
    w, l = air_plot('Naval bomber')
    p = lot(base, w + 25, l + 37)
    apron(p)
    x0, x1, z0, z1 = 6, 6 + w + 1, 6, 6 + l + 4
    c = (x0 + x1) // 2

    def cross(x, z):
        body, wing = abs(x - c) < 9, z0 + 14 < z < z0 + 37
        return 8 - abs(x - c) * 0.35 if body else 4 if wing else 0
    hall(p, x0, z0, x1, z1, 11, wall=NAVY, base=PRECAST, top=HAZE, floor=EPOXY, trim=WHITE_PAINT, ribs=8, shape=cross, band=HANGAR_GLASS, band_y=(4, 7))
    for z in range(z0 + 1, z1):                                        # glass along the raised middle
        for x in (c - 9, c + 9):
            for y in range(12, 18):
                if p.get(x, y, z) == HAZE and p.get(x, y + 1, z) != 'air' and z % 6:
                    p.set(x, y, z, HANGAR_GLASS)
    gate(p, x0 + 3, x1 - 3, z1, 11, 'slide', NAVY, 0.75, 8, HANGAR_GLASS, WHITE_PAINT)
    tail_slot(p, c, z1, 11, 16, 4, WHITE_PAINT)
    places(p, 'Naval bomber', (c,), z0 + 2, p.long - 1)
    gear(p, x0, x1, z0, z1)
    for s in (-1, 1):                                                  # St Andrew's cross on a white field, beside the slot
        a = c + s * 18
        p.fill(a - 5, 12, z1 + 1, a + 5, 12, z1 + 1, 'air')
        for x in range(a - 4, a + 5):
            for y in range(12, 17):
                d = abs((x - a) / 2) - abs(y - 14)
                p.set(x, y, z1 + 1, BLUE_PAINT if abs(d) < 0.6 else WHITE_PAINT)
    p.put('base/statue_anchor', c + 24, 0, z1 + 14, 0)
    p.fill(0, -1, p.long - 4, p.wide - 1, -1, p.long - 4, YELLOW_X)
    return p


def alligator_court(base):
    """Seven pockets of 19 × 21 on three sides of a yard with a landing circle, so the attack helicopters can lift off from their own door. After the army aviation bases rebuilt at Pushkin and Torzhok."""
    w, l = air_plot(KAMOV)
    n = 3
    p = lot(base, 2 * (l + 5) + n * (w + 2) + 10, 2 * (w + 2) + l + 25)
    p.floor(0, 0, p.wide - 1, p.long - 1, CONCRETE)
    # three pockets at the back, looking south
    x0 = 4 + l + 5
    x1 = x0 + n * (w + 2)
    if (x1 - x0) % 2:
        x1 += 1
    z0, z1 = 4, 4 + l + 4
    hall(p, x0, z0, x1, z1, 9, 'gable', 4, PRECAST, CONCRETE, GREEN_ROOF, SHOP_FLOOR, trim=FOREST, waves=1, ribs=8, lamps=0)
    for i in range(n):
        c = x0 + 1 + w // 2 + i * (w + 2)
        if i:
            p.fill(x0 + i * (w + 2), 0, z0 + 1, x0 + i * (w + 2), 9, z1 - 1, PRECAST)
            p.clear(x0 + i * (w + 2), 0, z0 + 3, x0 + i * (w + 2), 2, z0 + 5)
        gate(p, c - w // 2 + 1, c + w // 2 - 1, z1, 8, 'fold' if i == 1 else 'slide', FOREST, 0.9, 4, None, CONCRETE)
        spot(p, KAMOV, c, z0 + 2)
        p.set(c, 8, z0 + 8, LAMP)
        p.set(c, 9, z0 + 8, girder('y'))
        p.words(str(i + 3), c + 0.5, 9.4, z1 + 1.06, 0, 4)
        p.put('hangar/missile_rack', c - 7, 0, z0 + 8, 0)
    # two on each side, looking at the yard
    for side in (0, 1):
        a, b = (3, 3 + l + 4) if side == 0 else (p.wide - 4 - l - 4, p.wide - 4)
        zz = z1 + 4
        z2 = zz + 2 * (w + 2)
        front = b if side == 0 else a
        for x in range(a, b + 1):
            y = 10 + round(4 * (1 - abs(2 * (x - a) / (b - a) - 1)))
            p.fill(x, y, zz, x, y, z2, GREEN_ROOF)
            for z in (zz, zz + w + 2, z2):
                p.fill(x, 0, z, x, y - 1, z, PRECAST)
                p.fill(x, 0, z, x, 1, z, CONCRETE)
            p.set(x, y - 1, zz + 10, girder('x'))
            p.set(x, y - 1, zz + w + 12, girder('x'))
        p.floor(a, zz, b, z2, SHOP_FLOOR)
        back = a if side == 0 else b
        p.fill(back, 0, zz, back, 9, z2, PRECAST)
        p.fill(front, 8, zz, front, 9, z2, FOREST)
        for k in (0, 1):
            c = zz + 1 + w // 2 + k * (w + 2)
            for t in range(-(w // 2) + 1, w // 2):
                if abs(t) > 6:
                    p.fill(front + (1 if side == 0 else -1), 0, c + t, front + (1 if side == 0 else -1), 8, c + t, FOREST)
                    p.set(front + (1 if side == 0 else -1), 0, c + t, HAZARD)
            for x, zc in ((a + 2, c - 9), (b - 2, c - 9), (a + 2, c + 9), (b - 2, c + 9)):
                p.set(x, -1, zc, WHITE_PAINT)
                p.set(x + (1 if x < (a + b) / 2 else -1), -1, zc, WHITE_PAINT)
                p.set(x, -1, zc + (1 if zc < c else -1), WHITE_PAINT)
            p.fill(min(front, p.wide // 2), -1, c, max(front, p.wide // 2), -1, c, YELLOW_X)
            p.set((a + b) // 2, 12, c, LAMP)
            p.set((a + b) // 2, 13, c, girder('y'))
            p.words(str((2 - k) if side == 0 else 6 + k), front + (1.06 if side == 0 else -0.06), 9.0, c + 0.5, 270 if side == 0 else 90, 4)
            p.put('hangar/tool_chest', back + (2 if side == 0 else -2), 0, c - 5, 270 if side == 0 else 90)
            p.put('hangar/power_cart', back + (3 if side == 0 else -3), 0, c + 6, 0)
    cx, cz = p.wide // 2, z1 + 4 + w + 2
    p.disc(cx, cz, 14, -1, WHITE_PAINT, 13)
    p.disc(cx, cz, 5, -1, YELLOW_PAINT, 4)
    p.fill(cx - 3, -1, cz - 3, cx - 3, -1, cz + 3, WHITE_PAINT)
    p.fill(cx + 3, -1, cz - 3, cx + 3, -1, cz + 3, WHITE_PAINT)
    p.fill(cx - 2, -1, cz, cx + 2, -1, cz, WHITE_PAINT)
    for t in range(0, 360, 30):
        p.set(cx + round(15 * math.cos(math.radians(t))), -1, cz + round(15 * math.sin(math.radians(t))), GREEN_LAMP)
    p.put('airfield/windsock', cx + 18, 0, p.long - 6, 0)
    p.put('hangar/fire_truck', cx - 20, 0, p.long - 6, 90)
    return p


def rescue_hall(base):
    """Four rescue helicopters side by side behind glass doors, in white, blue and orange, with a watch tower at one end. After the emergency ministry's airfield at Zhukovsky."""
    w, l = air_plot(MI8)
    p = lot(base, 4 * w + 31, l + 41)
    apron(p)
    x0, x1, z0, z1 = 5, 5 + 4 * w + 6, 8, 8 + l + 5
    c = (x0 + x1) // 2
    hall(p, x0, z0, x1, z1, 11, 'south', 4, WHITE, PRECAST, WHITE, trim=ORANGE_PAINT, ribs=9, band=CURTAIN_GLASS, band_y=(6, 8))
    stripes(p, x0, z0, x1, z1, 3, BLUE_PAINT, ORANGE_PAINT)
    gate(p, x0 + 3, x1 - 3, z1, 10, 'glass', ORANGE_PAINT, 0.62, 7, HANGAR_GLASS, BLUE_PAINT)
    places(p, MI8, [x0 + 3 + w // 2 + i * w + (i > 1) for i in range(4)], z0 + 3, p.long - 1)
    gear(p, x0, x1, z0, z1)
    a, b = x1, x1 + 14                                                 # the tower
    p.room(a, 0, z0 + 6, b, 19, z0 + 20, WHITE, LINO, DECK_GRAY)
    stripes(p, a, z0 + 6, b, z0 + 20, 3, BLUE_PAINT, ORANGE_PAINT)
    for y in (6, 12):
        p.floor(a + 1, z0 + 7, b - 1, z0 + 19, LINO, y)
    for y in (2, 8, 14):
        for z in (z0 + 9, z0 + 14):
            p.fill(b, y, z, b, y + 1, z + 3, CURTAIN_GLASS)
        p.fill(a + 5, y, z0 + 20, b - 5 + 1, y + 1, z0 + 20, CURTAIN_GLASS) if y > 2 else None
        p.set((a + b) // 2, y + 2, z0 + 13, 'copper_lantern[hanging=true]')
    p.room(a - 1, 20, z0 + 5, b + 1, 25, z0 + 21, BRIDGE_GLASS, LINO, ORANGE_PAINT)
    p.fill(a + 2, 0, z0 + 8, a + 2, 20, z0 + 8, 'ladder[facing=south]')
    p.fill(a + 2, 0, z0 + 7, a + 2, 19, z0 + 7, WHITE)
    p.door((a + b) // 2, 0, z0 + 20, OFFICE_DOOR, 'south')
    link(p, a, z0 + 14, 'west')
    for x in (a + 5, b - 4):
        p.put('office/desk_ops', x, 20, z0 + 17, 180)
        p.put('office/desk', x, 6, z0 + 16, 180)
        p.put('office/desk', x, 12, z0 + 16, 180)
    p.words('МЧС', (a + b) / 2 + 0.5, 16.4, z0 + 21.06, 0, 5, 'blue')
    p.words('СПАСАТЕЛЬНЫЙ ОТРЯД', c + 0.5, 11.4, z1 + 1.06, 0, 4, 'blue')
    p.fill((a + b) // 2, 27, z0 + 13, (a + b) // 2, 34, z0 + 13, girder('y'))
    p.set((a + b) // 2, 35, z0 + 13, RED_LAMP)
    return p


def giant_rotor_hall(base):
    """41 × 49 clear for the largest helicopter in the world, under a barrel roof with a great half-round window at each end. After Rostov, where the Mi-26 is built."""
    w, l = air_plot('Giant helicopter')
    p = lot(base, w + 33, l + 41)
    apron(p)
    x0, x1, z0, z1 = 5, 5 + w + 3, 8, 8 + l + 5
    c = (x0 + x1) // 2
    hall(p, x0, z0, x1, z1, 10, 'arch', 13, HULL_RED, CONCRETE, PALE, SHOP_FLOOR, trim=WHITE_PAINT, ribs=8, sky=16)
    for z in (z0, z1):                                                 # the half-round windows
        for x in range(x0 + 5, x1 - 4):
            for y in range(13, 23):
                if math.hypot((x - c) / 17.5, (y - 13) / 9) < 1 and p.get(x, y, z) == HULL_RED:
                    p.set(x, y, z, WHITE_PAINT if (x - c) % 6 == 0 or (y - 13) % 4 == 0 else CURTAIN_GLASS)
    gate(p, x0 + 3, x1 - 3, z1, 12, 'slide', PALE, 0.75, 7, HANGAR_GLASS, WHITE_PAINT)
    places(p, 'Giant helicopter', (c,), z0 + 3, p.long - 1)
    gear(p, x0, x1, z0, z1)
    shops(p, x1, z0 + 5, p.wide - 4, z1 - 5, 2, HULL_RED, WHITE_PAINT)
    link(p, x1, z0 + 26, 'west')
    p.fill(x0 + 1, 11, z0 + 20, x1 - 1, 11, z0 + 20, YELLOW_PAINT)     # a crane for the rotor head
    p.fill(x0 + 1, 11, z0 + 23, x1 - 1, 11, z0 + 23, YELLOW_PAINT)
    p.fill(c - 1, 11, z0 + 21, c + 1, 11, z0 + 22, HAZE)
    p.set(c, 10, z0 + 21, HAZARD)
    furnish(p, x1, z0 + 5, p.wide - 4, z1 - 5, 2)
    return p


def desert_row(base):
    """Six tan shelters open at both ends, with HESCO walls between them and a net over the mechanics' camp. After the Russian air base at Khmeimim, Syria (2018)."""
    w, l = air_plot(FIGHTER)
    pitch = w + 7
    p = lot(base, 6 * pitch + 5, l + 39)
    p.floor(0, 0, p.wide - 1, p.long - 1, SAND)
    p.floor(0, 11, p.wide - 1, 14 + l + 8, CONCRETE)
    p.floor(0, p.long - 14, p.wide - 1, p.long - 1, ASPHALT)
    z0, z1 = 13, 13 + l + 3
    for i in range(6):
        a = 6 + i * pitch
        b = a + w - 1
        c = (a + b) // 2
        for x in range(a - 1, b + 2):
            y = 7 + round(5 * (1 - abs(x - c) / (w / 2 + 1)))
            for z in range(z0, z1 + 1):
                p.set(x, y, z, girder('x') if (z - z0) % 7 == 0 else TAN if (z - z0) % 7 else HAZE)
            for z in (z0, z1):
                if y > 9:
                    p.fill(x, 9, z, x, y, z, STUCCO)
        for z in range(z0, z1 + 1, 7):
            for x in (a - 1, b + 1):
                p.fill(x, 0, z, x, 7, z, girder('y'))
        for z in range(z0, z1 + 1):                                    # walls half way up
            for x in (a - 1, b + 1):
                if p.get(x, 0, z) == 'air':
                    p.fill(x, 4, z, x, 6, z, CORRUGATED)
        p.fill(b + 3, 0, z0 - 1, b + 4, 2, z1 + 1, HESCO)
        spot(p, FIGHTER, c, z0 + 1)
        p.fill(c, -1, 11, c, -1, p.long - 8, YELLOW_Z)
        for z in (z0 + 8, z0 + 20):
            p.set(c, 11, z, LAMP)
        p.put(('hangar/bomb_cart', 'hangar/fuel_cart', 'hangar/power_cart')[i % 3], a + 2, 0, z0 + 7, 0)
        p.put(('hangar/missile_rack', 'cargo/missile_crates')[i % 2], b - 2, 0, z0 + 18, 0)
        p.words(f'{i + 1:02d}', c + 0.5, 9.6, z1 + 1.06, 0, 3)
    p.fill(2, 0, z0 - 1, 3, 2, z1 + 1, HESCO)
    p.fill(0, -1, p.long - 7, p.wide - 1, -1, p.long - 7, YELLOW_X)
    for x in range(10, p.wide - 12, 26):                               # the camp behind
        for xx in range(x, x + 17):
            for z in range(1, 10):
                if (xx * 3 + z * 5) % 13 > 2:
                    p.set(xx, 5 + (4 < z < 7), z, NETTING)
        for xx in (x, x + 16):
            for z in (1, 9):
                p.fill(xx, 0, z, xx, 4, z, HANDRAIL)
        for k, mid in enumerate(('cargo/water_trailer', 'base/field_kitchen', 'office/bench', 'cargo/generator')):
            p.put(mid, x + 2 + k * 4, 0, 5, 0)
    return p


def stealth_drone_den(base):
    """Three bays of 25 × 19 for heavy stealth drones, each set back behind the last, with slanted black fronts. Our own design for the S-70 “Hunter”."""
    w, l = air_plot('Stealth drone')
    p = lot(base, 3 * (w + 4) + 9, l + 61)
    apron(p, joint=None)
    for i in range(3):
        x0 = 4 + i * (w + 4)
        x1 = x0 + w + 3 + (w + 3) % 2
        z0 = 7 + (2 - i) * 10
        z1 = z0 + l + 5
        c = (x0 + x1) // 2

        def slant(x, z, a=z0, b=z1):
            return 5 * (1 - (z - a) / (b - a)) if x >= 0 else 0
        hall(p, x0, z0, x1, z1, 6, wall=BLACK, base=DECK_GRAY, top=DECK_GRAY, floor=EPOXY, ribs=7, shape=slant, lamps=11)
        for k in range(1, 5):                                          # a brow that leans out over the door
            p.fill(x0 - 1 if i else x0, 7 + (k == 1), z1 + k, x1, 7 + (k == 1), z1 + k, DECK_GRAY)
        for x in (x0, x1):
            for k in range(1, 5):
                p.fill(x, k, z1 + k, x, 7, z1 + k, BLACK)
        gate(p, x0 + 2, x1 - 2, z1, 6, 'fabric', DECK_GRAY, (1.0, 0.0, 1.0)[i], 7, None, BLACK)
        places(p, 'Stealth drone', (c,), z0 + 2, p.long - 1)
        p.fill(x0 + 1, 6, z1 + 1, x1 - 1, 6, z1 + 1, RED_LAMP if i == 1 else GREEN_LAMP)
        p.put('hangar/power_cart', x0 + 3, 0, z0 + 6, 0)
        p.put('hangar/bomb_cart', x1 - 3, 0, z0 + 9, 0)
        p.words(('I', 'II', 'III')[i], c + 0.5, 6.4, z1 + 4.06 + 1, 0, 4, 'red')
    a = 4 + w + 4                                                      # the operators' block, behind the first two bays
    del a
    p.fill(0, -1, p.long - 5, p.wide - 1, -1, p.long - 5, YELLOW_X)
    p.put('base/camera_pole', 3, 0, p.long - 10, 0)
    p.put('base/camera_pole', p.wide - 4, 0, p.long - 10, 0)
    return p


def presidential_flight(base):
    """A glass box of 67 × 61 clear with a thin roof on white columns, for the president's airliner, with a flag right across the front. After the special flight unit at Vnukovo, Moscow."""
    w, l = air_plot('Long-range airliner')
    p = lot(base, w + 27, l + 47)
    apron(p)
    x0, x1, z0, z1 = 12, 12 + w + 1, 11, 11 + l + 4
    c, high = (x0 + x1) // 2, 21
    p.floor(x0 - 7, z0 - 7, x1 + 7, z1 + 5, TILE)
    hall(p, x0, z0, x1, z1, high, 'flat', 0, CURTAIN_GLASS, PRECAST, WHITE, WHITE, trim=None, ribs=12, foot=1)
    for x in (x0, x1):                                                 # a frame for the glass
        for z in range(z0, z1 + 1):
            for y in range(1, high):
                if (z - z0) % 5 == 0 or y % 7 == 0:
                    p.set(x, y, z, WHITE)
    for x in range(x0, x1 + 1):
        for y in range(1, high):
            if (x - x0) % 5 == 0 or y % 7 == 0:
                p.set(x, y, z0, WHITE)
    p.floor(x0 - 7, z0 - 7, x1 + 7, z1 + 5, WHITE, high + 1)           # the thin roof reaching out all round
    p.frame(x0 - 7, z0 - 7, x1 + 7, z1 + 5, high + 1, 'gold_block')
    p.floor(x0 + 6, z0 + 6, x1 - 6, z1 - 6, LIGHT_GRAY, high + 2)
    for x in range(x0 + 10, x1 - 8, 12):
        p.fill(x, high + 2, z0 + 9, x + 5, high + 2, z1 - 9, FROSTED)
    for z in range(z0 - 6, z1 + 5, 13):
        for x in (x0 - 6, x1 + 6):
            p.fill(x, 0, z, x, high, z, WHITE)
            p.set(x, 0, z, 'gold_block')
    for x in range(x0 + 7, x1 - 4, 13):
        p.fill(x, 0, z0 - 6, x, high, z0 - 6, WHITE)
        p.set(x, 0, z0 - 6, 'gold_block')
    gate(p, x0 + 2, x1 - 2, z1, 18, 'glass', WHITE, 0.72, 9, HANGAR_GLASS, WHITE)
    tricolour(p, x0 + 1, x1 - 1, 18, z1)
    places(p, 'Long-range airliner', (c,), z0 + 2, p.long - 1)
    gear(p, x0, x1, z0, z1)
    p.words('РОССИЯ', c + 0.5, 19.2, z1 + 1.06, 0, 6, 'gold')
    for x in (x0 - 9, x1 + 9):
        lawn(p, x - 1, z0, x + 1, z1, [(x, z, 5) for z in range(z0 + 6, z1 - 3, 13)])
    p.floor(c - 1, z0 - 11, c + 1, z0 - 1, RED_PAINT)
    p.fill(c - 2, 0, z0, c + 2, 3, z0, WHITE)
    p.door(c, 0, z0, OFFICE_DOOR, 'north')
    return p


def display_team(base):
    """Six jets of a display team under three high shells in white, blue and red, with a gallery for visitors above them. After Kubinka, home of the Russian Knights and the Swifts."""
    w, l = air_plot(FIGHTER)
    p = lot(base, 6 * w + 25, l + 45)
    apron(p)
    n = 6 * w + 10
    x0, z0, z1 = 5, 9, 9 + l + 8
    x1 = x0 + n + n % 2
    c = (x0 + x1) // 2
    over = hall(p, x0, z0, x1, z1, 11, 'arch', 9, PANEL, PRECAST, WHITE_PAINT, WHITE, trim=None, waves=3, ribs=9, lamps=12)
    third = (x1 - x0) / 3
    for x in range(x0, x1 + 1):                                        # one colour to a shell
        k = min(2, int((x - x0) / third))
        for z in range(z0, z1 + 1):
            for y in range(over(x, z), 8, -1):
                if p.get(x, y, z) == WHITE_PAINT:
                    p.set(x, y, z, (WHITE_PAINT, BLUE_PAINT, RED_PAINT)[k])
        for y in range(13, over(x, z1)):
            if p.get(x, y, z1) == PANEL:
                p.set(x, y, z1, girder('y') if (x - x0) % 5 == 0 else CURTAIN_GLASS)
    for k in range(3):
        a = round(x0 + third * k) + 2
        b = round(x0 + third * (k + 1)) - 2
        gate(p, a, b, z1, 10, 'glass' if k == 1 else 'slide', (WHITE_PAINT, BLUE_PAINT, RED_PAINT)[k], 0.7, 6, HANGAR_GLASS, HAZE)
        star(p, (a + b) // 2, 11, z1 + 1, 2, YELLOW_PAINT if k == 2 else RED_PAINT)
        for s in (-1, 1):
            places(p, FIGHTER, ((a + b) // 2 + s * (w // 2 + 1),), z0 + 6, p.long - 1)
    p.floor(x0 + 1, z0 + 1, x1 - 1, z0 + 4, WHITE, 4)                  # the gallery
    p.fill(x0 + 1, 5, z0 + 5, x1 - 1, 5, z0 + 5, HANDRAIL)
    p.fill(x0 + 1, 4, z0 + 5, x1 - 1, 4, z0 + 5, WHITE)
    for x in range(x0 + 8, x1 - 4, 12):
        p.fill(x, 0, z0 + 5, x, 3, z0 + 5, WHITE)
    for i in range(5):
        p.fill(x0 + 2 + i, i, z0 + 6, x0 + 2 + i, i, z0 + 7, stair(PLATE, 'east'))
    p.fill(x0 + 6, 5, z0 + 5, x0 + 7, 5, z0 + 5, 'air')
    p.fill(x0 + 7, 4, z0 + 6, x0 + 7, 4, z0 + 7, WHITE)
    p.fill(x0 + 8, 5, z0 + 6, x0 + 8, 5, z0 + 7, HANDRAIL)
    for x in range(x0 + 14, x1 - 8, 14):
        p.put('office/bench', x, 5, z0 + 2, 0)
    p.door(c, 0, z0, OFFICE_DOOR, 'north')
    gear(p, x0, x1, z0 + 8, z1)
    return p


def shell_halls(base):
    """Three concrete barrel shells side by side, with tall windows and a control tower, for whatever needs testing next. After the flight research institute at Zhukovsky, near Moscow."""
    p = lot(base, 137, 85)
    apron(p)
    z0, z1 = 9, 61
    for k in range(3):
        x0 = 3 + k * 38
        x1 = x0 + 38
        hall(p, x0, z0, x1, z1, 11, 'arch', 8, STUCCO, CONCRETE, CONCRETE, SHOP_FLOOR, trim=CONCRETE, ribs=8, piers=8, pier=CONCRETE, foot=3, band=HANGAR_GLASS, band_y=(5, 10), gap=4)
        c = (x0 + x1) // 2
        for z in range(z0, z1 + 1, 8):                                 # ribs over the shells
            for x in range(x0, x1 + 1):
                y = 13 + round(8 * math.sqrt(max(0, 1 - ((x - c) / 19) ** 2)))
                p.set(x, y, z, PRECAST)
        gate(p, x0 + 3, x1 - 3, z1, 11, 'slide', (PALE, HAZE, PALE)[k], (0.75, 0.0, 0.75)[k], 6, HANGAR_GLASS, CONCRETE)
        places(p, FIGHTER if k == 1 else 'Business jet', (c,), z0 + 8, p.long - 1)
        gear(p, x0, x1, z0, z1)
        p.words(('ЛИИ', '2', '3')[k], c + 0.5, 13.2, z1 + 1.06, 0, 4)
    for k in (1, 2):                                                   # ways through from hall to hall
        x = 3 + k * 38
        p.clear(x, 0, z0 + 20, x, 4, z0 + 27)
        p.fill(x, 5, z0 + 19, x, 5, z0 + 28, HAZARD)
    a = 3 + 3 * 38                                                     # the tower
    p.room(a + 1, 0, 28, a + 15, 4, 50, STUCCO, LINO, CONCRETE)
    link(p, a, 34, 'west')
    p.fill(a + 1, 0, 33, a + 1, 3, 35, 'air')
    p.door(a + 8, 0, 50, OFFICE_DOOR, 'south')
    for z in range(31, 48, 5):
        p.fill(a + 15, 1, z, a + 15, 3, z + 2, CURTAIN_GLASS)
        p.put('office/desk', a + 12, 0, z + 1, 90)
        p.set(a + 8, 4, z, 'copper_lantern[hanging=true]')
    p.walls(a + 4, 6, 32, a + 12, 25, 40, STUCCO)
    for y in range(9, 25, 5):
        p.fill(a + 7, y, 40, a + 9, y + 2, 40, CURTAIN_GLASS)
        p.fill(a + 12, y, 35, a + 12, y + 2, 37, CURTAIN_GLASS)
    p.room(a + 2, 26, 30, a + 14, 30, 42, BRIDGE_GLASS, LINO, WHITE)
    p.fill(a + 8, 0, 33, a + 8, 26, 33, 'ladder[facing=south]')
    p.fill(a + 8, 0, 32, a + 8, 25, 32, STUCCO)
    p.put('office/desk_ops', a + 5, 26, 39, 180)
    p.put('office/desk_ops', a + 11, 26, 39, 180)
    p.set(a + 8, 32, 36, RED_LAMP)
    return p


def amur_line(base):
    """The end of a fighter assembly line: 47 × 135, two rows of five jets nose to tail under a saw-tooth roof, with a gallery for the engineers. After the aircraft works at Komsomolsk-on-Amur."""
    w, l = air_plot(FIGHTER)
    p = lot(base, 2 * w + 33, 5 * l + 33)
    apron(p)
    x0, x1, z0, z1 = 5, 5 + 2 * w + 8, 6, 6 + 5 * l + 8
    c = (x0 + x1) // 2

    def saw(x, z):
        return 0 if z in (z0, z1) else 5 - (z1 - z) % 11 * 5 / 11
    hall(p, x0, z0, x1, z1, 13, wall=PRECAST, base=HULL_RED, top=HAZE, floor='white_concrete', trim=BLUE_PAINT, ribs=11, shape=saw, band=HANGAR_GLASS, band_y=(4, 10), gap=5)
    for z in range(z1 - 11, z0, -11):
        for x in range(x0 + 1, x1):
            for y in range(15, 19):
                if p.get(x, y, z) == HAZE:
                    p.set(x, y, z, FROSTED if (x - x0) % 6 else girder('y'))
    gate(p, x0 + 3, x1 - 3, z1, 11, 'slide', BLUE_PAINT, 0.75, 6, HANGAR_GLASS, PRECAST)
    for s in (-1, 1):
        m = c + s * (w // 2 + 2)
        for k in range(5):
            spot(p, FIGHTER, m, z0 + 4 + k * l)
            p.put('hangar/work_stand', m + 7, 0, z0 + 12 + k * l, 0)
            p.put(('hangar/engine_stand', 'hangar/tool_chest', 'hangar/hoist')[k % 3], m - 7, 0, z0 + 12 + k * l, 0)
        p.fill(m - 1, -1, z0 + 4, m - 1, -1, p.long - 1, girder('z'))  # the rails the line moves on
        p.fill(m + 1, -1, z0 + 4, m + 1, -1, p.long - 1, girder('z'))
    for z in (z0 + 40, z0 + 95):
        for zz in (z, z + 3):
            p.fill(x0 + 1, 11, zz, x1 - 1, 11, zz, YELLOW_PAINT)
        p.fill(c - 1, 11, z + 1, c + 1, 11, z + 2, HAZE)
        p.set(c, 10, z + 1, HAZARD)
    star(p, c, 11 + 2, z1 + 1, 2)
    top = shops(p, x1, z0 + 6, p.wide - 4, z1 - 8, 3, WHITE, BLUE_PAINT)
    for z in (z0 + 30, z0 + 62, z0 + 100):
        link(p, x1, z, 'west')
    p.fill(x1, 5, z0 + 12, x1, 6, z1 - 14, CURTAIN_GLASS)              # the engineers look down on the line
    furnish(p, x1, z0 + 6, p.wide - 4, z1 - 8, 3)
    del top
    return p


def air_hall(base):
    """Two hangars held up by air: white skins under a net of cables, each with a lock to drive through. Set up in a week where there is nothing yet."""
    w, l = air_plot(FIGHTER)
    p = lot(base, 2 * (w + 12) + 13, l + 53)
    p.floor(0, 0, p.wide - 1, p.long - 1, MAT)
    for i in range(2):
        c = 6 + (w + 12) // 2 + i * (w + 13)
        a, b = c - w // 2 - 4, c + w // 2 + 4
        z0, z1 = 5, 5 + l + 13
        cz, rx, rz = (z0 + z1) / 2, (b - a) / 2 + 0.5, (z1 - z0) / 2 + 0.5
        skin = WHITE_PAINT if i == 0 else FOREST

        def top(x, z, c=c, cz=cz, rx=rx, rz=rz):
            q = 1 - (abs(x - c) / rx) ** 3 - (abs(z - cz) / rz) ** 3
            return 13 * q ** 0.5 if q > 0 else -1
        p.floor(a, z0, b, z1, EPOXY)
        for x in range(a, b + 1):
            for z in range(z0, z1 + 1):
                y = round(top(x, z))
                if y < 0:
                    continue
                low = min(round(top(x + dx, z + dz)) for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)))
                net = (x - c) % 6 == 0 or (z - z0) % 6 == 0
                p.fill(x, max(0, min(y, low + 1)), z, x, y, z, HAZE if net else skin)
        for x in range(a - 1, b + 2, 3):                               # weights round the edge
            for z in (z0 - 1, z1 + 1):
                if abs(x - c) > 11 or z == z0 - 1:
                    p.set(x, 0, z, SANDBAGS)
        for z in range(z0, z1 + 1, 3):
            for x in (a - 1, b + 1):
                p.set(x, 0, z, SANDBAGS)
        zl = z1 - 3                                                    # the lock: a square frame with a curtain at each end
        p.clear(c - 9, 0, zl - 3, c + 9, 7, z1 + 9)
        p.room(c - 10, 0, zl, c + 10, 8, z1 + 9, HAZE, EPOXY, HAZE)
        for z, low in ((zl, 0 if i else 8), (z1 + 9, 8 if i == 0 else 6)):
            p.clear(c - 8, 0, z, c + 8, 7, z)
            if low < 8:
                p.fill(c - 8, low, z, c + 8, 7, z, ORANGE_PAINT)
            if not low:
                p.fill(c + 4, 0, z, c + 6, 2, z, HAZE)
                p.door(c + 5, 0, z, FIRE_DOOR, 'south')
        for x in range(c - 10, c + 11):                                # close the gap between the skin and the frame
            for y in range(9, 14):
                if p.get(x, y, zl) == 'air' and y < top(x, zl):
                    p.set(x, y, zl, skin)
        p.set(c, 7, zl + 5, LAMP)
        for z in (z0 + 9, z0 + 20):
            for x in (c - 6, c + 6):
                p.put('base/light_tower', x + (4 if x > c else -4), 0, z, 0)
        spot(p, FIGHTER, c, z0 + 6)
        p.fill(c, -1, z0 + 6, c, -1, p.long - 1, YELLOW_Z)
        p.room(b - 3, 0, z1 + 3, b + 1, 2, z1 + 8, NAVY, PLATE, HAZE)  # the blower
        p.fill(b - 3, 1, z1 + 4, b - 3, 1, z1 + 7, LOUVERS)
        p.fill(b + 1, 1, z1 + 4, b + 1, 1, z1 + 7, LOUVERS)
        p.tube(b - 1, z1 + 1, 1, 0, 2, HAZE, None)
        p.put('hangar/power_cart', c - 8, 0, z0 + 12, 0)
        p.put('cargo/crate_stack', c + 9, 0, z0 + 13, 0)
    return p


def trefoil_station(base):
    """A white dome with three arms, one in each colour of the flag: two hangars and a crew wing, joined so nobody has to go outside. After Nagurskoye, the northernmost air base in the world."""
    w, l = air_plot(FIGHTER)
    p = lot(base, 119, 101)
    p.floor(0, 0, p.wide - 1, p.long - 1, 'snow_block')
    cx, cz = 59, 34
    p.floor(6, 62, p.wide - 7, p.long - 1, CONCRETE)
    p.floor(8, 30, 40, 64, CONCRETE)
    p.floor(p.wide - 41, 30, p.wide - 9, 64, CONCRETE)
    for side, colour in ((-1, BLUE_PAINT), (1, RED_PAINT)):            # the two hangars, on legs over the frozen ground
        c = cx + side * 34
        x0, x1, z0, z1 = c - w // 2 - 3, c + w // 2 + 3, 18, 18 + l + 6
        over = hall(p, x0, z0, x1, z1, 9, 'arch', 6, colour, HAZE, colour, trim=WHITE_PAINT, ribs=8, lamps=0, foot=1)
        gate(p, x0 + 3, x1 - 3, z1, 9, 'fabric', PANEL, 0.95 if side < 0 else 0.3, 7, None, WHITE_PAINT)
        places(p, FIGHTER, (c,), z0 + 3, p.long - 1)
        for z in (z0 + 8, z0 + 20):
            p.set(c, over(c, z) - 3, z, LAMP)
            p.fill(c, over(c, z) - 2, z, c, over(c, z) - 2, z, girder('y'))
        p.put('hangar/power_cart', c - 8, 0, z0 + 8, 90)
        p.put('hangar/tool_chest', c + 8, 0, z0 + 6, 90)
        a, b = sorted((c - side * (w // 2 + 3), cx + side * 11))       # a tube to the dome
        p.room(a, 0, cz - 3, b, 4, cz + 3, WHITE_PAINT, LINO, colour)
        p.fill(a + 2, 2, cz - 3, b - 2, 2, cz - 3, CURTAIN_GLASS)
        p.fill(a + 2, 2, cz + 3, b - 2, 2, cz + 3, CURTAIN_GLASS)
        for x in (a, b):
            p.clear(x, 0, cz - 1, x, 2, cz + 1)
        p.set((a + b) // 2, 4, cz, 'sea_lantern')
    p.tube(cx, cz, 12, 0, 6, WHITE_PAINT, None)                          # the dome
    p.disc(cx, cz, 12, -1, LINO)
    p.dome(cx, cz, 12, 7, WHITE_PAINT)
    for t in range(0, 360, 15):
        x, z = cx + round(12 * math.cos(math.radians(t))), cz + round(12 * math.sin(math.radians(t)))
        if abs(z - cz) > 5:
            for y in (2, 3, 6):
                if p.get(x, y, z) == WHITE_PAINT:
                    p.set(x, y, z, CURTAIN_GLASS)
    for x in (cx - 12, cx - 11, cx + 11, cx + 12):
        p.clear(x, 0, cz - 1, x, 2, cz + 1)
    p.disc(cx, cz, 3, -1, 'gold_block', 2)
    for t in range(0, 360, 60):
        x, z = cx + round(7 * math.cos(math.radians(t + 30))), cz + round(7 * math.sin(math.radians(t + 30)))
        p.put('office/desk_ops' if t % 120 else 'office/bench', x, 0, z, (90 - t - 30 + 180) % 360)
    p.tree(cx, cz, 0, 4)                                               # a garden in the middle
    p.set(cx, -1, cz, GRASS)
    p.room(cx - 7, 0, cz + 11, cx + 7, 5, 72, WHITE_PAINT, LINO, WHITE_PAINT)          # the crew wing
    p.fill(cx - 7, 3, cz + 14, cx - 7, 4, 70, CURTAIN_GLASS)
    p.fill(cx + 7, 3, cz + 14, cx + 7, 4, 70, CURTAIN_GLASS)
    p.clear(cx - 1, 0, cz + 10, cx + 1, 2, cz + 13)
    p.floor(cx - 7, cz + 13, cx + 7, 72, WHITE_PAINT, 6)
    furnish(p, cx - 7, cz + 12, cx + 7, 72, 1)
    p.fill(cx - 1, 0, 72, cx + 1, 2, 72, HAZE)
    p.door(cx, 0, 72, WHITE_DOOR, 'south')
    star(p, cx, 7, 73, 2)
    p.fill(cx - 3, 7, 72, cx + 3, 10, 72, WHITE_PAINT)
    tower(p, cx - 2, 4, cx + 2, 8, 0, 26)
    p.set(cx, 27, 6, RED_LAMP)
    return p


def volcano_hangar(base):
    """Three interceptors behind walls of black rock, under a steep snow roof that slides its load off, with a covered way for the crews along the front. After Yelizovo, Kamchatka."""
    w, l = air_plot(MIG31)
    p = lot(base, 3 * w + 33, l + 45)
    p.floor(0, 0, p.wide - 1, p.long - 1, 'snow_block')
    rock = 'polished_blackstone_bricks'
    x0, x1, z0, z1 = 12, 12 + 3 * w + 7, 9, 9 + l + 5
    c = (x0 + x1) // 2
    p.floor(8, z1 + 1, p.wide - 9, p.long - 1, CONCRETE)
    over = hall(p, x0, z0, x1, z1, 10, 'long', 14, rock, CONCRETE, BLUE_PAINT, trim=ORANGE_PAINT, ribs=8, lamps=0)
    snow(p, over, x0 + 1, (z0 + z1) // 2 - 6, x1 - 1, (z0 + z1) // 2 + 6)
    for k in range(-1, 2):
        m = c + k * (w + 2)
        gate(p, m - w // 2 + 1, m + w // 2 - 1, z1, 9, 'slide', ORANGE_PAINT, (0.9, 0.9, 0.0)[k + 1], 4, None, CONCRETE)
        places(p, MIG31, (m,), z0 + 2, p.long - 1)
        p.words(str(k + 2), m + 0.5, 10.4, z1 + 1.06, 0, 4)
        for z in (z0 + 8, z0 + 20):
            p.set(m, 11, z, LAMP)
            p.fill(m, 12, z, m, over(m, z) - 1, z, 'copper_chain[axis=y]')
        p.put('hangar/power_cart', m - 6, 0, z0 + 6, 0)
        p.put('hangar/missile_rack', m + 6, 0, z0 + 9, 0)
    for x in (x0 - 5, x1 + 5):                                         # rough walls against the wind
        for z in range(z0 - 4, z1 + 9):
            h = 7 - abs(z - (z0 + z1) // 2) // 5 + (z * 7) % 3
            p.fill(x - 1, 0, z, x + 1, max(1, h - 2), z, BLACK if z % 3 else 'blackstone')
            p.fill(x, 0, z, x, max(1, h), z, 'blackstone')
            p.set(x, max(1, h) + 1, z, 'snow[layers=3]')
    for x in range(x0, x1 + 1):                                        # snow heaped behind
        for z in range(z0 - 6, z0):
            h = z - z0 + 6 - (x * 5) % 3
            if h > 0:
                p.fill(x, 0, z, x, h - 1, z, 'snow_block')
    for x in (4, p.wide - 5):                                          # firs
        for z in (z0 + 4, z0 + 16, z0 + 28):
            for y, r in ((2, 2), (3, 2), (4, 1), (5, 1), (6, 0)):
                p.disc(x, z, r, y, 'spruce_leaves[persistent=true]') if r else p.set(x, y, z, 'spruce_leaves[persistent=true]')
            p.fill(x, 0, z, x, 4, z, 'spruce_log[axis=y]')
    return p


def radar_plane_hall(base):
    """57 × 53 clear for a flying radar: the roof opens up into a round glass drum over the dish on its back. Our own design for the A-50."""
    w, l = air_plot('Airborne radar')
    p = lot(base, w + 41, l + 37)
    apron(p)
    x0, x1, z0, z1 = 5, 5 + w + 1, 7, 7 + l + 4
    c, cz = (x0 + x1) // 2, z0 + 26

    def drum(x, z):
        d = math.hypot(x - c, z - cz)
        return 9 - d * 0.12 if d < 13.5 else 0
    hall(p, x0, z0, x1, z1, 14, wall=LIGHT_GRAY, base=NAVY, top=HAZE, floor=EPOXY, trim=NAVY, ribs=13, shape=drum, band=HANGAR_GLASS, band_y=(7, 10), lamps=0)
    for x in range(c - 15, c + 16):
        for z in range(cz - 15, cz + 16):
            d = math.hypot(x - c, z - cz)
            if d < 13.5:
                for y in range(16, 21):
                    if p.get(x, y, z) == HAZE and max(math.hypot(x + dx - c, z + dz - cz) for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1))) >= 13.5:
                        p.set(x, y, z, CURTAIN_GLASS if y != 18 else NAVY)
    for x, z in ((c - 18, z0 + 9), (c + 18, z0 + 9), (c - 18, z0 + 44), (c + 18, z0 + 44), (c, cz), (c - 8, cz), (c + 8, cz)):
        y = 14 if abs(x - c) == 18 else 22
        while p.get(x, y + 1, z) == 'air' and y < 30:
            y += 1
        p.set(x, y, z, LAMP)
    gate(p, x0 + 3, x1 - 3, z1, 13, 'slide', HAZE, 0.75, 8, HANGAR_GLASS, NAVY)
    tail_slot(p, c, z1, 13, 15, 4, NAVY)
    places(p, 'Airborne radar', (c,), z0 + 2, p.long - 1)
    gear(p, x0, x1, z0, z1)
    shops(p, x1, z0 + 6, p.wide - 6, z1 - 6, 4, LIGHT_GRAY, NAVY)
    link(p, x1, z0 + 24, 'west')
    furnish(p, x1, z0 + 6, p.wide - 6, z1 - 6, 4)
    return p


def flying_boat_hall(base):
    """A hall of 47 × 45 on the water's edge for amphibious jets, with a ramp into the sea and a slipway trolley. After the Beriev works at Taganrog."""
    w, l = air_plot('Amphibian')
    p = lot(base, w + 27, l + 63)
    p.floor(0, 0, p.wide - 1, p.long - 1, CONCRETE)
    x0, x1, z0, z1 = 6, 6 + w + 5, 6, 6 + l + 5
    c = (x0 + x1) // 2
    hall(p, x0, z0, x1, z1, 12, 'butterfly', 6, WHITE, BLUE_PAINT, BLUE_PAINT, trim=BLUE_PAINT, ribs=8, band=CURTAIN_GLASS, band_y=(6, 9), gap=5)
    gate(p, x0 + 3, x1 - 3, z1, 11, 'glass', BLUE_PAINT, 0.72, 7, HANGAR_GLASS, WHITE)
    places(p, 'Amphibian', (c,), z0 + 3, z1 + 14, line=False)
    gear(p, x0, x1, z0, z1)
    p.fill(c - 2, -1, z0 + 6, c - 2, -1, z1 + 14, girder('z'))
    p.fill(c + 2, -1, z0 + 6, c + 2, -1, z1 + 14, girder('z'))
    wz = z1 + 14                                                       # the ramp and the basin
    half = 21
    for z in range(wz, p.long - 2):
        d = min(5, (z - wz) // 5)
        y = -2 - d
        p.fill(c - half, y, z, c + half, y, z, CONCRETE if z % 4 else PRECAST)
        p.fill(c - half, y - 1, z, c + half, y - 1, z, CONCRETE)
        if d:
            p.fill(c - half, y + 1, z, c + half, -1, z, 'water')
        else:
            p.clear(c - half, -1, z, c + half, -1, z)
        for x in (c - 2, c + 2):
            p.set(x, y, z, girder('z'))
        for x in (c - half - 1, c + half + 1):
            p.fill(x, y - 1, z, x, -1, z, QUAY)
    p.fill(c - half - 1, -8, p.long - 2, c + half + 1, -1, p.long - 2, QUAY)
    for x in (c - half - 1, c + half + 1):
        for z in range(wz + 3, p.long - 2, 6):
            p.set(x, 0, z, BOLLARDS)
        p.set(x, 0, p.long - 3, GREEN_LAMP if x > c else RED_LAMP)
    shops(p, x1, z0 + 4, p.wide - 4, z1 - 3, 2, WHITE, BLUE_PAINT)
    link(p, x1, z0 + 20, 'west')
    furnish(p, x1, z0 + 4, p.wide - 4, z1 - 3, 2)
    return p


def cosmodrome_hall(base):
    """A hall 41 × 83 and 27 high where a rocket and its cargo are joined lying down, with rails out of the door and offices down one side. After the assembly building at Vostochny."""
    p = lot(base, 91, 119)
    apron(p)
    x0, x1, z0, z1 = 6, 48, 8, 92
    c = (x0 + x1) // 2
    hall(p, x0, z0, x1, z1, 27, 'flat', 0, WHITE, PRECAST, LIGHT_GRAY, WHITE, trim=BLUE_PAINT, ribs=12, piers=12, pier=PALE, parapet=True, foot=1)
    for x in range(x0, x1 + 1):                                        # a front in rising blue bars
        for y in range(3, 27):
            if p.get(x, y, z1) == WHITE and (x - x0) % 4 == 1 and y < 27 - abs(x - c) * 0.5:
                p.set(x, y, z1, BLUE_PAINT)
    gate(p, c - 11, c + 11, z1, 21, 'slide', PALE, 0.8, 6, None, BLUE_PAINT)
    for dx in (-3, 3):
        p.fill(c + dx, -1, z0 + 4, c + dx, -1, p.long - 1, girder('z'))
    for z in range(z1 + 1, p.long, 2):
        for dx in (-2, -1, 0, 1, 2):
            p.set(c + dx, -1, z, DOCK_WOOD)
    for z in (z0 + 22, z0 + 56):                                       # cranes
        for zz in (z, z + 4):
            p.fill(x0 + 1, 22, zz, x1 - 1, 22, zz, YELLOW_PAINT)
            p.fill(x0 + 1, 23, zz, x1 - 1, 23, zz, girder('x'))
        p.fill(c - 2, 22, z + 1, c + 2, 23, z + 3, HAZE)
        p.fill(c, 16, z + 2, c, 21, z + 2, 'copper_chain[axis=y]')
        p.set(c, 15, z + 2, HAZARD)
    for s in (-1, 1):                                                  # work platforms along the train
        x = c + s * 9
        for y in (5, 10):
            p.fill(min(x, x + s * 2), y, z0 + 12, max(x, x + s * 2), y, z0 + 64, GRATE)
            p.fill(x, y + 1, z0 + 12, x, y + 1, z0 + 64, YELLOW_RAIL)
        for z in range(z0 + 12, z0 + 65, 13):
            p.fill(x + s * 2, 0, z, x + s * 2, 9, z, girder('y'))
        lx = x + s
        p.fill(lx, 0, z0 + 11, lx, 10, z0 + 11, 'ladder[facing=south]')
        p.fill(lx, 0, z0 + 10, lx, 11, z0 + 10, girder('y'))
    a = x1
    top = shops(p, a, z0 + 10, 72, z1 - 6, 4, PALE, BLUE_PAINT)
    for z in (z0 + 24, z0 + 60):
        link(p, a, z, 'west')
    furnish(p, a, z0 + 10, 72, z1 - 6, 4)
    lawn(p, 76, z0 + 10, 87, z1 - 6, [(81, z, 6) for z in range(z0 + 16, z1 - 8, 11)])
    p.words('КОСМОС', c + 0.5, 23.4, z1 + 1.06, 0, 4)
    del top
    return p


BUILDINGS = [(f.__name__, title, 'russian', f) for f, title in (
    (felon_hall, 'Stealth fighter hall in splinter colours'), (concrete_row, 'Concrete shelters, four arches'), (caponiers, 'Earth pens with roofs and nets'), (light_shelters, 'Light shelters with drone mesh'),
    (foxhound_alert, 'Interceptor alert hangar, two ways out'), (volcano_hangar, 'Interceptor hangar in the snow'), (trefoil_station, 'Arctic station with two hangars'), (air_hall, 'Inflatable hangars'),
    (desert_row, 'Desert shelters, six bays'), (display_team, 'Display team hangar, three shells'), (stealth_drone_den, 'Stealth drone den'), (swan_hall, 'Supersonic bomber hall'), (backfire_docks, 'Swing-wing bomber docks'),
    (bear_dock, 'Naval bomber hall with a cross roof'), (radar_plane_hall, 'Flying radar hall with a glass drum'), (nose_dock, 'Nose dock for transports'), (ruslan_hall, 'Giant transport hall under red frames'),
    (alligator_court, 'Attack helicopter court'), (rescue_hall, 'Rescue helicopter hall with tower'), (giant_rotor_hall, 'Giant helicopter hall'), (presidential_flight, 'Presidential flight, glass hall'),
    (flying_boat_hall, 'Flying boat hall with a sea ramp'), (shell_halls, 'Flight test halls, three shells'), (amur_line, 'Fighter assembly line'), (cosmodrome_hall, 'Rocket assembly hall'))]
