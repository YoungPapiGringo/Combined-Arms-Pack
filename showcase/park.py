"""The south of the showcase: every building on its own lot beside a road, two harbour basins, and outlines of plot sizes."""
import math

import buildings
import gallery
from classes import SHIPS, outline, sizes
from plan import ASPHALT, CONCRETE, DECK_GRAY, HAZARD, HAZE, LIGHT_GRAY, NAVY, QUAY, WHITE
from references import REAL
from tags import double, ints, single
from templates import MARK
from world import join, parse

TITLES = {name: words for name, words, *_ in buildings.ALL}
SPINE = (8, 16)                                                       # the road south from spawn, west and east edge
END = 1038                                                            # where it stops
# Rows of lots beside the spine road and in the east: (slug, title, west edge, front, the buildings from west to east).
# Lots never move once a showcase is out: name:85 keeps a lot 85 wide for a building that is smaller than the one before it.
ROWS = [
    ('headquarters', 'Headquarters and spawn', 24, 180, 'naval_headquarters parade_plaza air_terminal command_bunker lighthouse'),
    ('base_buildings', 'Base buildings', 24, 260, 'operations_center main_gate barracks base_hospital motor_pool'),
    ('depots', 'Stores, fuel and power', 24, 338, 'warehouse fuel_depot ammo_bunker power_station radar_site'),
    ('outposts', 'Outposts', 24, 420, 'desert_outpost coastal_battery pillbox watchtower'),
    ('airfield_buildings', 'Hangars and flight line', 24, 512, 'lattice_hangar:65 hardened_shelter bellman_hangar:47 helicopter_base control_tower flight_line'),
    ('hangars', 'More hangars', 512, 190, 'type_c_hangar quonset_camp blister_pen alert_hangar bomber_shelter'),
    ('big_hangars', 'Big hangars and radar stations', 512, 330, 'patrol_hangar mountain_airbase phased_radar radome_station'),
    ('forts', 'Airship hangar and forts', 512, 560, 'airship_hangar star_fort flak_tower gun_casemates'),
    ('big_headquarters', 'Big headquarters', 512, 730, 'pentagon_hq mountain_command'),
]
EAST_ROAD = (500, 508)
RUNWAY = (436, 100)                                                   # north-west corner of the joined runway pieces
WATER = (24, 633, 340, 763)                                           # the old basin
YARD = (-720, 640, -10, 800)                                          # the shipyard basin, west of the spine road
SHORE = [('container_terminal', 124, 538, 180), ('naval_pier', 224, 637, 0), ('timber_wharf', 262, 728, 0),          # (building, x, z, turned)
         ('escape_tower', 44, 590, 0), ('seaplane_hangar', 30, 746, 0), ('canal_lock', 170, 764, 0),
         ('sea_forts', 36, 641, 0), ('texas_tower', 157, 676, 0), ('concrete_battleship', 295, 640, 0),
         ('sectional_dock', -716, 646, 0), ('mulberry_harbour', -716, 709, 0), ('ship_memorial', -592, 722, 0)]
AFLOAT = {'sea_forts', 'texas_tower', 'concrete_battleship', 'sectional_dock', 'ship_memorial'}
# the shipyard from the spine road going west: (building, rows of the plan that stand in the water)
NORTH = [('pt_boat_shop', 0), ('covered_slip', 0), ('uboat_pens', 0), ('destroyer_ways', 0), ('submarine_hall', 0), ('covered_dock', 0), ('submarine_tunnel', 18), ('hammerhead_quay', 38)]
SOUTH = [('stepped_dock', 0), ('land_level_yard', 116), ('gantry_slip', 0), ('goliath_dock', 0), ('battleship_lock', 0), ('carrier_dock', 0)]
NORTH_ROAD, GAP = 428, 8
FLIP = {'north': 'south', 'south': 'north', 'east': 'west', 'west': 'east'}
SCALES = ((1.0, '1:1', WHITE, LIGHT_GRAY), (1.5, '1:1.5', HAZARD, HAZE), (2.0, '1:2', NAVY, DECK_GRAY))


