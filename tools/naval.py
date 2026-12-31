"""Guns, launchers and torpedo tubes for ships. See models.py for the conventions."""
import math

from kit import END, HAZE, OCEAN, T, barrel, paints, picture, tube
from models import Model


def build():
    out = []

    def add(m):
        out.append(m)
        return m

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
    out.append(m)

    m = Model('naval/gun_5in_barrel', tex, scale=(1.25, 1.25, 2.2), pivot=(8, 8, 32),
              notes='Barrel for the 5-inch gun; elevates about its root (pivot), muzzle at -Z.')
    m.box((5.5, 5.5, 24), (10.5, 10.5, 32), 'dark')                    # slide at the root
    m.prism((8, 8), 1.3, -13, 24, 'barrel', axis='z')
    m.prism((8, 8), 1.6, -15.9, -13, 'barrel', axis='z')                 # muzzle
    m.box((7, 7, -16), (9, 9, -15.9), 'bore', skip=('south', 'up', 'down', 'west', 'east'))
    out.append(m)

    m = add(Model('naval/ciws_mount', paints(white='dome', plain='gun_haze_plain', dark='metal_dark', panel='gun_haze', lens='lens'),
                  scale=(1.1, 1.1, 1.1), notes='Close-in weapon system: a slim turning mount under a tall white radar dome.'))
    m.prism((8, 8), 6.6, 0, 1.2, 'dark')
    m.prism((8, 8), 5.8, 1.2, 3.2, 'panel')
    m.box((3.2, 3.2, 3.4), (12.8, 6.4, 13.4), 'panel', faces={'up': 'plain'})
    m.box((2.6, 6, 5), (4.2, 16.4, 11.6), 'plain')                  # slim yoke arms
    m.box((11.8, 6, 5), (13.4, 16.4, 11.6), 'plain')
    m.box((4.2, 6.4, 9.6), (11.8, 12.4, 13.8), 'dark')              # electronics behind the gun
    m.box((4.4, 14, 5.2), (11.6, 16.6, 12.4), 'plain')              # neck under the dome
    m.box((5.4, 14.2, 3.8), (10.6, 17.4, 5.4), 'white')             # tracking radar, facing forward
    m.prism((8, 8.8), 4.5, 16.4, 27.4, 'white')                     # the big search-radar dome
    m.prism((8, 8.8), 4.6, 18.4, 18.8, 'plain')
    for r, y0, y1 in ((4.2, 27.4, 28.8), (3.6, 28.8, 30), (2.7, 30, 31.1), (1.5, 31.1, 31.8)):
        m.prism((8, 8.8), r, y0, y1, 'white')
    m.box((12.4, 17.6, 7.4), (13.6, 19.4, 10), 'dark', faces={'north': 'lens'})   # camera
    m.attach['barrels'] = [8, 10.2, 7.4]

    m = add(Model('naval/ciws_barrels', paints(dark='metal_dark', barrel='barrel', bore='bore', drum='gun_haze'),
                  scale=(1.1, 1.1, 1.1), pivot=(8, 8, 18),
                  notes='CIWS gun: six barrels and an ammunition drum. Elevates about its pivot; can also spin.'))
    m.prism((8, 5.4), 2.7, 13, 22, 'drum', axis='z')
    m.box((6, 6.2, 9), (10, 10.4, 21), 'dark')
    for dx, dy in ((0, 1.2), (1.04, 0.6), (1.04, -0.6), (0, -1.2), (-1.04, -0.6), (-1.04, 0.6)):
        m.box((8 + dx - 0.36, 8.4 + dy - 0.36, -10), (8 + dx + 0.36, 8.4 + dy + 0.36, 9), 'barrel', faces={'north': 'bore'})
    for z in (-8.6, -1, 6):
        m.prism((8, 8.4), 1.85, z, z + 1.1, 'dark', axis='z')

    m = add(Model('naval/vls_8cell', paints(frame='gun_haze_plain', lid='cell_hatch', dark='metal_dark'),
                  scale=(1.5, 1.5, 1.5), notes='Eight-cell vertical launcher, flush in the deck. Cells are the attach points.'))
    m.box((-4, 0, -12), (20, 2, 28), 'frame')
    m.box((7, 2, -11), (9, 2.6, 27), 'dark')                        # exhaust uptake between the rows
    n = 0
    for x in (-3, 9.5):
        for z in (-11, -1.3, 8.4, 18.1):
            m.box((x, 2, z), (x + 9.5, 3.2, z + 8.8), 'lid')
            picture(m, 'up')
            n += 1
            m.attach[f'cell{n}'] = [x + 4.75, 3, z + 4.4]

    m = add(Model('naval/vls_hatch', paints(lid='cell_hatch', dark='metal_dark'), scale=(1.5, 1.5, 1.5), pivot=(8, 0, 13),
                  notes='One cell lid on its own, hinged at the back, for opening on launch.'))
    m.box((3.25, 0, 3.6), (12.75, 1.2, 12.4), 'lid')
    picture(m, 'up')
    m.box((4, -0.2, 12.4), (12, 1, 13.4), 'dark')

    m = add(Model('naval/ssm_launcher', paints(tube='gun_haze_plain', dark='metal_dark', cover='tube_cover_round', back='tube_open'),
                  scale=(1.6, 1.6, 1.6), notes='Four anti-ship missile canisters on a fixed ramp.'))
    m.box((-3, 0, -4), (19, 1, 22), 'dark')
    n = 0
    for y in (6.5, 14):
        for x in (3.8, 12.2):
            tube(m, x, y, 3.4, -12, 28, 'tube', 'cover', 'back')
            for z in (-8, 6, 22):
                m.box((x - 3.8, y - 3.8, z), (x + 3.8, y + 3.8, z + 1.2), 'dark')
            n += 1
            m.attach[f'tube{n}'] = [x, y, -12]
    for z in (-3, 18):
        m.box((0, 1, z), (16, 4, z + 2), 'dark')

    m = add(Model('naval/torpedo_tubes_triple', paints(tube='gun_haze_plain', dark='metal_dark', mouth='tube_open'),
                  scale=(1.1, 1.1, 1.1), notes='Triple lightweight torpedo tubes on a turning base.'))
    m.prism((8, 8), 5, 0, 3, 'dark')
    m.box((4, 3, 2), (12, 6, 16), 'dark')
    for n, (x, y) in enumerate(((4.6, 8.8), (11.4, 8.8), (8, 14.4)), 1):
        tube(m, x, y, 3.2, -14, 30, 'tube', 'mouth', None)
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
    barrel(m, 8, 8, 0.8, -15.9, 8, muzzle=0.5, muzzle_len=2.5)
    m.prism((8, 8), 1.3, 2, 8, 'dark', axis='z')

    m = add(Model('naval/sam_launcher_mount', HAZE, scale=(1.2, 1.2, 1.2), notes='Turning base for the point-defence missile box.'))
    m.prism((8, 8), 7, 0, 3, 'dark')
    m.prism((8, 8), 4, 3, 7, 'plain')
    m.box((-1.5, 6, 3), (17.5, 9, 13), 'house', faces={'up': 'plain'})
    m.box((-1.5, 9, 4), (1, 18, 12), 'plain')
    m.box((15, 9, 4), (17.5, 18, 12), 'plain')
    m.attach['launcher'] = [8, 15, 8]

    m = add(Model('naval/sam_launcher_box', paints(house='gun_haze', plain='gun_haze_plain', dark='metal_dark', cover='tube_cover'),
                  scale=(1.2, 1.2, 1.2), pivot=(8, 8, 8), notes='Missile box with 21 cells; elevates about its pivot.'))
    m.box((1.5, 0.5, -8), (14.5, 14.5, 20), 'house', faces={'up': 'plain', 'north': 'dark'})
    n = 0
    for row in range(3):
        for col in range(3):
            x, y = 2.4 + col * 3.9, 1.4 + row * 4.3
            m.box((x, y, -8.6), (x + 3.4, y + 3.6, -8), 'dark', faces={'north': 'cover'})
            picture(m, 'north')
            n += 1
            m.attach[f'cell{n}'] = [x + 1.7, y + 1.8, -8.6]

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
    out.append(m)

    m = Model('naval/twin_turret_ww2_barrels', tex, scale=(1.5, 1.5, 2.4), pivot=(8, 8, 32),
              notes='Pair of barrels for the WW2 twin turret; elevate together about the root.')
    for cx in (2, 14):
        m.prism((cx, 8), 2.6, 24, 32, 'bag', axis='z')                 # blast bags
        m.prism((cx, 8), 1.5, -13, 24, 'barrel', axis='z')
        m.prism((cx, 8), 1.8, -15.9, -13, 'barrel', axis='z')
        m.box((cx - 1.1, 6.9, -16), (cx + 1.1, 9.1, -15.9), 'bore', skip=('south', 'up', 'down', 'west', 'east'))
    out.append(m)

    m = add(Model('naval/triple_turret_16in', OCEAN, scale=(3.2, 3.2, 3.2),
                  notes='Battleship triple turret.'))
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
        m.box((cx - 1, 7, -15.99), (cx + 1, 9, -15.9), 'bore', skip=END)
        picture(m, 'north')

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
        barrel(m, cx, 8, 1.15, -9, 22, muzzle=0.3, muzzle_len=2)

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
        picture(m, 'north')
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
    barrel(m, 8, 8, 0.6, -13, 8, muzzle=0.35, muzzle_len=2, bore=False)
    m.prism((8, 8), 1.05, 0, 8, 'dark', axis='z')
    for x in (4.6, 10.2):
        m.box((x, 6.5, 26), (x + 1.2, 10, 30), 'dark')
    m.box((4.6, 7.5, 24.8), (11.4, 8.7, 26), 'dark')

    m = add(Model('naval/torpedo_tubes_quint', paints(tube='gun_ocean_plain', dark='metal_dark', mouth='tube_open', house='gun_ocean'),
                  scale=(2, 2, 2), notes='WW2 five-tube torpedo mount. Turns to fire over the side.'))
    m.prism((8, 8), 9, 0, 2, 'dark')
    m.box((-5, 2, -2), (21, 4, 18), 'dark')
    for n in range(5):
        cx = -3.2 + n * 5.6
        tube(m, cx, 6.6, 2.5, -16 + 0.1, 30, 'tube', 'mouth', None)
        for z in (-10, 4, 18):
            m.box((cx - 2.75, 3.9, z), (cx + 2.75, 9.4, z + 1), 'dark')
        m.attach[f'tube{n + 1}'] = [cx, 6.6, -15.9]
    m.box((2, 9.1, 10), (14, 15, 20), 'house')                      # operator's shield

    m = add(Model('naval/depth_charge_rack', paints(frame='gun_ocean_plain', dark='metal_dark', drum='depth_charge', cap='depth_charge_end'),
                  scale=(1.4, 1.4, 1.4), notes='Stern rack that rolls depth charges off toward +Z (astern).'))
    for x in (0.5, 14):
        m.box((x, 0, -12), (x + 1.5, 2, 30), 'frame')
        m.box((x, 10, -12), (x + 1.5, 11.2, 30), 'frame')
        for z in (-12, 1.5, 15, 28.5):
            m.box((x, 2, z), (x + 1.5, 10, z + 1.5), 'frame')
    for z in (-7, 2, 11, 20):
        start = len(m.elements)
        m.prism((6, z), 3.8, 2.2, 13.8, 'drum', axis='x', faces={'west': 'cap', 'east': 'cap'})
        m.stores.append((start, len(m.elements)))
    m.attach['release'] = [8, 6, 30]

    m = add(Model('naval/k_gun', paints(plain='gun_ocean_plain', dark='metal_dark', drum='depth_charge', cap='depth_charge_end'),
                  scale=(1.1, 1.1, 1.1), notes='Depth-charge thrower; throws toward -Z.'))
    m.box((3, 0, 2), (13, 1.5, 15), 'dark')
    m.box((5.5, 1.5, 5), (10.5, 5, 12), 'plain')
    m.box((6, 3, 5.5), (10, 15, 9.5), 'plain', rot=('x', -45, (8, 5, 8)))
    start = len(m.elements)
    m.prism((14.5, -0.5), 4, 2, 14, 'drum', axis='x', faces={'west': 'cap', 'east': 'cap'})
    m.stores.append((start, len(m.elements)))
    m.attach['charge'] = [8, 14.5, -0.5]

    # ------------------------------------------------------------ more modern ship weapons
    m = add(Model('naval/gun_76mm_mount', dict(HAZE), scale=(1.1, 1.1, 1.1), notes='76 mm rapid-fire gun: rounded turret.'))
    m.prism((8, 8), 13, 0, 2, 'dark')
    m.prism((8, 8), 12, 2, 10, 'plain')
    m.prism((8, 8), 10.5, 10, 14, 'plain')
    m.prism((8, 8), 7.5, 14, 17, 'plain')
    m.box((4, 6, -5.5), (12, 14.5, 0), 'house', faces={'north': 'port'})
    m.box((-2, 11, 12), (2, 16, 17), 'plain')
    m.attach['barrel'] = [8, 10.5, -2]
    m = add(Model('naval/gun_76mm_barrel', dict(HAZE), scale=(1.1, 1.1, 1.8), pivot=(8, 8, 26), notes='Barrel for the 76 mm gun.'))
    m.box((6, 6, 18), (10, 10, 27), 'dark')
    m.prism((8, 8), 1.4, 6, 18, 'barrel', axis='z')
    barrel(m, 8, 8, 0.85, -13, 6, muzzle=0.45, muzzle_len=3)

    m = add(Model('naval/gatling_30mm_mount', dict(HAZE), scale=(1, 1, 1), notes='Drum-shaped 30 mm close-in gun mount.'))
    m.prism((8, 8), 9, 0, 1.5, 'dark')
    m.prism((8, 8), 7.5, 1.5, 12, 'plain')
    m.prism((8, 8), 6, 12, 14, 'plain')
    m.box((5, 4, -1.5), (11, 12, 2), 'dark')
    m.attach['barrels'] = [8, 8, 0]
    m = add(Model('naval/gatling_30mm_barrels', dict(HAZE), scale=(1, 1, 1), pivot=(8, 8, 14), notes='Six-barrel 30 mm gun in its cooling jacket; can spin.'))
    m.prism((8, 8), 2.3, 2, 14, 'dark', axis='z')
    m.prism((8, 8), 1.7, -6, 2, 'barrel', axis='z')
    m.prism((8, 8), 2.0, -8, -6, 'dark', axis='z')
    m.box((6.8, 6.8, -8.06), (9.2, 9.2, -8), 'bore', skip=END)
    picture(m, 'north')

    laser = paints(house='gun_haze', plain='gun_haze_plain', dark='metal_dark', eye='laser_glass')
    m = add(Model('naval/laser_mount', dict(laser), scale=(1.1, 1.1, 1.1), notes='Laser weapon: turning base and yoke.'))
    m.prism((8, 8), 8, 0, 3, 'dark')
    m.box((0, 3, 1), (16, 8, 15), 'house', faces={'up': 'plain'})
    m.box((-1.5, 6, 4), (1.5, 20, 12), 'plain')
    m.box((14.5, 6, 4), (17.5, 20, 12), 'plain')
    m.attach['head'] = [8, 15, 8]
    m = add(Model('naval/laser_head', dict(laser), scale=(1.1, 1.1, 1.1), pivot=(8, 8, 8), notes='Laser beam director; elevates about its pivot.'))
    m.prism((8, 8), 5.8, 1, 14, 'plain', axis='z')
    m.prism((8, 8), 6.2, 0, 2, 'dark', axis='z', faces={'north': 'eye'})
    m.box((10.8, 11, 0), (14, 14.2, 6), 'dark', faces={'north': 'eye'})
    picture(m, 'north')

    m = add(Model('naval/railgun_mount', dict(HAZE), scale=(1.4, 1.4, 1.4), notes='Railgun house: long, low and faceted.'))
    m.prism((8, 9), 14, 0, 2, 'dark')
    m.box((-6, 2, -8), (22, 9, 28), 'house', faces={'up': 'plain'})
    m.box((-6, 2, -13), (22, 8.6, -8), 'house', rot=('x', 45, (8, 2, -8)))
    m.box((-1, 9, -4), (17, 13, 26), 'house', faces={'up': 'plain'})
    m.box((4, 13, 8), (12, 14.5, 22), 'dark')
    m.attach['barrel'] = [8, 8.5, -6]
    m = add(Model('naval/railgun_barrel', dict(HAZE), scale=(1.4, 1.4, 2.4), pivot=(8, 8, 32), notes='Railgun barrel: two rails in a square casing.'))
    m.box((5, 5.5, 20), (11, 10.5, 32), 'plain')
    m.box((5.8, 6.2, -15), (10.2, 9.8, 20), 'plain')
    m.box((6.8, 5.8, -15.9), (9.2, 10.2, 18), 'dark')
    m.box((7, 7, -15.96), (9, 9, -15.9), 'port', skip=END)
    for z in (-10, -2, 6, 14):
        m.box((5.4, 5.6, z), (10.6, 10.4, z + 1.4), 'dark')

    m = add(Model('naval/decoy_launcher', paints(tube='gun_haze_plain', dark='metal_dark', mouth='tube_cover_round'), scale=(0.8, 0.8, 0.8),
                  notes='Six-tube launcher for flares and chaff.'))
    m.box((1, 0, 2), (15, 2, 15), 'dark')
    m.box((3, 2, 5), (13, 7, 14), 'tube')
    for i, x in enumerate((4, 8, 12)):
        for j, z in enumerate((5.5, 11)):
            m.prism((x, z), 1.9, 5, 17, 'tube', faces={'up': 'mouth'})
            m.attach[f'tube{i * 2 + j + 1}'] = [x, 17, z]

    m = add(Model('naval/asw_rocket_mount', dict(HAZE), scale=(1.1, 1.1, 1.1), notes='Turning base for the anti-submarine rocket launcher.'))
    m.prism((8, 8), 7, 0, 2, 'dark')
    m.prism((8, 8), 4, 2, 8, 'plain')
    m.box((0.5, 7, 5), (3, 16, 11), 'plain')
    m.box((13, 7, 5), (15.5, 16, 11), 'plain')
    m.box((0.5, 6, 5), (15.5, 8, 11), 'plain')
    m.attach['launcher'] = [8, 14, 8]
    m = add(Model('naval/asw_rocket_launcher', paints(tube='gun_haze_plain', dark='metal_dark', mouth='tube_open'), scale=(1.1, 1.1, 1.1), pivot=(8, 8, 10),
                  notes='Horseshoe of twelve rocket tubes; elevates about its pivot.'))
    for n in range(12):
        t = math.radians(-60 + n * 300 / 11)
        x, y = 8 + 8 * math.cos(t), 8 + 8 * math.sin(t)
        tube(m, x, y, 1.75, -10, 18, 'tube', 'mouth')
        m.attach[f'tube{n + 1}'] = [round(x, 2), round(y, 2), -10]
    m.prism((8, 8), 6, 0, 2, 'dark', axis='z')
    m.prism((8, 8), 6, 12, 14, 'dark', axis='z')

    m = add(Model('naval/twin_arm_mount', dict(HAZE), scale=(1.3, 1.3, 1.3), notes='Cold War twin-arm missile launcher: pedestal.'))
    m.prism((8, 8), 7, 0, 2, 'dark')
    m.prism((8, 8), 5, 2, 12, 'plain')
    m.prism((8, 8), 6, 12, 15, 'plain')
    m.attach['arms'] = [8, 13, 8]
    m = add(Model('naval/twin_arm_rails', dict(HAZE), scale=(1.3, 1.3, 1.3), pivot=(8, 8, 8), notes='Two launch rails; missiles hang at the attach points.'))
    m.box((-4, 6, 6), (20, 10, 10), 'plain')
    for i, x in enumerate((-3.5, 17.5), 1):
        m.box((x, 5, -8), (x + 2, 11, 16), 'plain')
        m.box((x - 0.4, 4.2, -9), (x + 2.4, 5, 17), 'dark')
        m.attach[f'rail{i}'] = [x + 1, 2, 2]

    m = add(Model('naval/heavy_ssm_ramp', paints(plain='gun_haze_plain', dark='metal_dark'), scale=(2.6, 2.6, 2.6),
                  notes='Ramp for the heavy missile tubes. For the sides of a big cruiser.'))
    m.box((0, 0, 0), (16, 1, 22), 'dark')
    for x in (0.6, 7.1, 13.6):
        m.box((x, 1, 17), (x + 1.8, 3.4, 20.5), 'plain')
        m.box((x, 1, 1.5), (x + 1.8, 8.6, 3.5), 'plain')
        m.box((x + 0.3, 1, 3.5), (x + 1.5, 2, 17), 'dark')
        m.box((x + 0.4, 1.4, 3.2), (x + 1.4, 2.4, 13), 'dark', rot=('x', 32, (x + 0.9, 1.4, 13)))
    m.attach['tubes'] = [8, 5, 19]

    m = add(Model('naval/heavy_ssm_tubes', paints(tube='gun_haze_plain', dark='metal_dark', cover='tube_cover_round'), scale=(2.6, 2.6, 2.6), pivot=(8, 8, 22),
                  notes='Pair of long anti-ship missile tubes; they sit angled up on their ramp.'))
    for i, x in enumerate((4.6, 11.4), 1):
        tube(m, x, 8, 2.75, -15, 29, 'tube', 'cover', 'cover')
        for z in (-14, -5, 5, 15, 25):
            m.prism((x, 8), 3.05, z, z + 1.1, 'dark', axis='z')
        m.box((x - 0.5, 10.6, -4), (x + 0.5, 11.3, 24), 'tube')     # cable duct along the top
        m.attach[f'tube{i}'] = [x, 8, -15]
    for z in (-2, 20):
        m.box((3, 4.6, z), (13, 5.6, z + 2), 'dark')

    # ------------------------------------------------------------ more WW2 ship weapons
    m = add(Model('naval/twin_turret_15in', dict(OCEAN), scale=(3, 3, 3), notes='Battleship twin turret with angled roof plates.'))
    m.prism((8, 10), 14, 0, 2.5, 'dark')
    m.box((-7, 2.5, -8), (23, 10, 27), 'house', faces={'up': 'plain'})
    m.box((-7, 2.5, -12), (23, 10, -8), 'house', rot=('x', 22.5, (8, 2.5, -8)))
    m.box((-4, 10, -5), (20, 13, 24), 'plain')
    m.box((-4, 9.6, -9), (20, 12.6, -5), 'plain', rot=('x', 30, (8, 10, -5)))
    m.box((-7, 9, -6), (-3, 10, 26), 'plain', rot=('z', 40, (-7, 9.5, 10)))
    m.box((19, 9, -6), (23, 10, 26), 'plain', rot=('z', -40, (23, 9.5, 10)))
    m.box((-13, 7, 18), (29, 10, 21.5), 'dark')
    for x in (-14, 27):
        m.box((x, 6.2, 17.4), (x + 3, 10.8, 22), 'house')
    for x in (-1, 11.5):
        m.box((x, 4, -12.6), (x + 5.5, 9.6, -12), 'port', rot=('x', 22.5, (8, 2.5, -8)))
    m.box((5, 13, 14), (11, 14, 20), 'plain')
    m.attach['barrels'] = [8, 7, -8.5]
    m = add(Model('naval/twin_turret_15in_barrels', dict(OCEAN), scale=(3, 3, 4.6), pivot=(8, 8, 32), notes='Two battleship barrels.'))
    for cx in (1.75, 14.25):
        m.prism((cx, 8), 2.5, 26, 32, 'bag', axis='z')
        m.prism((cx, 8), 2.0, 10, 26, 'barrel', axis='z')
        barrel(m, cx, 8, 1.6, -15.9, 10, muzzle=0.2, muzzle_len=2)

    m = add(Model('naval/casemate_gun', dict(OCEAN), scale=(1.5, 1.5, 1.5), pivot=(8, 8, 16), notes='Secondary gun in a hull casemate; its back (+Z) goes in the ship\'s side.'))
    m.prism((8, 10), 9, 0, 16, 'plain')
    m.box((3, 4, -0.5), (13, 13, 2), 'house')
    m.prism((8, 8.5), 2, -5, 0, 'bag', axis='z')
    barrel(m, 8, 8.5, 1.3, -15.9, -5, muzzle=0.3, muzzle_len=2)

    m = add(Model('naval/aa_25mm_triple_mount', dict(OCEAN), scale=(1, 1, 1), notes='Open triple 25 mm anti-aircraft mount.'))
    m.prism((8, 9), 9, 0, 1.2, 'dark')
    m.box((2, 1.2, 4), (14, 4, 16), 'plain')
    for x in (0.5, 13.5):
        m.box((x, 1.2, 5), (x + 2, 14, 11), 'plain')
    for x in (-3, 16):
        m.box((x, 1.2, 10), (x + 3, 5, 14), 'dark')
        m.box((x, 5, 13), (x + 3, 9, 14), 'dark')
    m.attach['barrels'] = [8, 12, 8]
    m = add(Model('naval/aa_25mm_triple_barrels', dict(OCEAN), scale=(1, 1, 1.2), pivot=(8, 8, 18), notes='Three 25 mm barrels with box magazines.'))
    for cx in (4, 8, 12):
        m.box((cx - 1, 6.6, 10), (cx + 1, 9.6, 26), 'dark')
        m.box((cx - 0.8, 9.6, 14), (cx + 0.8, 14.5, 18), 'dark')
        m.prism((cx, 8), 0.7, -8, 10, 'barrel', axis='z')
        m.prism((cx, 8), 1.0, -11, -8, 'dark', axis='z')

    m = add(Model('naval/aa_20mm_quad_mount', dict(OCEAN), scale=(1.1, 1.1, 1.1), notes='Quad 20 mm anti-aircraft mount with a split shield.'))
    m.prism((8, 9), 9, 0, 1.4, 'dark')
    m.prism((8, 9), 4, 1.4, 6, 'plain')
    for x in (-1, 14.5):
        m.box((x, 4, 5), (x + 2.5, 16, 13), 'plain')
    m.box((-1, 4, 6), (17, 6, 12), 'plain')
    m.box((-7, 3, -2), (5, 21, -1), 'house', rot=('y', 15, (5, 10, -1.5)))
    m.box((11, 3, -2), (23, 21, -1), 'house', rot=('y', -15, (11, 10, -1.5)))
    m.box((5, 5, 15), (11, 7, 19), 'dark')
    m.attach['barrels'] = [8, 13, 9]
    m = add(Model('naval/aa_20mm_quad_barrels', dict(OCEAN), scale=(1.1, 1.1, 1.25), pivot=(8, 8, 20), notes='Four 20 mm barrels, two above two.'))
    for cx in (2.6, 13.4):
        for cy in (6, 10):
            m.box((cx - 1.1, cy - 1.2, 12), (cx + 1.1, cy + 1.2, 28), 'dark')
            m.box((cx - (3.4 if cx < 8 else -1.1), cy - 0.8, 16), (cx + (-1.1 if cx < 8 else 3.4), cy + 0.8, 21), 'dark')
            barrel(m, cx, cy, 0.55, -9, 12, muzzle=0.35, muzzle_len=2, bore=False)

    m = add(Model('naval/pom_pom_mount', dict(OCEAN), scale=(1.3, 1.3, 1.3), notes='Eight-barrel pom-pom: heavy square mount.'))
    m.prism((8, 9), 13, 0, 2, 'dark')
    m.box((-4, 2, -1), (20, 5, 22), 'house')
    for x in (-3, 15.5):
        m.box((x, 5, 4), (x + 3.5, 18, 15), 'plain')
    for x in (-7.5, 19.5):
        m.box((x, 5, 6), (x + 4, 13, 18), 'house')
    m.box((-4, 5, 18), (20, 9, 22), 'house')
    m.attach['barrels'] = [8, 14, 9]
    m = add(Model('naval/pom_pom_barrels', dict(OCEAN), scale=(1.3, 1.3, 1.3), pivot=(8, 8, 18), notes='Eight 2-pounder barrels with flash cones.'))
    m.box((1, 3, 8), (15, 13, 24), 'dark')
    for cy in (5.6, 10.4):
        for cx in (2.6, 6.2, 9.8, 13.4):
            m.box((cx - 0.55, cy - 0.55, -4), (cx + 0.55, cy + 0.55, 8), 'barrel')
            m.box((cx - 1.1, cy - 1.1, -7), (cx + 1.1, cy + 1.1, -4), 'dark', faces={'north': 'bore'})
            picture(m, 'north')

    m = add(Model('naval/deck_gun_mount', dict(OCEAN), scale=(1, 1, 1), notes='Submarine deck gun: pedestal and cradle.'))
    m.prism((8, 8), 5, 0, 1.4, 'dark')
    m.prism((8, 8), 3.2, 1.4, 9, 'plain')
    m.box((4, 9, 4), (6, 16, 12), 'plain')
    m.box((10, 9, 4), (12, 16, 12), 'plain')
    m.box((1, 11, 7), (4, 13, 9), 'dark')
    m.box((12, 11, 7), (15, 13, 9), 'dark')
    m.attach['barrel'] = [8, 14, 8]
    m = add(Model('naval/deck_gun_barrel', dict(OCEAN), scale=(1, 1, 1.5), pivot=(8, 8, 20), notes='88 mm deck-gun barrel.'))
    m.box((6.2, 6.2, 14), (9.8, 9.8, 26), 'dark')
    m.box((7, 9.8, 6), (9, 11.4, 20), 'plain')
    m.prism((8, 8), 1.2, 0, 14, 'barrel', axis='z')
    barrel(m, 8, 8, 0.9, -15, 0, muzzle=0.25, muzzle_len=1.5)

    m = add(Model('naval/hedgehog', paints(base='gun_ocean_plain', dark='metal_dark', bomb='depth_charge'), scale=(1.2, 1.2, 1.2),
                  notes='Hedgehog: 24 anti-submarine bombs on spigots, thrown toward -Z.'))
    m.box((-2, 0, -2), (18, 1.5, 20), 'dark')
    m.box((-1, 1.5, 0), (17, 3.5, 18), 'base')
    for row in range(4):
        for col in range(6):
            x, z = 0.6 + col * 2.95, 2 + row * 4.4
            m.box((x - 0.25, 3.5, z - 0.25), (x + 0.25, 7, z + 0.25), 'dark')
            m.stores.append((len(m.elements), len(m.elements) + 1))
            m.box((x - 0.95, 7, z - 0.95), (x + 0.95, 11.5, z + 0.95), 'bomb')
    m.attach['bombs'] = [8, 12, 8]

    m = add(Model('naval/searchlight_mount', dict(OCEAN), scale=(1.2, 1.2, 1.2), notes='Large signal and search light: turning yoke.'))
    m.prism((8, 8), 6, 0, 2, 'dark')
    m.box((0, 2, 5), (16, 4, 11), 'plain')
    for x in (-0.5, 14.5):
        m.box((x, 2, 6), (x + 2, 15, 10), 'plain')
    m.attach['lamp'] = [8, 13, 8]
    m = add(Model('naval/searchlight_lamp', paints(plain='gun_ocean_plain', dark='metal_dark', lens='lens'), scale=(1.2, 1.2, 1.2), pivot=(8, 8, 8),
                  notes='Searchlight drum; elevates about its pivot. Its lens stays bright.'))
    m.prism((8, 8), 6, 1, 13, 'plain', axis='z')
    m.prism((8, 8), 6.3, 0, 2, 'dark', axis='z', faces={'north': 'lens'})
    m.box((5, 14, 5), (11, 15.5, 10), 'dark')
    for e in m.elements[4:8]:
        e['light_emission'] = 15

    m = add(Model('naval/catapult', paints(frame='gun_ocean_plain', dark='metal_dark'), scale=(2.6, 2.6, 2.6), pivot=(8, 0, 8), notes='Floatplane catapult on a turntable.'))
    m.prism((8, 8), 5, 0, 1.5, 'dark')
    for x in (4.5, 10):
        m.box((x, 1.5, -16), (x + 1.5, 2.3, 32), 'frame')
        m.box((x, 5, -16), (x + 1.5, 5.8, 32), 'frame')
        for z in range(-16, 32, 6):
            m.box((x + 0.3, 2.3, z), (x + 1.2, 5, z + 0.8), 'frame')
            m.box((x + 0.4, 3.2, z + 0.4), (x + 1.1, 4, z + 6.4) if z < 26 else (x + 1.1, 4, z + 5.6), 'dark', rot=('x', 24, (x, 3.6, z + 3.4)))
    for z in range(-14, 32, 9):
        m.box((6, 5, z), (10, 5.6, z + 1), 'frame')
    m.box((4, 5.8, 18), (12, 7.4, 24), 'dark')
    m.attach['aircraft'] = [8, 7.4, 21]

    # ------------------------------------------------------------ boats and deck gear
    m = add(Model('naval/rhib', paints(tubes='boat_gray', deck='metal_dark', orange='orange', engine='black'), scale=(2.2, 2.2, 2.2), notes='Rigid inflatable boat.'))
    for x in (1.2, 14.8):
        m.prism((x, 4), 2.2, -6, 28, 'tubes', axis='z')
    m.box((-0.6, 2, -13), (3, 6, -4), 'tubes', rot=('y', -35, (1.2, 4, -5)))
    m.box((13, 2, -13), (16.6, 6, -4), 'tubes', rot=('y', 35, (14.8, 4, -5)))
    m.box((2, 0.6, -8), (14, 3, 27), 'deck')
    m.box((5.5, 3, 8), (10.5, 8.5, 12), 'orange')
    m.box((5.5, 8.5, 8), (10.5, 11, 8.5), 'deck')
    for z in (14, 19):
        m.box((5.5, 3, z), (10.5, 6, z + 3), 'engine')
    m.box((5.5, 2, 27), (10.5, 9, 31), 'engine')

    m = add(Model('naval/lifeboat', paints(hull='orange', cover='orange', white='missile', dark='black'), scale=(2.6, 2.6, 2.6), notes='Covered orange lifeboat.'))
    m.box((2, 0, -8), (14, 3, 24), 'hull')
    m.box((0, 3, -10), (16, 7, 26), 'hull')
    m.box((3, 1.5, -13), (13, 6.5, -10), 'hull')
    m.box((1, 7, -8), (15, 10, 24), 'cover')
    m.box((3, 10, -5), (13, 12, 20), 'cover')
    m.box((-0.1, 5.8, -9), (16.1, 6.6, 25), 'white')
    for z in (-4, 2, 8, 14):
        m.box((0.9, 7.8, z), (15.1, 9.2, z + 3), 'dark')
    m.box((4.5, 12, 14), (11.5, 14.5, 19), 'cover', faces={'north': 'dark'})

    m = add(Model('naval/anchor', paints(steel='metal_dark'), scale=(1.4, 1.4, 1.4), pivot=(8, 16, 8), notes='Stockless anchor, hanging from its pivot.'))
    m.box((7, 2, 7), (9, 15, 9), 'steel')
    m.box((3, 0, 6), (13, 3, 10), 'steel')
    m.box((1.5, 0.5, 6.8), (4, 9, 9.2), 'steel', rot=('z', 14, (3, 1, 8)))
    m.box((12, 0.5, 6.8), (14.5, 9, 9.2), 'steel', rot=('z', -14, (13, 1, 8)))
    m.box((5.8, 14, 7.5), (10.2, 15, 8.5), 'steel')

    m = add(Model('naval/crane_mount', paints(frame='yellow', dark='metal_dark', cab='gun_haze_plain'), scale=(1.8, 1.8, 1.8), notes='Deck crane: turning post and cab.'))
    m.prism((8, 8), 6, 0, 2, 'dark')
    m.prism((8, 8), 3.5, 2, 18, 'cab')
    m.box((2, 18, 3), (14, 26, 15), 'cab', faces={'north': 'dark'})
    m.box((4, 26, 6), (12, 29, 14), 'frame')
    m.attach['jib'] = [8, 20, 3]
    m = add(Model('naval/crane_jib', paints(frame='yellow', dark='metal_dark'), scale=(1.8, 1.8, 2.8), pivot=(8, 8, 32), notes='Crane jib; lifts about its root. The hook hangs at the attach point.'))
    for x in (5, 10):
        for y in (6, 9.6):
            m.box((x, y, -15), (x + 0.9, y + 0.9, 32), 'frame')
    for z in range(-15, 31, 5):
        m.box((5, 6, z), (10.9, 6.8, z + 0.6), 'frame')
        m.box((5, 9.7, z), (10.9, 10.5, z + 0.6), 'frame')
        m.box((5.1, 6.4, z), (5.8, 10, z + 0.6), 'frame')
        m.box((10.1, 6.4, z), (10.8, 10, z + 0.6), 'frame')
    m.box((6, 5.4, -15.9), (10, 10.6, -13), 'dark')
    m.attach['hook'] = [8, 5, -14.5]

    # ------------------------------------------------------------ submarines
    m = add(Model('submarine/periscope', paints(steel='metal_light', dark='metal_dark', glass='periscope'), scale=(1, 1, 1), notes='Periscope mast; raise it from the sail and turn it about its pivot.'))
    m.prism((8, 8), 1.3, -16, 20, 'steel')
    m.prism((8, 8), 1.0, 20, 27, 'steel')
    m.box((6.8, 27, 6.6), (9.2, 32, 9.4), 'steel', faces={'north': 'glass'})
    picture(m, 'north')
    m = add(Model('submarine/snorkel', paints(steel='metal_light', dark='metal_dark'), scale=(1.1, 1.1, 1.1), notes='Snorkel mast.'))
    m.prism((8, 8), 2.2, -16, 18, 'steel')
    m.prism((8, 8), 3.4, 18, 24, 'dark')
    m.prism((8, 8), 2.6, 24, 26, 'steel')
    m = add(Model('submarine/sensor_mast', paints(steel='metal_light', dark='metal_dark', dome='boot_black'), scale=(1, 1, 1), notes='Radar and electronic-warfare mast.'))
    m.prism((8, 8), 1.6, -16, 18, 'steel')
    m.box((2, 18, 6.5), (14, 21, 9.5), 'dome')
    m.prism((8, 8), 2, 21, 25, 'dark')
    m.prism((8, 8), 1.2, 25, 28, 'dome')
    m = add(Model('submarine/torpedo_door', paints(steel='boot_black', dark='metal_dark', mouth='tube_open'), scale=(1.2, 1.2, 1.2), pivot=(8, 8, 16),
                  notes='Bow torpedo tube with its door open; its back (+Z) goes in the hull.'))
    m.prism((8, 8), 6, 10, 16, 'steel', axis='z', faces={'north': 'mouth'})
    m.box((14, 3, 4), (15, 13, 11), 'steel')
    m.attach['tube'] = [8, 8, 10]
    return out
