"""The south of the showcase: a street for each kind of building, a harbour basin, and outlines of plot sizes."""
import math

import buildings
import gallery
from classes import SHIPS, outline, sizes
from plan import ASPHALT, CONCRETE, DECK_GRAY, HAZARD, HAZE, LIGHT_GRAY, NAVY, QUAY, WHITE
from references import FITS, REAL
from tags import double, ints, single
from templates import MARK
from world import join, parse

TITLES = {name: words for name, words, *_ in buildings.ALL}
SPINE = (8, 16)                                                       # the road south from spawn, west and east edge
END = 2456                                                            # where it stops
GAP = 8                                                               # grass between two lots
FRONT = 8                                                             # from the middle of a street to its lots
# One street for each kind of building, off the spine road. (slug, title, east or west of the spine, where its middle runs,
# (name of the north side, its buildings from the spine outward), (the same for the south side))
STREETS = [
    ('modern_hangars', 'Hangars: modern', 'east', 213,
     ('NATO', 'sunshade_line stealth_hangar tail_hangar patrol_hangar bomber_shelter hardened_shelter'),
     ('Russia, and our own ideas', 'bomber_hall arctic_hangar lift_hangar turntable_hangar')),
    ('older_hangars', 'Hangars: older', 'east', 440,
     ('Russia', 'mig_workshop soviet_shelters shukhov_hangar shuttle_hall seaplane_hangar'),
     ('NATO countries', 'belfast_hangar type_c_hangar lattice_hangar bellman_hangar blister_pen alert_hangar blue_glass_hangar arch_hangar airship_hangar')),
    ('dry_docks', 'Dry docks', 'west', 640,
     ('A plain dock for every class of ship', ' '.join(name for name, *_ in buildings.drydocks.STANDARD) + ' boat_dock_hall rock_dock brick_dock_hall sliding_roof_dock'),
     ('Docks with a design', 'twin_docks stepped_dock covered_dock glass_dock_hall arched_dock goliath_dock canopy_dock carrier_dock')),
    ('buildings', 'Military and civilian buildings', 'east', 922,
     ('Military', 'naval_headquarters parade_plaza operations_center main_gate ammo_bunker desert_outpost coastal_battery pentagon_hq radome_station'),
     ('Civilian', 'air_terminal warehouse fuel_depot')),
    ('tank_garages', 'Tank garages', 'west', 977,
     ('Modern', 'nato_tank_hall tank_warehouse armata_hall underground_park tank_bunker motor_pool'),
     ('Older', 'tank_arsenal ural_works panzer_barracks soviet_boxes ww1_shed')),
]
# Streets that cross the spine, for the second hundred. (slug, title, where the middle runs, (what is to the east, north side, south side), (the same to the west)); a side is (its name, its buildings)
CROSSINGS = [
    ('american_hangars', 'Modern American hangars', 1244,
     (('Fighters', 'raptor_row sunport navy_spine jumpjet_hangar alert_barn frost_hangar'), ('Islands, shows and secrets', 'aloha_hangar blue_team black_hangar flight_test spaceplane')),
     (('Bombers and drones', 'depot_line raider_shelters spirit_docks stealth_paint triton_hangar reaper_row'),
      ('Transports and helicopters', 'globemaster tanker_pair galaxy_canopy presidential chinook_barn osprey_hangar coast_guard apache_line'))),
    ('russian_hangars', 'Modern Russian hangars', 1487,
     (('Fighters', 'felon_hall concrete_row light_shelters caponiers foxhound_alert desert_row'), ('The north, testing and factories', 'volcano_hangar trefoil_station air_hall display_team shell_halls cosmodrome_hall amur_line')),
     (('Bombers and big aircraft', 'swan_hall backfire_docks bear_dock radar_plane_hall stealth_drone_den'),
      ('Transports and helicopters', 'nose_dock ruslan_hall presidential_flight flying_boat_hall giant_rotor_hall alligator_court rescue_hall'))),
    ('more_garages', 'More tank garages', 1808,
     (('Garages', 'green_roof_garage wave_garage brick_quadrangle hanok_garage snow_country_garage red_barns'), ('Garages with an idea', 'village_garages shade_yard dome_garages viaduct_garages tank_tower splash_shed')),
     (('Repair, factories and loading', 'maintenance_shop tank_rebuild_plant tank_factory modern_ural_line rail_hall wash_hall'),
      ('Training, museums and older ones', 'simulator_center range_line round_museum timber_museum clapboard_shops romney_huts timbered_workshop'))),
    ('headquarters', 'Headquarters, memorials and defense contractors', 2067,
     (('Headquarters', 'admiralty twin_tower_ministry alliance_headquarters strategic_command horse_guards intelligence_headquarters space_operations'), ('Academies, clubs and churches', 'cadet_castle academy_chapel officers_club soldiers_dome')),
     (('Memorials', 'memorial_amphitheater pillars_and_pool wall_of_names victory_obelisk memorial_gate field_of_honor naval_tower arch_of_the_missing'),
      ('Defense contractors', 'aerospace_campus missile_works shipbuilder_headquarters wind_tunnel engine_test_house radar_works'))),
    ('more_shipyards', 'More shipyards', 2434,
     (('Great docks', 'puget_dock island_dock twin_build_dock three_in_a_row joined_docks pearl_dock'), ('Docks inside halls', 'refit_sheds groton_hall northern_hall hanseatic_docks dome_dock')),
     (('Old stone', 'brooklyn_dock nelson_dock cross_dock star_docks venice_sheds cherry_dock malta_tandem'),
      ('Our own ideas', 'ring_dock gallery_dock petal_dock tent_dock village_dock glass_sea cutter_docks'))),
]
AIRFIELD = 600                                                        # the street of the modern hangars ends on the airfield
WATER = (24, 633, 340, 763)                                           # the harbour basin
SHORE = [('container_terminal', 124, 538, 180), ('naval_pier', 224, 637, 0), ('timber_wharf', 262, 728, 0),          # (building, x, z, turned)
         ('concrete_battleship', 295, 640, 0), ('sectional_dock', 30, 705, 0), ('ship_memorial', 40, 638, 0)]
