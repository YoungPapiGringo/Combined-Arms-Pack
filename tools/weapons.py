"""Second batch of weapon, sensor and munition models. Same conventions as models.py.

Two-part weapons are a mount (turns about its pivot) and a second part that elevates about its root.
The plugin puts the second part's pivot at the mount's attach point.
"""
from models import Model

T = 'combinedarms:item/'


def _t(**kw):
    return {k: T + v for k, v in kw.items()}


HAZE = _t(house='gun_haze', plain='gun_haze_plain', dark='metal_dark', barrel='barrel', bore='bore', port='black')
OCEAN = _t(house='gun_ocean', plain='gun_ocean_plain', dark='metal_dark', barrel='barrel', bore='bore', port='black',
           bag='blast_bag')

_END = ('south', 'up', 'down', 'west', 'east')


def _barrel(m, cx, cy, r, z0, z1, tex='barrel', muzzle=0.25, muzzle_len=3, bore=True):
    """A round barrel from its root at z1 to its muzzle at z0, with a slightly thicker muzzle."""
    z0 = max(z0, -15.9)
    m.prism((cx, cy), r, z0 + muzzle_len, z1, tex, axis='z')
    m.prism((cx, cy), r + muzzle, z0, z0 + muzzle_len, tex, axis='z')
    if bore:
        b = r * 0.75
        m.box((cx - b, cy - b, z0 - 0.06), (cx + b, cy + b, z0), 'bore', skip=_END)


def _tube(m, cx, cy, r, z0, z1, tex, front=None, back=None):
    """A launch tube along Z with pictures on its ends."""
    m.prism((cx, cy), r, z0, z1, tex, axis='z')
    if front:
        m.box((cx - r * 0.92, cy - r * 0.92, z0 - 0.09), (cx + r * 0.92, cy + r * 0.92, z0 - 0.05), front, skip=_END)
        m.elements[-1]['faces']['north']['uv'] = [0, 0, 16, 16]
    if back:
        m.box((cx - r * 0.92, cy - r * 0.92, z1 + 0.05), (cx + r * 0.92, cy + r * 0.92, z1 + 0.09), back,
              skip=('north', 'up', 'down', 'west', 'east'))
        m.elements[-1]['faces']['south']['uv'] = [0, 0, 16, 16]


def _picture(m, face):
    """Stretches the whole texture over the last box's face."""
    m.elements[-1]['faces'][face]['uv'] = [0, 0, 16, 16]


