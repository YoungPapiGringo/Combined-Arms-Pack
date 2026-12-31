"""The south of the showcase: every building on its own lot beside a road, a harbour basin for the docks, and outlines of plot sizes."""
import math

import buildings
import gallery
from plan import ASPHALT, CONCRETE, DECK_GRAY, HAZARD, HAZE, LIGHT_GRAY, NAVY, QUAY, WHITE
from tags import double, ints, single
from templates import MARK
from world import join, parse

TITLES = {name: words for name, words, *_ in buildings.ALL}
SPINE = (8, 16)                                                       # the road south from spawn, west and east edge
ROWS = [                                                              # (front of the lots, the buildings from west to east)
    (180, 'naval_headquarters parade_plaza air_terminal command_bunker lighthouse'),
    (260, 'operations_center main_gate barracks base_hospital motor_pool'),
    (338, 'warehouse fuel_depot ammo_bunker power_station radar_site'),
    (420, 'desert_outpost coastal_battery pillbox watchtower'),
    (512, 'maintenance_hangar hardened_shelter ww2_hangar helicopter_base control_tower flight_line'),
]
RUNWAY = (436, 100)                                                   # north-west corner of the joined runway pieces
WATER = (24, 633, 340, 763)                                           # the basin for the docks
SHORE = [('submarine_pen', 40, 526, 180), ('container_terminal', 124, 538, 180), ('dry_dock', 30, 764, 0), ('ship_hall', 108, 764, 0), ('slipway', 178, 764, 0), ('naval_pier', 224, 637, 0),
         ('timber_wharf', 262, 728, 0), ('floating_dock', 298, 645, 0)]
FLIP = {'north': 'south', 'south': 'north', 'east': 'west', 'west': 'east'}

# class, an example, its real length and beam in metres, and how deep it sits
SHIPS = [
    ('PT boat', 'Elco 80 ft', 24, 6, 2), ('Submarine, WW2', 'U-boat Type VII', 67, 6, 5), ('Submarine, modern', 'Virginia class', 115, 10, 9), ('Corvette', 'Visby to Sa’ar 6', 90, 13, 4),
    ('Destroyer, WW2', 'Fletcher class', 115, 12, 5), ('Frigate', 'Constellation class', 151, 20, 6), ('Destroyer, modern', 'Arleigh Burke class', 155, 20, 7), ('Cruiser', 'Ticonderoga class', 173, 17, 7),
    ('Amphibious ship', 'Wasp class', 257, 32, 8), ('Battleship', 'Iowa class', 270, 33, 11), ('Aircraft carrier', 'Nimitz class', 333, 77, 12),
]
SCALES = ((1.0, '1:1', WHITE, LIGHT_GRAY), (1.5, '1:1.5', HAZARD, HAZE), (2.0, '1:2', NAVY, DECK_GRAY))


def odd(v):
    return 2 * round((v - 1) / 2) + 1


def sizes(ship, scale):
    """(hull width, hull length, plot width, plot length, blocks below the water), all sides odd."""
    _, _, long, wide, deep = ship
    b, l = max(3, odd(wide / scale)), odd(long / scale)
    margin = 2 if b < 23 else 3 if b < 45 else 4
    return b, l, b + 2 * margin, l + 2 * margin, max(2, math.ceil(deep / scale))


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


def lot_sign(w, plans, name, x, z, yaw, also=''):
    p = plans[name]
    w.text(x + 0.5, 4.2, z + 0.5, TITLES[name], yaw, 2.6, width=600)
    w.text(x + 0.5, 3.3, z + 0.5, f'{p.wide} x {p.long} blocks     /function build:{name}{also}', yaw, 1.2, 'yellow', width=900)


def road(w, x0, z0, x1, z1):
    w.fill(x0, -1, z0, x1, -1, z1, ASPHALT)