AFLOAT = {'concrete_battleship', 'sectional_dock', 'ship_memorial'}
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
    same = {n: n for k in (x0, z0) for n in range(k, k + max(plan.wide, plan.long) + 1)}      # one object per number: millions of blocks share them
    for (x, y, z), state in plan.blocks.items():
        if turn:
            x, z, extra = plan.wide - 1 - x, plan.long - 1 - z, plan.extra.get((x, y, z))
        else:
            extra = plan.extra.get((x, y, z))
        at = (same[x0 + x], y0 + y, same[z0 + z])
        if state == 'air' and w.get(*at) == 'air':
            continue
        if at not in w.site_cells and at in w.blocks:                  # what lies under a building, where that isn't plain ground
            w.under[at] = w.blocks[at]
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
    elif name in FITS:
        rows = [FITS[name][0].upper() + FITS[name][1:]]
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


def lot(w, plans, name, x, z, north):
    """One building beside a street whose middle runs at z. Its front and its sign face the street."""
    p = plans[name]
    site(w, plans, [(name, x, 0, z - FRONT - p.long + 1 if north else z + FRONT, 0 if north else 180)])
    lot_sign(w, plans, name, x + p.wide // 2, z - FRONT + 2 if north else z + FRONT - 2, 0 if north else 180)


def side_road(w, plans, title, side, z, *rows):
    """A road off the spine to the east or west, with buildings on both sides."""
    a, b = SPINE
    east, far = side == 'east', 0
    for (words, names), north in zip(rows, (True, False)):
        out = 0                                                        # how far from the spine the next lot starts
        for name in names.split():
            wide = plans[name].wide
            lot(w, plans, name, b + GAP + out if east else a - GAP - out - wide + 1, z, north)
            out += wide + GAP
        far = max(far, out)
        w.text(b + 5.5 if east else a - 4.5, 4.2, z + 0.5 + (-6.5 if north else 6.5), words, 90 if east else -90, 2.4, 'yellow', width=500)
    x0, x1 = (b + 1, b + GAP + far) if east else (a - GAP - far, a - 1)
    road(w, x0, z - 4, x1, z + 4)
    stripes(w, x0, z - 4, x1, z + 4)
    w.text(b + 5.5 if east else a - 4.5, 8.2, z + 0.5, title, 90 if east else -90, 4.5, width=900)


def street(w, plans, slug, title, side, z, *rows):
    """A road off the spine on one side. Returns where to go to see it."""
    a, b = SPINE
    east = side == 'east'
    side_road(w, plans, title, side, z, *rows)
    turn = ('left', 'right') if east else ('right', 'left')            # for someone who comes from spawn, and for someone on the way back
    w.text((a + b) / 2 + 0.5, 6.2, z - 7.5, f'{title}: turn {turn[0]}', 180, 1.8, width=900)
    w.text((a + b) / 2 + 0.5, 6.2, z + 8.5, f'{title}: turn {turn[1]}', 0, 1.8, width=900)
    return slug, title, b + 14 if east else a - 14, z, 270 if east else 90


def crossing(w, plans, slug, title, z, east, west):
    """A street that runs both ways from the spine. Returns where to go to see it."""
    a, b = SPINE
    side_road(w, plans, title, 'east', z, *east)
    side_road(w, plans, title, 'west', z, *west)
    left, right = (' and '.join(words[0].lower() + words[1:] for words, _ in side) for side in (east, west))
    for zz, yaw, one, two in ((z - 7.5, 180, left, right), (z + 8.5, 0, right, left)):
        w.text((a + b) / 2 + 0.5, 7.2, zz, title, yaw, 2.2, width=900)
        w.text((a + b) / 2 + 0.5, 5.6, zz, f'Left: {one}\nRight: {two}', yaw, 1.3, 'yellow', width=900)
    return slug, title, (a + b) // 2, z - 14, 0


def airfield(w, plans, z):
    """At the end of the modern hangars: the flight line and helicopters on one side, the runways on the other."""
    x, ends = AIRFIELD, []
    for name in ('flight_line', 'helicopter_base'):
        lot(w, plans, name, x, z, True)
        x += plans[name].wide + GAP
    ends.append(x)
    x, zz = AIRFIELD, z + FRONT
    for name in ('taxiway_junction', 'runway_middle', 'runway_end'):   # three pieces that join up
        site(w, plans, [(name, x, 0, zz, 0)])
        w.text(x - 1.5, 3.6, zz + plans[name].long / 2, TITLES[name], 90, 2.4, width=600)
        zz += plans[name].long
    x += plans['taxiway_junction'].wide + GAP
    lot(w, plans, 'grass_strip', x, z, False)
    ends.append(x + plans['grass_strip'].wide)
    start = max(s['box'][2] for s in w.sites if s['name'] in STREETS[0][4][1].split() + STREETS[0][5][1].split()) + GAP + 1
    road(w, start, z - 4, max(ends), z + 4)
    stripes(w, start, z - 4, max(ends), z + 4)
    w.text(AIRFIELD - 8.5, 8.2, z + 0.5, 'Airfield', 90, 4.5, width=600)
    return 'airfield', 'Airfield', AIRFIELD - 4, z, 270


def draw(w, plans):
    """Returns [(short name, words, x, z, yaw)]: places to go to."""
    w.sites, w.site_cells, w.under = [], set(), {}
    places = []
    a, b = SPINE
    road(w, a, 18, b, END)
    for z in range(24, END - 2, 6):
        w.fill((a + b) // 2, -1, z, (a + b) // 2, -1, z + 2, WHITE)
    for row in STREETS:
        places.append(street(w, plans, *row))
    places.insert(2, airfield(w, plans, STREETS[0][3]))
    crossings = [crossing(w, plans, *row) for row in CROSSINGS]
    basin(w, *WATER, ladders=((WATER[0], 'east'),))
    for name, x, z, turn in SHORE:
        p = plans[name]
        site(w, plans, [(name, x, 0, z, turn)])
        if name in AFLOAT:
            lot_sign(w, plans, name, x + p.wide // 2, z - 2, 180, 3)
        else:
            lot_sign(w, plans, name, x + p.wide // 2, z - 2 if turn else z + p.long, 180 if turn else 0)
    w.text(b + 3.5, 7.5, 700.5, 'Harbor: everything that stands in water', 90, 3.4, width=700)
    places.append(('harbor', 'Harbor', 20, 700, 270))
    return places + crossings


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

