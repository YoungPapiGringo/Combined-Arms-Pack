"""Box models for the Combined Arms pack.

Conventions (also written to pack/models.json for the plugin):
- 16 units = 1 block at display scale 1. Elements stay inside -16..32 on every axis (Minecraft's limit).
- Forward (bow, muzzle, nose) is -Z, "north". Up is +Y.
- Turrets turn about their pivot; barrels elevate about theirs. The plugin reads both from models.json.
- Block-sized parts (helm, engines) fill the block 0..16 so they can cover the block they sit on.
"""
import math

FACES = ('north', 'south', 'west', 'east', 'up', 'down')


def _span(a0, a1):
    """UV start and end for one axis: true size up to 16 units, stretched beyond that."""
    size = a1 - a0
    if size >= 16:
        return 0.0, 16.0
    start = a0 % 16
    start = min(max(start, 0.0), 16.0 - size)
    return round(start, 4), round(start + size, 4)


def auto_uv(face, f, t):
    x0, y0, z0 = f
    x1, y1, z1 = t
    if face in ('north', 'south'):
        u0, u1 = _span(x0, x1)
        v0, v1 = _span(16 - y1, 16 - y0) if (y1 - y0) < 16 else (0.0, 16.0)
        if face == 'north':
            u0, u1 = 16 - u1, 16 - u0
        return [u0, v0, u1, v1]
    if face in ('west', 'east'):
        u0, u1 = _span(z0, z1)
        v0, v1 = _span(16 - y1, 16 - y0) if (y1 - y0) < 16 else (0.0, 16.0)
        if face == 'east':
            u0, u1 = 16 - u1, 16 - u0
        return [u0, v0, u1, v1]
    u0, u1 = _span(x0, x1)
    v0, v1 = _span(z0, z1)
    return [u0, v0, u1, v1]


class Model:
    def __init__(self, mid, textures, kind='part', scale=(1, 1, 1), pivot=(8, 0, 8), notes=''):
        self.id = mid                  # e.g. 'naval/gun_5in_mount'
        self.textures = dict(textures)  # variable -> texture id
        self.elements = []
        self.kind = kind               # 'block', 'part', 'held', 'munition'
        self.scale = scale             # default display scale for the plugin
        self.pivot = pivot             # turning point, in model units
        self.notes = notes
        self.attach = {}               # named points for the plugin (e.g. where a barrel sits)

    def box(self, f, t, tex, faces=None, rot=None, skip=()):
        """Adds a box. tex: texture variable for all faces; faces: per-face overrides;
        rot: (axis, angle, origin) with angle in -45..45 by 22.5; skip: faces to leave out."""
        for v in list(f) + list(t):
            assert -16 <= v <= 32, (self.id, f, t)
        assert all(t[i] > f[i] for i in range(3)) or any(t[i] == f[i] for i in range(3)), (self.id, f, t)
        el = {'from': [round(v, 4) for v in f], 'to': [round(v, 4) for v in t], 'faces': {}}
        for face in FACES:
            if face in skip:
                continue
            var = (faces or {}).get(face, tex)
            if var is None:
                continue
            el['faces'][face] = {'uv': auto_uv(face, f, t), 'texture': '#' + var}
        if rot:
            axis, angle, origin = rot
            assert angle in (-45, -22.5, 0, 22.5, 45), (self.id, angle)
            el['rotation'] = {'angle': angle, 'axis': axis, 'origin': list(origin)}
        self.elements.append(el)
        return el

    def prism(self, centre, radius, y0, y1, tex, sides=8, axis='y', faces=None):
        """An octagonal prism made of two crossed boxes plus one turned 45 degrees: reads as round."""
        cx, cz = centre
        r = radius
        w = r * math.tan(math.pi / sides) * 1.0
        if axis == 'y':
            self.box((cx - r, y0, cz - w), (cx + r, y1, cz + w), tex, faces)
            self.box((cx - w, y0, cz - r), (cx + w, y1, cz + r), tex, faces)
            self.box((cx - w, y0, cz - r), (cx + w, y1, cz + r), tex, faces, rot=('y', 45, (cx, (y0 + y1) / 2, cz)))
        elif axis == 'z':  # centre = (x, y), y0..y1 is the z range
            cx, cy = centre
            self.box((cx - r, cy - w, y0), (cx + r, cy + w, y1), tex, faces)
            self.box((cx - w, cy - r, y0), (cx + w, cy + r, y1), tex, faces)
            self.box((cx - w, cy - r, y0), (cx + w, cy + r, y1), tex, faces, rot=('z', 45, (cx, cy, (y0 + y1) / 2)))

    def bounds(self):
        lo = [min(e['from'][i] for e in self.elements) for i in range(3)]
        hi = [max(e['to'][i] for e in self.elements) for i in range(3)]
        return lo, hi

    def to_json(self):
        lo, hi = self.bounds()
        extent = max(hi[i] - lo[i] for i in range(3))
        k = 16.0 / max(extent, 16.0)
        cy = (lo[1] + hi[1]) / 2
        display = {
            'gui': {'rotation': [30, 225, 0], 'translation': [0, round(-(cy - 8) * 0.625 * k, 2), 0],
                    'scale': [round(0.625 * k, 4)] * 3},
            'ground': {'rotation': [0, 0, 0], 'translation': [0, 3, 0], 'scale': [round(0.25 * k, 4)] * 3},
            'fixed': {'rotation': [0, 0, 0], 'translation': [0, 0, 0], 'scale': [1, 1, 1]},
            'thirdperson_righthand': {'rotation': [75, 45, 0], 'translation': [0, 2.5, 0],
                                      'scale': [round(0.375 * k, 4)] * 3},
            'firstperson_righthand': {'rotation': [0, 45, 0], 'translation': [0, 0, 0],
                                      'scale': [round(0.4 * k, 4)] * 3},
            'head': {'rotation': [0, 0, 0], 'translation': [0, 0, 0], 'scale': [round(0.6 * k, 4)] * 3},
        }
        if self.kind == 'held':
            display.update(HELD_DISPLAY)
        tex = {k2: v for k2, v in self.textures.items()}
        tex.setdefault('particle', next(iter(self.textures.values())))
        return {'textures': tex, 'elements': self.elements, 'display': display}


