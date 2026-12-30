"""Everything that flies, falls or swims to its target. See models.py for the conventions."""
from kit import T, paints, picture
from models import Model


def build():
    out = []

    def add(m):
        out.append(m)
        return m

    m = Model('munition/shell', {'body': T + 'shell', 'band': T + 'copper', 'tip': T + 'metal_dark'},
              kind='munition', scale=(1, 1, 1), pivot=(8, 8, 8),
              notes='Gun shell in flight. Scale it per calibre (small, medium, large).')
    m.prism((8, 8), 1.6, 4, 14, 'body', axis='z')
    m.prism((8, 8), 1.75, 11, 12.5, 'band', axis='z')
    m.prism((8, 8), 1.15, 1.5, 4, 'body', axis='z')
    m.prism((8, 8), 0.6, 0, 1.5, 'tip', axis='z')
    out.append(m)

    m = Model('munition/torpedo', {'body': T + 'torpedo', 'nose': T + 'torpedo_nose', 'fin': T + 'metal_dark',
                                   'prop': T + 'brass', 'ring': T + 'yellow'}, kind='munition', scale=(2, 2, 2), pivot=(8, 8, 8),
              notes='Torpedo, about 0.6 m across and 7 m long at its default scale.')
    m.prism((8, 8), 2.5, -10, 24, 'body', axis='z')
    m.prism((8, 8), 2.0, -13, -10, 'nose', axis='z')
    m.prism((8, 8), 2.55, 6, 7, 'ring', axis='z')
    m.prism((8, 8), 1.2, -15, -13, 'nose', axis='z')
    m.prism((8, 8), 2.0, 24, 27, 'body', axis='z')
    m.prism((8, 8), 1.2, 27, 30, 'fin', axis='z')
    m.box((7.75, 4, 26), (8.25, 12, 29.5), 'fin')                      # fins
    m.box((4, 7.75, 26), (12, 8.25, 29.5), 'fin')
    m.box((7.6, 5.5, 30), (8.4, 10.5, 30.6), 'prop')                   # propellers
    m.box((5.5, 7.6, 30.6), (10.5, 8.4, 31.2), 'prop')
    out.append(m)

    m = Model('munition/missile', {'body': T + 'missile', 'nose': T + 'missile_nose', 'fin': T + 'metal_dark',
                                   'exhaust': T + 'exhaust', 'ring': T + 'red'}, kind='munition', scale=(2, 2, 2), pivot=(8, 8, 8),
              notes='Anti-ship or air-to-air missile; about 0.5 m across and 5.5 m long at its default scale.')
    m.prism((8, 8), 2.0, -8, 28, 'body', axis='z')
    m.box((6.6, 6.6, 28), (9.4, 9.4, 28.06), 'exhaust', skip=('north', 'up', 'down', 'west', 'east'))
    m.prism((8, 8), 1.5, -11.5, -8, 'nose', axis='z')
    m.prism((8, 8), 2.05, -4, -3, 'ring', axis='z')
    m.prism((8, 8), 0.8, -14, -11.5, 'nose', axis='z')
    for f, t in [((7.75, 2.5, 2), (8.25, 13.5, 6)), ((2.5, 7.75, 2), (13.5, 8.25, 6))]:  # mid wings
        m.box(f, t, 'fin')
    for f, t in [((7.75, 3, 22), (8.25, 13, 28)), ((3, 7.75, 22), (13, 8.25, 28))]:      # tail fins
        m.box(f, t, 'fin')
    out.append(m)

    m = Model('munition/bomb', {'body': T + 'bomb', 'nose': T + 'bomb_nose', 'fin': T + 'olive_plain', 'ring': T + 'yellow'},
              kind='munition', scale=(0.8, 0.8, 0.8), pivot=(8, 8, 8),
              notes='WW2-style general-purpose bomb with a box tail.')
    m.prism((8, 8), 3.4, 2, 17, 'body', axis='z')
    m.prism((8, 8), 3.45, 3.5, 4.5, 'ring', axis='z')
    m.prism((8, 8), 2.6, -1, 2, 'nose', axis='z')
    m.prism((8, 8), 1.5, -2.5, -1, 'nose', axis='z')
    m.prism((8, 8), 2.6, 17, 20, 'body', axis='z')
    m.prism((8, 8), 1.6, 20, 24, 'body', axis='z')
    for f, t in [((4.5, 4.5, 21), (11.5, 5, 25)), ((4.5, 11, 21), (11.5, 11.5, 25)),
                 ((4.5, 5, 21), (5, 11, 25)), ((11, 5, 21), (11.5, 11, 25))]:  # box tail
        m.box(f, t, 'fin')
    m.box((7.8, 4.5, 18), (8.2, 11.5, 25), 'fin', rot=('z', 45, (8, 8, 22)))  # tail struts
    m.box((4.5, 7.8, 18), (11.5, 8.2, 25), 'fin', rot=('z', 45, (8, 8, 22)))
    out.append(m)

    m = add(Model('munition/shell_heavy', paints(ring='yellow', body='shell_heavy', band='copper', tip='metal_dark'), kind='munition', scale=(2, 2, 2), pivot=(8, 8, 8),
                  notes='Battleship armour-piercing shell.'))
    m.prism((8, 8), 2.5, 4, 17, 'body', axis='z')
    m.prism((8, 8), 2.7, 13.5, 15.5, 'band', axis='z')
    m.prism((8, 8), 2.55, 5, 6, 'ring', axis='z')
    m.prism((8, 8), 1.9, 0.5, 4, 'body', axis='z')
    m.prism((8, 8), 1.0, -2, 0.5, 'tip', axis='z')

    m = add(Model('munition/tracer', paints(glow='tracer'), kind='munition', scale=(1, 1, 1), pivot=(8, 8, 8),
                  notes='Tracer round for small and medium guns. Show it at full brightness.'))
    m.box((7.6, 7.6, 0), (8.4, 8.4, 14), 'glow')
    m.glow('glow')

    m = add(Model('munition/rocket', paints(ring='yellow', body='rocket', nose='olive_plain', fin='metal_dark', exhaust='exhaust'), kind='munition', scale=(1, 1, 1),
                  pivot=(8, 8, 8), notes='Unguided aircraft rocket.'))
    m.prism((8, 8), 1.1, -4, 20, 'body', axis='z')
    m.prism((8, 8), 1.5, -9, -4, 'nose', axis='z')
    m.prism((8, 8), 1.55, -6, -5.2, 'ring', axis='z')
    m.prism((8, 8), 0.8, -11, -9, 'nose', axis='z')
    m.box((7.8, 4.6, 15), (8.2, 11.4, 20), 'fin')
    m.box((4.6, 7.8, 15), (11.4, 8.2, 20), 'fin')

    m = add(Model('munition/sam', paints(ring='yellow', body='missile_gray', nose='missile_nose', fin='metal_dark', exhaust='exhaust'), kind='munition', scale=(2, 2, 2),
                  pivot=(8, 8, 8), notes='Surface-to-air missile: long and thin with strakes.'))
    m.prism((8, 8), 1.4, -9, 28, 'body', axis='z')
    m.prism((8, 8), 1.45, -5, -4, 'ring', axis='z')
    m.prism((8, 8), 1.0, -13, -9, 'nose', axis='z')
    m.prism((8, 8), 0.5, -15.5, -13, 'nose', axis='z')
    for f, t in (((7.8, 5, 4), (8.2, 11, 20)), ((5, 7.8, 4), (11, 8.2, 20)), ((7.8, 3.4, 23), (8.2, 12.6, 28)), ((3.4, 7.8, 23), (12.6, 8.2, 28))):
        m.box(f, t, 'fin')

    m = add(Model('munition/aam', paints(ring='yellow', body='missile_gray', nose='missile_nose', fin='metal_light', exhaust='exhaust'), kind='munition',
                  scale=(1.2, 1.2, 1.2), pivot=(8, 8, 8), notes='Short-range air-to-air missile with nose canards.'))
    m.prism((8, 8), 1.0, -10, 24, 'body', axis='z')
    m.prism((8, 8), 1.05, 2, 3, 'ring', axis='z')
    m.prism((8, 8), 0.65, -12.5, -10, 'nose', axis='z')
    for f, t in (((7.85, 4.6, -7), (8.15, 11.4, -4)), ((4.6, 7.85, -7), (11.4, 8.15, -4)), ((7.85, 2.6, 18), (8.15, 13.4, 24)), ((2.6, 7.85, 18), (13.4, 8.15, 24))):
        m.box(f, t, 'fin')

    m = add(Model('munition/cruise_missile', paints(ring='yellow', body='missile_gray', nose='missile_nose', fin='metal_dark', exhaust='exhaust', intake='black'), kind='munition',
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

    m = add(Model('munition/glide_bomb', paints(ring='yellow', body='bomb_gray', nose='missile_nose', fin='gun_haze_plain', glass='periscope'), kind='munition',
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

    m = add(Model('munition/depth_charge', paints(drum='depth_charge', cap='depth_charge_end'), kind='munition', scale=(1.2, 1.2, 1.2), pivot=(8, 8, 8),
                  notes='Depth charge drum.'))
    m.prism((8, 8), 4.5, 2, 14, 'drum', faces={'up': 'cap', 'down': 'cap'})

    m = add(Model('munition/naval_mine', paints(body='mine', horn='metal_light', dark='metal_dark'), kind='munition', scale=(1.5, 1.5, 1.5), pivot=(8, 8, 8),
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

    m = add(Model('munition/flare', paints(glow='tracer', body='red'), kind='munition', scale=(0.8, 0.8, 0.8), pivot=(8, 8, 8),
                  notes='Countermeasure flare. Show it at full brightness.'))
    m.box((7, 7, 5), (9, 9, 8), 'glow')
    m.glow('glow')
    m.box((7.2, 7.2, 8), (8.8, 8.8, 11), 'body')

    # ------------------------------------------------------------ more munitions
    m = add(Model('munition/tank_sabot', paints(dart='metal_light', fin='metal_dark'), kind='munition', scale=(1.2, 1.2, 1.2), pivot=(8, 8, 8), notes='Armour-piercing dart in flight.'))
    m.prism((8, 8), 0.5, -8, 20, 'dart', axis='z')
    m.prism((8, 8), 0.3, -11, -8, 'dart', axis='z')
    m.box((7.9, 6, 16), (8.1, 10, 20), 'fin')
    m.box((6, 7.9, 16), (10, 8.1, 20), 'fin')
    m = add(Model('munition/tank_shell', paints(body='olive_plain', band='copper', tip='metal_dark', ring='yellow'), kind='munition', scale=(1, 1, 1), pivot=(8, 8, 8), notes='High-explosive tank shell.'))
    m.prism((8, 8), 1.6, 3, 13, 'body', axis='z')
    m.prism((8, 8), 1.65, 4.5, 5.5, 'ring', axis='z')
    m.prism((8, 8), 1.75, 10.5, 11.5, 'band', axis='z')
    m.prism((8, 8), 1.1, 0, 3, 'body', axis='z')
    m.prism((8, 8), 0.55, -2, 0, 'tip', axis='z')
    m = add(Model('munition/atgm', paints(body='olive_plain', nose='metal_dark', fin='metal_dark', ring='yellow'), kind='munition', scale=(1, 1, 1), pivot=(8, 8, 8), notes='Anti-tank guided missile.'))
    m.prism((8, 8), 1.4, -4, 18, 'body', axis='z')
    m.prism((8, 8), 0.9, -7, -4, 'nose', axis='z')
    m.prism((8, 8), 0.4, -11, -7, 'nose', axis='z')
    m.prism((8, 8), 1.45, -1, 0, 'ring', axis='z')
    for f, t in (((7.85, 4, 13), (8.15, 12, 17)), ((4, 7.85, 13), (12, 8.15, 17))):
        m.box(f, t, 'fin')
    m = add(Model('munition/mortar_round', paints(body='olive_plain', fin='metal_dark', tip='copper'), kind='munition', scale=(0.8, 0.8, 0.8), pivot=(8, 8, 8), notes='Mortar round.'))
    m.prism((8, 8), 2, 2, 9, 'body', axis='z')
    m.prism((8, 8), 1.3, 0, 2, 'body', axis='z')
    m.prism((8, 8), 0.6, -1.6, 0, 'tip', axis='z')
    m.prism((8, 8), 1.2, 9, 12, 'body', axis='z')
    m.prism((8, 8), 0.5, 12, 17, 'fin', axis='z')
    m.box((7.9, 6, 13.5), (8.1, 10, 17), 'fin')
    m.box((6, 7.9, 13.5), (10, 8.1, 17), 'fin')
    m = add(Model('munition/artillery_rocket', paints(body='tan_plain', nose='metal_dark', fin='metal_dark', ring='yellow'), kind='munition', scale=(1.6, 1.6, 1.6), pivot=(8, 8, 8), notes='Guided artillery rocket.'))
    m.prism((8, 8), 1.5, -9, 27, 'body', axis='z')
    m.prism((8, 8), 1.0, -12, -9, 'nose', axis='z')
    m.prism((8, 8), 0.5, -14, -12, 'nose', axis='z')
    m.prism((8, 8), 1.55, -7, -6, 'ring', axis='z')
    for f, t in (((7.85, 5, -10.5), (8.15, 11, -9)), ((5, 7.85, -10.5), (11, 8.15, -9)), ((7.85, 4, 23), (8.15, 12, 27)), ((4, 7.85, 23), (12, 8.15, 27))):
        m.box(f, t, 'fin')
    m = add(Model('munition/missile_heavy', paints(body='missile_gray', nose='missile_nose', fin='metal_dark', exhaust='exhaust', ring='red', intake='black'), kind='munition', scale=(3.2, 3.2, 3.2),
                  pivot=(8, 8, 8), notes='Very large anti-ship missile with swept wings and a chin intake.'))
    m.prism((8, 8), 2.6, -9, 27, 'body', axis='z')
    m.prism((8, 8), 1.9, -12, -9, 'body', axis='z')
    m.prism((8, 8), 1.1, -15, -12, 'nose', axis='z')
    m.prism((8, 8), 2.65, -5, -4, 'ring', axis='z')
    m.box((-1, 7.6, 7), (17, 8.4, 14), 'fin')
    m.box((6.4, 4, -7), (9.6, 6, 6), 'body', faces={'north': 'intake'})
    for f, t in (((7.7, 1, 21), (8.3, 15, 26)), ((1, 7.7, 21), (15, 8.3, 26))):
        m.box(f, t, 'fin')
    m.box((6, 6, 27), (10, 10, 27.06), 'exhaust', skip=('north', 'up', 'down', 'west', 'east'))
    picture(m, 'south')
    m = add(Model('munition/missile_hypersonic', paints(body='missile_gray', nose='boot_black', fin='metal_dark', hot='orange'), kind='munition', scale=(2.4, 2.4, 2.4), pivot=(8, 8, 8), notes='Hypersonic glide weapon: a flat wedge with a glowing nose.'))
    m.box((5, 7, -8), (11, 9, 18), 'body')
    m.box((3, 7.2, 0), (13, 8.8, 18), 'body')
    m.box((1, 7.4, 8), (15, 8.6, 18), 'body')
    m.box((6.4, 7.2, -13), (9.6, 8.8, -8), 'nose')
    m.box((7.2, 7.4, -14.5), (8.8, 8.6, -13), 'hot')
    for x in (3, 12.4):
        m.box((x, 8.6, 12), (x + 0.6, 12, 18), 'fin')
    m.glow('hot')
    m = add(Model('munition/torpedo_light', paints(body='gun_ocean_plain', nose='boot_black', fin='metal_dark', prop='brass', ring='orange'), kind='munition', scale=(1.5, 1.5, 1.5), pivot=(8, 8, 8), notes='Lightweight anti-submarine torpedo.'))
    m.prism((8, 8), 2.3, -4, 20, 'body', axis='z')
    m.prism((8, 8), 1.9, -6.5, -4, 'nose', axis='z')
    m.prism((8, 8), 2.35, 4, 5, 'ring', axis='z')
    m.prism((8, 8), 1.5, 20, 23, 'fin', axis='z')
    m.box((7.8, 4.6, 20), (8.2, 11.4, 23), 'fin')
    m.box((4.6, 7.8, 20), (11.4, 8.2, 23), 'fin')
    m.box((7.5, 5.8, 23), (8.5, 10.2, 23.6), 'prop')
    m.box((5.8, 7.5, 23.6), (10.2, 8.5, 24.2), 'prop')
    m = add(Model('munition/torpedo_aerial', paints(body='metal_light', nose='torpedo_nose', fin='olive_plain', prop='brass'), kind='munition', scale=(1.8, 1.8, 1.8), pivot=(8, 8, 8), notes='WW2 air-dropped torpedo with its wooden tail box.'))
    m.prism((8, 8), 2.4, -8, 20, 'body', axis='z')
    m.prism((8, 8), 1.8, -11, -8, 'nose', axis='z')
    m.prism((8, 8), 1.5, 20, 24, 'body', axis='z')
    for f, t in (((3.6, 3.6, 21), (12.4, 4.2, 27)), ((3.6, 11.8, 21), (12.4, 12.4, 27)), ((3.6, 4.2, 21), (4.2, 11.8, 27)), ((11.8, 4.2, 21), (12.4, 11.8, 27))):
        m.box(f, t, 'fin')
    m.box((7.6, 6, 24), (8.4, 10, 24.8), 'prop')
    m = add(Model('munition/bomb_heavy', paints(body='bomb', nose='bomb_nose', fin='olive_plain', ring='yellow'), kind='munition', scale=(1.8, 1.8, 1.8), pivot=(8, 8, 8), notes='Very large streamlined bomb with canted fins.'))
    m.prism((8, 8), 3.8, 0, 12, 'body', axis='z')
    m.prism((8, 8), 3.0, -5, 0, 'body', axis='z')
    m.prism((8, 8), 1.9, -9, -5, 'nose', axis='z')
    m.prism((8, 8), 0.9, -11, -9, 'nose', axis='z')
    m.prism((8, 8), 3.85, 2, 3, 'ring', axis='z')
    m.prism((8, 8), 3.0, 12, 18, 'body', axis='z')
    m.prism((8, 8), 2.0, 18, 25, 'body', axis='z')
    for f, t in (((7.7, 2.5, 19), (8.3, 13.5, 26)), ((2.5, 7.7, 19), (13.5, 8.3, 26))):
        m.box(f, t, 'fin')
    m = add(Model('munition/bomb_cluster', paints(body='bomb_gray', nose='missile_nose', fin='metal_dark', ring='yellow'), kind='munition', scale=(1.1, 1.1, 1.1), pivot=(8, 8, 8), notes='Dispenser bomb with pop-out fins.'))
    m.prism((8, 8), 3, -4, 18, 'body', axis='z')
    m.prism((8, 8), 2, -7, -4, 'nose', axis='z')
    m.prism((8, 8), 3.05, -2, -1, 'ring', axis='z')
    m.prism((8, 8), 3.05, 1, 2, 'ring', axis='z')
    for f, t in (((7.75, 2, 14), (8.25, 14, 18)), ((2, 7.75, 14), (14, 8.25, 18))):
        m.box(f, t, 'fin', rot=('z', 45, (8, 8, 16)))
    m = add(Model('munition/bomb_small', paints(body='olive_plain', nose='metal_dark', fin='olive_plain', ring='yellow'), kind='munition', scale=(0.6, 0.6, 0.6), pivot=(8, 8, 8), notes='Small general-purpose bomb.'))
    m.prism((8, 8), 2.6, 2, 13, 'body', axis='z')
    m.prism((8, 8), 1.6, 0, 2, 'nose', axis='z')
    m.prism((8, 8), 2.65, 3.4, 4.4, 'ring', axis='z')
    m.prism((8, 8), 1.4, 13, 17, 'body', axis='z')
    for f, t in (((7.8, 4.6, 14), (8.2, 11.4, 18)), ((4.6, 7.8, 14), (11.4, 8.2, 18))):
        m.box(f, t, 'fin')
    m = add(Model('munition/hedgehog_round', paints(body='depth_charge', nose='metal_dark', fin='metal_dark'), kind='munition', scale=(0.9, 0.9, 0.9), pivot=(8, 8, 8), notes='Hedgehog anti-submarine bomb.'))
    m.prism((8, 8), 2.6, 2, 9, 'body', axis='z')
    m.prism((8, 8), 1.4, 0.5, 2, 'nose', axis='z')
    m.prism((8, 8), 0.6, 9, 18, 'fin', axis='z')
    m.prism((8, 8), 1.8, 15, 18, 'fin', axis='z')
    m = add(Model('munition/asw_rocket', paints(body='gun_haze_plain', nose='boot_black', fin='metal_dark', ring='red'), kind='munition', scale=(1.1, 1.1, 1.1), pivot=(8, 8, 8), notes='Anti-submarine rocket.'))
    m.prism((8, 8), 2, -4, 5, 'body', axis='z')
    m.prism((8, 8), 1.3, -6, -4, 'nose', axis='z')
    m.prism((8, 8), 2.05, -1, 0, 'ring', axis='z')
    m.prism((8, 8), 1.3, 5, 17, 'body', axis='z')
    m.prism((8, 8), 2, 14, 18, 'fin', axis='z')
    m = add(Model('munition/drone_attack', paints(body='missile_gray', dark='metal_dark', eye='laser_glass'), kind='munition', scale=(1.8, 1.8, 1.8), pivot=(8, 8, 8), notes='Delta-wing attack drone.'))
    m.box((6.4, 6.8, -8), (9.6, 9.4, 14), 'body')
    m.box((7, 7.2, -10), (9, 9, -8), 'dark', faces={'north': 'eye'})
    picture(m, 'north')
    for i in range(6):
        m.box((6 - i * 1.9, 7.4, -4 + i * 2.8), (10 + i * 1.9, 8.2, 14), 'body')
    for x in (-4, 19.4):
        m.box((x, 6, 9), (x + 0.6, 11, 14), 'body')
    m.box((4, 7.6, 14.6), (12, 8.4, 15), 'dark')
    m = add(Model('munition/drone_recon', paints(body='missile_gray', dark='metal_dark', eye='laser_glass'), kind='munition', scale=(2.4, 2.4, 2.4), pivot=(8, 8, 8), notes='Long-winged reconnaissance drone.'))
    m.prism((8, 8), 1.4, -6, 16, 'body', axis='z')
    m.prism((8, 9), 1.5, -9, -4, 'body', axis='z')
    m.box((-15, 8.4, 2), (31, 8.9, 5), 'body')
    m.box((7.4, 5, -6), (8.6, 6.8, -4.6), 'dark', faces={'north': 'eye'})
    m.box((3, 8, 14), (13, 8.4, 17), 'body', rot=('z', 0, (8, 8, 15)))
    m.box((4, 6, 14), (4.4, 12, 17), 'body')
    m.box((11.6, 6, 14), (12, 12, 17), 'body')
    m.box((5, 7.7, 16.4), (11, 8.3, 16.8), 'dark')
    m = add(Model('munition/sonobuoy', paints(body='missile', ring='orange', dark='metal_dark'), kind='munition', scale=(0.8, 0.8, 0.8), pivot=(8, 8, 8), notes='Sonar buoy, upright in the water.'))
    m.prism((8, 8), 2, 0, 14, 'body')
    m.prism((8, 8), 2.6, 10, 12, 'ring')
    m.box((7.7, 14, 7.7), (8.3, 22, 8.3), 'dark')
    m = add(Model('munition/smoke_canister', paints(body='gun_haze_plain', ring='white'), kind='munition', scale=(0.8, 0.8, 0.8), pivot=(8, 8, 8), notes='Smoke canister.'))
    m.prism((8, 8), 1.8, 4, 12, 'body', axis='z')
    m.prism((8, 8), 1.85, 6, 7, 'ring', axis='z')
    m = add(Model('munition/land_mine', paints(body='olive_plain', dark='metal_dark'), kind='munition', scale=(1, 1, 1), pivot=(8, 0, 8), notes='Anti-tank mine; rests on the ground.'))
    m.prism((8, 8), 5, 0, 2, 'body')
    m.prism((8, 8), 3, 2, 2.8, 'dark')
    m.box((7, 0.8, 12.8), (9, 1.6, 14.2), 'dark')
    return out
