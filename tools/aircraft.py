"""Weapons and parts for aircraft and helicopters. See models.py for the conventions."""
from kit import END, T, barrel, paints, picture
from models import Model


def build():
    out = []

    def add(m):
        out.append(m)
        return m

    m = Model('aircraft/wing_gun', {'jacket': T + 'cooling_jacket', 'barrel': T + 'barrel', 'bore': T + 'bore',
                                    'body': T + 'metal_dark'}, scale=(0.7, 0.7, 0.7), pivot=(8, 8, 20),
              notes='Wing-mounted machine gun or cannon; muzzle at -Z.')
    m.box((6.5, 6.5, 16), (9.5, 9.5, 28), 'body')
    m.box((7, 9.5, 19), (9, 10.5, 26), 'body')                         # feed cover
    m.prism((8, 8), 1.3, 2, 16, 'jacket', axis='z')
    m.prism((8, 8), 0.6, -12, 2, 'barrel', axis='z')
    m.prism((8, 8), 0.85, -14, -12, 'barrel', axis='z')
    out.append(m)

    m = add(Model('aircraft/propeller', paints(blade='metal_dark', hub='red', tip='yellow'), scale=(1.8, 1.8, 1.8), pivot=(8, 8, 8),
                  notes='Four-bladed propeller with a spinner. Spin it about Z.'))
    m.prism((8, 8), 2.2, 6, 10, 'hub', axis='z')
    m.prism((8, 8), 1.4, 4.4, 6, 'hub', axis='z')
    for f, t, tip in (((6.6, 9, 7.6), (9.4, 21.5, 8.2), (6.6, 21.5, 7.6, 9.4, 23.5, 8.2)), ((6.6, -5.5, 7.6), (9.4, 7, 8.2), (6.6, -7.5, 7.6, 9.4, -5.5, 8.2)),
                      ((9, 6.6, 7.6), (21.5, 9.4, 8.2), (21.5, 6.6, 7.6, 23.5, 9.4, 8.2)), ((-5.5, 6.6, 7.6), (7, 9.4, 8.2), (-7.5, 6.6, 7.6, -5.5, 9.4, 8.2))):
        m.box(f, t, 'blade')
        m.box(tip[:3], tip[3:], 'tip')

    m = add(Model('aircraft/rocket_pod', paints(pod='gun_haze_plain', face='rocket_face', dark='metal_dark'), scale=(0.9, 0.9, 0.9), pivot=(8, 14, 8),
                  notes='Rocket pod with 19 tubes; hangs from its pivot.'))
    m.prism((8, 8), 4, -8, 22, 'pod', axis='z')
    m.box((4.2, 4.2, -8.02), (11.8, 11.8, -8.01), 'face', skip=END)
    picture(m, 'north')
    m.prism((8, 8), 3, 22, 24, 'dark', axis='z')
    m.box((7, 12, 3), (9, 14, 13), 'dark')
    m.attach['muzzle'] = [8, 8, -8]

    m = add(Model('aircraft/gun_pod', paints(pod='gun_haze_plain', dark='metal_dark', barrel='barrel', bore='bore'), scale=(0.9, 0.9, 0.9), pivot=(8, 14, 8),
                  notes='Cannon pod; hangs from its pivot.'))
    m.prism((8, 8), 3.4, -6, 22, 'pod', axis='z')
    m.prism((8, 8), 2.4, -9, -6, 'pod', axis='z')
    m.prism((8, 8), 2.2, 22, 26, 'pod', axis='z')
    m.box((6.6, 6.6, -14), (9.4, 9.4, -9), 'barrel', faces={'north': 'bore'})
    picture(m, 'north')
    m.box((7, 11.4, 3), (9, 14, 13), 'dark')

    m = add(Model('aircraft/ball_turret', paints(skin='aluminum', glass='canopy_glass', dark='metal_dark'), scale=(1.3, 1.3, 1.3), pivot=(8, 8, 8),
                  notes='Bomber ball turret; turns and elevates about its centre.'))
    m.prism((8, 8), 7.5, 4.9, 11.1, 'skin', axis='y')
    m.prism((8, 8), 7.5, 4.9, 11.1, 'skin', axis='x')
    m.prism((8, 8), 7.5, 4.9, 11.1, 'skin', axis='z')
    m.box((5, 5, 0.2), (11, 11, 1), 'skin', faces={'north': 'glass'})
    picture(m, 'north')
    m.attach['guns'] = [8, 8, 1]

    m = add(Model('aircraft/ball_turret_guns', paints(jacket='cooling_jacket', barrel='barrel', dark='metal_dark'), scale=(1.3, 1.3, 1.3), pivot=(8, 8, 12),
                  notes='Twin machine guns for the ball turret.'))
    for cx in (3.8, 12.2):
        m.box((cx - 0.8, 7.2, 0), (cx + 0.8, 8.8, 12), 'jacket')
        m.box((cx - 0.45, 7.55, -11), (cx + 0.45, 8.45, 0), 'barrel')

    m = add(Model('aircraft/missile_rail', paints(plain='gun_haze_plain', dark='metal_dark'), scale=(1, 1, 1), pivot=(8, 12, 8),
                  notes='Launch rail under a wing. A missile hangs at its attach point.'))
    m.box((7, 6, -6), (9, 8, 22), 'plain')
    m.box((7.3, 8, 0), (8.7, 12, 14), 'plain')
    m.box((7.2, 5.4, -4), (8.8, 6, 20), 'dark')
    m.attach['missile'] = [8, 4, 6]

    # ------------------------------------------------------------ rotors and propellers
    m = add(Model('aircraft/main_rotor', paints(blade='metal_dark', hub='metal_light', tip='yellow'), scale=(5, 2, 5), pivot=(8, 8, 8), notes='Five-bladed helicopter rotor, about 14 blocks across. Spin it about Y.'))
    m.prism((8, 8), 1.0, 5, 8, 'hub')
    m.prism((8, 8), 1.6, 8, 9.4, 'hub')
    for k in range(5):
        angle, sign = 72.0 * k, -1
        if 90 < angle < 270:
            angle, sign = angle - 180, 1
        elif angle >= 270:
            angle -= 360
        spans = [(1, 3.5, 0.35, 'hub'), (3.5, 21, 0.75, 'blade'), (21, 23.4, 0.75, 'tip')]
        for a, b, half, tex in spans:
            z0, z1 = (8 + a, 8 + b) if sign > 0 else (8 - b, 8 - a)
            m.box((8 - half, 8.4, z0), (8 + half, 8.8, z1), tex, rot=('y', angle, (8, 8, 8)))
    m = add(Model('aircraft/tail_rotor', paints(blade='metal_dark', hub='metal_light', tip='yellow'), scale=(1.4, 1.4, 1.4), pivot=(8, 8, 8), notes='Four-bladed tail rotor. Spin it about X.'))
    m.prism((8, 8), 1.4, 6, 10, 'hub', axis='x')
    for f, t, tex in (((8, 9, 7.2), (8.5, 21, 8.8), 'blade'), ((8, 21, 7.2), (8.5, 23, 8.8), 'tip'), ((8, -5, 7.2), (8.5, 7, 8.8), 'blade'), ((8, -7, 7.2), (8.5, -5, 8.8), 'tip'),
                      ((8, 7.2, 9), (8.5, 8.8, 21), 'blade'), ((8, 7.2, 21), (8.5, 8.8, 23), 'tip'), ((8, 7.2, -5), (8.5, 8.8, 7), 'blade'), ((8, 7.2, -7), (8.5, 8.8, -5), 'tip')):
        m.box(f, t, tex)
    m = add(Model('aircraft/propeller_three_blade', paints(blade='metal_dark', hub='metal_light', tip='yellow'), scale=(1.6, 1.6, 1.6), pivot=(8, 8, 8), notes='Three-bladed propeller. Spin it about Z.'))
    m.prism((8, 8), 2.4, 5, 10, 'hub', axis='z')
    m.prism((8, 8), 1.4, 3, 5, 'hub', axis='z')
    for angle, up in ((0, True), (60, False), (-60, False)):
        for a, b, half, tex in ((2, 21, 1.4, 'blade'), (21, 23, 1.3, 'tip')):
            y0, y1 = (8 + a, 8 + b) if up else (8 - b, 8 - a)
            m.box((8 - half, y0, 7.6), (8 + half, y1, 8.2), tex, rot=('z', angle, (8, 8, 8)))

    # ------------------------------------------------------------ more stores, turrets and fittings
    m = add(Model('aircraft/drop_tank', paints(skin='gun_haze_plain', dark='metal_dark', nose='gun_haze'), scale=(1.4, 1.4, 1.4), pivot=(8, 14, 8), notes='External fuel tank; hangs from its pivot.'))
    m.prism((8, 8), 3.6, -4, 20, 'skin', axis='z')
    m.prism((8, 8), 2.8, -8, -4, 'skin', axis='z')
    m.prism((8, 8), 1.6, -11, -8, 'skin', axis='z')
    m.prism((8, 8), 2.6, 20, 24, 'skin', axis='z')
    m.prism((8, 8), 1.4, 24, 28, 'skin', axis='z')
    m.box((7.5, 11.4, 2), (8.5, 14, 14), 'dark')
    m.box((3, 7.8, 23), (13, 8.2, 28), 'dark')
    m = add(Model('aircraft/targeting_pod', paints(skin='gun_haze_plain', dark='metal_dark', eye='laser_glass'), scale=(0.9, 0.9, 0.9), pivot=(8, 12, 8), notes='Targeting pod with a turning camera nose.'))
    m.prism((8, 8), 2.4, -6, 20, 'skin', axis='z')
    m.prism((8, 8), 2.6, -11, -6, 'dark', axis='z', faces={'north': 'eye'})
    m.box((7.4, 10.4, 2), (8.6, 12, 12), 'dark')
    m = add(Model('aircraft/bomb_rack', paints(steel='gun_haze_plain', dark='metal_dark'), scale=(1, 1, 1), pivot=(8, 14, 8), notes='Triple bomb rack; bombs hang at the attach points.'))
    m.box((7, 10, -4), (9, 14, 20), 'steel')
    m.box((4, 9, -2), (12, 11, 18), 'steel')
    for z in (1, 13):
        m.box((3, 8, z), (13, 9.4, z + 2), 'dark')
    m.attach.update({'bomb1': [8, 5, 8], 'bomb2': [3, 8, 8], 'bomb3': [13, 8, 8]})
    m = add(Model('aircraft/quad_launcher', paints(steel='olive_plain', dark='metal_dark'), scale=(1, 1, 1), pivot=(8, 14, 8), notes='Four-rail launcher for anti-tank missiles.'))
    m.box((7, 11, 2), (9, 14, 14), 'dark')
    m.box((2, 7, 0), (14, 9, 16), 'steel')
    m.box((7, 2, 1), (9, 12, 15), 'steel')
    for i, (x, y) in enumerate(((3.4, 10.6), (12.6, 10.6), (3.4, 5), (12.6, 5)), 1):
        m.box((x - 0.5, 7 if y < 8 else 8.8, -2), (x + 0.5, 7.4 if y < 8 else 9.4, 18), 'dark')
        m.attach[f'missile{i}'] = [x, y, 8]
    m = add(Model('aircraft/tail_turret', paints(skin='aluminum', glass='canopy_glass', dark='metal_dark'), scale=(1.4, 1.4, 1.4), pivot=(8, 8, 16), notes='Bomber tail turret; its back (+Z) joins the fuselage.'))
    m.prism((8, 8), 7, 4, 16, 'skin', axis='z')
    m.box((3, 4, 0.5), (13, 14, 4), 'skin', faces={'north': 'glass', 'west': 'glass', 'east': 'glass', 'up': 'glass'})
    for f in ('north', 'west', 'east', 'up'):
        picture(m, f)
    m.attach['guns'] = [8, 5, 3]
    m = add(Model('aircraft/tail_turret_guns', paints(jacket='cooling_jacket', barrel='barrel', dark='metal_dark'), scale=(1.4, 1.4, 1.4), pivot=(8, 8, 12), notes='Four machine guns for the tail turret.'))
    for cx in (3.6, 6, 10, 12.4):
        m.box((cx - 0.6, 7.4, 2), (cx + 0.6, 8.6, 13), 'jacket')
        m.box((cx - 0.35, 7.65, -8), (cx + 0.35, 8.35, 2), 'barrel')
    m = add(Model('aircraft/chin_turret', paints(skin='olive_plain', dark='metal_dark'), scale=(1, 1, 1), pivot=(8, 14, 8), notes='Gunship chin turret; hangs from its pivot.'))
    m.prism((8, 8), 5, 12, 14, 'dark')
    m.prism((8, 8), 4, 8, 12, 'skin')
    m.box((3, 4, 5), (5, 11, 11), 'dark')
    m.box((11, 4, 5), (13, 11, 11), 'dark')
    m.attach['gun'] = [8, 6, 8]
    m = add(Model('aircraft/chin_gun', paints(dark='metal_dark', barrel='barrel', bore='bore'), scale=(1, 1, 1.2), pivot=(8, 8, 18), notes='30 mm chain gun for the chin turret.'))
    m.box((6, 6, 12), (10, 10.6, 26), 'dark')
    m.prism((8, 8), 1.2, 4, 12, 'dark', axis='z')
    barrel(m, 8, 8, 0.7, -13, 4, muzzle=0.35, muzzle_len=2, bore=False)
    m = add(Model('aircraft/door_gun', paints(dark='metal_dark', barrel='barrel', box='olive_plain'), scale=(0.8, 0.8, 0.8), pivot=(8, 0, 12), notes='Helicopter door gun on a post.'))
    m.prism((8, 12), 1, 0, 9, 'dark')
    m.box((6.6, 9, 8), (9.4, 12, 20), 'dark')
    m.prism((8, 10.4), 1.7, -2, 8, 'dark', axis='z')
    for dx, dy in ((0, 0.9), (0.8, -0.45), (-0.8, -0.45)):
        m.box((8 + dx - 0.35, 10.4 + dy - 0.35, -13), (8 + dx + 0.35, 10.4 + dy + 0.35, -2), 'barrel')
    m.box((9.4, 6, 10), (13, 11, 16), 'box')
    for x in (6.4, 8.8):
        m.box((x, 9, 20), (x + 0.8, 13, 21), 'dark')
    m = add(Model('aircraft/ejection_seat', paints(frame='metal_dark', cushion='olive_plain', strap='yellow'), scale=(1, 1, 1), notes='Ejection seat with its yellow handle.'))
    m.box((3, 0, 3), (13, 4, 14), 'frame')
    m.box((3.6, 4, 3), (12.4, 6, 12), 'cushion')
    m.box((3, 4, 12), (13, 22, 15), 'frame')
    m.box((3.8, 6, 10.8), (12.2, 17, 12), 'cushion')
    m.box((4.6, 17.5, 10.2), (11.4, 22.5, 12.4), 'cushion')
    m.box((7, 5.6, 2.4), (9, 7.4, 3), 'strap')
    for x in (4, 11):
        m.box((x, 21, 12), (x + 1, 24, 14), 'strap')
    m = add(Model('aircraft/jet_nozzle', paints(steel='metal_dark', inside='nozzle'), scale=(1.6, 1.6, 1.6), pivot=(8, 8, 0), notes='Jet exhaust nozzle; its front (-Z) joins the fuselage. The flame attaches at the back.'))
    m.prism((8, 8), 7, 0, 5, 'steel', axis='z')
    m.prism((8, 8), 6.2, 5, 9, 'steel', axis='z')
    m.prism((8, 8), 5.4, 9, 12, 'steel', axis='z', faces={'south': 'inside'})
    m.attach['flame'] = [8, 8, 12]
    return out
