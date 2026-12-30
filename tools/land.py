"""Tank turrets and guns, and weapons for bases. See models.py for the conventions."""
from kit import END, OCEAN, T, barrel, paints, picture
from models import Model


def build():
    out = []

    def add(m):
        out.append(m)
        return m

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
    out.append(m)

    m = Model('tank/gun', tex, scale=(1.25, 1.25, 1.7), pivot=(8, 8, 32),
              notes='Tank main gun with muzzle brake; elevates about its root.')
    m.box((6, 6, 26), (10, 10, 32), 'dark')
    m.prism((8, 8), 1.1, -12, 26, 'barrel', axis='z')
    m.prism((8, 8), 1.7, 2, 9, 'barrel', axis='z')                     # fume extractor
    m.box((6.2, 6.6, -15.9), (9.8, 9.4, -12), 'dark')                    # muzzle brake
    m.box((7.1, 7.1, -16), (8.9, 8.9, -15.9), 'bore', skip=('south', 'up', 'down', 'west', 'east'))
    out.append(m)

    tan = paints(hull='tan', plain='tan_plain', dark='metal_dark', barrel='barrel_tan', bore='bore', glass='periscope', sleeve='tan_plain')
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
    m.box((7.1, 7.1, -15.99), (8.9, 8.9, -15.9), 'bore', skip=END)
    picture(m, 'north')

    m = add(Model('tank/roof_gun', paints(dark='metal_dark', jacket='cooling_jacket', barrel='barrel', box='olive'), scale=(0.75, 0.75, 0.75), pivot=(8, 0, 12),
                  notes='Heavy machine gun on a ring mount, for tank roofs, trucks and rails.'))
    m.prism((8, 12), 1.4, 0, 8, 'dark')
    m.box((6.4, 8, 8), (9.6, 11.6, 20), 'dark')
    m.box((3, 7, 10), (6.4, 11, 15), 'box')
    m.prism((8, 9.8), 1, 0, 8, 'jacket', axis='z')
    m.prism((8, 9.8), 0.55, -14, 0, 'barrel', axis='z')
    for x in (6.6, 8.6):
        m.box((x, 9, 20), (x + 0.8, 12.6, 21.5), 'dark')

    olive = paints(hull='olive', plain='olive_plain', dark='metal_dark', barrel='barrel_olive', bore='bore', sand='sandbags')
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
    m.box((7.2, 7.2, -15.99), (8.8, 8.8, -15.9), 'bore', skip=END)
    picture(m, 'north')

    m = add(Model('base/howitzer_carriage', paints(hull='olive', plain='olive_plain', dark='metal_dark', tyre='black', hub='olive_plain'), scale=(1.3, 1.3, 1.3),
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
    m.box((7, 7, -10.06), (9, 9, -10), 'bore', skip=END)
    picture(m, 'north')

    m = add(Model('base/sam_battery_mount', olive, scale=(1.6, 1.6, 1.6), notes='Turning base of a long-range missile battery.'))
    m.box((-6, 0, -8), (22, 3, 26), 'hull', faces={'up': 'plain'})
    for x in (-10, 22):
        for z in (-6, 20):
            m.box((x, 0, z), (x + 4, 1.5, z + 4), 'dark')
    m.prism((8, 10), 7, 3, 5, 'dark')
    m.box((0, 5, 14), (3, 13, 20), 'plain')
    m.box((13, 5, 14), (16, 13, 20), 'plain')
    m.attach['launcher'] = [8, 11, 17]

    m = add(Model('base/sam_battery_launcher', paints(hull='olive', plain='olive_plain', dark='metal_dark', cover='tube_cover'), scale=(1.6, 1.6, 1.6),
                  pivot=(8, 4, 24), notes='Four missile canisters; elevates about its pivot at the back.'))
    n = 0
    for x in (0.5, 8.4):
        for y in (4, 11.4):
            m.box((x, y, -14), (x + 7.1, y + 6.8, 30), 'hull', faces={'north': 'cover'})
            picture(m, 'north')
            n += 1
            m.attach[f'cell{n}'] = [x + 3.5, y + 3.4, -14]
    for z in (-10, 6, 22):
        m.box((0, 3.4, z), (16, 18.8, z + 1.2), 'dark')

    m = add(Model('base/bunker_gun', paints(sand='sandbags', dark='metal_dark', jacket='cooling_jacket', barrel='barrel', box='olive'), scale=(1.1, 1.1, 1.1),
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

    # ------------------------------------------------------------ more vehicle turrets
    green = paints(hull='green', plain='green_plain', dark='metal_dark', barrel='barrel_green', bore='bore', glass='periscope')
    m = add(Model('tank/turret_dome', dict(green), scale=(1.4, 1.4, 1.4), notes='Low, rounded Soviet-style tank turret with add-on armour blocks.'))
    m.prism((8, 8), 13, 0, 5, 'hull')
    m.prism((8, 8), 11, 5, 8, 'plain')
    m.prism((8, 8), 7, 8, 10, 'plain')
    for i in range(7):
        ang = -60 + i * 20
        m.box((5.6, 1, -7.5), (10.4, 6, -4), 'plain', rot=('y', ang, (8, 3, 8)))
    m.box((5.5, 1, -6), (10.5, 6.5, -2), 'dark')
    m.prism((12, 10), 3, 9, 12, 'plain')
    m.box((3, 8, 1), (6, 11, 5), 'plain', faces={'north': 'glass'})
    m.box((-2, 2, 18), (18, 6, 22), 'plain')
    for x in (-6, 20):
        for z in (2, 5, 8):
            m.box((x, 4, z), (x + 2, 6.5, z + 2), 'dark')
    m.box((3, 9, 16), (3.6, 30, 16.6), 'dark')
    m.attach['barrel'] = [8, 4, -4]
    m.attach['roof_gun'] = [12, 12, 10]
    m = add(Model('tank/gun_125mm', dict(green), scale=(1.4, 1.4, 2.1), pivot=(8, 8, 32), notes='125 mm smoothbore for the dome turret.'))
    m.box((6, 6, 28), (10, 10, 32), 'dark')
    m.prism((8, 8), 1.25, 6, 28, 'barrel', axis='z')
    m.prism((8, 8), 1.8, -1, 6, 'barrel', axis='z')
    m.prism((8, 8), 1.15, -15.9, -1, 'barrel', axis='z')
    m.box((7.1, 7.1, -15.96), (8.9, 8.9, -15.9), 'bore', skip=END)
    picture(m, 'north')

    grey = paints(hull='panzer', plain='panzer_plain', dark='metal_dark', barrel='barrel_panzer', bore='bore', glass='periscope')
    m = add(Model('tank/turret_heavy_ww2', dict(grey), scale=(1.4, 1.4, 1.4), notes='Heavy WW2 tank turret: slab sides, big mantlet, rear stowage bin.'))
    m.box((-4, 0, -6), (20, 11, 22), 'hull', faces={'up': 'plain'})
    m.box((-6, 0, -2), (22, 11, 18), 'hull', faces={'up': 'plain'})
    m.box((-1, 1, -11), (17, 10.5, -6), 'dark')
    m.prism((14, 14), 3.8, 11, 15.5, 'plain')
    m.box((11, 13, 9.9), (17, 14.4, 10.4), 'glass')
    m.box((0, 11, 4), (5, 12, 9), 'plain')
    m.box((1, 2, 22), (15, 10, 28), 'plain')
    for x in (-8, 22):
        for z in (-2, 1, 4):
            m.box((x, 6, z), (x + 2, 9, z + 2), 'dark')
    m.attach['barrel'] = [8, 5.5, -8]
    m = add(Model('tank/gun_88mm', dict(grey), scale=(1.4, 1.4, 2.0), pivot=(8, 8, 32), notes='Long 88 mm gun with its double muzzle brake.'))
    m.prism((8, 8), 2.2, 26, 32, 'barrel', axis='z')
    m.prism((8, 8), 1.4, 8, 26, 'barrel', axis='z')
    m.prism((8, 8), 1.1, -11, 8, 'barrel', axis='z')
    m.box((6, 6.6, -13), (10, 9.4, -11), 'dark')
    m.box((6, 6.6, -15.9), (10, 9.4, -14), 'dark')
    m.prism((8, 8), 1.2, -14, -13, 'barrel', axis='z')
    m.box((7.1, 7.1, -15.96), (8.9, 8.9, -15.9), 'bore', skip=END)
    picture(m, 'north')

    tan = paints(hull='tan', plain='tan_plain', dark='metal_dark', barrel='barrel_tan', bore='bore', glass='periscope', cover='tube_cover')
    m = add(Model('tank/turret_ifv', dict(tan), scale=(1.2, 1.2, 1.2), notes='Infantry fighting vehicle turret with a two-missile launcher on its side.'))
    m.prism((8, 9), 10, 0, 1.5, 'dark')
    m.box((-1, 1.5, -4), (17, 10, 20), 'hull', faces={'up': 'plain'})
    m.box((-1, 1.5, -8), (17, 9.4, -4), 'hull', rot=('x', 30, (8, 1.5, -4)))
    m.box((5, 3, -8), (11, 8.6, -4), 'dark')
    m.box((-6, 3, 2), (-1.4, 9, 18), 'plain', faces={'north': 'cover'})
    m.box((2, 10, 2), (6, 13, 6), 'plain', faces={'north': 'glass'})
    m.prism((12, 11), 3, 10, 12, 'plain')
    m.attach['barrel'] = [8, 6, -4]
    m.attach['missiles'] = [-3.7, 6, 2]
    m = add(Model('tank/autocannon', dict(tan), scale=(1.2, 1.2, 1.7), pivot=(8, 8, 28), notes='25 to 40 mm autocannon.'))
    m.box((6.4, 6.4, 20), (9.6, 9.6, 28), 'dark')
    m.prism((8, 8), 1.0, 8, 20, 'dark', axis='z')
    barrel(m, 8, 8, 0.65, -12, 8, muzzle=0.4, muzzle_len=3)

    m = add(Model('tank/turret_aa', dict(green), scale=(1.3, 1.3, 1.3), notes='Anti-aircraft tank turret with a search radar.'))
    m.prism((8, 9), 11, 0, 1.5, 'dark')
    m.box((0, 1.5, -4), (16, 11, 22), 'hull', faces={'up': 'plain'})
    for x in (-3.5, 16):
        m.box((x, 3, 2), (x + 3.5, 11, 12), 'plain')
    m.box((3, 3, -6), (13, 9, -4), 'dark')
    m.box((6, 11, 16), (10, 16, 20), 'dark')
    m.box((0, 14, 14), (16, 22, 16), 'plain', rot=('x', 12, (8, 16, 15)))
    m.prism((8, 7), 3.4, -8.5, -6, 'plain', axis='z')
    m.attach['barrels'] = [8, 7.5, 7]
    m = add(Model('tank/aa_guns', dict(green), scale=(1.3, 1.3, 1.6), pivot=(8, 8, 22), notes='Two 35 mm guns, one each side of the turret.'))
    for cx in (-1.8, 17.8):
        m.box((cx - 1.6, 6, 14), (cx + 1.6, 10, 26), 'dark')
        m.prism((cx, 8), 1.0, 4, 14, 'dark', axis='z')
        barrel(m, cx, 8, 0.7, -12, 4, muzzle=0.55, muzzle_len=3)

    m = add(Model('tank/turret_howitzer', dict(tan), scale=(1.7, 1.7, 1.7), notes='Self-propelled howitzer turret.'))
    m.prism((8, 9), 13, 0, 1.2, 'dark')
    m.box((-6, 1.2, -4), (22, 15, 27), 'hull', faces={'up': 'plain'})
    m.box((-6, 1.2, -9), (22, 14, -4), 'hull', rot=('x', 20, (8, 1.2, -4)))
    m.box((3, 4, -10), (13, 12, -4), 'dark')
    m.prism((15, 6), 3, 15, 17, 'plain')
    m.box((-2, 15, 12), (6, 16, 20), 'plain')
    m.box((-4, 3, 27), (20, 13, 30), 'plain')
    m.attach['barrel'] = [8, 8, -6]
    m = add(Model('tank/gun_155mm', dict(tan), scale=(1.7, 1.7, 2.6), pivot=(8, 8, 32), notes='155 mm howitzer barrel.'))
    m.prism((8, 8), 2, 22, 32, 'barrel', axis='z')
    m.prism((8, 8), 1.5, -8, 22, 'barrel', axis='z')
    m.prism((8, 8), 2.0, 4, 10, 'barrel', axis='z')
    m.box((5.8, 6.2, -14), (10.2, 9.8, -8), 'dark')
    m.box((6.9, 6.9, -14.06), (9.1, 9.1, -14), 'bore', skip=END)
    picture(m, 'north')

    # ------------------------------------------------------------ more base weapons and obstacles
    olive = paints(hull='olive', plain='olive_plain', dark='metal_dark', barrel='barrel_olive', bore='bore', cover='tube_cover', sand='sandbags')
    m = add(Model('base/atgm_launcher', dict(olive), scale=(0.8, 0.8, 0.8), pivot=(8, 0, 8), notes='Anti-tank missile launcher on a tripod.'))
    m.prism((8, 8), 1.4, 6.5, 13, 'dark')
    m.box((7.4, -2.5, 7.4), (8.6, 7.5, 8.6), 'dark', rot=('x', 42, (8, 7.5, 8)))       # tripod
    m.box((7.4, -2.5, 7.4), (8.6, 7.5, 8.6), 'dark', rot=('z', 42, (8, 7.5, 8)))
    m.box((7.4, -2.5, 7.4), (8.6, 7.5, 8.6), 'dark', rot=('z', -42, (8, 7.5, 8)))
    m.prism((8, 15), 2.2, -10, 24, 'plain', axis='z')
    m.prism((8, 15), 2.6, -11, -8, 'dark', axis='z', faces={'north': 'bore'})
    m.prism((8, 15), 2.6, 22, 25, 'dark', axis='z')
    m.box((10.6, 13, 6), (14, 18, 13), 'hull')
    m.attach['missile'] = [8, 15, -10]
    m = add(Model('base/mortar', dict(olive), scale=(0.9, 0.9, 0.9), notes='Infantry mortar; fires up and toward -Z.'))
    m.prism((8, 12), 4, 0, 1, 'dark')
    m.box((6.9, 0.5, 10.9), (9.1, 22, 13.1), 'dark', faces={'up': 'bore'}, rot=('x', -22.5, (8, 1, 12)))
    m.box((4, 0, 2), (4.8, 13, 2.8), 'dark', rot=('z', -14, (4.4, 0, 2.4)))
    m.box((11.2, 0, 2), (12, 13, 2.8), 'dark', rot=('z', 14, (11.6, 0, 2.4)))
    m.attach['muzzle'] = [8, 20, 4]
    m = add(Model('base/rocket_artillery_mount', dict(olive), scale=(1.7, 1.7, 1.7), notes='Rocket artillery: turning base.'))
    m.box((-4, 0, -6), (20, 3, 24), 'hull')
    m.prism((8, 9), 8, 3, 5, 'dark')
    for x in (0, 13):
        m.box((x, 5, 13), (x + 3, 11, 19), 'plain')
    m.attach['launcher'] = [8, 9, 16]
    m = add(Model('base/rocket_artillery_pod', dict(olive), scale=(1.7, 1.7, 1.7), pivot=(8, 3, 22), notes='Two six-rocket pods; elevate about the pivot at the back.'))
    n = 0
    for px in (-5.5, 8.5):
        m.box((px, 2, -12), (px + 13, 12, 28), 'hull', faces={'up': 'plain', 'north': 'dark'})
        for row in range(2):
            for col in range(3):
                x, y = px + 0.6 + col * 4.1, 2.6 + row * 4.7
                m.box((x, y, -12.5), (x + 3.7, y + 4.1, -12), 'dark', faces={'north': 'cover'})
                picture(m, 'north')
                n += 1
                m.attach[f'rocket{n}'] = [x + 1.85, y + 2, -12.5]
    m = add(Model('base/coastal_gun_mount', dict(OCEAN), scale=(2.2, 2.2, 2.2), notes='Heavy coastal gun: armoured half-turret on a concrete ring.'))
    m.prism((8, 8), 15, 0, 2, 'dark')
    m.box((-4, 2, -6), (20, 15, 16), 'house', faces={'up': 'plain'})
    m.box((-4, 2, -11), (20, 14, -6), 'house', rot=('x', 20, (8, 2, -6)))
    m.box((-6, 2, 4), (-4, 11, 14), 'plain')
    m.box((20, 2, 4), (22, 11, 14), 'plain')
    m.box((4.5, 4, -11.6), (11.5, 13, -11), 'port', rot=('x', 20, (8, 2, -6)))
    m.box((2, 15, 2), (6, 17, 6), 'plain')
    m.attach['barrel'] = [8, 8.5, -6]
    m = add(Model('base/coastal_gun_barrel', dict(OCEAN), scale=(2.2, 2.2, 3.6), pivot=(8, 8, 32), notes='Heavy coastal gun barrel.'))
    m.prism((8, 8), 2.2, 24, 32, 'bag', axis='z')
    m.prism((8, 8), 1.7, 6, 24, 'barrel', axis='z')
    barrel(m, 8, 8, 1.3, -15.9, 6, muzzle=0.25, muzzle_len=2)
    m = add(Model('base/quad_50_mount', dict(olive), scale=(1, 1, 1), notes='Quad heavy machine-gun mount.'))
    m.box((-1, 0, -1), (17, 2, 19), 'hull')
    m.prism((8, 9), 4, 2, 6, 'dark')
    m.box((3, 6, 8), (13, 8, 17), 'plain')
    m.box((3, 8, 15), (13, 15, 17), 'plain')
    m.box((3, 8, 2), (13, 19, 3), 'hull')
    m.attach['guns'] = [8, 11, 8]
    m = add(Model('base/quad_50_guns', dict(olive), scale=(1, 1, 1), pivot=(8, 8, 14), notes='Four heavy machine guns, two each side, with their drums.'))
    for cx in (1, 15):
        for cy in (6, 10.5):
            m.box((cx - 0.9, cy - 1, 8), (cx + 0.9, cy + 1.2, 20), 'dark')
            m.box((cx - 0.45, cy - 0.45, -12), (cx + 0.45, cy + 0.45, 8), 'barrel')
        m.box((cx - 1.4 if cx > 8 else cx - 3.4, 4.6, 11), (cx + 3.4 if cx > 8 else cx + 1.4, 12, 17), 'plain')
    m = add(Model('base/tank_trap', paints(steel='rust_plate'), scale=(1.3, 1.3, 1.3), notes='Steel anti-tank obstacle.'))
    for axis, ang in (('z', 45), ('z', -45)):
        m.box((6.8, -4, 6.8), (9.2, 20, 9.2), 'steel', rot=(axis, ang, (8, 8, 8)))
    m.box((6.8, 6.8, -4), (9.2, 9.2, 20), 'steel', rot=('x', 35, (8, 8, 8)))
    m = add(Model('base/ammo_pallet', paints(wood='sandbags', shell='shell', tip='copper', dark='metal_dark'), scale=(1, 1, 1), notes='Pallet of artillery shells.'))
    for z in (1, 7, 13):
        m.box((0, 0, z), (16, 1.6, z + 2), 'wood')
    m.box((0, 1.6, 0), (16, 2.4, 16), 'wood')
    for x in (3, 8, 13):
        for z in (3, 8, 13):
            m.prism((x, z), 1.9, 2.4, 11, 'shell')
            m.prism((x, z), 1.2, 11, 14, 'shell')
            m.box((x - 0.5, 14, z - 0.5), (x + 0.5, 15.2, z + 0.5), 'tip')
    return out