HELD_DISPLAY = {
    'firstperson_righthand': {'rotation': [0, -90, 25], 'translation': [1.1, 3.2, 1.1], 'scale': [0.68, 0.68, 0.68]},
    'firstperson_lefthand': {'rotation': [0, 90, -25], 'translation': [1.1, 3.2, 1.1], 'scale': [0.68, 0.68, 0.68]},
    'thirdperson_righthand': {'rotation': [0, -90, 55], 'translation': [0, 4.0, 0.5], 'scale': [0.85, 0.85, 0.85]},
    'thirdperson_lefthand': {'rotation': [0, 90, -55], 'translation': [0, 4.0, 0.5], 'scale': [0.85, 0.85, 0.85]},
    'gui': {'rotation': [30, 225, 0], 'translation': [0, 0, 0], 'scale': [0.75, 0.75, 0.75]},
}

T = 'combinedarms:item/'  # texture folder prefix


def build_models():
    models = []

    # ------------------------------------------------------------ vehicle control blocks
    m = Model('control/helm', {'side': T + 'console_side', 'top': T + 'console_top', 'plate': T + 'hull_plate',
                               'wheel': T + 'wheel', 'brass': T + 'brass'}, kind='block',
              notes='Ship helm: a console with a wheel facing the pilot (north).')
    m.box((0, 0, 0), (16, 16, 16), 'plate', faces={'north': 'side', 'up': 'top', 'south': 'side'})
    m.box((1, 3, -1.0), (15, 15, -0.5), 'wheel', faces={'west': None, 'east': None, 'up': None, 'down': None})
    m.box((7, 8, -2.0), (9, 10, 0), 'brass')
    models.append(m)

    m = Model('control/cockpit', {'panel': T + 'instruments', 'body': T + 'metal_dark', 'grip': T + 'grip',
                                  'red': T + 'red'}, kind='block',
              notes='Aircraft cockpit: instrument panel on the front, control stick on top.')
    m.box((0, 0, 0), (16, 16, 16), 'body', faces={'north': 'panel'})
    m.box((7.5, 16, 9.5), (8.5, 22, 10.5), 'body')
    m.box((7, 21, 9), (9, 25, 11), 'grip')
    m.box((7.5, 25, 9.5), (8.5, 25.5, 10.5), 'red')
    m.box((12, 16, 6), (13, 20, 7), 'body')      # throttle lever
    m.box((11.5, 19, 5.5), (13.5, 21, 7.5), 'red')
    models.append(m)

    m = Model('control/tank_controls', {'body': T + 'olive', 'glass': T + 'periscope', 'grip': T + 'grip',
                                        'panel': T + 'instruments'}, kind='block',
              notes='Tank driver: periscope and steering levers on top.')
    m.box((0, 0, 0), (16, 16, 16), 'body', faces={'north': 'panel'})
    m.box((5, 16, 3), (11, 21, 7), 'body', faces={'north': 'glass'})
    for x in (3.5, 11.5):
        m.box((x, 16, 10), (x + 1, 22, 11), 'body')
        m.box((x - 0.5, 21, 9.5), (x + 1.5, 24, 11.5), 'grip')
    models.append(m)

    # ------------------------------------------------------------ engines (cover their block)
    m = Model('engine/boiler', {'plate': T + 'hull_plate', 'door': T + 'firebox', 'pipe': T + 'pipe',
                                'top': T + 'metal_dark'}, kind='block',
              notes='Boiler: riveted drum casing, firebox door, steam pipes on top.')
    m.box((0, 0, 0), (16, 14, 16), 'plate', faces={'north': 'door', 'up': 'top'})
    for z in (3, 11):
        m.box((0, 14, z), (16, 16, z + 2), 'pipe')
    m.box((6, 14, 0), (10, 16, 16), 'pipe')
    models.append(m)

    m = Model('engine/diesel', {'body': T + 'engine_green', 'head': T + 'metal_dark', 'grille': T + 'grille',
                                'pipe': T + 'pipe'}, kind='block',
              notes='Diesel: engine block with a row of cylinder heads and an exhaust.')
    m.box((0, 0, 0), (16, 12, 16), 'body', faces={'north': 'grille', 'south': 'grille'})
    for z in (1, 6, 11):
        m.box((2, 12, z), (10, 15, z + 4), 'head')
    m.box((11, 12, 2), (15, 16, 14), 'pipe')
    models.append(m)

    m = Model('engine/turbine', {'casing': T + 'metal_light', 'fan': T + 'fan', 'band': T + 'metal_dark'},
              kind='block', notes='Gas turbine: light casing with an intake fan on the front.')
    m.box((0, 0, 0), (16, 16, 16), 'casing', faces={'north': 'fan'})
    for z in (4, 10):
        m.box((-0.25, -0.25, z), (16.25, 16.25, z + 2), 'band', skip=('north', 'south'))
    models.append(m)

    m = Model('engine/reactor', {'body': T + 'reactor_body', 'window': T + 'reactor_window', 'top': T + 'metal_dark'},
              kind='block', notes='Nuclear reactor: shielded vessel with a glowing core window and hazard trim.')
    m.box((0, 0, 0), (16, 16, 16), 'body', faces={'north': 'window', 'up': 'top'})
    models.append(m)

    m = Model('engine/piston', {'body': T + 'metal_dark', 'cyl': T + 'cylinder', 'hub': T + 'brass'}, kind='block',
              notes='Aircraft piston engine: radial cylinders round a hub on the front.')
    m.box((0, 0, 3), (16, 16, 16), 'body')
    m.box((6, 6, 0), (10, 10, 3), 'hub')
    for k in range(9):
        a = 2 * math.pi * k / 9
        cx, cy = 8 + 5.2 * math.cos(a), 8 + 5.2 * math.sin(a)
        m.box((cx - 1.4, cy - 1.4, 0.5), (cx + 1.4, cy + 1.4, 3), 'cyl')
    models.append(m)

    m = Model('engine/jet', {'nacelle': T + 'metal_light', 'fan': T + 'fan', 'exhaust': T + 'exhaust'}, kind='block',
              notes='Jet engine: nacelle with a fan intake on the front and an exhaust nozzle behind.')
    m.box((0, 0, 0), (16, 16, 16), 'nacelle', faces={'north': 'fan', 'south': 'exhaust'})
    models.append(m)

    # ------------------------------------------------------------ the controls the pilot holds
    m = Model('control/controls', {'base': T + 'metal_dark', 'stick': T + 'metal_light', 'grip': T + 'grip',
                                   'red': T + 'red'}, kind='held',
              notes='Held control stick, replacing the plain stick item.')
    m.box((5.5, 0, 5.5), (10.5, 2, 10.5), 'base')
    m.box((7.5, 2, 7.5), (8.5, 11, 8.5), 'stick')
    m.box((6.75, 10, 6.75), (9.25, 16, 9.25), 'grip')
    m.box((7.4, 16, 6.9), (8.6, 16.6, 8.1), 'red')
    m.box((7.25, 13.5, 6.25), (8.75, 14.5, 6.75), 'red')  # trigger
    models.append(m)

    # ------------------------------------------------------------ modern 5-inch gun (two parts)
    tex = {'house': T + 'gun_haze', 'plain': T + 'gun_haze_plain', 'dark': T + 'metal_dark',
           'barrel': T + 'barrel', 'bore': T + 'bore', 'port': T + 'black'}
    m = Model('naval/gun_5in_mount', tex, scale=(1.25, 1.25, 1.25), pivot=(8, 0, 8),
              notes='Modern 5-inch gun house: faceted, low radar profile. Turns about its pivot.')
    m.prism((8, 9), 15, 0, 3, 'dark')                                  # training ring
    m.box((-8, 3, -12), (24, 13, 30), 'house', faces={'up': 'plain'})  # lower house
    m.box((-8, 3, -15), (24, 13, -12), 'house', rot=('x', 22.5, (8, 3, -12)))  # sloped face, leaning back
    m.box((-2, 13, -6), (18, 19, 28), 'house', faces={'up': 'plain'})  # upper house
    m.box((-2, 13, -9), (18, 19, -6), 'house', rot=('x', 22.5, (8, 13, -6)))
    # 45-degree side facets from the lower house up to the roof, with fillers underneath
    m.box((-8, 12, -6), (0.49, 13, 28), 'house', rot=('z', 45, (-8, 13, 11)))
    m.box((15.51, 12, -6), (24, 13, 28), 'house', rot=('z', -45, (24, 13, 11)))
    for (a, b) in [(-7, 14), (-6, 15), (-4, 17)]:
        m.box((a, 13, -6), (-2, b, 28), 'plain')
        m.box((18, 13, -6), (16 - a + 2, b, 28), 'plain')
    m.box((5, 6, -15.6), (11, 12.5, -15), 'port', rot=('x', 22.5, (8, 3, -12)))  # gun port, on the slope
    m.box((2, 19, 16), (10, 20, 24), 'plain')                          # roof hatch
    m.box((12, 19, 18), (14, 23, 20), 'dark')                          # small antenna post
    m.attach['barrel'] = [8, 10, -12]
    models.append(m)

    m = Model('naval/gun_5in_barrel', tex, scale=(1.25, 1.25, 2.2), pivot=(8, 8, 32),
              notes='Barrel for the 5-inch gun; elevates about its root (pivot), muzzle at -Z.')
    m.box((5.5, 5.5, 24), (10.5, 10.5, 32), 'dark')                    # slide at the root
    m.prism((8, 8), 1.3, -13, 24, 'barrel', axis='z')
    m.prism((8, 8), 1.6, -15.99, -13, 'barrel', axis='z')                 # muzzle
    m.box((7, 7, -16), (9, 9, -15.99), 'bore', skip=('south', 'up', 'down', 'west', 'east'))
    models.append(m)

    # ------------------------------------------------------------ WW2 twin main turret (two parts)
    tex = {'house': T + 'gun_ocean', 'plain': T + 'gun_ocean_plain', 'dark': T + 'metal_dark',
           'barrel': T + 'barrel', 'bore': T + 'bore', 'bag': T + 'blast_bag', 'port': T + 'black'}
    m = Model('naval/twin_turret_ww2', tex, scale=(1.5, 1.5, 1.5), pivot=(8, 0, 8),
              notes='WW2 twin main-battery turret: armoured house, sloped face, rangefinder.')
    m.prism((8, 10), 16, 0, 3, 'dark')                                 # barbette ring top
    m.box((-10, 3, -10), (26, 19, 30), 'house', faces={'up': 'plain'})
    m.box((-10, 3, -15), (26, 19, -10), 'house', rot=('x', 22.5, (8, 3, -10)))
    m.box((-10.5, 19, -10.5), (26.5, 20, 30.5), 'plain')               # roof plate with a lip
    m.box((-16, 12, 19), (32, 16, 23), 'dark')                         # rangefinder
    m.box((-16, 11, 18), (-12, 17, 24), 'house')
    m.box((28, 11, 18), (32, 17, 24), 'house')
    for x in (-3, 15):                                                 # sighting hoods
        m.box((x, 20, -7), (x + 4, 23, -1), 'plain')
    for x in (0, 12):                                                  # gun ports, on the slope
        m.box((x, 6, -15.6), (x + 4, 15, -15), 'port', rot=('x', 22.5, (8, 3, -10)))
    m.box((4, 20, 21), (12, 21, 28), 'plain')                          # roof hatch
    for z in (6, 12):                                                  # ventilators
        m.box((-6, 20, z), (-3, 22, z + 3), 'dark')
        m.box((19, 20, z), (22, 22, z + 3), 'dark')
    m.attach['barrels'] = [8, 10, -11]
    models.append(m)

    m = Model('naval/twin_turret_ww2_barrels', tex, scale=(1.5, 1.5, 2.4), pivot=(8, 8, 32),
              notes='Pair of barrels for the WW2 twin turret; elevate together about the root.')
    for cx in (2, 14):
        m.prism((cx, 8), 2.6, 24, 32, 'bag', axis='z')                 # blast bags
        m.prism((cx, 8), 1.5, -13, 24, 'barrel', axis='z')
        m.prism((cx, 8), 1.8, -15.99, -13, 'barrel', axis='z')
        m.box((cx - 1.1, 6.9, -16), (cx + 1.1, 9.1, -15.99), 'bore', skip=('south', 'up', 'down', 'west', 'east'))
    models.append(m)

    # ------------------------------------------------------------ munitions
    m = Model('munition/shell', {'body': T + 'shell', 'band': T + 'copper', 'tip': T + 'metal_dark'},
              kind='munition', scale=(1, 1, 1), pivot=(8, 8, 8),
              notes='Gun shell in flight. Scale it per calibre (small, medium, large).')
    m.prism((8, 8), 1.6, 4, 14, 'body', axis='z')
    m.prism((8, 8), 1.75, 11, 12.5, 'band', axis='z')
    m.prism((8, 8), 1.15, 1.5, 4, 'body', axis='z')
    m.prism((8, 8), 0.6, 0, 1.5, 'tip', axis='z')
    models.append(m)

    m = Model('munition/torpedo', {'body': T + 'torpedo', 'nose': T + 'torpedo_nose', 'fin': T + 'metal_dark',
                                   'prop': T + 'brass'}, kind='munition', scale=(2, 2, 2), pivot=(8, 8, 8),
              notes='Torpedo, about 0.6 m across and 7 m long at its default scale.')
    m.prism((8, 8), 2.5, -10, 24, 'body', axis='z')
    m.prism((8, 8), 2.0, -13, -10, 'nose', axis='z')
    m.prism((8, 8), 1.2, -15, -13, 'nose', axis='z')
    m.prism((8, 8), 2.0, 24, 27, 'body', axis='z')
    m.prism((8, 8), 1.2, 27, 30, 'fin', axis='z')
    m.box((7.75, 4, 26), (8.25, 12, 29.5), 'fin')                      # fins
    m.box((4, 7.75, 26), (12, 8.25, 29.5), 'fin')
    m.box((7.6, 5.5, 30), (8.4, 10.5, 30.6), 'prop')                   # propellers
    m.box((5.5, 7.6, 30.6), (10.5, 8.4, 31.2), 'prop')
    models.append(m)

    m = Model('munition/missile', {'body': T + 'missile', 'nose': T + 'missile_nose', 'fin': T + 'metal_dark',
                                   'exhaust': T + 'exhaust'}, kind='munition', scale=(2, 2, 2), pivot=(8, 8, 8),
              notes='Anti-ship or air-to-air missile; about 0.5 m across and 5.5 m long at its default scale.')
    m.prism((8, 8), 2.0, -8, 28, 'body', axis='z')
    m.box((6.6, 6.6, 28), (9.4, 9.4, 28.01), 'exhaust', skip=('north', 'up', 'down', 'west', 'east'))
    m.prism((8, 8), 1.5, -11.5, -8, 'nose', axis='z')
    m.prism((8, 8), 0.8, -14, -11.5, 'nose', axis='z')
    for f, t in [((7.75, 2.5, 2), (8.25, 13.5, 6)), ((2.5, 7.75, 2), (13.5, 8.25, 6))]:  # mid wings
        m.box(f, t, 'fin')
    for f, t in [((7.75, 3, 22), (8.25, 13, 28)), ((3, 7.75, 22), (13, 8.25, 28))]:      # tail fins
        m.box(f, t, 'fin')
    models.append(m)

    m = Model('munition/bomb', {'body': T + 'bomb', 'nose': T + 'bomb_nose', 'fin': T + 'olive'},
              kind='munition', scale=(0.8, 0.8, 0.8), pivot=(8, 8, 8),
              notes='WW2-style general-purpose bomb with a box tail.')
    m.prism((8, 8), 3.4, 2, 18, 'body', axis='z')
    m.prism((8, 8), 2.6, -1, 2, 'nose', axis='z')
    m.prism((8, 8), 1.5, -2.5, -1, 'nose', axis='z')
    m.prism((8, 8), 2.6, 18, 22, 'body', axis='z')
    m.prism((8, 8), 1.4, 22, 27, 'fin', axis='z')
    for f, t in [((4.5, 4.5, 23), (11.5, 5, 30)), ((4.5, 11, 23), (11.5, 11.5, 30)),
                 ((4.5, 4.5, 23), (5, 11.5, 30)), ((11, 4.5, 23), (11.5, 11.5, 30))]:  # box tail
        m.box(f, t, 'fin')
    m.box((7.8, 5, 23), (8.2, 11, 30), 'fin')                          # tail struts
    m.box((5, 7.8, 23), (11, 8.2, 30), 'fin')
    models.append(m)

    # ------------------------------------------------------------ aircraft gun
    m = Model('aircraft/wing_gun', {'jacket': T + 'cooling_jacket', 'barrel': T + 'barrel', 'bore': T + 'bore',
                                    'body': T + 'metal_dark'}, scale=(0.7, 0.7, 0.7), pivot=(8, 8, 20),
              notes='Wing-mounted machine gun or cannon; muzzle at -Z.')
    m.box((6.5, 6.5, 16), (9.5, 9.5, 28), 'body')
    m.box((7, 9.5, 19), (9, 10.5, 26), 'body')                         # feed cover
    m.prism((8, 8), 1.3, 2, 16, 'jacket', axis='z')
    m.prism((8, 8), 0.6, -12, 2, 'barrel', axis='z')
    m.prism((8, 8), 0.85, -14, -12, 'barrel', axis='z')
    models.append(m)

    # ------------------------------------------------------------ tank turret (two parts)
    tex = {'hull': T + 'olive', 'plain': T + 'olive_plain', 'dark': T + 'metal_dark', 'barrel': T + 'barrel_olive',
           'bore': T + 'bore', 'glass': T + 'periscope'}
    m = Model('tank/turret', tex, scale=(1.25, 1.25, 1.25), pivot=(8, 0, 8),
              notes='Medium tank turret with mantlet, cupola and bustle.')
    m.box((-6, 0, -8), (22, 12, 24), 'hull', faces={'up': 'plain'})
    m.box((-3, 12, -4), (19, 16, 22), 'hull', faces={'up': 'plain'})
    m.box((-6, 0, -12), (22, 12, -8), 'hull', rot=('x', 22.5, (8, 0, -8)))
    m.box((-3, 12, -7), (19, 16, -4), 'hull', rot=('x', 22.5, (8, 12, -4)))
    m.box((1, 2, -16), (15, 12, -11), 'dark')                          # mantlet
    m.box((-4, 2, 24), (20, 11, 31), 'hull')                           # bustle
    m.prism((13, 14), 3.5, 16, 20, 'plain')                            # cupola
    m.box((10, 18, 10), (16, 19.5, 10.6), 'glass')
    m.box((-1, 16, 4), (4, 17, 9), 'plain')                            # loader hatch
    for x in (-8, 22):                                                 # smoke dischargers
        m.box((x, 6, -4), (x + 2, 9, 2), 'dark')
    m.box((17, 16, 24), (18, 32, 25), 'dark')                          # antenna
    m.attach['barrel'] = [8, 7, -14]
    models.append(m)

    m = Model('tank/gun', tex, scale=(1.25, 1.25, 1.7), pivot=(8, 8, 32),
              notes='Tank main gun with muzzle brake; elevates about its root.')
    m.box((6, 6, 26), (10, 10, 32), 'dark')
    m.prism((8, 8), 1.1, -12, 26, 'barrel', axis='z')
    m.prism((8, 8), 1.7, 2, 9, 'barrel', axis='z')                     # fume extractor
    m.box((6.2, 6.6, -15.99), (9.8, 9.4, -12), 'dark')                    # muzzle brake
    m.box((7.1, 7.1, -16), (8.9, 8.9, -15.99), 'bore', skip=('south', 'up', 'down', 'west', 'east'))
    models.append(m)

    return models