# ---------------------------------------------------------------- putting plans into the world

def turned(state):
    """A block state turned half round."""
    name, props = parse(state)
    out = {FLIP.get(k, k): v for k, v in props.items()}
    if 'facing' in out:
        out['facing'] = FLIP.get(out['facing'], out['facing'])
    if 'rotation' in out:
        out['rotation'] = str((int(out['rotation']) + 8) % 16)
    if 'orientation' in out:
        out['orientation'] = '_'.join(FLIP.get(p, p) for p in out['orientation'].split('_'))
    return join(name, out)


def stamp(w, plan, x0, z0, turn=0, y0=0):
    """Copies a building into the world, its north-west corner at x0, z0. turn: 0 or 180 degrees. Remembers which blocks are its own."""
    for (x, y, z), state in plan.blocks.items():
        if turn:
            x, z, extra = plan.wide - 1 - x, plan.long - 1 - z, plan.extra.get((x, y, z))
        else:
            extra = plan.extra.get((x, y, z))
        at = (x0 + x, y0 + y, z0 + z)
        if state == 'air' and w.get(*at) == 'air':
            continue
        w.under.setdefault(at, w.blocks.get(at))
        w.set(*at, turned(state) if turn else state)
        w.site_cells.add(at)
        if extra:
            w.extra[at] = extra
    for e in plan.entities:
        x, y, z = (v.value for v in e['Pos'])
        yaw, pitch = (v.value for v in e['Rotation'])
        if turn:
            x, z, yaw = plan.wide - x, plan.long - z, yaw + 180
        n = w.r.getrandbits(128) & ~(0xF << 76) | 4 << 76
        parts = [(n >> s) & 0xFFFFFFFF for s in (96, 64, 32, 0)]
        w.entities.append({**e, 'Pos': [double(x0 + x), double(y0 + y), double(z0 + z)], 'Rotation': [single(yaw % 360), single(pitch)], 'Tags': ['ca_show', MARK, 'ca_site'],
                           'UUID': ints([p - (1 << 32) if p >> 31 else p for p in parts])})
        w.touched.add((math.floor(x0 + x) >> 4, math.floor(z0 + z) >> 4))


def site(w, plans, parts):
    """One lot. parts: [(building, x, y, z, turn)]; the first one gives the lot its size and name."""
    name, x, _, z, _ = parts[0]
    for b, a, y, c, turn in parts:
        stamp(w, plans[b], a, c, turn, y)
    w.sites.append({'name': name, 'parts': parts, 'box': (x, z, x + plans[name].wide - 1, z + plans[name].long - 1)})


def lot_sign(w, plans, name, x, z, yaw, y=0):
    """The name, the real place it's after, and which plots fit."""
    p = plans[name]
    rows = []
    if name in REAL:
        real, size, fits, _ = REAL[name]
        rows = [f'After {real}: {size}', fits[0].upper() + fits[1:]]
    w.text(x + 0.5, y + 4.4 + (0.45 if rows else 0), z + 0.5, TITLES[name], yaw, 2.6, width=600)
    w.text(x + 0.5, y + 3.3 - (0.35 if rows else 0), z + 0.5, '\n'.join([*rows, f'{p.wide} x {p.long} blocks']), yaw, 1.2, 'yellow', width=900)


def road(w, x0, z0, x1, z1):
    w.fill(x0, -1, z0, x1, -1, z1, ASPHALT)


