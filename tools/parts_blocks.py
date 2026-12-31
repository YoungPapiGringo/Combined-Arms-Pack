"""Placed vehicle parts, cargo and wall fittings: more vanilla blocks with a new shape.

Same rules as blocks.py. Three kinds of block carry them:
- amethyst cluster and buds: stick to any face and can sit in water (ship propeller, rudder);
- buttons: go on floors, walls and ceilings and keep their facing (landing gear, gauges, alarm);
- candles: one to four of a thing in one block (shells, cans, buckets).
"""
import math

from models import Model

B = 'combinedarms:block/'


def _m(mid, tex, notes=''):
    return Model(mid, {k: B + v for k, v in tex.items()}, kind='block', notes=notes)


def _face(m, face, turn=0):
    """Whole picture on one face of the last box, turned by turn degrees."""
    spec = m.elements[-1]['faces'][face]
    spec['uv'] = [0, 0, 16, 16]
    if turn:
        spec['rotation'] = turn


def _blades(m, count, tex, build):
    """Repeats build(sign) round the Y axis. sign = -1 points to -Z, +1 to +Z; the rest is a rotation."""
    for k in range(count):
        angle = 360.0 * k / count
        sign = -1
        if 90 < angle < 270:
            angle, sign = angle - 180, 1
        elif angle >= 270:
            angle -= 360
        before = len(m.elements)
        build(sign)
        for e in m.elements[before:]:
            if angle:
                e['rotation'] = {'angle': round(angle, 3), 'axis': 'y', 'origin': [8, 8, 8]}


def _candles(name, tex, build, spots, notes):
    """Four models: one to four things standing on the block. build(m, x, z, i) draws one."""
    out = []
    for n in range(1, 5):
        m = _m(f'cargo/{name}_{n}', tex, notes)
        for i, (x, z) in enumerate(spots[n]):
            build(m, x, z, i)
        out.append(m)
    return out


SPOTS = {1: [(8, 8)], 2: [(4.6, 8), (11.4, 8)], 3: [(4.6, 5), (11.4, 5), (8, 11.4)], 4: [(4.6, 4.6), (11.4, 4.6), (4.6, 11.4), (11.4, 11.4)]}