def draw(w, plans):
    """Returns [(short name, words, x, z, yaw)]: places to go to."""
    w.sites, w.site_cells = [], set()
    places = []
    a, b = SPINE
    road(w, a, 18, b, 777)
    for z in range(24, 776, 6):
        w.fill((a + b) // 2, -1, z, (a + b) // 2, -1, z + 2, WHITE)
    slugs = ('headquarters', 'base_buildings', 'depots', 'outposts', 'airfield_buildings')
    words = ('Headquarters and spawn', 'Base buildings', 'Stores, fuel and power', 'Outposts', 'Hangars and flight line')
    for (front, names), slug, title in zip(ROWS, slugs, words):
        x = 24
        for name in names.split():
            p = plans[name]
            site(w, plans, [(name, x, 0, front - p.long + 1, 0)])
            lot_sign(w, plans, name, x + p.wide // 2, front + 1, 0)
            x += p.wide + 8
        road(w, b + 1, front + 3, max(x, 434), front + 11)
        w.text(b + 3.5, 6.5, front + 1.5, title, 0, 4, width=600)
        places.append((slug, title, 60, front + 8, 180))
    # the runway: three pieces joined
    x, z = RUNWAY
    for name in ('taxiway_junction', 'runway_middle', 'runway_end'):
        site(w, plans, [(name, x, 0, z, 0)])
        w.text(x - 1.5, 3.8, z + plans[name].long / 2, TITLES[name], 90, 2.4, width=600)
        w.text(x - 1.5, 3.0, z + plans[name].long / 2, f'/function build:{name}', 90, 1.2, 'yellow', width=600)
        z += plans[name].long
    p = plans['grass_strip']
    site(w, plans, [('grass_strip', x, 0, z + 8, 0)])
    lot_sign(w, plans, 'grass_strip', x + p.wide // 2, z + 8 + p.long, 0)
    places.append(('runways', 'Runways', x + 18, z + 3, 180))
    # the docks
    x0, z0, x1, z1 = WATER
    w.fill(x0 - 1, -12, z0 - 1, x1 + 1, -12, z1 + 1, CONCRETE)
    w.fill(x0, -11, z0, x1, -2, z1, 'water')
    w.fill(x0, -1, z0, x1, -1, z1, 'air')
    for c, d, e, f in ((x0 - 1, z0 - 1, x1 + 1, z0 - 1), (x0 - 1, z1 + 1, x1 + 1, z1 + 1), (x0 - 1, z0, x0 - 1, z1), (x1 + 1, z0, x1 + 1, z1)):
        w.fill(c, -11, d, e, -2, f, CONCRETE)
        w.fill(c, -1, d, e, -1, f, QUAY)
    for z in range(z0 + 15, z1, 25):
        for y in range(-4, 0):
            w.set(x0, y, z, 'ladder[facing=east' + (',waterlogged=true]' if y < -1 else ']'))
    for name, x, z, turn in SHORE:
        p = plans[name]
        parts = [(name, x, 0, z, turn)]
        if name == 'dry_dock':
            parts.append(('half_built_ship', x + 25, -10, z + 22, 0))
        site(w, plans, parts)
        if name == 'floating_dock':
            w.text(x + 20.5, 6.5, z - 1.5, TITLES[name], 180, 3)
            w.text(x + 20.5, 5.5, z - 1.5, f'41 x 101 blocks     /function build:{name}', 180, 1.3, 'yellow', width=900)
            continue
        lot_sign(w, plans, name, x + p.wide // 2, z - 2 if turn else z + p.long, 180 if turn else 0, '     and build:half_built_ship' if name == 'dry_dock' else '')
    places += [('docks', 'Docks and dry docks', 20, 700, 270), ('dry_dock', 'Dry dock', 62, 908, 180), ('submarine_pen', 'Submarine pen and container terminal', 114, 521, 0)]
    return places


# ---------------------------------------------------------------- plot sizes

def _half(t, wide, carrier):
    """Half the width of a hull at t (0 bow, 1 stern)."""
    if carrier:
        return wide / 2 * (0.42 + 0.58 * min(1, t / 0.28) if t < 0.28 else 1 if t < 0.86 else 0.72)
    return wide / 2 * (math.sin(math.pi / 2 * min(1, (t + 0.015) / 0.36)) ** 0.75 if t < 0.36 else 1 if t < 0.8 else 1 - (t - 0.8) * 0.8)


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
                h = _half((i + 0.5) / l, b, 'carrier' in ship[0])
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
    spots = [(side, z, y) for side in (-6, 6) for y in (1, 0) for z in (-4, -2, 0, 2, 4)]
    assert len(places) <= len(spots), len(places)
    for (x, z, y), (slug, words, *_) in zip(spots, places):
        w.fill(x, 0, z, x, 1, z, 'polished_tuff')
        face, dx = ('east', 1) if x < 0 else ('west', -1)
        lines = gallery.wrap(words, 15, 3)
        w.sign(x + dx, y, z, face, [('Go to', 'dark_gray')] + [(line, 'dark_blue') for line in lines], True)
        front = w.extra[(x + dx, y, z)]['front_text']['messages']
        front[0] = {**front[0], 'click_event': {'action': 'run_command', 'command': f'/function go:{slug}'}}

