"""Twenty-five modern American hangars: Air Force, Navy, Marines, Army, Coast Guard and space. They stand empty, doors to the south.

The clear floor of each is made of the parking spaces of its aircraft at 1:1 (classes.py), so the real thing fits.
"""
from classes import air_plot
from hangars import YELLOW_X, YELLOW_Z, shop_floor, spot
from halls import WHITE_PAINT, apron, furnish, gate, gear, hall, lawn, link, lot, places, shops, snow, solar, stripes, tail_slot
from plan import *  # noqa: F401,F403
from plan import girder, stair
from yard import BLUE_PAINT, ORANGE_PAINT, RED_PAINT, YELLOW_PAINT, tower

JET, BIG_JET, HELI = 'Jet fighter', 'Large jet fighter', 'Attack helicopter'


def flags(p, xs, z, colours=(RED_PAINT, WHITE_PAINT, BLUE_PAINT), high=9):
    """Flagpoles with a plain three-coloured flag each."""
    for x in xs:
        p.fill(x, 0, z, x, high, z, HANDRAIL)
        for i, paint in enumerate(colours):
            p.fill(x + 1, high - i, z, x + 4, high - i, z, paint)
        p.set(x, high + 1, z, 'gold_block')


def raptor_row(base):
    """Six bays of 17 × 23 under a roof of six gables, each with a curtain door, crew rooms behind. After the stealth fighter hangars in Alaska."""
    w, l = air_plot(JET)
    n, pitch = 6, w + 2
    p = lot(base, n * pitch + 9, 55)
    apron(p)
    x0, x1, z0, z1 = 4, 4 + n * pitch, 13, 13 + l + 3
    over = hall(p, x0, z0, x1, z1, 10, 'gable', 4, TAN, PRECAST, BROWN, trim=BROWN, waves=n, ribs=9, lamps=0)
    for i in range(n):
        c = x0 + 1 + i * pitch + w // 2
        if i:
            p.fill(x0 + i * pitch, 0, z0 + 1, x0 + i * pitch, 10, z1 - 1, TAN)
            p.clear(x0 + i * pitch, 0, z0 + 4, x0 + i * pitch, 3, z0 + 7)
        gate(p, c - w // 2 + 1, c + w // 2 - 1, z1, 9, 'fabric', PANEL, (0.95, 0, 0.7, 0.95, 0, 0.45)[i], 8, None, TAN)
        places(p, JET, (c,), z0 + 2, 54)
        p.words(str(i + 1), c + 0.5, 11.2, z1 + 1.05, 0, 5)
        for z in (z0 + 6, z0 + 18):
            p.set(c, over(c, z) - 4, z, LAMP)
        p.put('hangar/tool_chest', c - 7, 0, z0 + 2, 270)
        p.put('hangar/power_cart', c + 6, 0, z0 + 9, 0)
    shops(p, x0 + 20, 2, x1 - 20, z0, 2, TAN, BROWN, 'north')
    for x in (x0 + 30, x1 - 30):
        p.fill(x - 1, 0, z0, x + 1, 2, z0, TAN)
        p.door(x, 0, z0, FIRE_DOOR, 'south')
    p.fill(0, -1, 51, p.wide - 1, -1, 51, YELLOW_X)
    furnish(p, x0 + 20, 2, x1 - 20, z0, 2)
    return p


def sunport(base):
    """Ten open bays of 17 × 23 in two rows, nose to nose, under tilted roofs of solar panels. After the fighter sunshades of the Arizona desert; the solar roof is our own idea."""
    w, l = air_plot(JET)
    p = lot(base, 5 * (w + 2) + 9, 73)
    apron(p)
    for side, z0 in ((0, 8), (1, 38)):
        z1 = z0 + l + 2
        for x in range(4, p.wide - 4):
            for z in range(z0, z1 + 1):
                t = (z - z0) / (z1 - z0) if side else 1 - (z - z0) / (z1 - z0)
                y = 7 + round(5 * t)
                p.set(x, y, z, WHITE)
                if (z - z0) % 5 < 4 and (x - 4) % 8 < 7 and 0 < x - 4:
                    p.set(x, y + 1, z, NAVY if (x + z) % 2 else ARMOR_GLASS)
        for i in range(6):
            x = 4 + i * (w + 2)
            for z in (z0, (z0 + z1) // 2, z1):
                t = (z - z0) / (z1 - z0) if side else 1 - (z - z0) / (z1 - z0)
                p.fill(x, 0, z, x, 6 + round(5 * t), z, girder('y'))
                p.fill(x - (1 if i else 0), 0, z, x + 1 if i < 5 else x, 0, z, HAZARD)
        for i in range(5):
            c = 4 + i * (w + 2) + 1 + w // 2
            spot(p, JET, c, z0 + 2)
            p.fill(c, -1, 0 if not side else z0 + 2, c, -1, z1 - 1 if not side else 72, YELLOW_Z)
            p.words(str(i + 1 + side * 5), c + 0.5, 5.2, (z1 + 0.6) if side else (z0 - 0.1), 0 if side else 180, 4)
            for z in (z0 + 7, z0 + 18):
                t = (z - z0) / (z1 - z0) if side else 1 - (z - z0) / (z1 - z0)
                p.set(c, 6 + round(5 * t), z, LAMP)
            p.put('hangar/power_cart', c + 6, 0, z0 + 12, 0)
            p.put('hangar/chock', c - 3, 0, z0 + 14, 0)
    p.fill(4, 0, 35, p.wide - 5, 2, 36, PRECAST)  # a wall between the two rows
    for x in range(12, p.wide - 8, 16):
        p.clear(x, 0, 35, x + 2, 2, 36)
        p.put('base/toilet' if x == 12 else 'cargo/drums_pallet', x + 7, 0, 33, 0) if x < 80 else None
    return p


def raider_shelters(base):
    """Two shelters of 59 × 27 for flying-wing bombers: steel legs and a peaked roof, open at both ends. After the ones built at Ellsworth, South Dakota."""
    w, l = air_plot('Flying-wing bomber')
    p = lot(base, 2 * w + 25, 61)
    apron(p)
    p.floor(0, 47, p.wide - 1, 60, ASPHALT)
    for i in range(2):
        x0 = 6 + i * (w + 12)
        x1, z0, z1, c = x0 + w + 1, 13, 13 + l + 3, x0 + (w + 1) // 2
        for x in range(x0 - 1, x1 + 2):
            t = min(1, abs(x - c) / (w / 2 + 1))
            y = 9 + round(9 * (1 - t))
            for z in range(z0 - 1, z1 + 2):
                p.set(x, y, z, LIGHT_GRAY if (x - x0) % 6 else HAZE)
                if t > 0.92:
                    p.fill(x, 4, z, x, y, z, LIGHT_GRAY)
        for z in range(z0, z1 + 1, 6):                                 # portal frames
            for x in range(x0, x1 + 1):
                y = 9 + round(9 * (1 - min(1, abs(x - c) / (w / 2 + 1))))
                p.set(x, y - 1, z, girder('x'))
                p.set(x, y - 2, z, LATTICE) if abs(x - c) < w // 2 - 1 else None
            for x in (x0, x1):
                p.fill(x, 0, z, x, 8, z, girder('y'))
                p.fill(x - 1, 0, z, x + 1, 0, z, PRECAST)
        for z in (z0 + 6, z0 + 18):
            for dx in (-18, 0, 18):
                p.set(c + dx, 9 + round(9 * (1 - abs(dx) / (w / 2 + 1))) - 3, z, LAMP)
        places(p, 'Flying-wing bomber', (c,), z0 + 2, 60)
        p.fill(c, -1, 0, c, -1, z0 + 2, YELLOW_Z)
        p.words(f'SHELTER {i + 1}', c + 0.5, 15.2, z1 + 2.05, 0, 3, 'black')
        for x, s in ((x0 + 3, 90), (x1 - 3, 270)):
            p.put('hangar/power_cart', x, 0, z1 - 3, s)
            p.put('base/light_tower', x, 0, z1 + 5, 0)
    p.fill(0, -1, 53, p.wide - 1, -1, 53, YELLOW_X)
    return p


def spirit_docks(base):
    """Two docks of 59 × 27 under rounded white roofs, with the squadron's offices between them. After the bomber docks at Whiteman, Missouri."""
    w, l = air_plot('Flying-wing bomber')
    p = lot(base, 2 * w + 31, 67)
    apron(p)
    z0, z1 = 12, 12 + l + 5
    for i, x0 in enumerate((3, 3 + w + 25 - 1)):
        x1 = x0 + w + 1
        c = (x0 + x1) // 2
        hall(p, x0, z0, x1, z1, 9, 'arch', 9, PANEL, HAZE, WHITE, trim=NAVY, ribs=8, sky=0, band=HANGAR_GLASS, band_y=(4, 5))
        gate(p, x0 + 2, x1 - 2, z1, 10, 'slide', HAZE, 0.72, 8, HANGAR_GLASS, NAVY)
        places(p, 'Flying-wing bomber', (c,), z0 + 3, 66)
        p.words(f'DOCK {i + 1}', c + 0.5, 12.6, z1 + 1.06, 0, 4, 'black')
        gear(p, x0, x1, z0, z1)
    a, b = 3 + w + 1, 3 + w + 24
    shops(p, a, z0 + 4, b, z1 - 2, 3, PANEL, NAVY)
    link(p, a, z0 + 18, 'west')
    link(p, b, z0 + 18, 'east')
    lawn(p, a + 1, z1 + 4, b - 1, z1 + 10, ((a + 5, z1 + 7), (b - 5, z1 + 7)))
    p.floor((a + b) // 2 - 1, z1 - 1, (a + b) // 2 + 1, 66, PRECAST)
    flags(p, ((a + b) // 2 - 5,), z1 + 3)
    p.fill(0, -1, 62, p.wide - 1, -1, 62, YELLOW_X)
    furnish(p, a, z0 + 4, b, z1 - 2, 3)
    return p


def stealth_paint(base):
    """Two sealed bays of 59 × 27 where a stealth bomber gets its skin back, with a wall of chimneys behind. After the coating shop at Ellsworth, South Dakota."""
    w, l = air_plot('Flying-wing bomber')
    p = lot(base, 2 * w + 17, 71)
    apron(p)
    z0, z1, x0, x1 = 18, 18 + l + 5, 5, 5 + 2 * w + 6
    m = (x0 + x1) // 2
    hall(p, x0, z0, x1, z1, 14, 'flat', 0, WHITE, PRECAST, DECK_GRAY, WHITE, trim=ORANGE_PAINT, parapet=True, ribs=8, lamps=0, foot=1)
    p.fill(m - 1, 0, z0 + 1, m + 1, 14, z1 - 1, WHITE)
    for i, c in enumerate((x0 + 2 + w // 2, x1 - 2 - w // 2)):
        gate(p, c - w // 2 + 1, c + w // 2 - 1, z1, 11, 'fabric', PANEL, (0.95, 0.35)[i], 9, None, HAZE)
        places(p, 'Flying-wing bomber', (c,), z0 + 3, 70)
        for z in range(z0 + 3, z1 - 1, 4):                             # a bright ceiling and floor grates, for even paint
            for x in range(c - 24, c + 25, 6):
                p.set(x, 12 if p.get(x, 12, z) == 'air' else 11, z, PANEL_LAMP if p.get(x, 13, z) != 'air' else 'air')
            p.fill(c - 26, -1, z, c + 26, -1, z, SAFETY_GRATE) if z % 8 == 5 else None
        p.words(('COATING', 'CURING')[i], c + 0.5, 12.4, z1 + 1.06, 0, 3, 'black')
        for k in range(5):                                             # the chimneys
            x = c - 22 + k * 11
            p.tube(x, z0 - 5, 3, 0, 21, LIGHT_GRAY, None)
            p.tube(x, z0 - 5, 3, 19, 20, ORANGE_PAINT, None)
            p.fill(x - 1, 9, z0 - 3, x + 1, 11, z0 - 1, HAZE)
    p.room(x0 + 2, 0, 5, x1 - 2, 6, z0 - 9, HAZE, PLATE, DECK_GRAY)    # fans
    for x in range(x0 + 5, x1 - 5, 7):
        p.fill(x, 2, 5, x + 3, 4, 5, LOUVERS)
    p.door(m, 0, 5, FIRE_DOOR, 'north')
    p.fill(m - 1, 0, z1, m + 1, 3, z1, WHITE)
    p.fill(m, 0, z1 - 4, m, 2, z1 - 1, 'air')
    p.door(m, 0, z1, SECURITY_DOOR, 'south')
    for x in (m - 2, m + 2):
        p.clear(min(x, m), 0, z1 - 3, max(x, m), 1, z1 - 3)
    return p


def presidential(base):
    """A white hangar of 73 × 71 clear for the president's jet, with a glass reception hall and a guard of flags. After the one at Andrews, Maryland."""
    p = lot(base, 107, 107)
    apron(p)
    x0, x1, z0, z1 = 8, 82, 8, 80
    c = 45
    hall(p, x0, z0, x1, z1, 22, 'bow', 5, WHITE, WHITE, LIGHT_GRAY, WHITE, trim='gold_block', ribs=10, band=CURTAIN_GLASS, band_y=(17, 19), gap=6)
    stripes(p, x0, z0, x1, z1, 7, BLUE_PAINT, BLUE_PAINT, 'gold_block', 'light_blue_concrete')
    gate(p, x0 + 3, x1 - 3, z1, 19, 'slide', WHITE, 0.7, 9, HANGAR_GLASS, NAVY)
    places(p, 'Heavy transport', (c,), z0 + 7, 106)
    gear(p, x0, x1, z0, z1)
    p.words('UNITED STATES OF AMERICA', c + 0.5, 20.3, z1 + 1.06, 0, 6, 'blue')
    a, b = 82, 101                                                     # the reception: glass from the ground to the roof
    p.room(a, 0, 44, b, 9, 76, CURTAIN_GLASS, TILE, WHITE)
    for z in range(44, 77, 8):
        for x in (a, b):
            p.fill(x, 0, z, x, 9, z, WHITE)
    for x in range(a, b + 1, 6):
        p.fill(x, 0, 76, x, 9, 76, WHITE)
        p.fill(x, 0, 44, x, 9, 44, WHITE)
    p.frame(a - 0, 44, b, 76, 11, 'gold_block')
    p.floor(90, 46, 92, 92, RED_PAINT)                                 # the red carpet
    p.fill(88, 0, 76, 94, 4, 76, WHITE)
    p.clear(90, 0, 76, 92, 2, 76)
    p.fill(a, 0, 56, a, 4, 60, WHITE)
    p.clear(a, 0, 57, a, 2, 59)
    for z in (50, 58, 66, 73):
        p.set(91, 9, z, 'sea_lantern')
        p.put('office/bench', 97, 0, z, 90)
    p.put('office/lectern_flag', 91, 0, 48, 0)
    lawn(p, 84, 80, 88, 96, ((86, 84), (86, 92)))
    lawn(p, 94, 80, 101, 96, ((98, 84), (98, 92)))
    flags(p, (85, 88, 95, 98), 98)
    p.fill(0, -1, 100, 106, -1, 100, YELLOW_X)
    return p


def globemaster(base):
    """57 × 59 clear under one low arch, with a slot in the front for the tail and docks along the walls. After the heavy transport hangars at Charleston, South Carolina."""
    w, l = air_plot('Heavy transport')
    p = lot(base, w + 26, l + 31)
    apron(p)
    x0, x1, z0, z1 = 12, 12 + w + 1, 6, 6 + l + 3
    c = (x0 + x1) // 2
    over = hall(p, x0, z0, x1, z1, 14, 'bow', 7, PANEL, HULL_RED, HAZE, trim=NAVY, ribs=10, piers=10, sky=20)
    gate(p, x0 + 3, x1 - 3, z1, 13, 'slide', LIGHT_GRAY, 0.74, 8, HANGAR_GLASS, NAVY)
    tail_slot(p, c, z1, 13, 19, 3, NAVY)
    places(p, 'Heavy transport', (c,), z0 + 3, p.long - 1)
    p.words('AIRLIFT WING', c - 17, 15.2, z1 + 1.06, 0, 4, 'white')
    for x, s in ((x0 + 6, 1), (x1 - 6, -1)):                           # rolling docks that close round the wings
        for y in (5, 9):
            p.fill(x - 2, y, z0 + 22, x + 2, y, z0 + 38, GRATE)
            p.fill(x + s * 2, y + 1, z0 + 22, x + s * 2, y + 1, z0 + 38, YELLOW_RAIL)
        for z in range(z0 + 22, z0 + 39, 8):
            p.fill(x - 2, 0, z, x - 2, 8, z, girder('y'))
            p.fill(x + 2, 0, z, x + 2, 8, z, girder('y'))
        for i in range(10):
            zz = z0 + 21 - (9 - i)
            p.fill(x - 1, i, zz, x + 1, i, zz, stair(PLATE, 'south'))
            p.clear(x - 1, i + 1, zz, x + 1, i + 3, zz)
        p.clear(x - 2, 6, z0 + 22, x + 2, 8, z0 + 22)
        p.fill(x, 6, z0 + 38, x, 9, z0 + 38, girder('y'))
        p.fill(x, 6, z0 + 37, x, 9, z0 + 37, 'ladder[facing=north]')
    shop_floor(p, x0 + 2, z0 + 44, z1 - 3, 1)
    for a, b, d in ((2, x0, 'west'), (x1, p.wide - 3, 'east')):        # brick shops along both sides
        p.room(a, 0, z0 + 6, b, 5, z1 - 6, HULL_RED, LINO, DECK_GRAY)
        side = a if d == 'west' else b
        for z in range(z0 + 9, z1 - 10, 6):
            p.fill(side, 2, z, side, 3, z + 3, CURTAIN_GLASS)
            p.set((a + b) // 2, 5, z + 1, 'sea_lantern')
        p.door(side, 0, z0 + 32, OFFICE_DOOR, d)
        far = side + (1 if d == 'west' else -1)
        for k, z in enumerate(range(z0 + 9, z1 - 9, 5)):
            if abs(z - z0 - 32) < 3:
                continue
            if k % 2:
                p.fill(far, 0, z, far, 0, z + 2, 'smithing_table')
            else:
                p.put(('hangar/tool_chest', 'cargo/pallet_boxes', 'hangar/engine_stand', 'cargo/drums_olive')[k // 2 % 4], far + (1 if d == 'west' else -1), 0, z + 1, 270 if d == 'west' else 90)
        wall = x0 if d == 'west' else x1
        p.fill(wall, 0, z0 + 31, wall, 3, z0 + 33, HULL_RED)
        p.door(wall, 0, z0 + 32, FIRE_DOOR, 'east' if d == 'west' else 'west')
    del over
    return p


def galaxy_canopy(base):
    """A canopy of 79 × 75 hung on cables from four masts, open in front, for the largest transports. After the cable-stayed hangars of the jet age."""
    w, l = air_plot('Giant transport')
    p = lot(base, w + 18, l + 26)
    apron(p)
    x0, x1, z0, z1 = 8, 8 + w + 1, 8, 8 + l + 3
    c, high = (x0 + x1) // 2, 23
    p.floor(x0, z0, x1, z1, EPOXY)
    for z in range(z0, z1 + 1):                                        # a flat roof that thins toward the front
        y = high + round(3 * (z - z0) / (z1 - z0))
        p.fill(x0, y, z, x1, y, z, WHITE if (z - z0) % 12 else HAZE)
        if (z - z0) % 12 == 6:
            for x in range(x0 + 1, x1):
                p.set(x, y - 1, z, girder('x'))
                p.set(x, y - 2, z, LATTICE)
                p.set(x, y - 3, z, girder('x'))
            for x in range(c - 30, c + 31, 15):
                p.set(x, y - 4, z, LAMP)
    p.fill(x0, high + 3, z1, x1, high + 4, z1, NAVY)
    p.fill(x0, high, z0, x1, high + 1, z0, NAVY)
    for x in (x0, x1):                                                 # side walls half way, and a wall behind
        p.fill(x, 0, z0, x, high, z0 + 52, CORRUGATED)
        p.fill(x, 0, z0, x, 2, z0 + 52, PRECAST)
        p.fill(x, 10, z0 + 4, x, 14, z0 + 48, HANGAR_GLASS)
        for z in range(z0 + 4, z0 + 50, 11):
            p.fill(x, 0, z, x, high, z, girder('y'))
    p.fill(x0, 0, z0, x1, high, z0, CORRUGATED)
    p.fill(x0, 0, z0, x1, 2, z0, PRECAST)
    for x in range(x0 + 5, x1 - 5, 10):
        p.fill(x, 10, z0, x + 6, 14, z0, HANGAR_GLASS)
    for x in (x0 + 9, c - 13, c + 13, x1 - 9):                         # masts behind, cables to the front and to the ground
        p.fill(x - 1, 0, z0 - 3, x + 1, 43, z0 - 1, ORANGE_PAINT)
        p.fill(x, 44, z0 - 2, x, 45, z0 - 2, RED_LAMP)
        for far, y1 in ((56, high + 4), (34, high + 2)):
            for k in range(0, far + 1):
                y = 43 - round((43 - y1) * k / far) - (0 if far > 40 else 4 - round(4 * k / far))
                p.set(x, y, z0 + k, girder('z') if k % 6 else HAZARD)
        for k in range(1, 6):
            p.fill(x, 43 - k * 8, z0 - 3 - k, x, 43 - k * 8 + 8, z0 - 3 - k, girder('y')) if z0 - 3 - k >= 0 else None
        p.fill(x, 0, 0, x, 2, 1, PRECAST)
    places(p, 'Giant transport', (c,), z0 + 3, p.long - 1)
    gear(p, x0, x1, z0, z0 + 50)
    p.words('HEAVY LIFT', c + 0.5, high + 3.0, z1 + 1.06, 0, 6)
    p.fill(c - 1, 0, z0, c + 1, 3, z0, PRECAST)
    p.door(c, 0, z0, FIRE_DOOR, 'north')
    return p


def tanker_pair(base):
    """Two bays of 53 × 57 side by side, one step higher than the other, with a parts tower between. After the tanker hangars at McConnell, Kansas."""
    w, l = air_plot('Tanker')
    p = lot(base, 2 * w + 23, l + 27)
    apron(p)
    z0, z1 = 6, 6 + l + 3
    for i, (x0, high) in enumerate(((3, 17), (3 + w + 16 - 1, 20))):
        x1 = x0 + w + 1
        c = (x0 + x1) // 2
        hall(p, x0, z0, x1, z1, high, 'south', 4, LIGHT_GRAY if i else CORRUGATED, HULL_RED, DECK_GRAY, trim=NAVY, ribs=10, band=HANGAR_GLASS, band_y=(6, 9), gap=6)
        gate(p, x0 + 3, x1 - 3, z1, high - 2, 'fabric', PANEL, (0.95, 0.4)[i], 9, None, NAVY)
        places(p, 'Tanker', (c,), z0 + 2, p.long - 1)
        gear(p, x0, x1, z0, z1)
        p.words(f'BAY {i + 1}', c + 0.5, high + 0.8, z1 + 1.06, 0, 4)
    a, b = 3 + w + 1, 3 + w + 15
    top = shops(p, a, z0 + 6, b, z1 - 6, 6, HULL_RED, NAVY)
    link(p, a, z0 + 30, 'west')
    link(p, b, z0 + 30, 'east')
    p.words('REFUEL', (a + b) / 2 + 0.5, top - 2.6, z1 - 4.94, 0, 5)
    lawn(p, a + 1, z1 - 3, a + 4, z1 + 4, ((a + 3, z1),))
    lawn(p, b - 4, z1 - 3, b - 1, z1 + 4, ((b - 3, z1),))
    furnish(p, a, z0 + 6, b, z1 - 6, 6)
    return p


def navy_spine(base):
    """Two halls for four jets each on either side of a spine of offices three floors high. After the strike fighter hangars at Lemoore, California."""
    w, l = air_plot(JET)
    p = lot(base, 4 * w + 37, 2 * l + 29)
    apron(p)
    z0, z1 = 8, 8 + 2 * l + 5
    for i, x0 in enumerate((3, 3 + 2 * w + 26)):
        x1 = x0 + 2 * w + 4
        c = (x0 + x1) // 2
        hall(p, x0, z0, x1, z1, 11, 'north', 5, CORRUGATED, PRECAST, HAZE, trim=NAVY, ribs=9, sky=12, waves=2)
        for z, out in ((z1, 1),):
            gate(p, x0 + 2, x1 - 2, z, 10, 'slide', HAZE, 0.7, 6, HANGAR_GLASS, NAVY)
        for k in (-1, 1):
            places(p, JET, (c + k * (w // 2 + 1),), z0 + 2, z0 + 3, line=False)
            places(p, JET, (c + k * (w // 2 + 1),), z0 + 4 + l, p.long - 1)
        gear(p, x0, x1, z0, z1)
        p.words(('VFA', 'STRIKE')[i], c + 0.5, 12.4, z1 + 1.06, 0, 5)
        del out
    a, b = 3 + 2 * w + 4, 3 + 2 * w + 26
    top = shops(p, a, z0 + 2, b, z1 + 3, 3, NAVY, WHITE)
    link(p, a, z0 + 24, 'west')
    link(p, b, z0 + 24, 'east')
    tower(p, a + 9, z0 + 6, a + 13, z0 + 10, top + 1, top + 14)        # a mast with a lookout
    p.fill(a + 8, top + 15, z0 + 5, a + 14, top + 15, z0 + 11, PLATE)
    p.set(a + 11, top + 16, z0 + 8, RED_LAMP)
    p.put('base/statue_anchor', (a + b) // 2, 0, z1 + 9, 0)
    furnish(p, a, z0 + 2, b, z1 + 3, 3)
    return p


def jumpjet_hangar(base):
    """53 × 31 clear for three jets that land straight down, with a pad of steel mat in front and hot-air vents in the roof. After the Marine Corps hangars at Cherry Point, North Carolina."""
    w, l = air_plot(JET)
    p = lot(base, 3 * w + 27, 97)
    apron(p)
    x0, x1, z0, z1 = 5, 5 + 3 * w + 5, 6, 6 + l + 9
    c = (x0 + x1) // 2
    over = hall(p, x0, z0, x1, z1, 11, 'butterfly', 5, TAN, HULL_RED, FOREST, trim=HULL_RED, ribs=8, band=HANGAR_GLASS, band_y=(5, 7))
    gate(p, x0 + 3, x1 - 3, z1, 10, 'slide', FOREST, 0.75, 7, HANGAR_GLASS, HULL_RED)
    places(p, JET, (c - w - 1, c, c + w + 1), z0 + 5, p.long - 1, line=False)
    for x in (c - w - 1, c, c + w + 1):
        for z in (z0 + 12, z0 + 22):                                   # vents
            y = over(x, z)
            p.walls(x - 2, y + 1, z - 2, x + 2, y + 2, z + 2, LOUVERS)
            p.fill(x - 2, y + 3, z - 2, x + 2, y + 3, z + 2, HAZE)
    gear(p, x0, x1, z0, z1)
    shops(p, x1, z0 + 3, p.wide - 3, z1 - 2, 2, HULL_RED, TAN)
    link(p, x1, z0 + 16, 'west')
    pz = 70                                                            # the pad
    p.floor(c - 17, pz - 17, c + 17, pz + 17, MAT)
    p.frame(c - 17, pz - 17, c + 17, pz + 17, -1, YELLOW_PAINT)
    p.disc(c, pz, 13, -1, WHITE, 12)
    p.disc(c, pz, 7, -1, YELLOW_PAINT, 6)
    p.fill(c - 1, -1, pz - 1, c + 1, -1, pz + 1, WHITE)
    for x, z in ((c - 19, pz - 19), (c + 19, pz - 19), (c - 19, pz + 19), (c + 19, pz + 19)):
        p.set(x, 0, z, GREEN_LAMP)
    p.words('MARINES', c + 0.5, 11.2, z1 + 1.06, 0, 5, 'yellow')
    p.put('airfield/windsock', p.wide - 8, 0, 60, 0)
    p.put('hangar/fire_truck', p.wide - 8, 0, 76, 0)
    furnish(p, x1, z0 + 3, p.wide - 3, z1 - 2, 2)
    return p


def triton_hangar(base):
    """45 × 47 clear for two long-winged drones, low and wide, with the control rooms next door. After the Navy's drone hangar at Mayport, Florida."""
    w, l = air_plot('Large drone')
    p = lot(base, w + 33, 2 * l + 31)
    apron(p)
    x0, x1, z0, z1 = 4, 4 + w + 1, 6, 6 + 2 * l + 5
    c = (x0 + x1) // 2
    over = hall(p, x0, z0, x1, z1, 8, 'east', 5, 'light_gray_concrete', PRECAST, WHITE, trim=BLUE_PAINT, ribs=9, sky=0, band=CURTAIN_GLASS, band_y=(3, 5), gap=8)
    gate(p, x0 + 2, x1 - 2, z1, 8, 'fabric', 'light_blue_concrete', 0.95, 11, None, BLUE_PAINT)
    solar(p, over, x0 + 3, z0 + 3, x1 - 3, z1 - 3)
    places(p, 'Large drone', (c,), z0 + 2, z0 + 3, line=False)
    places(p, 'Large drone', (c,), z0 + 4 + l, p.long - 1)
    gear(p, x0, x1, z0, z1)
    top = shops(p, x1, z0 + 2, p.wide - 5, z1 - 4, 3, 'light_gray_concrete', BLUE_PAINT)
    link(p, x1, z0 + 20, 'west')
    for x, z in ((x1 + 8, z0 + 10), (x1 + 18, z0 + 22)):               # radomes on the roof
        p.tube(x, z, 3, top + 1, top + 2, PRECAST, None)
        p.dome(x, z, 4, top + 3, WHITE)
    p.put('office/desk_ops', x1 + 7, 0, z0 + 20, 90)
    p.put('office/desk_ops', x1 + 7, 0, z0 + 25, 90)
    p.words('UNMANNED PATROL', c + 0.5, 8.0, z1 + 1.06, 0, 3)
    furnish(p, x1, z0 + 2, p.wide - 5, z1 - 4, 3)
    return p


def reaper_row(base):
    """Six tan shelters of 25 × 17 for attack drones, with the pilots' cabins in containers beside them. After Creech, Nevada."""
    w, l = air_plot('Drone')
    p = lot(base, 3 * (w + 6) + 7, 87)
    p.floor(0, 0, p.wide - 1, 86, 'sand')
    p.floor(0, 30, p.wide - 1, 47, CONCRETE)
    p.floor(0, 72, p.wide - 1, 86, CONCRETE)
    for i in range(6):
        x0, z0 = 4 + i % 3 * (w + 6), 6 + i // 3 * 43
        x1, z1 = x0 + w + 1, z0 + l + 4
        c = (x0 + x1) // 2
        hall(p, x0, z0, x1, z1, 5, 'arch', 4, TAN, PRECAST, TAN, SHOP_FLOOR, trim=BROWN, ribs=7, lamps=9)
        gate(p, x0 + 1, x1 - 1, z1, 5, 'roll' if i % 2 else 'stack', TAN, 1.0 if i != 3 else 0.2, 11, None, BROWN)
        places(p, 'Drone', (c,), z0 + 2, z1 + 9)
        p.words(str(i + 1), c + 0.5, 6.0, z1 + 1.06, 0, 4, 'black')
        p.put('hangar/bomb_cart', x0 + 3, 0, z0 + 4, 0)
    for i, x in enumerate((8, 20, 46, 58, 72)):                        # cabins, dishes and generators
        p.room(x, 0, 34, x + 8, 3, 37, WHITE if i % 2 else TAN, LINO, HAZE)
        p.door(x + 4, 0, 37, SECURITY_DOOR, 'south')
        p.fill(x + 1, 1, 37, x + 2, 2, 37, CURTAIN_GLASS)
        p.put('office/desk_ops', x + 2, 0, 35, 180)
        p.put('cargo/generator', x + 10, 0, 36, 0) if x < 70 else None
    p.fill(0, -1, 82, p.wide - 1, -1, 82, YELLOW_X)
    p.put('airfield/windsock', p.wide - 5, 0, 30, 0)
    return p


def chinook_barn(base):
    """Two aisles of 25 × 67 for four heavy helicopters, brick below and glass above, with travelling cranes. After the Army's aviation hangars at Fort Campbell, Kentucky."""
    w, l = air_plot('Heavy helicopter')
    p = lot(base, 2 * w + 29, 2 * l + 23)
    apron(p)
    z0, z1 = 5, 5 + 2 * l + 5
    for i, x0 in enumerate((4, 4 + w + 5)):
        x1 = x0 + w + 5
        c = (x0 + x1) // 2
        hall(p, x0, z0, x1, z1, 13, 'gable', 5, HULL_RED, PRECAST, GREEN_ROOF, SHOP_FLOOR, trim=WHITE, ribs=9, band=HANGAR_GLASS, band_y=(8, 11), gap=6, lamps=11)
        gate(p, x0 + 3, x1 - 3, z1, 10, 'slide', FOREST, 0.7, 5, HANGAR_GLASS, WHITE)
        for k in range(2):
            places(p, 'Heavy helicopter', (c,), z0 + 2 + k * (l + 1), p.long - 1 if k else z0 + 6)
        for x in (x0 + 1, x1 - 1):
            p.fill(x, 10, z0 + 1, x, 10, z1 - 1, girder('z'))
        zz = z0 + 18 + i * 30                                          # its crane
        p.fill(x0 + 1, 11, zz, x1 - 1, 11, zz, YELLOW_PAINT)
        p.fill(x0 + 1, 11, zz + 3, x1 - 1, 11, zz + 3, YELLOW_PAINT)
        p.fill(c - 1, 11, zz + 1, c + 1, 11, zz + 2, HAZE)
        p.fill(c, 7, zz + 1, c, 10, zz + 1, 'copper_chain[axis=y]')
        p.set(c, 6, zz + 1, HAZARD)
        p.words(('ALPHA', 'BRAVO')[i], c + 0.5, 12.0, z1 + 1.06, 0, 4)
    p.fill(4 + w + 5, 0, z0 + 1, 4 + w + 5, 9, z1 - 1, 'air')          # the aisles are open to each other
    for z in range(z0 + 6, z1 - 1, 9):
        p.fill(4 + w + 5, 0, z, 4 + w + 5, 13, z, girder('y'))
        p.fill(4 + w + 5, 0, z, 4 + w + 5, 1, z, HAZARD)
    a = 4 + 2 * w + 10
    shops(p, a, z0 + 6, p.wide - 3, z1 - 6, 2, HULL_RED, WHITE)
    link(p, a, z0 + 30, 'west')
    shop_floor(p, 6, z0 + 5, z1 - 4, 1)
    furnish(p, a, z0 + 6, p.wide - 3, z1 - 6, 2)
    return p


def apache_line(base):
    """Eight bays of 19 × 21 for attack helicopters behind shutters, each with a shade of tilted steel in front. After the desert flight lines of Fort Bliss, Texas."""
    w, l = air_plot(HELI)
    n, pitch = 8, w + 2
    p = lot(base, n * pitch + 9, 73)
    p.floor(0, 0, p.wide - 1, 72, CONCRETE)
    x0, x1, z0, z1 = 4, 4 + n * pitch, 8, 8 + l + 3
    hall(p, x0, z0, x1, z1, 8, 'north', 4, STUCCO, BROWN, WHITE, SHOP_FLOOR, trim=BROWN, ribs=8, lamps=0)
    for i in range(n):
        c = x0 + 1 + i * pitch + w // 2
        if i:
            p.fill(x0 + i * pitch, 0, z0 + 1, x0 + i * pitch, 8, z1 - 1, STUCCO)
            p.clear(x0 + i * pitch, 0, z0 + 3, x0 + i * pitch, 3, z0 + 5)
        gate(p, c - w // 2 + 1, c + w // 2 - 1, z1, 7, 'roll', BROWN, 1.0 if i % 3 else 0.0, w, HANGAR_GLASS, STUCCO)
        places(p, HELI, (c,), z0 + 2, z1 + 1)
        p.set(c, 7, z0 + 7, LAMP) if p.get(c, 8, z0 + 7) != 'air' else p.set(c, 9, z0 + 7, LAMP)
        p.words(str(i + 1), c + 0.5, 8.0, z1 + 1.06, 0, 4, 'black')
        p.put('hangar/missile_rack', c + 7, 0, z0 + 8, 0)
        for z in range(z1 + 8, z1 + 31):                               # the shade in front
            y = 6 + round((z - z1 - 8) * 3 / 22)
            p.fill(c - 9, y, z, c + 9, y, z, TAN if (z - z1) % 6 else HAZE)
        for x in (c - 9, c + 9):
            for z in (z1 + 8, z1 + 19, z1 + 30):
                p.fill(x, 0, z, x, 5 + round((z - z1 - 8) * 3 / 22), z, girder('y'))
        spot(p, HELI, c, z1 + 9)
        p.put('hangar/chock', c + 3, 0, z1 + 18, 0)
    for x in range(8, p.wide - 6, 18):
        p.put('cargo/water_trailer' if x % 4 else 'cargo/jerrycan_rack', x, 0, 4, 0)
    p.fill(0, -1, 69, p.wide - 1, -1, 69, YELLOW_X)
    return p


def osprey_hangar(base):
    """Three bays of 31 × 23 for tiltrotors under one wide bow, glazed all along the front. After the Marine Corps hangars at Miramar, California."""
    w, l = air_plot('Tiltrotor')
    p = lot(base, 3 * w + 15, l + 37)
    apron(p)
    x0, x1, z0, z1 = 4, 4 + 3 * w + 5, 13, 13 + l + 4
    c = (x0 + x1) // 2
    hall(p, x0, z0, x1, z1, 11, 'bow', 7, STUCCO, HULL_RED, RED_ROOF, trim=HULL_RED, ribs=9, sky=0)
    for k in (-1, 0, 1):
        m = c + k * (w + 1)
        gate(p, m - w // 2 + 1, m + w // 2 - 1, z1, 10, 'glass', HAZE, (0.75, 0.4, 0.75)[k + 1], 7, HANGAR_GLASS, HULL_RED)
        places(p, 'Tiltrotor', (m,), z0 + 2, p.long - 1)
        p.words(('ONE', 'TWO', 'THREE')[k + 1], m + 0.5, 11.2, z1 + 1.06, 0, 3)
    gear(p, x0, x1, z0, z1)
    shops(p, x0 + 8, 2, x1 - 8, z0, 2, STUCCO, HULL_RED, 'north')
    for x in (c - 20, c + 20):
        p.fill(x - 1, 0, z0, x + 1, 2, z0, STUCCO)
        p.door(x, 0, z0, FIRE_DOOR, 'south')
    for x in (6, p.wide - 7):
        p.tree(x, z1 + 6, 0, 7)
    furnish(p, x0 + 8, 2, x1 - 8, z0, 2)
    return p


def coast_guard(base):
    """An air station for a big plane and two helicopters: white walls, a red roof, a slanted red and blue stripe and a radio tower. After Kodiak, Alaska."""
    w, l = air_plot('Transport')
    hw, hl = air_plot('Naval helicopter')
    p = lot(base, w + 2 * hw + 25, l + 41)
    apron(p)
    z0, z1 = 8, 8 + l + 5
    x0, x1 = 4, 4 + w + 3
    c = (x0 + x1) // 2
    hall(p, x0, z0, x1, z1, 14, 'gable', 6, WHITE, HAZE, RED_ROOF, trim=RED_PAINT, ribs=9, band=HANGAR_GLASS, band_y=(9, 11))
    gate(p, x0 + 2, x1 - 2, z1, 12, 'slide', WHITE, 0.72, 8, HANGAR_GLASS, RED_PAINT)
    places(p, 'Transport', (c,), z0 + 3, p.long - 1)
    gear(p, x0, x1, z0, z1)
    a, b = x1, x1 + 2 * hw + 4
    hall(p, a, z0 + 8, b, z0 + 8 + hl + 5, 9, 'gable', 4, WHITE, HAZE, RED_ROOF, trim=RED_PAINT, ribs=8, lamps=11)
    zz = z0 + 8 + hl + 5
    for k in (0, 1):
        m = a + 2 + hw // 2 + k * (hw + 1)
        gate(p, m - hw // 2 + 1, m + hw // 2 - 1, zz, 8, 'roll', RED_PAINT if k else WHITE, 1.0 if k else 0.0, hw, HANGAR_GLASS, WHITE)
        places(p, 'Naval helicopter', (m,), z0 + 11, p.long - 1)
    for z in range(z0, z1 + 1):                                        # the slanted stripe on the side walls, and one on the doors
        k = (z - z0) // 2
        for y in range(3, 13):
            t = y - k + 6
            if 0 <= t < 4 and p.get(x0, y, z) == WHITE:
                p.set(x0, y, z, RED_PAINT)
            elif t == 5 and p.get(x0, y, z) == WHITE:
                p.set(x0, y, z, BLUE_PAINT)
    for x in range(x0 + 2, x0 + 14):
        for y in range(1, 12):
            t = (x - x0) - y
            for zz2 in (z1 + 1, z1 + 2):
                if p.get(x, y, zz2) == WHITE and 1 <= t <= 5:
                    p.set(x, y, zz2, RED_PAINT if t < 5 else BLUE_PAINT)
    p.words('COAST GUARD', c + 0.5, 13.2, z1 + 1.06, 0, 5, 'dark_blue')
    tower(p, b + 5, z0 + 10, b + 9, z0 + 14, 0, 26)
    p.floor(b + 4, z0 + 9, b + 10, z0 + 15, PLATE, 27)
    p.set(b + 7, 28, z0 + 12, RED_LAMP)
    p.disc((a + b) // 2, 57, 9, -1, WHITE, 8)
    p.fill((a + b) // 2 - 3, -1, 54, (a + b) // 2 - 3, -1, 60, WHITE)
    p.fill((a + b) // 2 + 3, -1, 54, (a + b) // 2 + 3, -1, 60, WHITE)
    p.fill((a + b) // 2 - 2, -1, 57, (a + b) // 2 + 2, -1, 57, WHITE)
    return p


def alert_barn(base):
    """Four pockets whose doors tip up in seconds, and a glass ready room in the middle where the pilots wait. After the Air National Guard's new alert hangars."""
    w, l = air_plot(BIG_JET)
    p = lot(base, 4 * w + 42, l + 31)
    apron(p)
    z0, z1, high = 6, 6 + l + 3, 10
    left = 4
    for side in (0, 1):
        x0 = left if side == 0 else left + 2 * w + 4 + 25
        x1 = x0 + 2 * w + 4
        hall(p, x0, z0, x1, z1, high, 'west' if side == 0 else 'east', 4, PANEL, NAVY, DECK_GRAY, trim=YELLOW_PAINT, ribs=8, lamps=0)
        m = (x0 + x1) // 2
        p.fill(m, 0, z0 + 1, m, high, z1 - 1, PANEL)
        for k in (0, 1):
            c = x0 + 1 + w // 2 + k * (w + 2)
            gate(p, c - w // 2 + 1, c + w // 2 - 1, z1, 9, 'fold' if (side + k) % 2 == 0 else 'fabric', NAVY, 0.0 if (side + k) % 2 else 1, 8, None, YELLOW_PAINT)
            places(p, BIG_JET, (c,), z0 + 2, p.long - 1)
            p.words(str(side * 2 + k + 1), c + 0.5, high + 0.2, z1 + 1.06, 0, 5)
            p.set(c, high - 1, z0 + 8, LAMP)
            p.put('hangar/missile_rack', c - 9, 0, z0 + 5, 0)
            p.put('hangar/power_cart', c + 9, 0, z0 + 15, 0)
    a, b = left + 2 * w + 4, left + 2 * w + 4 + 25
    p.room(a, 0, z0 - 2, b, 7, z1 + 4, CURTAIN_GLASS, TILE, WHITE)     # the ready room
    for x in range(a, b + 1, 5):
        for z in (z0 - 2, z1 + 4):
            p.fill(x, 0, z, x, 7, z, YELLOW_PAINT if x in (a, b) else HAZE)
    for x, d in ((a, 'west'), (b, 'east')):
        p.fill(x, 0, z0 - 2, x, 7, z1 + 4, PANEL)
        for z in (z0 + 8, z0 + 18):
            p.clear(x, 0, z, x, 2, z + 1)
        del d
    c = (a + b) // 2
    p.fill(c - 1, 0, z1 + 4, c + 1, 2, z1 + 4, HAZE)
    p.door(c, 0, z1 + 4, OFFICE_DOOR, 'south')
    for x in range(a + 5, b - 3, 5):
        for z in (z0 + 6, z0 + 14, z0 + 22):
            p.put('hangar/ready_room_chair', x, 0, z, 180)
            p.set(x, 7, z + 1, 'sea_lantern')
    p.room(a + 4, 9, z0 + 6, b - 4, 12, z1 - 4, BRIDGE_GLASS, LINO, WHITE)
    p.fill(c - 1, 9, z0 + 6, c + 1, 11, z0 + 6, WHITE)
    p.door(c, 9, z0 + 6, OFFICE_DOOR, 'north')
    for x in (c - 5, c, c + 5):
        p.put('office/desk_ops', x, 9, z1 - 6, 180)
        p.set(x, 12, z0 + 14, 'copper_lantern[hanging=true]')
    p.words('ALERT', c + 0.5, 6.4, z1 + 5.06, 0, 5, 'red')
    p.put('base/siren', c, 14, z0 + 14, 0)
    p.fill(b - 6, 0, z0 - 2, b - 6, 8, z0 - 2, HAZE)
    p.fill(b - 6, 0, z0 - 1, b - 6, 9, z0 - 1, 'ladder[facing=south]')
    p.fill(b - 6, 9, z0 - 2, b - 6, 9, z0 - 2, HANDRAIL)
    return p


def blue_team(base):
    """Six jets of a display team side by side behind a wall of glass, in deep blue with yellow edges, with a hall for visitors. After Pensacola, Florida."""
    w, l = air_plot(JET)
    p = lot(base, 6 * w + 17, l + 47)
    apron(p)
    x0, x1, z0, z1 = 5, 5 + 6 * w + 6, 14, 14 + l + 6
    c = (x0 + x1) // 2
    hall(p, x0, z0, x1, z1, 11, 'arch', 8, BLUE_PAINT, NAVY, BLUE_PAINT, WHITE, trim=YELLOW_PAINT, ribs=9, sky=0)
    gate(p, x0 + 3, x1 - 3, z1, 11, 'glass', YELLOW_PAINT, 0.6, 7, HANGAR_GLASS, YELLOW_PAINT)
    places(p, JET, [x0 + 2 + w // 2 + i * w + (i > 2) for i in range(6)], z0 + 3, p.long - 1)
    for i in range(6):
        p.words(str(i + 1), x0 + 2.5 + w // 2 + i * w + (1 if i > 2 else 0), 4, z0 + 1.06, 0, 8, 'yellow')
    p.words('FLIGHT DEMONSTRATION TEAM', c + 0.5, 12.6, z1 + 1.06, 0, 5, 'yellow')
    p.room(c - 26, 0, 3, c + 26, 7, z0, CURTAIN_GLASS, TILE, WHITE)    # visitors
    for x in range(c - 26, c + 27, 6):
        p.fill(x, 0, 3, x, 7, 3, YELLOW_PAINT)
    p.fill(c - 26, 0, z0, c + 26, 7, z0, BLUE_PAINT)
    p.fill(c - 22, 3, z0, c + 22, 6, z0, CURTAIN_GLASS)
    p.fill(c - 2, 0, 3, c + 2, 3, 3, BLUE_PAINT)
    p.door(c, 0, 3, OFFICE_DOOR, 'north')
    p.fill(c + 23, 0, z0, c + 25, 2, z0, BLUE_PAINT)
    p.door(c + 24, 0, z0, FIRE_DOOR, 'south')
    for x in range(c - 20, c + 21, 10):
        p.put('office/bench', x, 0, 7, 0)
        p.set(x, 7, 8, 'sea_lantern')
    lawn(p, 2, 2, c - 30, 10, ((8, 6), (18, 6)))
    lawn(p, c + 30, 2, p.wide - 3, 10, ((p.wide - 19, 6), (p.wide - 9, 6)))
    for i in range(3):
        p.fill(0, -1, p.long - 9 + i * 2, p.wide - 1, -1, p.long - 9 + i * 2, (BLUE_PAINT, YELLOW_PAINT, BLUE_PAINT)[i])
    return p


def spaceplane(base):
    """A tall white bay of 27 × 41 with doors as high as a house and a clean room beside it, for a small robot spaceplane. After the orbiter halls of Kennedy Space Center, Florida."""
    p = lot(base, 83, 83)
    apron(p)
    x0, x1, z0, z1 = 8, 36, 8, 50
    c = 22
    hall(p, x0, z0, x1, z1, 26, 'flat', 0, WHITE, HAZE, LIGHT_GRAY, WHITE, trim=BLUE_PAINT, parapet=True, ribs=10, band=None)
    for x in (x0, x1):
        for z in range(z0 + 5, z1 - 3, 9):
            p.fill(x, 4, z, x, 22, z + 1, 'light_blue_concrete')
    gate(p, x0 + 3, x1 - 3, z1, 21, 'slide', LIGHT_GRAY, 0.9, 5, None, BLUE_PAINT)
    p.words('SPACE\nVEHICLE\nPROCESSING', c + 0.5, 22.4, z1 + 1.06, 0, 2.6, 'dark_blue')
    p.fill(c, -1, z0 + 6, c, -1, 82, YELLOW_Z)
    p.frame(c - 8, z0 + 8, c + 8, z0 + 34, -1, HAZARD)
    for s in (-1, 1):                                                  # platforms round the vehicle
        for y in (6, 12, 18):
            xx = c + s * 11
            p.fill(min(xx, xx + s), y, z0 + 6, max(xx, xx + s), y, z0 + 34, GRATE)
            p.fill(xx, y + 1, z0 + 6, xx, y + 1, z0 + 34, YELLOW_RAIL)
            for z in (z0 + 6, z0 + 20, z0 + 34):
                p.fill(xx, y - 6 if y > 6 else 0, z, xx, y - 1, z, girder('y'))
        p.ladder(c + s * 12, 0, 18, z0 + 5, 'south')
        p.fill(c + s * 12 - 1, 0, z0 + 4, c + s * 12 + 1, 19, z0 + 4, girder('y'))
        for y in (6, 12, 18):
            p.fill(c + s * 12, y, z0 + 5, c + s * 12, y, z0 + 5, 'ladder[facing=south]')
    a, b = x1, 76                                                      # the clean room and the offices
    p.room(a, 0, 14, b, 13, 46, PANEL, WHITE, LIGHT_GRAY)
    p.walls(a, 13, 14, b, 13, 46, BLUE_PAINT)
    p.fill(a + 1, 7, 15, b - 1, 7, 45, 'air')
    for z in range(17, 45, 6):
        for x in range(a + 4, b - 2, 6):
            p.set(x, 13, z, PANEL_LAMP)
        p.fill(b, 3, z, b, 9, z + 3, CURTAIN_GLASS)
    p.fill(a, 0, 24, a, 9, 36, CLEAR)                                  # you can look in through a glass wall
    p.clear(a, 0, 29, a, 3, 31)
    p.fill((a + b) // 2 - 1, 0, 46, (a + b) // 2 + 1, 2, 46, PANEL)
    p.door((a + b) // 2, 0, 46, SECURITY_DOOR, 'south')
    for x in (a + 8, a + 16, a + 24):
        p.put('hangar/work_stand', x, 0, 22, 0)
        p.put('office/desk_ops', x, 0, 38, 0)
    lawn(p, 44, 52, 78, 64, ((50, 58), (62, 58), (73, 58)))
    flags(p, (41,), 56)
    return p


def flight_test(base):
    """65 × 53 clear for whatever flies next, under a great glazed bow, with a tower that watches the lake bed. After the test center at Edwards, California."""
    p = lot(base, 99, 91)
    p.floor(0, 0, 98, 90, 'sand')
    p.floor(0, 62, 98, 90, CONCRETE)
    x0, x1, z0, z1 = 5, 71, 8, 62
    c = 38
    hall(p, x0, z0, x1, z1, 13, 'arch', 14, STUCCO, PRECAST, WHITE, trim=ORANGE_PAINT, ribs=9, sky=0, band=HANGAR_GLASS, band_y=(6, 9))
    for z in (z0, z1):                                                 # glass above the doors
        for x in range(x0 + 4, x1 - 3):
            for y in range(16, 27):
                if p.get(x, y, z) == STUCCO:
                    p.set(x, y, z, girder('y') if (x - c) % 6 == 0 else HANGAR_GLASS if y % 5 else HAZE)
    gate(p, x0 + 3, x1 - 3, z1, 13, 'slide', ORANGE_PAINT, 0.75, 8, HANGAR_GLASS, PRECAST)
    places(p, 'Patrol aircraft', (c,), z0 + 4, 90)
    gear(p, x0, x1, z0, z1)
    a, b = x1, 93
    top = shops(p, a, z0 + 8, b, z1 - 6, 2, STUCCO, ORANGE_PAINT)
    link(p, a, z0 + 26, 'west')
    tx, tz = 84, z0 + 18                                               # the tower
    p.room(tx - 4, top + 1, tz - 4, tx + 4, top + 16, tz + 4, STUCCO)
    p.room(tx - 6, top + 17, tz - 6, tx + 6, top + 21, tz + 6, BRIDGE_GLASS, LINO, ORANGE_PAINT)
    p.clear(tx - 3, top + 1, tz - 3, tx + 3, top + 16, tz + 3)
    lx = tx + 2
    p.fill(lx, top - 3, tz - 4, lx, top + 16, tz - 4, STUCCO)
    p.ladder(lx, top - 3, top + 17, tz - 3, 'south')
    p.fill(lx, top - 3, tz - 3, lx, top + 17, tz - 3, 'ladder[facing=south]')
    p.set(tx, top + 23, tz, RED_LAMP)
    p.words('FLIGHT TEST CENTER', c + 0.5, 13.0, z1 + 1.06, 0, 4, 'black')
    for i in range(3):                                                 # stripes like the ones on test aircraft
        p.fill(0, -1, 84 + i * 2, 98, -1, 84 + i * 2, (ORANGE_PAINT, WHITE, ORANGE_PAINT)[i])
    furnish(p, a, z0 + 8, b, z1 - 6, 2)
    return p


def depot_line(base):
    """A hall of 63 × 117 where bombers are taken apart and put together again, one behind the other, under a saw-tooth roof. After the overhaul depot at Tinker, Oklahoma."""
    w, l = air_plot('Strategic bomber')
    p = lot(base, w + 26, 2 * l + 27)
    apron(p)
    x0, x1, z0, z1 = 4, 4 + w + 1, 6, 6 + 2 * l + 7
    c = (x0 + x1) // 2

    def saw(x, z):
        k = (z1 - z) % 13
        return 0 if z in (z0, z1) else 6 - k * 6 / 13
    over = hall(p, x0, z0, x1, z1, 17, wall=CORRUGATED, base=HULL_RED, top=HAZE, floor=SHOP_FLOOR, trim=NAVY, ribs=13, shape=saw, band=HANGAR_GLASS, band_y=(7, 13), gap=8)
    for z in range(z1 - 13, z0, -13):                                  # glass in the upright side of every tooth
        for x in range(x0 + 1, x1):
            for y in range(19, 24):
                if p.get(x, y, z) == HAZE:
                    p.set(x, y, z, FROSTED if (x - x0) % 6 else girder('y'))
    gate(p, x0 + 3, x1 - 3, z1, 15, 'slide', HAZE, 0.75, 9, HANGAR_GLASS, NAVY)
    for k in range(2):
        places(p, 'Strategic bomber', (c,), z0 + 3 + k * (l + 1), p.long - 1 if k else z0 + 8)
    for z in (z0 + 28, z0 + 84):                                       # cranes across the hall
        for zz in (z, z + 3):
            p.fill(x0 + 1, 14, zz, x1 - 1, 14, zz, YELLOW_PAINT)
        p.fill(c + 8, 14, z + 1, c + 11, 14, z + 2, HAZE)
        p.fill(c + 9, 8, z + 1, c + 9, 13, z + 1, 'copper_chain[axis=y]')
        p.set(c + 9, 7, z + 1, HAZARD)
    gear(p, x0, x1, z0, z1)
    p.room(x1, 0, z0 + 8, p.wide - 4, 8, z1 - 10, HULL_RED, SHOP_FLOOR, DECK_GRAY)
    for z in range(z0 + 12, z1 - 14, 10):
        p.fill(p.wide - 4, 2, z, p.wide - 4, 6, z + 5, HANGAR_GLASS)
        p.set(x1 + 9, 8, z + 2, LAMP)
        p.put('hangar/engine_stand', x1 + 6, 0, z + 2, 90)
    p.clear(x1, 0, z0 + 50, x1, 5, z0 + 60)
    p.fill(x1, 6, z0 + 49, x1, 6, z0 + 61, HAZARD)
    p.words('AIR LOGISTICS COMPLEX', c + 0.5, 16.0, z1 + 1.06, 0, 4)
    del over
    return p


def aloha_hangar(base):
    """Four jets under a great hipped roof that reaches far over walls of lava stone, with palms along the front. After the fighter hangar at Pearl Harbor, Hawaii."""
    w, l = air_plot(JET)
    p = lot(base, 4 * w + 25, l + 45)
    p.floor(0, 0, p.wide - 1, p.long - 1, GRASS)
    x0, x1, z0, z1 = 8, 8 + 4 * w + 8, 9, 9 + l + 7
    c = (x0 + x1) // 2
    p.floor(2, z1 + 1, p.wide - 3, p.long - 1, CONCRETE)
    rock = 'polished_blackstone_bricks'
    hall(p, x0, z0, x1, z1, 10, 'hip', 12, STUCCO, rock, RED_ROOF, trim=TEAK, ribs=9, foot=5, band=HANGAR_GLASS, band_y=(6, 8))
    for k in range(1, 5):                                              # the eaves, sweeping out and down
        for x in range(x0 - k, x1 + k + 1):
            for z in range(z0 - k, z1 + k + 1):
                if x in (x0 - k, x1 + k) or z in (z0 - k, z1 + k):
                    p.set(x, 11 - (k + 1) // 2, z, 'acacia_slab[type=%s]' % ('top' if k % 2 == 0 else 'bottom')) if k > 1 else p.set(x, 11, z, RED_ROOF)
    for z in range(z0 + 3, z1, 7):
        for x in (x0 - 4, x1 + 4):
            p.fill(x, 0, z, x, 8, z, TEAK)
    gate(p, x0 + 3, x1 - 3, z1, 9, 'slide', TEAK, 0.75, 7, HANGAR_GLASS, rock)
    for x in range(x0 - 4, x1 + 5, 14):
        p.fill(x, 0, z1 + 4, x, 8, z1 + 4, TEAK)
    places(p, JET, [x0 + 3 + w // 2 + i * (w + 1) for i in range(4)], z0 + 5, p.long - 1)
    gear(p, x0, x1, z0, z1)
    p.words('ALOHA', c + 0.5, 9.4, z1 + 1.06, 0, 5, 'yellow')
    for x in range(4, p.wide - 2, 12):                                 # palms
        z = z1 + 9
        if abs((x - c) % (w + 1)) < 3:
            continue
        p.floor(x - 1, z - 1, x + 1, z + 1, GRASS)
        for y in range(8):
            p.set(x, y, z, 'stripped_jungle_log[axis=y]' if 'stripped_jungle_log' in p.registry else TEAK)
        for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            for k in range(1, 4):
                p.set(x + dx * k, 8 - (k == 3), z + dz * k, 'jungle_leaves[persistent=true]')
        p.set(x, 8, z, 'jungle_leaves[persistent=true]')
    return p


def frost_hangar(base):
    """Four jets in a warm hall with double skins and a porch for each door, snow on the roof and orange gates. After the fighter hangars at Eielson, Alaska."""
    w, l = air_plot(JET)
    n = 4
    p = lot(base, n * (w + 4) + 13, l + 45)
    p.floor(0, 0, p.wide - 1, p.long - 1, 'snow_block')
    x0, x1, z0, z1 = 6, 6 + n * (w + 4), 10, 10 + l + 5
    p.floor(3, z1 + 1, p.wide - 4, p.long - 1, CONCRETE)
    over = hall(p, x0, z0, x1, z1, 11, 'gable', 7, 'cyan_terracotta', PRECAST, HAZE, trim=ORANGE_PAINT, ribs=9, piers=8, pier=HAZE, lamps=0)
    snow(p, over, x0 + 1, z0 + 1, x1 - 1, z1 - 1)
    for i in range(n):
        c = x0 + 2 + (w + 4) * i + w // 2
        a, b = c - w // 2, c + w // 2
        p.room(a - 1, 0, z1, b + 1, 11, z1 + 6, HAZE, EPOXY, ORANGE_PAINT)     # the porch: two doors, never both open
        p.clear(a, 0, z1 - 0, b, 8, z1)
        gate(p, a + 1, b - 1, z1 + 6, 9, 'fabric', ORANGE_PAINT, (0.95, 0, 0.95, 0.5)[i], 8, None, HAZE)
        p.fill(a - 1, 9, z1, b + 1, 11, z1, HAZE)
        places(p, JET, (c,), z0 + 3, p.long - 1)
        p.words(str(i + 1), c + 0.5, 10.2, z1 + 7.06, 0, 4, 'black')
        for z in (z0 + 8, z0 + 19):
            p.set(c, 10, z, LAMP)
            p.set(c, 11, z, girder('y'))
        p.fill(a + 2, 9, z1 - 2, b - 2, 9, z1 - 2, 'purpur_pillar[axis=x]')
        p.put('hangar/power_cart', a + 2, 0, z0 + 7, 0)
        p.put('hangar/tool_chest', b - 1, 0, z0 + 5, 90)
    for x, z in ((8, 4), (30, 5), (60, 4), (p.wide - 9, 5)):
        for y, r in ((1, 2), (2, 2), (3, 1), (4, 1), (5, 0)):
            p.disc(x, z, r, y, 'spruce_leaves[persistent=true]') if r else p.set(x, y, z, 'spruce_leaves[persistent=true]')
        p.fill(x, 0, z, x, 3, z, 'spruce_log[axis=y]')
    p.room(x0 + 20, 0, 4, x1 - 20, 4, z0, 'cyan_terracotta', LINO, HAZE)
    p.door((x0 + x1) // 2, 0, 4, OFFICE_DOOR, 'north')
    p.fill((x0 + x1) // 2 - 1, 0, z0, (x0 + x1) // 2 + 1, 2, z0, PRECAST)
    p.door((x0 + x1) // 2, 0, z0, FIRE_DOOR, 'south')
    for x in range(x0 + 23, x1 - 22, 6):
        p.fill(x, 1, 4, x + 2, 2, 4, CURTAIN_GLASS) if abs(x + 1 - (x0 + x1) // 2) > 3 else None
        p.set(x, 4, 7, 'sea_lantern')
    return p


def black_hangar(base):
    """A hangar with no windows, no name and no number: two bays for aircraft that don't exist, with a shed to hide in when a satellite comes over. After the secret bases of the Nevada desert."""
    w, l = air_plot('Flying-wing bomber')
    p = lot(base, w + 45, l + 65)
    p.floor(0, 0, p.wide - 1, p.long - 1, 'sand')
    p.floor(0, 60, p.wide - 1, p.long - 1, CONCRETE)
    x0, x1, z0, z1 = 6, 6 + w + 5, 6, 6 + l + 22
    c = (x0 + x1) // 2

    def fold(x, z):
        return max(0, min(8, min(x - x0, x1 - x) * 0.5, (z - z0) * 0.5)) - max(0, z - (z1 - 8)) * 0.4
    hall(p, x0, z0, x1, z1, 14, wall=BLACK, base=BLACK, top=DECK_GRAY, floor=EPOXY, ribs=9, shape=fold)
    gate(p, x0 + 3, x1 - 3, z1, 12, 'slide', BLACK, 0.72, 10, None, DECK_GRAY)
    places(p, 'Flying-wing bomber', (c,), z0 + 8, p.long - 1)
    gear(p, x0, x1, z0, z1)
    a, b = x1 + 5, p.wide - 4                                          # the hiding shed: open at both ends, beside the taxiway
    for z in range(62, 88):
        for x in range(a, b + 1):
            y = 7 + round(3 * (1 - abs(2 * (x - a) / (b - a) - 1)))
            p.set(x, y, z, TAN)
        if (z - 62) % 6 == 0:
            for x in (a, b):
                p.fill(x, 0, z, x, 6, z, girder('y'))
    spot(p, 'Jet fighter', (a + b) // 2, 64)
    p.fill((a + b) // 2, -1, 60, (a + b) // 2, -1, p.long - 1, YELLOW_Z)
    p.room(x1, 0, z0 + 6, x1 + 18, 5, z0 + 26, BLACK, LINO, DECK_GRAY)
    p.door(x1 + 18, 0, z0 + 16, SECURITY_DOOR, 'east')
    link(p, x1, z0 + 16, 'west', state=SECURITY_DOOR)
    for z in (z0 + 10, z0 + 20):
        p.set(x1 + 9, 5, z, 'sea_lantern')
        p.put('office/desk_ops', x1 + 9, 0, z, 90)
    p.fence_line(0, 0, p.wide - 1, 0)
    p.fence_line(p.wide - 1, 0, p.wide - 1, 58)
    p.fence_line(0, 0, 0, 58)
    p.put('base/camera_pole', 3, 0, 56, 0)
    p.put('base/camera_pole', p.wide - 4, 0, 56, 0)
    return p


BUILDINGS = [(f.__name__, title, 'american', f) for f, title in (
    (raptor_row, 'Stealth fighter row, six gables'), (sunport, 'Solar sunshades for ten fighters'), (jumpjet_hangar, 'Jump jet hangar with landing pad'), (navy_spine, 'Navy strike fighter hangar'),
    (alert_barn, 'Alert hangar with tip-up doors'), (blue_team, 'Display team hangar'), (aloha_hangar, 'Island fighter hangar'), (frost_hangar, 'Cold-weather fighter hangar'), (raider_shelters, 'Twin bomber shelters'),
    (spirit_docks, 'Twin bomber docks'), (stealth_paint, 'Stealth coating shop'), (black_hangar, 'The hangar that isn’t there'), (reaper_row, 'Attack drone shelters'), (triton_hangar, 'Navy patrol drone hangar'),
    (apache_line, 'Attack helicopter line'), (chinook_barn, 'Heavy helicopter hangar'), (osprey_hangar, 'Tiltrotor hangar'), (coast_guard, 'Coast Guard air station'), (globemaster, 'Heavy transport hangar with tail slot'),
    (tanker_pair, 'Tanker hangar, two bays'), (galaxy_canopy, 'Cable-stayed canopy for giants'), (presidential, 'Presidential hangar'), (depot_line, 'Bomber overhaul depot'), (flight_test, 'Flight test hangar with tower'),
    (spaceplane, 'Spaceplane processing hall'))]