def stripes(w, x0, z0, x1, z1):
    """A broken white line down the middle of a road."""
    along_x = x1 - x0 > z1 - z0
    for k in range((x0 if along_x else z0) + 4, (x1 if along_x else z1) - 3, 6):
        a, b, c, d = (k, (z0 + z1) // 2, k + 2, (z0 + z1) // 2) if along_x else ((x0 + x1) // 2, k, (x0 + x1) // 2, k + 2)
        w.fill(a, -1, b, c, -1, d, WHITE)


def basin(w, x0, z0, x1, z1, ladders=()):
    w.fill(x0 - 1, -12, z0 - 1, x1 + 1, -12, z1 + 1, CONCRETE)
    w.fill(x0, -11, z0, x1, -2, z1, 'water')
    w.fill(x0, -1, z0, x1, -1, z1, 'air')
    for c, d, e, f in ((x0 - 1, z0 - 1, x1 + 1, z0 - 1), (x0 - 1, z1 + 1, x1 + 1, z1 + 1), (x0 - 1, z0, x0 - 1, z1), (x1 + 1, z0, x1 + 1, z1)):
        w.fill(c, -11, d, e, -2, f, CONCRETE)
        w.fill(c, -1, d, e, -1, f, QUAY)
    for x, face in ladders:
        for z in range(z0 + 15, z1, 25):
            for y in range(-4, 0):
                w.set(x, y, z, f'ladder[facing={face}' + (',waterlogged=true]' if y < -1 else ']'))


def draw(w, plans):
    """Returns [(short name, words, x, z, yaw)]: places to go to."""
    w.sites, w.site_cells, w.under = [], set(), {}
    places = []
    a, b = SPINE
    road(w, a, 18, b, END)
    for z in range(24, END - 2, 6):
        w.fill((a + b) // 2, -1, z, (a + b) // 2, -1, z + 2, WHITE)
    c, d = EAST_ROAD
    road(w, c, -8, d, 741)
    stripes(w, c, 0, d, 741)
    for slug, title, x, front, names in ROWS:
        far, start = x, x
        for entry in names.split():
            name, _, slot = entry.partition(':')
            p = plans[name]
            slot = int(slot or p.wide)
            at = far + (slot - p.wide) // 2
            site(w, plans, [(name, at, 0, front - p.long + 1, 0)])
            lot_sign(w, plans, name, at + p.wide // 2, front + 1, 0)
            far += slot + GAP
        if start == 24:
            road(w, b + 1, front + 3, max(far, 434), front + 11)
            w.text(b + 3.5, 6.5, front + 1.5, title, 0, 4, width=600)
        else:
            road(w, d + 1, front + 3, far, front + 11)
            stripes(w, d + 1, front + 3, far, front + 11)
            w.text(d + 8.5, 8.5, front + 7.5, title, -90, 4, width=600)
        places.append((slug, title, start + 36, front + 8, 180))
    # the runway: three pieces joined
    x, z = RUNWAY
    for name in ('taxiway_junction', 'runway_middle', 'runway_end'):
        site(w, plans, [(name, x, 0, z, 0)])
        w.text(x - 1.5, 3.6, z + plans[name].long / 2, TITLES[name], 90, 2.4, width=600)
        z += plans[name].long
    p = plans['grass_strip']
    site(w, plans, [('grass_strip', x, 0, z + 8, 0)])
    lot_sign(w, plans, 'grass_strip', x + p.wide // 2, z + 8 + p.long, 0)
    places.append(('runways', 'Runways', x + 18, z + 3, 180))
    # the harbours
    basin(w, *WATER, ladders=((WATER[0], 'east'),))
    basin(w, *YARD, ladders=((YARD[2], 'west'), (YARD[0], 'east')))
    for name, x, z, turn in SHORE:
        p = plans[name]
        site(w, plans, [(name, x, 0, z, turn)])
        if name in AFLOAT:
            lot_sign(w, plans, name, x + p.wide // 2, z - 2, 180, 3)
        else:
            lot_sign(w, plans, name, x + p.wide // 2, z - 2 if turn else z + p.long, 180 if turn else 0)
    # the shipyard: small ships on the north shore, big ones on the south shore
    x0, z0, x1, z1 = YARD
    for lots, north in ((NORTH, True), (SOUTH, False)):
        right = x1
        for name, wet in lots:
            p = plans[name]
            x = right - p.wide + 1
            z = z0 - p.long + wet if north else z1 + 1 - wet
            site(w, plans, [(name, x, 0, z, 180 if north else 0)])
            c = x + p.wide // 2
            lot_sign(w, plans, name, c, z - 2 if north else z + p.long, 180 if north else 0)
            if north:
                road(w, c - 1, NORTH_ROAD + 5, c + 1, z - 4)           # a path from the road to its land side
            else:
                road(w, c - 1, z + p.long + 2, c + 1, END - 9)
            right = x - GAP - 1
        zz = NORTH_ROAD if north else END - 4
        road(w, right, zz - 4, a - 1, zz + 4)
        stripes(w, right, zz - 4, a - 1, zz + 4)
        w.text(3.5, 7.5, zz + 0.5, 'Shipyard: ' + ('PT boats to submarines' if north else 'frigates to carriers'), -90, 3, width=600)
    w.text(5.5, 7.5, 720.5, 'Shipyard: a plot for every class of ship', -90, 3.4, width=700)
    w.text(19.5, 7.5, 700.5, 'Harbour and forts at sea', 90, 3.4, width=700)
    places += [('docks', 'Harbour and forts at sea', 20, 700, 270), ('shipyard_small', 'Shipyard: PT boats to submarines', -60, NORTH_ROAD, 0), ('shipyard_big', 'Shipyard: frigates to carriers', -60, END - 4, 180),
               ('shipyard_water', 'Shipyard from the water side', 4, 720, 90)]
    return places


# ---------------------------------------------------------------- plot sizes

def plots(w):
    """For every class: how much ground a plot takes at three scales, one inside the other, with the ship's outline."""
    x, top = -320, 24
    w.text(-312.5, 9, top - 3.5, 'Plot sizes by class: white is 1:1, yellow 1:1.5, blue 1:2. Ideas only, nothing is decided.', 180, 2.4, width=900)
    w.text(-309.5, 7, top + 30.5, 'Plot sizes by class: keep going west', -90, 2.2, width=600)
    for ship in SHIPS:
        whole = sizes(ship, 1.0)[2]
        c = x - whole // 2
        for scale, _, line, hull in SCALES:
            b, l, pw, pl, _ = sizes(ship, scale)
            m = (pl - l) // 2
            for i in range(l):
                h = outline((i + 0.5) / l, b, 'carrier' in ship[0])
                for k in range(-(b // 2), b // 2 + 1):
                    if abs(k) <= max(0.4, h):
                        w.set(c + k, -1, top + m + i, hull)
            r = pw // 2
            for zz in range(top, top + pl):
                w.set(c - r, -1, zz, line)
                w.set(c + r, -1, zz, line)
            for xx in range(c - r, c + r + 1):
                w.set(xx, -1, top, line)
                w.set(xx, -1, top + pl - 1, line)
        rows = [f'{label}: {sizes(ship, s)[2]} x {sizes(ship, s)[3]}' for s, label, *_ in SCALES]
        w.text(c + 0.5, 4.6, top - 1.5, ship[0], 180, 1.8, width=600)
        w.text(c + 0.5, 2.3, top - 1.5, '\n'.join(rows), 180, 1.1, 'yellow', width=600)
        for scale, label, *_ in SCALES[1:]:                            # labels where each smaller plot ends
            w.text(c + 0.5, 1.4, top + sizes(ship, scale)[3] + 0.6, label, 180, 1.4)
        x -= whole + 10
    return [('plots', 'Plot sizes by class', -330, top - 8, 0)]


def directory(w, places):
    """Signs round the spawn platform that take you there when you click them."""
    spots = [(side, z, y) for side in (-6, 6) for y in (1, 0) for z in (-5, -3, -1, 1, 3, 5)]
    assert len(places) <= len(spots), len(places)
    for (x, z, y), (slug, words, *_) in zip(spots, places):
        w.fill(x, 0, z, x, 1, z, 'polished_tuff')
        face, dx = ('east', 1) if x < 0 else ('west', -1)
        lines = gallery.wrap(words, 15, 3)
        w.sign(x + dx, y, z, face, [('Go to', 'dark_gray')] + [(line, 'dark_blue') for line in lines], True)
        front = w.extra[(x + dx, y, z)]['front_text']['messages']
        front[0] = {**front[0], 'click_event': {'action': 'run_command', 'command': f'/function go:{slug}'}}