def build_part_models():
    out = []

    # ------------------------------------------------------------ on hulls and airframes: +Y points away from the surface
    m = _m('vehicle/ship_propeller', {'bronze': 'bronze', 'dark': 'metal_dark'},
           'Ship propeller, three blocks across (amethyst cluster). Place it on the back of the hull; it can sit in water.')
    m.prism((8, 8), 2.2, 0, 4, 'dark')
    m.prism((8, 8), 3, 4, 11, 'bronze')
    m.prism((8, 8), 1.8, 11, 13.5, 'bronze')

    def screw(s):
        def z(a, b):
            return (8 + s * a, 8 + s * b) if s > 0 else (8 + s * b, 8 + s * a)
        for (a, b, half, lift) in ((2.5, 8, 2.4, 0), (8, 16, 4.2, 0), (16, 21, 3.4, 0), (21, 23, 2.0, 0)):
            z0, z1 = z(a, b)
            m.box((8 - half, 6.2 + lift, z0), (8, 7.2 + lift, z1), 'bronze')       # leading half sits lower: a hint of pitch
            m.box((8, 7.0 + lift, z0), (8 + half, 8.0 + lift, z1), 'bronze')
    _blades(m, 5, 'bronze', screw)
    out.append(m)

    m = _m('vehicle/rudder', {'plate': 'hull_red_plate', 'dark': 'metal_dark'},
           'Rudder, about three blocks tall (large amethyst bud). Place it on the back of the hull; it can sit in water.')
    m.box((7, 0, 14), (9, 3, 18), 'dark')
    m.box((6.75, 0, -12), (9.25, 1.5, 28), 'dark')
    m.box((7, 1.5, -14), (9, 15, 26), 'plate')
    m.box((7.2, 15, -12), (8.8, 18, 24), 'plate')
    for z in (-6, 5, 16):
        m.box((6.6, 1, z), (9.4, 4, z + 2.5), 'dark')
    out.append(m)

    m = _m('vehicle/aircraft_propeller', {'blade': 'metal_dark', 'hub': 'red', 'tip': 'yellow', 'spinner': 'metal_light'},
           'Three-bladed aircraft propeller, three blocks across (medium amethyst bud). Place it on the front of the engine.')
    m.prism((8, 8), 3.2, 0, 3, 'spinner')
    m.prism((8, 8), 2.6, 3, 5.5, 'hub')
    m.prism((8, 8), 1.6, 5.5, 7.5, 'hub')

    def blade(s):
        def z(a, b):
            return (8 + s * a, 8 + s * b) if s > 0 else (8 + s * b, 8 + s * a)
        for a, b, half, tex in ((2, 6, 1.1, 'blade'), (6, 20.5, 1.7, 'blade'), (20.5, 23, 1.5, 'tip')):
            z0, z1 = z(a, b)
            m.box((8 - half, 2.4, z0), (8 + half, 3.1, z1), tex)
    _blades(m, 3, 'blade', blade)
    out.append(m)

    m = _m('vehicle/sonar_dome', {'dome': 'boot_black', 'ring': 'metal_dark'}, 'Sonar dome (small amethyst bud).')
    m.prism((8, 8), 7.5, 0, 1.5, 'ring')
    m.prism((8, 8), 7, 1.5, 5, 'dome')
    m.prism((8, 8), 5.4, 5, 7.5, 'dome')
    m.prism((8, 8), 3, 7.5, 9, 'dome')
    out.append(m)

    # ------------------------------------------------------------ on buttons: front is -Z, +Y points away from the surface
    gear = {'strut': 'metal_light', 'dark': 'metal_dark', 'tyre': 'gear_tyre', 'hub': 'gear_wheel', 'white': 'dome', 'red': 'red', 'yellow': 'yellow', 'lamp': 'lamp_glass'}

    def landing_gear(name, notes, wheels, extra):
        """wheels: [(height of the axle, z, radius, x0, x1)]. A button hangs its model, so +Y is down."""
        m = _m('fitting/' + name, {}, notes)
        m.textures = {k: 'combinedarms:block/' + v for k, v in gear.items()}
        extra(m)
        for y, z, r, x0, x1 in wheels:
            m.prism((y, z), r, x0, x1, 'tyre', axis='x', faces={'west': 'hub', 'east': 'hub'})
        used = {f['texture'][1:] for e in m.elements for f in e['faces'].values()}
        m.textures = {k: v for k, v in m.textures.items() if k in used}
        out.append(m)

    def tail(m):
        m.box((6, 0, 6), (10, 1, 11), 'dark')
        m.prism((8, 8), 0.9, 1, 4, 'strut')
        for x in (6.7, 8.7):
            m.box((x, 3.4, 7.4), (x + 0.6, 8, 9), 'dark', rot=('x', 18, (8, 3.6, 8)))
    landing_gear('landing_gear_tail', 'Tail wheel, half a block tall (birch button).', [(7.4, 9.2, 2.6, 7.1, 8.9)], tail)

    def medium(m):
        m.box((5.6, 0, 5), (10.4, 1.2, 12), 'dark')
        m.prism((8, 8), 1.3, 1.2, 7, 'strut')
        m.prism((8, 8), 0.8, 7, 11.4, 'strut')
        m.box((7.2, 4, 8.6), (8.8, 7, 11), 'dark', rot=('x', 40, (8, 7, 9)))
        m.box((7.2, 7, 8.6), (8.8, 10.6, 11), 'dark', rot=('x', -36, (8, 7, 9)))
        m.box((6.4, 10.4, 7.3), (9.4, 11.6, 8.7), 'dark')
        m.box((5, 1, 5), (5.5, 10, 11.4), 'white')
    landing_gear('landing_gear', 'Landing gear, one wheel, one block tall (cherry button). Hang it under a wing; the wheel rolls the way you face.', [(11.2, 8, 4.8, 8.8, 11.4)], medium)

    def nose(m):
        m.box((5, 0, 5), (11, 1.4, 12), 'dark')
        m.prism((8, 8), 1.6, 1.4, 11, 'white')
        m.prism((8, 8), 1.0, 11, 18, 'strut')
        m.box((7.2, 2, 9), (8.8, 13, 10.4), 'white', rot=('x', -24, (8, 13, 9.6)))
        m.box((5.4, 7, 5.6), (7.4, 9.4, 6.6), 'lamp')
        m.box((8.6, 7, 5.6), (10.6, 9.4, 6.6), 'lamp')
        m.prism((18, 8), 0.8, 5.4, 10.6, 'dark', axis='x')
        m.box((7.2, 16.4, -2), (8.8, 17.4, 7), 'red', rot=('x', 12, (8, 17, 7)))
    landing_gear('landing_gear_nose', 'Nose gear with two wheels, a block and a half tall (poplar button).', [(18, 8, 4.2, 4.4, 6.8), (18, 8, 4.2, 9.2, 11.6)], nose)

    def large(m):
        m.box((4, 0, 3), (12, 2, 13), 'dark')
        m.prism((8, 8), 2.0, 2, 14, 'white')
        m.prism((8, 8), 1.2, 14, 24, 'strut')
        m.box((7, 3, 9.4), (9, 18, 11), 'white', rot=('x', -20, (8, 18, 10)))
        m.box((7, 11, 9), (9, 17, 11.6), 'dark', rot=('x', 32, (8, 17, 9.6)))
        m.box((7, 17, 9), (9, 23, 11.6), 'dark', rot=('x', -30, (8, 17, 9.6)))
        m.box((5.4, 22.6, 7), (9, 24.4, 9), 'dark')
        m.box((3.2, 2, 2.6), (3.9, 20, 13.4), 'white')
        m.box((3.9, 8, 7), (6.2, 9.2, 9), 'yellow')
    landing_gear('landing_gear_large', 'Large landing gear, one big wheel, two blocks tall (dark oak button).', [(23.6, 8, 8.2, 8.6, 13)], large)

    def bogie(m):
        m.box((2, 0, 2), (14, 2.4, 14), 'dark')
        m.prism((8, 8), 2.6, 2.4, 14, 'white')
        m.prism((8, 8), 1.6, 14, 24, 'strut')
        m.box((6.6, 3, 10), (9.4, 18, 12), 'white', rot=('x', -20, (8, 18, 11)))
        m.box((6.6, 22.6, -3), (9.4, 25.6, 19), 'dark')
        for z in (-2.4, 18.4):
            m.prism((24.8, z), 1.0, 2, 14, 'dark', axis='x')
        for x in (5.2, 9.8):
            m.box((x, 21, -1), (x + 1, 22.4, 17), 'red')
        m.box((4, 6, 7), (5.4, 9, 9), 'yellow')
        m.box((10.6, 6, 7), (12, 9, 9), 'yellow')
    landing_gear('landing_gear_bogie', 'Heavy landing gear, four wheels, two blocks tall (spruce button).',
                 [(24.8, z, 7, x, x + 3.6) for z in (-2.4, 18.4) for x in (1, 11.4)], bogie)

    m = _m('fitting/valve', {'pipe': 'pipe', 'dark': 'metal_dark', 'wheel': 'valve_wheel'}, 'Valve with a red handwheel (pale oak button).')
    m.box((0, 0.5, 6), (16, 4.5, 10), 'pipe')
    m.box((5.5, 0, 5), (10.5, 5, 11), 'dark')
    m.prism((8, 8), 0.8, 5, 8, 'dark')
    m.box((2.5, 8, 2.5), (13.5, 8.6, 13.5), 'wheel', skip=('north', 'south', 'west', 'east'))
    _face(m, 'up')
    out.append(m)

    m = _m('fitting/loudspeaker', {'dark': 'metal_dark', 'horn': 'metal_haze', 'mouth': 'grating_dark'}, 'Ship loudspeaker (bamboo button).')
    m.box((6, 0, 6), (10, 1, 10), 'dark')
    m.box((7, 1, 7), (9, 4, 9), 'dark')
    m.prism((8, 8), 2.6, 4, 7, 'horn')
    m.prism((8, 8), 4, 7, 9, 'horn')
    m.prism((8, 8), 5.4, 9, 11, 'horn', faces={'up': 'mouth'})
    out.append(m)

    m = _m('fitting/alarm', {'dark': 'metal_dark', 'red': 'red', 'yellow': 'yellow'}, 'Alarm button (crimson button).')
    m.box((4, 0, 4), (12, 2, 12), 'yellow')
    m.prism((8, 8), 3, 2, 3, 'dark')
    m.prism((8, 8), 2.4, 3, 4.5, 'red')
    out.append(m)

    m = _m('fitting/telephone', {'dark': 'metal_dark', 'box': 'metal_haze', 'handset': 'boot_black'}, 'Ship telephone (warped button).')
    m.box((4.5, 0, 3), (11.5, 3, 13), 'box')
    m.box((6, 3, 4), (10, 3.6, 6.5), 'dark')
    m.box((7, 3, 3.5), (9, 5.2, 12.5), 'handset')
    m.box((6.4, 2.8, 10.5), (9.6, 5.6, 13), 'handset')
    m.box((6.4, 2.8, 3), (9.6, 5.6, 5.5), 'handset')
    out.append(m)

    m = _m('fitting/gauge', {'brass': 'brass', 'dial': 'dial', 'pipe': 'pipe'}, 'Pressure gauge (acacia button).')
    m.box((7.2, 0.4, -2), (8.8, 2, 4), 'pipe')
    m.prism((8, 8), 4.6, 0, 2.2, 'brass')
    m.box((4, 2.2, 4), (12, 2.5, 12), 'dial', faces={'up': 'dial'}, skip=('down', 'north', 'south', 'west', 'east'))
    _face(m, 'up', 180)
    out.append(m)

    m = _m('fitting/clock', {'brass': 'brass', 'face': 'clock_face'}, 'Ship clock (jungle button).')
    m.prism((8, 8), 6, 0, 1.8, 'brass')
    m.box((2.8, 1.8, 2.8), (13.2, 2.1, 13.2), 'face', skip=('down', 'north', 'south', 'west', 'east'))
    _face(m, 'up', 180)
    out.append(m)

    m = _m('fitting/cleat', {'dark': 'metal_dark'}, 'Mooring cleat (mangrove button).')
    m.box((5, 0, 4), (11, 0.8, 12), 'dark')
    m.box((6.8, 0.8, 5), (9.2, 3, 7), 'dark')
    m.box((6.8, 0.8, 9), (9.2, 3, 11), 'dark')
    m.box((7, 3, 1), (9, 4.6, 15), 'dark')
    out.append(m)

    # ------------------------------------------------------------ cargo: one to four per block
    def shell(m, x, z, i):
        m.prism((x, z), 1.7, 0, 9, 'case')
        m.prism((x, z), 1.9, 0, 0.8, 'case')
        m.prism((x, z), 1.45, 9, 13, 'body')
        m.prism((x, z), 0.9, 13, 15.4, 'body')
        m.prism((x, z), 0.45, 15.4, 16.4, 'tip')
    out += _candles('shells', {'case': 'brass', 'body': 'shell_body', 'tip': 'metal_dark'}, shell, SPOTS, 'Gun shells standing on deck (yellow candles).')

    def ammo(m, x, z, i):
        m.box((x - 2, 0, z - 3), (x + 2, 6, z + 3), 'can', faces={'west': 'side', 'east': 'side', 'up': 'can'})
        for f in ('west', 'east'):
            _face(m, f)
        m.box((x - 2.2, 5.2, z - 3.2), (x + 2.2, 6.4, z + 3.2), 'can')
        m.box((x - 0.4, 6.4, z - 1.6), (x + 0.4, 7.2, z + 1.6), 'dark')
    out += _candles('ammo_cans', {'can': 'olive_plain', 'side': 'can_side', 'dark': 'metal_dark'}, ammo, SPOTS, 'Ammunition cans (green candles).')

    def jerry(m, x, z, i):
        m.box((x - 1.5, 0, z - 3), (x + 1.5, 9, z + 3), 'can', faces={'west': 'side', 'east': 'side'})
        for f in ('west', 'east'):
            _face(m, f)
        m.box((x - 0.9, 9, z - 2.2), (x + 0.9, 10.2, z - 1.6), 'can')
        m.box((x - 0.9, 9, z + 1.0), (x + 0.9, 10.2, z + 1.6), 'can')
        m.box((x - 0.9, 10, z - 2.2), (x + 0.9, 10.6, z + 1.6), 'can')
        m.box((x - 0.7, 9, z + 1.8), (x + 0.7, 10, z + 2.9), 'dark')
    out += _candles('jerry_cans', {'can': 'olive_plain', 'side': 'jerry_side', 'dark': 'metal_dark'}, jerry, SPOTS, 'Fuel cans (lime candles).')

    def mug(m, x, z, i):
        m.prism((x, z), 1.5, 0, 3.4, 'white', faces={'up': 'coffee'})
        m.box((x + 1.4, 0.8, z - 0.3), (x + 2.5, 2.8, z + 0.3), 'white')
    out += _candles('mugs', {'white': 'white', 'coffee': 'wood'}, mug, SPOTS, 'Coffee mugs (white candles).')

    def bucket(m, x, z, i):
        m.prism((x, z), 2.2, 0, 1, 'red')
        m.prism((x, z), 2.7, 1, 5.5, 'red', faces={'up': 'sand'})
        m.prism((x, z), 2.85, 4.9, 5.4, 'dark')
    out += _candles('fire_buckets', {'red': 'red', 'sand': 'sand', 'dark': 'metal_dark'}, bucket, SPOTS, 'Fire buckets filled with sand (red candles).')

    def cone(m, x, z, i):
        m.box((x - 2.6, 0, z - 2.6), (x + 2.6, 0.7, z + 2.6), 'black')
        m.prism((x, z), 1.9, 0.7, 3.4, 'orange')
        m.prism((x, z), 1.45, 3.4, 5.4, 'white')
        m.prism((x, z), 1.05, 5.4, 7.6, 'orange')
        m.prism((x, z), 0.6, 7.6, 9.2, 'orange')
    out += _candles('cones', {'orange': 'orange', 'white': 'white', 'black': 'black'}, cone, SPOTS, 'Traffic cones (orange candles).')

    # ------------------------------------------------------------ beds
    for kind, tex, note in (('bunk', {'frame': 'metal_haze', 'wool': 'blanket_gray', 'sheet': 'white', 'pillow': 'white'}, 'Crew bunk; stack two for a bunk bed (gray bed).'),
                            ('cot', {'frame': 'wood', 'wool': 'blanket_olive', 'sheet': 'tarp', 'pillow': 'white'}, 'Field cot (green bed).')):
        for part in ('head', 'foot'):
            m = _m(f'furniture/{kind}_{part}', tex, note)
            z0, z1 = (0.5, 16) if part == 'head' else (0, 15.5)
            end = (0, 1.2) if part == 'head' else (14.8, 16)
            top = 16 if kind == 'bunk' else 6
            for x in (0, 14.8):
                m.box((x, 0, end[0]), (x + 1.2, top, end[1]), 'frame')
                m.box((x, 4, z0), (x + 1.2, 6, z1), 'frame')
            m.box((1.2, 4, end[0]), (14.8, 6 if kind == 'cot' else 9.5, end[1]), 'frame')
            m.box((1.2, 4.6, z0 + 0.7 if part == 'head' else z0), (14.8, 5.4, z1 - (0.7 if part == 'foot' else 0)), 'sheet')
            if kind == 'bunk':
                m.box((1.4, 5.4, 1.4 if part == 'head' else 0), (14.6, 7.6, 16 if part == 'head' else 14.6), 'sheet')
            y = 7.6 if kind == 'bunk' else 5.4
            if part == 'head':
                m.box((1.2, y, 8), (14.8, y + 0.7, 16), 'wool')
                m.box((3, y, 2), (13, y + 1.8, 7), 'pillow')
            else:
                m.box((1.2, y, 0), (14.8, y + 0.7, 14.7), 'wool')
            out.append(m)

    # ------------------------------------------------------------ flagpoles
    for kind in ('us', 'uk', 'jp'):
        m = _m(f'fitting/flagpole_{kind}', {'pole': 'white', 'ball': 'brass', 'flag': 'flag_' + kind, 'dark': 'metal_dark'}, 'Flagpole, two blocks tall.')
        m.box((6.5, 0, 6.5), (9.5, 1, 9.5), 'dark')
        m.box((7.5, 1, 7.5), (8.5, 31, 8.5), 'pole')
        m.box((7.2, 31, 7.2), (8.8, 32, 8.8), 'ball')
        m.box((8.5, 15, 7.95), (31, 30, 8.05), 'flag', skip=('up', 'down', 'west', 'east'))
        m.elements[-1]['faces']['south']['uv'] = [0, 0, 16, 16]
        m.elements[-1]['faces']['north']['uv'] = [16, 0, 0, 16]      # seen from behind, the flag reads mirrored
        out.append(m)
    return out