def build_more_models():
    out = []

    def add(m):
        out.append(m)
        return m

    # ============================================================ modern naval
    m = add(Model('naval/ciws_mount', _t(white='dome', plain='gun_haze_plain', dark='metal_dark', panel='gun_haze'),
                  scale=(1.1, 1.1, 1.1), notes='Close-in weapon system: turning base, yoke and radar dome.'))
    m.prism((8, 8), 9, 0, 2, 'dark')
    m.box((-1, 2, 0), (17, 8, 17), 'panel', faces={'up': 'plain'})
    m.box((-2, 8, 4), (1.5, 20, 13), 'plain')                       # yoke arms
    m.box((14.5, 8, 4), (18, 20, 13), 'plain')
    m.box((2.5, 17, 5), (13.5, 22, 14), 'plain')                    # radar housing
    m.prism((8, 9.5), 5, 22, 29, 'white')                           # dome
    m.prism((8, 9.5), 3.8, 29, 31, 'white')
    m.prism((8, 9.5), 2, 31, 32, 'white')
    m.box((3, 8, 15), (13, 15, 19), 'dark')                         # electronics
    m.attach['barrels'] = [8, 13, 8]

    m = add(Model('naval/ciws_barrels', _t(dark='metal_dark', barrel='barrel', bore='bore', drum='gun_haze'),
                  scale=(1.1, 1.1, 1.1), pivot=(8, 8, 18),
                  notes='CIWS gun: six barrels and an ammunition drum. Elevates about its pivot; can also spin.'))
    m.prism((8, 5.5), 4, 12, 24, 'drum', axis='z')
    m.box((5.5, 6, 8), (10.5, 11, 22), 'dark')
    for dx, dy in ((0, 1.5), (1.3, 0.75), (1.3, -0.75), (0, -1.5), (-1.3, -0.75), (-1.3, 0.75)):
        m.box((8 + dx - 0.45, 8.6 + dy - 0.45, -10), (8 + dx + 0.45, 8.6 + dy + 0.45, 8), 'barrel', faces={'north': 'bore'})
    for z in (-8.5, 0):
        m.prism((8, 8.6), 2.3, z, z + 1.2, 'dark', axis='z')

    m = add(Model('naval/vls_8cell', _t(frame='gun_haze_plain', lid='cell_hatch', dark='metal_dark'),
                  scale=(1.5, 1.5, 1.5), notes='Eight-cell vertical launcher, flush in the deck. Cells are the attach points.'))
    m.box((-4, 0, -12), (20, 2, 28), 'frame')
    m.box((7, 2, -11), (9, 2.6, 27), 'dark')                        # exhaust uptake between the rows
    n = 0
    for x in (-3, 9.5):
        for z in (-11, -1.3, 8.4, 18.1):
            m.box((x, 2, z), (x + 9.5, 3.2, z + 8.8), 'lid')
            _picture(m, 'up')
            n += 1
            m.attach[f'cell{n}'] = [x + 4.75, 3, z + 4.4]

    m = add(Model('naval/vls_hatch', _t(lid='cell_hatch', dark='metal_dark'), scale=(1.5, 1.5, 1.5), pivot=(8, 0, 13),
                  notes='One cell lid on its own, hinged at the back, for opening on launch.'))
    m.box((3.25, 0, 3.6), (12.75, 1.2, 12.4), 'lid')
    _picture(m, 'up')
    m.box((4, -0.2, 12.4), (12, 1, 13.4), 'dark')

    m = add(Model('naval/ssm_launcher', _t(tube='gun_haze_plain', dark='metal_dark', cover='tube_cover_round', back='tube_open'),
                  scale=(1.6, 1.6, 1.6), notes='Four anti-ship missile canisters on a fixed ramp.'))
    m.box((-3, 0, -4), (19, 1, 22), 'dark')
    n = 0
    for y in (6.5, 14):
        for x in (3.8, 12.2):
            _tube(m, x, y, 3.4, -12, 28, 'tube', 'cover', 'back')
            for z in (-8, 6, 22):
                m.box((x - 3.8, y - 3.8, z), (x + 3.8, y + 3.8, z + 1.2), 'dark')
            n += 1
            m.attach[f'tube{n}'] = [x, y, -12]
    for z in (-3, 18):
        m.box((0, 1, z), (16, 4, z + 2), 'dark')

    m = add(Model('naval/torpedo_tubes_triple', _t(tube='gun_haze_plain', dark='metal_dark', mouth='tube_open'),
                  scale=(1.1, 1.1, 1.1), notes='Triple lightweight torpedo tubes on a turning base.'))
    m.prism((8, 8), 5, 0, 3, 'dark')
    m.box((4, 3, 2), (12, 6, 16), 'dark')
    for n, (x, y) in enumerate(((4.6, 8.8), (11.4, 8.8), (8, 14.4)), 1):
        _tube(m, x, y, 3.2, -14, 30, 'tube', 'mouth', None)
        m.prism((x, y), 3.6, -14, -12, 'dark', axis='z')
        m.prism((x, y), 3.6, 24, 30, 'dark', axis='z')
        m.attach[f'tube{n}'] = [x, y, -14]

    m = add(Model('naval/gun_30mm_mount', HAZE, scale=(0.9, 0.9, 0.9),
                  notes='Small remote-controlled gun mount with a camera ball.'))
    m.prism((8, 8), 7, 0, 2, 'dark')
    m.box((2, 2, 2), (14, 9, 15), 'house', faces={'up': 'plain'})
    m.box((1, 9, 4), (3.5, 19, 13), 'plain')
    m.box((12.5, 9, 4), (15, 19, 13), 'plain')
    m.box((14.9, 10, 5), (19, 18, 14), 'house')                     # ammunition box
    m.box((-1.5, 15, 4), (1, 20, 9), 'dark', faces={'north': 'port'})  # camera
    m.attach['barrel'] = [8, 14, 7]

    m = add(Model('naval/gun_30mm_barrel', HAZE, scale=(0.9, 0.9, 0.9), pivot=(8, 8, 18), notes='Barrel for the 30 mm mount.'))
    m.box((5.5, 5.5, 8), (10.5, 11, 26), 'dark')
    _barrel(m, 8, 8, 0.8, -15.9, 8, muzzle=0.5, muzzle_len=2.5)
    m.prism((8, 8), 1.3, 2, 8, 'dark', axis='z')

    m = add(Model('naval/sam_launcher_mount', HAZE, scale=(1.2, 1.2, 1.2), notes='Turning base for the point-defence missile box.'))
    m.prism((8, 8), 7, 0, 3, 'dark')
    m.prism((8, 8), 4, 3, 7, 'plain')
    m.box((-1.5, 6, 3), (17.5, 9, 13), 'house', faces={'up': 'plain'})
    m.box((-1.5, 9, 4), (1, 18, 12), 'plain')
    m.box((15, 9, 4), (17.5, 18, 12), 'plain')
    m.attach['launcher'] = [8, 15, 8]

    m = add(Model('naval/sam_launcher_box', _t(house='gun_haze', plain='gun_haze_plain', dark='metal_dark', cover='tube_cover'),
                  scale=(1.2, 1.2, 1.2), pivot=(8, 8, 8), notes='Missile box with 21 cells; elevates about its pivot.'))
    m.box((1.5, 0.5, -8), (14.5, 14.5, 20), 'house', faces={'up': 'plain', 'north': 'dark'})
    n = 0
    for row in range(3):
        for col in range(3):
            x, y = 2.4 + col * 3.9, 1.4 + row * 4.3
            m.box((x, y, -8.6), (x + 3.4, y + 3.6, -8), 'dark', faces={'north': 'cover'})
            _picture(m, 'north')
            n += 1
            m.attach[f'cell{n}'] = [x + 1.7, y + 1.8, -8.6]

    # ============================================================ WW2 naval
    m = add(Model('naval/triple_turret_16in', OCEAN, scale=(3.2, 3.2, 3.2),
                  notes='Battleship triple turret. About 9 blocks wide at its default scale.'))
    m.prism((8, 10), 15.5, 0, 2.5, 'dark')
    m.box((-14, 2.5, -8), (30, 13, 30), 'house', faces={'up': 'plain'})
    m.box((-14, 2.5, -12), (30, 13, -8), 'house', rot=('x', 22.5, (8, 2.5, -8)))
    m.box((-14.4, 13, -8.6), (30.4, 13.8, 30.4), 'plain')           # roof plate
    m.box((-16, 7.5, 21), (32, 11, 24.5), 'dark')                   # rangefinder
    for x in (-16, 29.5):
        m.box((x, 6.8, 20.4), (x + 2.5, 11.6, 25), 'house')
    for x in (-4.5, 6.25, 17):
        m.box((x, 4.5, -12.6), (x + 3.5, 10.5, -12), 'port', rot=('x', 22.5, (8, 2.5, -8)))
    for x in (-9, 21):                                              # 20 mm tubs on the roof
        m.prism((x + 2, 20), 3.2, 13.8, 16, 'dark')
    m.box((4, 13.8, 22), (12, 14.8, 28), 'plain')
    for x in (-10, 24):                                             # periscopes
        m.box((x, 13.8, -4), (x + 2, 15.6, -1), 'dark')
    m.attach['barrels'] = [8, 7.4, -8.5]

    m = add(Model('naval/triple_turret_16in_barrels', OCEAN, scale=(3.2, 3.2, 4.4), pivot=(8, 8, 32),
                  notes='Three battleship barrels; elevate together about their root.'))
    for cx in (-2.75, 8, 18.75):
        m.prism((cx, 8), 2.4, 24, 32, 'bag', axis='z')
        m.prism((cx, 8), 1.9, 8, 24, 'barrel', axis='z')
        m.prism((cx, 8), 1.5, -13, 8, 'barrel', axis='z')
        m.prism((cx, 8), 1.7, -15.9, -13, 'barrel', axis='z')
        m.box((cx - 1, 7, -15.99), (cx + 1, 9, -15.9), 'bore', skip=_END)
        _picture(m, 'north')

    m = add(Model('naval/gun_5in38_twin', OCEAN, scale=(1.35, 1.35, 1.35),
                  notes='WW2 twin 5-inch dual-purpose mount: rounded gun house, high elevation.'))
    m.prism((8, 9), 13, 0, 2, 'dark')
    m.box((-5, 2, -4), (21, 19, 24), 'house', faces={'up': 'plain'})
    m.box((-5, 2, -8), (21, 19, -4), 'house', rot=('x', 22.5, (8, 2, -4)))
    m.box((-3, 19, -2), (19, 21, 22), 'plain')
    for x in (-0.5, 11):
        m.box((x, 6, -8.6), (x + 5.5, 18, -8), 'port', rot=('x', 22.5, (8, 2, -4)))
    for x in (0, 11):
        m.box((x, 21, 4), (x + 5, 23.5, 10), 'plain')               # sight hoods
    m.box((-5.6, 6, 6), (-5, 16, 13), 'dark')                       # side doors
    m.box((21, 6, 6), (21.6, 16, 13), 'dark')
    m.attach['barrels'] = [8, 11, -4]

    m = add(Model('naval/gun_5in38_twin_barrels', OCEAN, scale=(1.35, 1.35, 1.8), pivot=(8, 8, 30),
                  notes='Barrels for the twin 5-inch mount.'))
    for cx in (2.25, 13.75):
        m.prism((cx, 8), 2.2, 22, 31, 'bag', axis='z')
        _barrel(m, cx, 8, 1.15, -9, 22, muzzle=0.3, muzzle_len=2)

    m = add(Model('naval/aa_40mm_quad_mount', OCEAN, scale=(1.15, 1.15, 1.15),
                  notes='Quadruple 40 mm anti-aircraft mount with a splinter shield and crew seats.'))
    m.prism((8, 9), 12, 0, 1.5, 'dark')
    m.box((-4, 1.5, 0), (20, 4, 22), 'plain')
    m.box((-1.5, 4, 5), (1, 15, 15), 'plain')                       # trunnion arms
    m.box((15, 4, 5), (17.5, 15, 15), 'plain')
    m.box((-7, 4, -5), (0.5, 17, -3.8), 'house')                    # shield, open in the middle
    m.box((15.5, 4, -5), (23, 17, -3.8), 'house')
    m.box((0.5, 4, -5), (15.5, 8, -3.8), 'house')
    m.box((-7, 4, -3.8), (-5.8, 14, 6), 'house')
    m.box((21.8, 4, -3.8), (23, 14, 6), 'house')
    for x in (-5, 17.5):                                            # pointer and trainer seats
        m.box((x, 4, 12), (x + 3.5, 7, 15.5), 'dark')
        m.box((x, 7, 15), (x + 3.5, 11, 16), 'dark')
    m.attach['barrels'] = [8, 13, 9]

    m = add(Model('naval/aa_40mm_quad_barrels', OCEAN, scale=(1.15, 1.15, 1.35), pivot=(8, 8, 22),
                  notes='Four 40 mm barrels with flash cones and loading trays.'))
    for cx in (3.2, 6, 10, 12.8):
        m.box((cx - 1.1, 6.6, 14), (cx + 1.1, 11, 27), 'dark')
        m.box((cx - 0.8, 11, 18), (cx + 0.8, 14.5, 22), 'dark')     # clips
        m.box((cx - 0.55, 7.4, -9), (cx + 0.55, 8.6, 14), 'barrel')
        m.box((cx - 1, 7, -12), (cx + 1, 9, -9), 'dark', faces={'north': 'bore'})
        _picture(m, 'north')
        m.box((cx - 0.9, 7.1, 6), (cx + 0.9, 8.9, 14), 'dark')      # recoil spring

    m = add(Model('naval/aa_20mm_mount', OCEAN, scale=(1, 1, 1), notes='Single 20 mm pedestal with a shield.'))
    m.prism((8, 8), 5, 0, 1.5, 'dark')
    m.prism((8, 8), 2.6, 1.5, 14, 'plain')
    m.box((5.5, 14, 6), (10.5, 18, 10), 'dark')
    m.box((-3, 10, 1), (6, 25, 2), 'house')
    m.box((10, 10, 1), (19, 25, 2), 'house')
    m.box((6, 10, 1), (10, 16, 2), 'house')
    m.attach['barrel'] = [8, 19, 8]

    m = add(Model('naval/aa_20mm_barrel', OCEAN, scale=(1, 1, 1.15), pivot=(8, 8, 18), notes='20 mm gun with its drum and shoulder rests.'))
    m.box((6.8, 6.6, 8), (9.2, 9.4, 26), 'dark')
    m.prism((8, 16), 3, 9.4, 12.4, 'dark')                          # drum
    _barrel(m, 8, 8, 0.6, -13, 8, muzzle=0.35, muzzle_len=2, bore=False)
    m.prism((8, 8), 1.05, 0, 8, 'dark', axis='z')
    for x in (4.6, 10.2):
        m.box((x, 6.5, 26), (x + 1.2, 10, 30), 'dark')
    m.box((4.6, 7.5, 24.8), (11.4, 8.7, 26), 'dark')

    m = add(Model('naval/torpedo_tubes_quint', _t(tube='gun_ocean_plain', dark='metal_dark', mouth='tube_open', house='gun_ocean'),
                  scale=(2, 2, 2), notes='WW2 five-tube torpedo mount. Turns to fire over the side.'))
    m.prism((8, 8), 9, 0, 2, 'dark')
    m.box((-5, 2, -2), (21, 4, 18), 'dark')
    for n in range(5):
        cx = -3.2 + n * 5.6
        _tube(m, cx, 6.6, 2.5, -16 + 0.1, 30, 'tube', 'mouth', None)
        for z in (-10, 4, 18):
            m.box((cx - 2.75, 3.9, z), (cx + 2.75, 9.4, z + 1), 'dark')
        m.attach[f'tube{n + 1}'] = [cx, 6.6, -15.9]
    m.box((2, 9.1, 10), (14, 15, 20), 'house')                      # operator's shield

    m = add(Model('naval/depth_charge_rack', _t(frame='gun_ocean_plain', dark='metal_dark', drum='depth_charge', cap='depth_charge_end'),
                  scale=(1.4, 1.4, 1.4), notes='Stern rack that rolls depth charges off toward +Z (astern).'))
    for x in (0.5, 14):
        m.box((x, 0, -12), (x + 1.5, 2, 30), 'frame')
        m.box((x, 10, -12), (x + 1.5, 11.2, 30), 'frame')
        for z in (-12, 1.5, 15, 28.5):
            m.box((x, 2, z), (x + 1.5, 10, z + 1.5), 'frame')
    for z in (-7, 2, 11, 20):
        m.prism((6, z), 3.8, 2.2, 13.8, 'drum', axis='x', faces={'west': 'cap', 'east': 'cap'})
    m.attach['release'] = [8, 6, 30]

    m = add(Model('naval/k_gun', _t(plain='gun_ocean_plain', dark='metal_dark', drum='depth_charge', cap='depth_charge_end'),
                  scale=(1.1, 1.1, 1.1), notes='Depth-charge thrower; throws toward -Z.'))
    m.box((3, 0, 2), (13, 1.5, 15), 'dark')
    m.box((5.5, 1.5, 5), (10.5, 5, 12), 'plain')
    m.box((6, 3, 5.5), (10, 15, 9.5), 'plain', rot=('x', -45, (8, 5, 8)))
    m.prism((14.5, -0.5), 4, 2, 14, 'drum', axis='x', faces={'west': 'cap', 'east': 'cap'})
    m.attach['charge'] = [8, 14.5, -0.5]

    # ============================================================ sensors
    m = add(Model('sensor/radar_base', _t(plain='gun_haze_plain', dark='metal_dark'), notes='Pedestal for any turning radar antenna.'))
    m.prism((8, 8), 4, 0, 2, 'dark')
    m.prism((8, 8), 2.4, 2, 10, 'plain')
    m.prism((8, 8), 3.2, 10, 12, 'dark')
    m.attach['antenna'] = [8, 12, 8]

    m = add(Model('sensor/radar_air_search', _t(mesh='radar_mesh', frame='metal_light', dark='metal_dark'),
                  scale=(1.8, 1.8, 1.8), notes='Large open-mesh air-search antenna. Spin it about its pivot.'))
    m.box((7, 0, 7), (9, 4, 9), 'dark')
    m.box((-12, 4, 7.6), (28, 18, 7.9), 'mesh', skip=('up', 'down', 'west', 'east'))
    for y in (3.6, 17.4):
        m.box((-12.4, y, 7), (28.4, y + 1, 8.6), 'frame')
    for x in (-12.4, 1, 14, 27.4):
        m.box((x, 4.6, 7), (x + 1, 17.4, 8.6), 'frame')
    m.box((7.4, 6, -1), (8.6, 7.2, 7), 'frame')                     # feed arm
    m.box((3, 5.4, -3), (13, 7.8, -1), 'dark')

    m = add(Model('sensor/radar_navigation', _t(white='dome', dark='metal_dark'), scale=(1, 1, 1),
                  notes='Navigation radar bar. Spin it about its pivot.'))
    m.prism((8, 8), 2, 0, 2, 'dark')
    m.box((-6, 2, 6.4), (22, 5, 9.6), 'white')

    m = add(Model('sensor/radar_phased_array', _t(face='array_face', plain='gun_haze_plain'), scale=(2, 2, 2), pivot=(8, 8, 16),
                  notes='Flat phased-array face; put its back (+Z) against a superstructure wall.'))
    m.box((1, -3, 14), (15, 19, 16), 'plain', faces={'north': 'face'})
    _picture(m, 'north')
    m.box((-3, 1, 14.01), (19, 15, 16), 'plain', faces={'north': 'face'})
    _picture(m, 'north')
    m.box((0.5, 0.5, 14.02), (15.5, 15.5, 16), 'plain', faces={'north': 'face'}, rot=('z', 45, (8, 8, 15)))
    _picture(m, 'north')

    m = add(Model('sensor/radar_ww2', _t(mesh='radar_mesh', frame='gun_ocean_plain', dark='metal_dark'), scale=(1.4, 1.4, 1.4),
                  notes='WW2 "bedspring" air-warning radar. Spin it about its pivot.'))
    m.box((7, 0, 7), (9, 5, 9), 'dark')
    m.box((-2, 5, 8), (18, 25, 8.3), 'mesh', skip=('up', 'down', 'west', 'east'))
    for a in (-2.5, 7.5, 17.5):
        m.box((a, 4.5, 7.4), (a + 1, 25.5, 9), 'frame')
        m.box((-2.5, a + 7, 7.4), (18.5, a + 8, 9), 'frame')
    for x in (1, 5, 10, 14):                                        # dipoles
        for y in (8, 13, 18, 22):
            m.box((x, y, 5.5), (x + 1.2, y + 0.6, 7.4), 'frame')

    m = add(Model('sensor/gun_director_ww2', OCEAN, scale=(1.3, 1.3, 1.3), notes='WW2 gun director with its rangefinder and radar dish.'))
    m.prism((8, 8), 7, 0, 3, 'dark')
    m.box((0, 3, -1), (16, 15, 17), 'house', faces={'up': 'plain'})
    m.box((-9, 9, 5), (25, 12, 8.5), 'dark')
    for x in (-9.5, 23.5):
        m.box((x, 8.5, 4.5), (x + 2, 12.5, 9), 'plain')
    m.prism((8, 21), 5, 4, 5.5, 'plain', axis='z')                  # dish
    m.box((7.5, 20.5, 1.5), (8.5, 21.5, 4), 'dark')
    m.box((6.5, 15, 5.5), (9.5, 22, 9), 'dark')
    m.box((3, 7, -1.4), (6, 10, -1), 'port')
    m.box((10, 7, -1.4), (13, 10, -1), 'port')

    m = add(Model('sensor/fire_control_modern', _t(plain='gun_haze_plain', dish='dome', dark='metal_dark', house='gun_haze'),
                  scale=(1.1, 1.1, 1.1), notes='Modern fire-control illuminator: a round dish on a turning yoke.'))
    m.prism((8, 8), 5, 0, 3, 'dark')
    m.box((4, 3, 4), (12, 8, 13), 'house')
    for x in (0.5, 13.5):
        m.box((x, 6, 6), (x + 2, 18, 11), 'plain')
    m.box((2.5, 6, 6.5), (13.5, 8, 10.5), 'plain')
    m.prism((8, 15), 6, 2, 4.5, 'dish', axis='z')
    m.prism((8, 15), 4.2, 4.5, 9, 'plain', axis='z')
    m.box((7.4, 14.4, -0.5), (8.6, 15.6, 2), 'dark')

    # ============================================================ aircraft
    m = add(Model('aircraft/propeller', _t(blade='metal_dark', hub='red', tip='yellow'), scale=(1.8, 1.8, 1.8), pivot=(8, 8, 8),
                  notes='Four-bladed propeller with a spinner. Spin it about Z.'))
    m.prism((8, 8), 2.2, 6, 10, 'hub', axis='z')
    m.prism((8, 8), 1.4, 4.4, 6, 'hub', axis='z')
    for f, t, tip in (((6.6, 9, 7.6), (9.4, 21.5, 8.2), (6.6, 21.5, 7.6, 9.4, 23.5, 8.2)), ((6.6, -5.5, 7.6), (9.4, 7, 8.2), (6.6, -7.5, 7.6, 9.4, -5.5, 8.2)),
                      ((9, 6.6, 7.6), (21.5, 9.4, 8.2), (21.5, 6.6, 7.6, 23.5, 9.4, 8.2)), ((-5.5, 6.6, 7.6), (7, 9.4, 8.2), (-7.5, 6.6, 7.6, -5.5, 9.4, 8.2))):
        m.box(f, t, 'blade')
        m.box(tip[:3], tip[3:], 'tip')

    m = add(Model('aircraft/rocket_pod', _t(pod='gun_haze_plain', face='rocket_face', dark='metal_dark'), scale=(0.9, 0.9, 0.9), pivot=(8, 14, 8),
                  notes='Rocket pod with 19 tubes; hangs from its pivot.'))
    m.prism((8, 8), 4, -8, 22, 'pod', axis='z')
    m.box((4.2, 4.2, -8.02), (11.8, 11.8, -8.01), 'face', skip=_END)
    _picture(m, 'north')
    m.prism((8, 8), 3, 22, 24, 'dark', axis='z')
    m.box((7, 12, 3), (9, 14, 13), 'dark')
    m.attach['muzzle'] = [8, 8, -8]

    m = add(Model('aircraft/gun_pod', _t(pod='gun_haze_plain', dark='metal_dark', barrel='barrel', bore='bore'), scale=(0.9, 0.9, 0.9), pivot=(8, 14, 8),
                  notes='Cannon pod; hangs from its pivot.'))
    m.prism((8, 8), 3.4, -6, 22, 'pod', axis='z')
    m.prism((8, 8), 2.4, -9, -6, 'pod', axis='z')
    m.prism((8, 8), 2.2, 22, 26, 'pod', axis='z')
    m.box((6.6, 6.6, -14), (9.4, 9.4, -9), 'barrel', faces={'north': 'bore'})
    _picture(m, 'north')
    m.box((7, 11.4, 3), (9, 14, 13), 'dark')

    m = add(Model('aircraft/ball_turret', _t(skin='aluminum', glass='canopy_glass', dark='metal_dark'), scale=(1.3, 1.3, 1.3), pivot=(8, 8, 8),
                  notes='Bomber ball turret; turns and elevates about its centre.'))
    m.prism((8, 8), 7.5, 4.9, 11.1, 'skin', axis='y')
    m.prism((8, 8), 7.5, 4.9, 11.1, 'skin', axis='x')
    m.prism((8, 8), 7.5, 4.9, 11.1, 'skin', axis='z')
    m.box((5, 5, 0.2), (11, 11, 1), 'skin', faces={'north': 'glass'})
    _picture(m, 'north')
    m.attach['guns'] = [8, 8, 1]

    m = add(Model('aircraft/ball_turret_guns', _t(jacket='cooling_jacket', barrel='barrel', dark='metal_dark'), scale=(1.3, 1.3, 1.3), pivot=(8, 8, 12),
                  notes='Twin machine guns for the ball turret.'))
    for cx in (3.8, 12.2):
        m.box((cx - 0.8, 7.2, 0), (cx + 0.8, 8.8, 12), 'jacket')
        m.box((cx - 0.45, 7.55, -11), (cx + 0.45, 8.45, 0), 'barrel')

    m = add(Model('aircraft/missile_rail', _t(plain='gun_haze_plain', dark='metal_dark'), scale=(1, 1, 1), pivot=(8, 12, 8),
                  notes='Launch rail under a wing. A missile hangs at its attach point.'))
    m.box((7, 6, -6), (9, 8, 22), 'plain')
    m.box((7.3, 8, 0), (8.7, 12, 14), 'plain')
    m.box((7.2, 5.4, -4), (8.8, 6, 20), 'dark')
    m.attach['missile'] = [8, 4, 6]

    # ============================================================ tanks and vehicles
    tan = _t(hull='tan', plain='tan_plain', dark='metal_dark', barrel='barrel_tan', bore='bore', glass='periscope', sleeve='tan_plain')
    m = add(Model('tank/turret_modern', tan, scale=(1.45, 1.45, 1.45),
                  notes='Modern main battle tank turret: wedge armour, sights, bustle rack.'))
    m.prism((8, 8), 13, 0, 1.5, 'dark')
    m.box((-7, 1.5, -4), (23, 9.5, 22), 'hull', faces={'up': 'plain'})
    m.box((-7, 1.5, -12), (5, 9.4, -3), 'hull', rot=('y', 22.5, (5, 5, -4)))       # wedge cheeks
    m.box((11, 1.5, -12), (23, 9.4, -3), 'hull', rot=('y', -22.5, (11, 5, -4)))
    m.box((5, 2, -10), (11, 9, -4), 'dark')                         # mantlet
    m.box((-5, 2.5, 22), (21, 9, 30), 'hull', faces={'up': 'plain'})  # bustle
    m.box((-7, 9.5, 23), (23, 12.5, 24), 'dark')                    # bustle rack rail
    m.box((-1, 9.5, 2), (4.5, 13, 7), 'plain', faces={'north': 'glass'})   # gunner's sight
    m.prism((14, 9), 3.8, 9.5, 11.5, 'plain')                       # commander's hatch
    m.prism((14, 3), 1.6, 9.5, 15, 'plain')                         # panoramic sight
    m.box((12.9, 12, 1.3), (15.1, 14.5, 1.5), 'glass')
    m.box((-1, 9.5, 11), (5, 10.6, 18), 'plain')                    # loader's hatch
    for x in (-9, 23):
        for y in (5, 7.4):
            m.box((x, y, 6), (x + 2, y + 1.8, 13), 'dark')          # smoke launchers
    for x in (-4.5, 19.5):
        m.box((x, 9, 27), (x + 0.6, 31, 27.6), 'dark')              # antennas
    m.attach['barrel'] = [8, 5.5, -8]
    m.attach['roof_gun'] = [2, 10.6, 14]

    m = add(Model('tank/gun_modern', tan, scale=(1.45, 1.45, 2.0), pivot=(8, 8, 32), notes='120 mm smoothbore with thermal sleeve and bore evacuator.'))
    m.box((5.8, 5.8, 27), (10.2, 10.2, 32), 'dark')
    m.prism((8, 8), 1.3, 9, 27, 'sleeve', axis='z')
    m.prism((8, 8), 1.85, 2, 9, 'sleeve', axis='z')
    m.prism((8, 8), 1.2, -14, 2, 'sleeve', axis='z')
    m.prism((8, 8), 1.4, -15.9, -14, 'dark', axis='z')
    m.box((7.1, 7.1, -15.99), (8.9, 8.9, -15.9), 'bore', skip=_END)
    _picture(m, 'north')

    m = add(Model('tank/roof_gun', _t(dark='metal_dark', jacket='cooling_jacket', barrel='barrel', box='olive'), scale=(0.75, 0.75, 0.75), pivot=(8, 0, 12),
                  notes='Heavy machine gun on a ring mount, for tank roofs, trucks and rails.'))
    m.prism((8, 12), 1.4, 0, 8, 'dark')
    m.box((6.4, 8, 8), (9.6, 11.6, 20), 'dark')
    m.box((3, 7, 10), (6.4, 11, 15), 'box')
    m.prism((8, 9.8), 1, 0, 8, 'jacket', axis='z')
    m.prism((8, 9.8), 0.55, -14, 0, 'barrel', axis='z')
    for x in (6.6, 8.6):
        m.box((x, 9, 20), (x + 0.8, 12.6, 21.5), 'dark')

    # ============================================================ base defence
    olive = _t(hull='olive', plain='olive_plain', dark='metal_dark', barrel='barrel_olive', bore='bore', sand='sandbags')
    m = add(Model('base/flak_mount', olive, scale=(1.4, 1.4, 1.4), notes='Heavy anti-aircraft gun: cruciform base, pedestal and shield.'))
    m.box((6, 0, -14), (10, 2, 30), 'plain')
    m.box((-14, 0, 6), (30, 2, 10), 'plain')
    for x, z in ((-14, 5), (28, 5), (5, -14), (5, 28)):
        w, d = (2, 6) if x in (-14, 28) else (6, 2)
        m.box((x, 0, z), (x + w, 1, z + d), 'dark')
    m.prism((8, 8), 4, 2, 9, 'hull')
    m.box((2.5, 9, 4), (5, 17, 13), 'plain')
    m.box((11, 9, 4), (13.5, 17, 13), 'plain')
    m.box((-6, 6, -1), (5, 22, 0.2), 'hull')
    m.box((11, 6, -1), (22, 22, 0.2), 'hull')
    m.box((5, 6, -1), (11, 11, 0.2), 'hull')
    m.attach['barrel'] = [8, 14, 8]

    m = add(Model('base/flak_barrel', olive, scale=(1.4, 1.4, 1.9), pivot=(8, 8, 22), notes='Long anti-aircraft barrel with its cradle.'))
    m.box((6, 5, 6), (10, 11, 28), 'plain')
    m.box((6.6, 11, 2), (9.4, 13, 20), 'dark')                      # recuperator
    m.prism((8, 8), 1.3, -2, 6, 'barrel', axis='z')
    m.prism((8, 8), 1, -15.9, -2, 'barrel', axis='z')
    m.box((7.2, 7.2, -15.99), (8.8, 8.8, -15.9), 'bore', skip=_END)
    _picture(m, 'north')

    m = add(Model('base/howitzer_carriage', _t(hull='olive', plain='olive_plain', dark='metal_dark', tyre='black', hub='olive_plain'), scale=(1.3, 1.3, 1.3),
                  notes='Field howitzer carriage: split trails, wheels and shield.'))
    for x in (-4, 16.5):
        m.prism((7, 4), 7, x, x + 3.5, 'tyre', axis='x')
        m.prism((7, 4), 3.6, x - 0.3, x + 3.8, 'hub', axis='x')
    m.box((-0.5, 5.5, 2.5), (16.5, 8.5, 5.5), 'dark')               # axle
    m.box((2, 3, 5), (5, 6, 31), 'plain', rot=('y', -22.5, (4, 4, 5)))
    m.box((11, 3, 5), (14, 6, 31), 'plain', rot=('y', 22.5, (12, 4, 5)))
    m.box((-3, 6, -1), (5, 19, 0), 'hull')
    m.box((11, 6, -1), (19, 19, 0), 'hull')
    m.box((5, 6, -1), (11, 9, 0), 'hull')
    m.attach['barrel'] = [8, 12, 4]

    m = add(Model('base/howitzer_barrel', olive, scale=(1.3, 1.3, 1.6), pivot=(8, 8, 22), notes='Howitzer barrel, breech and recoil gear.'))
    m.box((5.5, 5.5, 20), (10.5, 10.5, 29), 'dark')
    m.box((6.4, 3.6, 4), (9.6, 6, 20), 'plain')
    m.prism((8, 8), 1.5, -6, 20, 'barrel', axis='z')
    m.box((5.8, 6.4, -10), (10.2, 9.6, -6), 'dark')                 # muzzle brake
    m.box((7, 7, -10.06), (9, 9, -10), 'bore', skip=_END)
    _picture(m, 'north')

    m = add(Model('base/sam_battery_mount', olive, scale=(1.6, 1.6, 1.6), notes='Turning base of a long-range missile battery.'))
    m.box((-6, 0, -8), (22, 3, 26), 'hull', faces={'up': 'plain'})
    for x in (-10, 22):
        for z in (-6, 20):
            m.box((x, 0, z), (x + 4, 1.5, z + 4), 'dark')
    m.prism((8, 10), 7, 3, 5, 'dark')
    m.box((0, 5, 14), (3, 13, 20), 'plain')
    m.box((13, 5, 14), (16, 13, 20), 'plain')
    m.attach['launcher'] = [8, 11, 17]

    m = add(Model('base/sam_battery_launcher', _t(hull='olive', plain='olive_plain', dark='metal_dark', cover='tube_cover'), scale=(1.6, 1.6, 1.6),
                  pivot=(8, 4, 24), notes='Four missile canisters; elevates about its pivot at the back.'))
    n = 0
    for x in (0.5, 8.4):
        for y in (4, 11.4):
            m.box((x, y, -14), (x + 7.1, y + 6.8, 30), 'hull', faces={'north': 'cover'})
            _picture(m, 'north')
            n += 1
            m.attach[f'cell{n}'] = [x + 3.5, y + 3.4, -14]
    for z in (-10, 6, 22):
        m.box((0, 3.4, z), (16, 18.8, z + 1.2), 'dark')

    m = add(Model('base/bunker_gun', _t(sand='sandbags', dark='metal_dark', jacket='cooling_jacket', barrel='barrel', box='olive'), scale=(1.1, 1.1, 1.1),
                  notes='Machine gun behind sandbags.'))
    m.box((-8, 0, -4), (24, 8, 2), 'sand')
    m.box((-6, 8, -3.4), (4, 11, 1.4), 'sand')
    m.box((12, 8, -3.4), (22, 11, 1.4), 'sand')
    m.box((-8, 0, 2), (-2, 8, 14), 'sand')
    m.box((18, 0, 2), (24, 8, 14), 'sand')
    m.prism((8, 8), 1.2, 0, 9, 'dark')
    m.box((6.6, 9, 4), (9.4, 12, 15), 'dark')
    m.box((3.6, 8, 6), (6.6, 11.4, 11), 'box')
    m.prism((8, 10.4), 1, -5, 4, 'jacket', axis='z')
    m.prism((8, 10.4), 0.5, -14, -5, 'barrel', axis='z')

    # ============================================================ munitions
    m = add(Model('munition/shell_heavy', _t(ring='yellow', body='shell_heavy', band='copper', tip='metal_dark'), kind='munition', scale=(2, 2, 2), pivot=(8, 8, 8),
                  notes='Battleship armour-piercing shell.'))
    m.prism((8, 8), 2.5, 4, 17, 'body', axis='z')
    m.prism((8, 8), 2.7, 13.5, 15.5, 'band', axis='z')
    m.prism((8, 8), 2.55, 5, 6, 'ring', axis='z')
    m.prism((8, 8), 1.9, 0.5, 4, 'body', axis='z')
    m.prism((8, 8), 1.0, -2, 0.5, 'tip', axis='z')

    m = add(Model('munition/tracer', _t(glow='tracer'), kind='munition', scale=(1, 1, 1), pivot=(8, 8, 8),
                  notes='Tracer round for small and medium guns. Show it at full brightness.'))
    m.box((7.6, 7.6, 0), (8.4, 8.4, 14), 'glow')
    m.glow('glow')

    m = add(Model('munition/rocket', _t(ring='yellow', body='rocket', nose='olive_plain', fin='metal_dark', exhaust='exhaust'), kind='munition', scale=(1, 1, 1),
                  pivot=(8, 8, 8), notes='Unguided aircraft rocket.'))
    m.prism((8, 8), 1.1, -4, 20, 'body', axis='z')
    m.prism((8, 8), 1.5, -9, -4, 'nose', axis='z')
    m.prism((8, 8), 1.55, -6, -5.2, 'ring', axis='z')
    m.prism((8, 8), 0.8, -11, -9, 'nose', axis='z')
    m.box((7.8, 4.6, 15), (8.2, 11.4, 20), 'fin')
    m.box((4.6, 7.8, 15), (11.4, 8.2, 20), 'fin')

    m = add(Model('munition/sam', _t(ring='yellow', body='missile_gray', nose='missile_nose', fin='metal_dark', exhaust='exhaust'), kind='munition', scale=(2, 2, 2),
                  pivot=(8, 8, 8), notes='Surface-to-air missile: long and thin with strakes.'))
    m.prism((8, 8), 1.4, -9, 28, 'body', axis='z')
    m.prism((8, 8), 1.45, -5, -4, 'ring', axis='z')
    m.prism((8, 8), 1.0, -13, -9, 'nose', axis='z')
    m.prism((8, 8), 0.5, -15.5, -13, 'nose', axis='z')
    for f, t in (((7.8, 5, 4), (8.2, 11, 20)), ((5, 7.8, 4), (11, 8.2, 20)), ((7.8, 3.4, 23), (8.2, 12.6, 28)), ((3.4, 7.8, 23), (12.6, 8.2, 28))):
        m.box(f, t, 'fin')

    m = add(Model('munition/aam', _t(ring='yellow', body='missile_gray', nose='missile_nose', fin='metal_light', exhaust='exhaust'), kind='munition',
                  scale=(1.2, 1.2, 1.2), pivot=(8, 8, 8), notes='Short-range air-to-air missile with nose canards.'))
    m.prism((8, 8), 1.0, -10, 24, 'body', axis='z')
    m.prism((8, 8), 1.05, 2, 3, 'ring', axis='z')
    m.prism((8, 8), 0.65, -12.5, -10, 'nose', axis='z')
    for f, t in (((7.85, 4.6, -7), (8.15, 11.4, -4)), ((4.6, 7.85, -7), (11.4, 8.15, -4)), ((7.85, 2.6, 18), (8.15, 13.4, 24)), ((2.6, 7.85, 18), (13.4, 8.15, 24))):
        m.box(f, t, 'fin')

    m = add(Model('munition/cruise_missile', _t(ring='yellow', body='missile_gray', nose='missile_nose', fin='metal_dark', exhaust='exhaust', intake='black'), kind='munition',
                  scale=(2.4, 2.4, 2.4), pivot=(8, 8, 8), notes='Cruise missile with flip-out wings.'))
    m.prism((8, 8), 1.9, -10, 26, 'body', axis='z')
    m.prism((8, 8), 1.95, -6, -5, 'ring', axis='z')
    m.prism((8, 8), 1.3, -13, -10, 'nose', axis='z')
    m.prism((8, 8), 0.7, -14.5, -13, 'nose', axis='z')
    m.box((-3, 7.7, 6), (19, 8.2, 9.5), 'fin')
    m.box((7.75, 8, 21), (8.25, 13.5, 25.5), 'fin')
    m.box((4, 7.75, 21), (12, 8.25, 25.5), 'fin')
    m.box((6.9, 5.2, 13), (9.1, 6.4, 19), 'body', faces={'north': 'intake'})
    m.box((6.8, 6.8, 26), (9.2, 9.2, 26.06), 'exhaust', skip=('north', 'up', 'down', 'west', 'east'))

    m = add(Model('munition/glide_bomb', _t(ring='yellow', body='bomb_gray', nose='missile_nose', fin='gun_haze_plain', glass='periscope'), kind='munition',
                  scale=(1.4, 1.4, 1.4), pivot=(8, 8, 8), notes='Guided glide bomb: seeker nose, strakes and swing-out wings.'))
    m.prism((8, 8), 2.4, -4, 20, 'body', axis='z')
    m.prism((8, 8), 2.45, -2.5, -1.5, 'ring', axis='z')
    m.prism((8, 8), 1.7, -7, -4, 'body', axis='z')
    m.prism((8, 8), 1.0, -10, -7, 'nose', axis='z')
    m.box((-6, 10.2, 5), (22, 10.7, 9), 'fin')
    m.box((6, 10.2, 1), (10, 11.4, 14), 'fin')
    for f, t in (((7.75, 3.2, 20), (8.25, 12.8, 25)), ((3.2, 7.75, 20), (12.8, 8.25, 25))):
        m.box(f, t, 'fin')
    m.prism((8, 8), 1.5, 20, 25, 'body', axis='z')

    m = add(Model('munition/depth_charge', _t(drum='depth_charge', cap='depth_charge_end'), kind='munition', scale=(1.2, 1.2, 1.2), pivot=(8, 8, 8),
                  notes='Depth charge drum.'))
    m.prism((8, 8), 4.5, 2, 14, 'drum', faces={'up': 'cap', 'down': 'cap'})

    m = add(Model('munition/naval_mine', _t(body='mine', horn='metal_light', dark='metal_dark'), kind='munition', scale=(1.5, 1.5, 1.5), pivot=(8, 8, 8),
                  notes='Moored contact mine with its horns.'))
    m.box((2.5, 4.5, 4.5), (13.5, 11.5, 11.5), 'body')
    m.box((4.5, 2.5, 4.5), (11.5, 13.5, 11.5), 'body')
    m.box((4.5, 4.5, 2.5), (11.5, 11.5, 13.5), 'body')
    for axis, f, t in (('x', (5, 3.4, 3.4), (11, 12.6, 12.6)), ('y', (3.4, 5, 3.4), (12.6, 11, 12.6)), ('z', (3.4, 3.4, 5), (12.6, 12.6, 11))):
        m.box(f, t, 'body', rot=(axis, 45, (8, 8, 8)))
    for f, t in (((7.4, 13.5, 7.4), (8.6, 15.5, 8.6)), ((13.5, 7.4, 7.4), (15.5, 8.6, 8.6)), ((0.5, 7.4, 7.4), (2.5, 8.6, 8.6)),
                 ((7.4, 7.4, 13.5), (8.6, 8.6, 15.5)), ((7.4, 7.4, 0.5), (8.6, 8.6, 2.5))):
        m.box(f, t, 'horn')
    for ang in (45, -45):
        m.box((7.4, 13.4, 7.4), (8.6, 15.4, 8.6), 'horn', rot=('x', ang, (8, 8, 8)))
        m.box((7.4, 13.4, 7.4), (8.6, 15.4, 8.6), 'horn', rot=('z', ang, (8, 8, 8)))
    m.box((7, 0.5, 7), (9, 2.6, 9), 'dark')

    m = add(Model('munition/flare', _t(glow='tracer', body='red'), kind='munition', scale=(0.8, 0.8, 0.8), pivot=(8, 8, 8),
                  notes='Countermeasure flare. Show it at full brightness.'))
    m.box((7, 7, 5), (9, 9, 8), 'glow')
    m.glow('glow')
    m.box((7.2, 7.2, 8), (8.8, 8.8, 11), 'body')
    return out
