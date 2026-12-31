"""Radars and gun directors. See models.py for the conventions."""
from kit import OCEAN, paints, picture
from models import Model


def build():
    out = []

    def add(m):
        out.append(m)
        return m

    m = add(Model('sensor/radar_base', paints(plain='gun_haze_plain', dark='metal_dark'), notes='Pedestal for any turning radar antenna.'))
    m.prism((8, 8), 4, 0, 2, 'dark')
    m.prism((8, 8), 2.4, 2, 10, 'plain')
    m.prism((8, 8), 3.2, 10, 12, 'dark')
    m.attach['antenna'] = [8, 12, 8]

    m = add(Model('sensor/radar_air_search', paints(mesh='radar_mesh', frame='metal_light', dark='metal_dark'),
                  scale=(1.8, 1.8, 1.8), notes='Large open-mesh air-search antenna. Spin it about its pivot.'))
    m.box((7, 0, 7), (9, 5, 9), 'dark')
    n = len(m.elements)
    m.box((-12, 4, 7.6), (28, 18, 7.9), 'mesh', skip=('up', 'down', 'west', 'east'))
    for y in (3.6, 17.4):
        m.box((-12.4, y, 7), (28.4, y + 1, 8.6), 'frame')
    for x in (-12.4, 1, 14, 27.4):
        m.box((x, 4.6, 7), (x + 1, 17.4, 8.6), 'frame')
    m.lean(14, (8, 4, 8), n)                                        # real search dishes look slightly up
    m.box((7.4, 3, -1), (8.6, 4.2, 7), 'frame')                     # feed arm
    m.box((3, 2.4, -3), (13, 4.8, -1), 'dark')

    m = add(Model('sensor/radar_navigation', paints(white='dome', dark='metal_dark'), scale=(1, 1, 1),
                  notes='Navigation radar bar. Spin it about its pivot.'))
    m.prism((8, 8), 2, 0, 2, 'dark')
    m.box((-6, 2, 6.4), (22, 5, 9.6), 'white')

    m = add(Model('sensor/radar_phased_array', paints(face='array_face', plain='gun_haze_plain'), scale=(2, 2, 2), pivot=(8, 8, 16),
                  notes='Flat phased-array face; put its back (+Z) against a superstructure wall.'))
    lean = ('x', 16, (8, -3, 6))
    m.disc((8, 8), 11, 6, 8, 'plain', 'face', lean, steps=5)       # the face slopes back like the walls of a modern bridge
    m.disc((8, 8), 11.6, 6.6, 9, 'plain', None, lean, steps=5)
    for i in range(6):                                              # the wedge that joins it to the wall
        y0, y1 = -3.6 + i * 3.85, -3.6 + (i + 1) * 3.85
        half = 7 if i in (0, 5) else 11
        m.box((8 - half, y0, 7.4 + (y1 + 3) * 0.287), (8 + half, y1, 16), 'plain')

    m = add(Model('sensor/radar_ww2', paints(mesh='radar_mesh', frame='gun_ocean_plain', dark='metal_dark'), scale=(1.4, 1.4, 1.4),
                  notes='WW2 "bedspring" air-warning radar. Spin it about its pivot.'))
    m.box((7, 0, 7), (9, 6, 9), 'dark')
    n = len(m.elements)
    m.box((-2, 5, 8), (18, 25, 8.3), 'mesh', skip=('up', 'down', 'west', 'east'))
    for a in (-2.5, 7.5, 17.5):
        m.box((a, 4.5, 7.4), (a + 1, 25.5, 9), 'frame')
        m.box((-2.5, a + 7, 7.4), (18.5, a + 8, 9), 'frame')
    for x in (1, 5, 10, 14):                                        # dipoles
        for y in (8, 13, 18, 22):
            m.box((x, y, 5.5), (x + 1.2, y + 0.6, 7.4), 'frame')
    m.lean(8, (8, 5, 8), n)

    m = add(Model('sensor/gun_director_ww2', OCEAN, scale=(1.3, 1.3, 1.3), notes='WW2 gun director with its rangefinder and radar dish.'))
    m.prism((8, 8), 7, 0, 3, 'dark')
    m.box((0, 3, -1), (16, 15, 17), 'house', faces={'up': 'plain'})
    m.box((-9, 9, 5), (25, 12, 8.5), 'dark')
    for x in (-9.5, 23.5):
        m.box((x, 8.5, 4.5), (x + 2, 12.5, 9), 'plain')
    up = ('x', 24, (8, 21, 6))
    m.disc((8, 21), 5, 4, 5.5, 'plain', rot=up)                     # dish, looking up
    m.disc((8, 21), 3.4, 5.5, 6.6, 'plain', rot=up)
    m.box((7.5, 20.5, 1), (8.5, 21.5, 4), 'dark', rot=up)
    m.box((6.5, 15, 5.5), (9.5, 22, 9), 'dark')
    m.box((3, 7, -1.4), (6, 10, -1), 'port')
    m.box((10, 7, -1.4), (13, 10, -1), 'port')

    m = add(Model('sensor/fire_control_modern', paints(plain='gun_haze_plain', dish='dome', dark='metal_dark', house='gun_haze'),
                  scale=(1.1, 1.1, 1.1), notes='Modern fire-control illuminator: a round dish on a turning yoke.'))
    m.prism((8, 8), 5, 0, 3, 'dark')
    m.box((4, 3, 4), (12, 8, 13), 'house')
    for x in (0.5, 13.5):
        m.box((x, 6, 6), (x + 2, 18, 11), 'plain')
    m.box((2.5, 6, 6.5), (13.5, 8, 10.5), 'plain')
    up = ('x', 28, (8, 15, 8))
    m.disc((8, 15), 6, 1.5, 3, 'dish', rot=up)
    m.disc((8, 15), 5, 3, 5, 'dish', rot=up)
    m.disc((8, 15), 3.8, 5, 10, 'plain', rot=up)
    m.box((7.4, 14.4, -2), (8.6, 15.6, 1.5), 'dark', rot=up)

    # ------------------------------------------------------------ more sensors
    m = add(Model('sensor/radar_long_range', paints(face='array_face_dark', plain='gun_haze_plain', dark='metal_dark'), scale=(2, 2, 2), notes='Long-range radar: a wide dark slab. Spin it about its pivot.'))
    m.prism((8, 8), 2.5, 0, 4, 'dark')
    n = len(m.elements)
    m.box((-14, 3, 6), (30, 15, 9), 'plain', faces={'north': 'face'})
    picture(m, 'north')
    m.box((2, 4, 9), (14, 13, 13), 'dark')
    m.lean(12, (8, 3, 8), n)
    m = add(Model('sensor/camera_turret', paints(plain='gun_haze_plain', dark='metal_dark', eye='laser_glass'), scale=(0.7, 0.7, 0.7), pivot=(8, 14, 8), notes='Camera ball for ships, helicopters and drones; hangs from its pivot.'))
    m.prism((8, 8), 4, 12, 14, 'dark')
    m.prism((8, 8), 5, 5, 12, 'plain')
    m.prism((8, 8), 4, 3, 5, 'plain')
    m.box((4.6, 5.6, 2.7), (8.6, 9.6, 4), 'dark', faces={'north': 'eye'})
    picture(m, 'north')
    m.box((9, 6.6, 2.8), (11.4, 9, 4), 'dark', faces={'north': 'eye'})
    picture(m, 'north')
    m = add(Model('sensor/radar_trailer', paints(face='array_face_dark', body='olive_plain', dark='metal_dark', tyre='tire', hub='wheel_olive'), scale=(1.8, 1.8, 1.8), notes='Mobile ground radar for bases.'))
    m.box((0, 4, -4), (16, 7, 28), 'body')
    for z in (4, 18):
        for x in (-1, 14):
            m.prism((3, z), 3, x, x + 3, 'tyre', axis='x', faces={'west': 'hub', 'east': 'hub'})
    m.box((2, 7, 14), (14, 14, 27), 'body')
    m.box((6, 7, 2), (10, 14, 8), 'dark')
    m.box((-6, 11, 3), (22, 29, 5), 'body', faces={'north': 'face'}, rot=('x', 20, (8, 12, 4)))
    picture(m, 'north')
    return out
