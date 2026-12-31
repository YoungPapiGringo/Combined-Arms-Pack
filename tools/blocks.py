"""Blocks that get a new shape or per-side pictures, not just a new texture.

Everything here works with the resource pack alone: the vanilla block keeps its id, its behaviour and
its hitbox, and only looks different. Because these are real blocks, they turn and move with a vehicle.

Rules that keep them free of see-through holes:
- A vanilla block that fills its whole space hides the neighbouring faces, so its model must fill the
  whole 0..16 cube too. Details may stick out of the cube, never cut into it.
- A block with a full bottom (campfire, stonecutter, daylight detector) needs a full base plate.
"""
import math

import extra_blocks
import waxed
from models import Model
from parts_blocks import build_part_models

B = 'combinedarms:block/'
AGES = ('', 'exposed_', 'weathered_', 'oxidized_')

ENGINE_NOTE = 'Shown for the vanilla block the plugin uses for this engine (engines.yml).'


def _m(mid, tex, notes=''):
    return Model(mid, {k: B + v for k, v in tex.items()}, kind='block', notes=notes)


def _cube(m, tex, **faces):
    m.box((0, 0, 0), (16, 16, 16), tex, faces=faces)


def build_block_models():
    out = []

    # ------------------------------------------------------------ helm and engines (full blocks)
    m = _m('control/helm', {'side': 'console_side', 'top': 'console_top', 'wheel': 'wheel', 'brass': 'brass',
                            'dark': 'metal_dark', 'compass': 'compass'},
           'Helm station (lodestone). The lodestone has no facing, so the wheel lies flat and it looks '
           'right from every side, for ships, aircraft and tanks alike.')
    _cube(m, 'side', up='top', down='dark')
    m.prism((8, 8), 3.2, 16, 18.5, 'dark')
    m.box((0.5, 19, 0.5), (15.5, 19.4, 15.5), 'wheel', skip=('north', 'south', 'west', 'east'))
    m.box((7, 18.5, 7), (9, 20.4, 9), 'brass')
    m.box((5.6, 20.4, 5.6), (10.4, 20.9, 10.4), 'brass', faces={'up': 'compass'})
    m.elements[-1]['faces']['up']['uv'] = [0, 0, 16, 16]
    out.append(m)

    m = _m('engine/boiler', {'plate': 'hull_plate', 'door': 'firebox', 'pipe': 'pipe', 'top': 'metal_dark',
                             'brass': 'brass'}, ENGINE_NOTE)
    _cube(m, 'plate', north='door', up='top', down='top')
    m.box((3.5, 2.5, -0.75), (12.5, 11.5, 0), 'door')
    for z in (2.5, 11):
        m.box((0, 16, z), (16, 18.5, z + 2.5), 'pipe')
    m.box((6.75, 16, 0), (9.25, 18, 16), 'pipe')
    m.box((6.5, 18, 6.5), (9.5, 20.5, 9.5), 'brass')           # safety valve
    out.append(m)

    m = _m('engine/diesel', {'body': 'engine_green', 'head': 'metal_dark', 'grille': 'grille', 'pipe': 'pipe'},
           ENGINE_NOTE)
    _cube(m, 'body', north='grille', south='grille')
    for z in (0.75, 5.9, 11.05):
        m.box((1.5, 16, z), (9.5, 19, z + 4.2), 'head')
        m.box((9.5, 16.75, z + 1.2), (11.5, 18.25, z + 3), 'pipe')
    m.box((11.5, 16, 1), (14.5, 19.5, 15), 'pipe')             # exhaust manifold
    out.append(m)

    m = _m('engine/turbine', {'casing': 'metal_light', 'fan': 'fan', 'band': 'metal_dark', 'exhaust': 'exhaust'},
           ENGINE_NOTE)
    _cube(m, 'casing', north='fan', south='exhaust')
    _ring(m, 'band', -1.25, 0)
    _ring(m, 'band', 16, 17)
    for z in (4, 10.5):
        m.box((-0.3, -0.3, z), (16.3, 16.3, z + 1.5), 'band', skip=('north', 'south'))
    out.append(m)

    m = _m('engine/reactor', {'body': 'reactor_body', 'window': 'reactor_window', 'top': 'metal_dark',
                              'rod': 'metal_light', 'pipe': 'pipe'}, ENGINE_NOTE)
    m.box((0, 0, 0), (16, 16, 16), 'window', faces={'up': 'top', 'down': 'top'})
    for x, z in ((4, 4), (12, 4), (8, 8), (4, 12), (12, 12)):   # control-rod drives
        m.box((x - 1.2, 16, z - 1.2), (x + 1.2, 19 if (x, z) != (8, 8) else 21, z + 1.2), 'rod')
    m.box((0, 16, 7.25), (6.8, 17.5, 8.75), 'pipe')
    m.box((9.2, 16, 7.25), (16, 17.5, 8.75), 'pipe')
    out.append(m)

    m = _m('engine/piston', {'body': 'metal_dark', 'cyl': 'cylinder', 'hub': 'brass', 'ring': 'metal_light'},
           ENGINE_NOTE)
    _cube(m, 'body')
    m.box((5.5, 5.5, -2.5), (10.5, 10.5, 0), 'ring')
    m.box((6.75, 6.75, -4), (9.25, 9.25, -2.5), 'hub')
    for k in range(9):
        a = 2 * math.pi * k / 9 + math.pi / 2
        cx, cy = 8 + 5.6 * math.cos(a), 8 + 5.6 * math.sin(a)
        m.box((cx - 1.5, cy - 1.5, -2), (cx + 1.5, cy + 1.5, 0), 'cyl')
    out.append(m)

    m = _m('engine/jet', {'casing': 'metal_light', 'fan': 'fan', 'exhaust': 'exhaust', 'band': 'metal_dark'},
           ENGINE_NOTE)
    _cube(m, 'casing', north='fan', south='exhaust')
    _ring(m, 'casing', -2.5, 0)
    _ring(m, 'band', 16, 18.5, inset=1.5)
    m.box((6.75, 6.75, -1.5), (9.25, 9.25, 0), 'band')         # spinner
    out.append(m)

    # ------------------------------------------------------------ fittings
    for colour, glass in (('', 'lamp_glass'), ('_red', 'lamp_red'), ('_green', 'lamp_green'), ('_blue', 'lamp_blue')):
        m = _m(f'fitting/deck_lamp{colour}', {'metal': 'metal_dark', 'glass': glass}, 'Caged deck lamp (copper lantern).')
        m.box((4.5, 0, 4.5), (11.5, 1.5, 11.5), 'metal')
        m.prism((8, 8), 2.4, 1.5, 7, 'glass')
        m.box((5, 7, 5), (11, 8, 11), 'metal')
        out.append(m)

        m = _m(f'fitting/deck_lamp{colour}_hanging', {'metal': 'metal_dark', 'glass': glass}, 'Hanging caged lamp.')
        m.box((7.5, 9, 7.5), (8.5, 16, 8.5), 'metal')
        m.box((4.5, 7.5, 4.5), (11.5, 9, 11.5), 'metal')
        m.prism((8, 8), 2.4, 2, 7.5, 'glass')
        m.box((5.5, 1.2, 5.5), (10.5, 2, 10.5), 'metal')
        out.append(m)

    m = _m('fitting/whip_antenna', {'metal': 'metal_light', 'dark': 'metal_dark'},
           'Whip antenna, two blocks tall (lightning rod). Point it sideways for a yardarm.')
    m.box((6, 0, 6), (10, 1.5, 10), 'dark')
    m.box((6.9, 1.5, 6.9), (9.1, 4.5, 9.1), 'dark')
    m.box((7.5, 4.5, 7.5), (8.5, 17, 8.5), 'metal')
    m.box((7.2, 16.5, 7.2), (8.8, 18, 8.8), 'dark')
    m.box((7.7, 18, 7.7), (8.3, 31.4, 8.3), 'metal')
    m.box((7.5, 31.2, 7.5), (8.5, 32, 8.5), 'dark')
    out.append(m)

    m = _m('fitting/searchlight', {'metal': 'metal_haze', 'dark': 'metal_dark', 'lens': 'lens'},
           'Searchlight (grindstone); shines the way you look when you place it.')
    m.box((3, 0, 5), (13, 1.5, 11), 'dark')
    m.box((2, 0, 6.75), (3.25, 10, 9.25), 'dark')
    m.box((12.75, 0, 6.75), (14, 10, 9.25), 'dark')
    m.prism((8, 9), 4.75, 3.5, 12, 'metal', axis='z', faces={'north': 'lens'})
    m.box((6, 7, 12), (10, 11, 13.5), 'dark')
    out.append(m)

    m = _m('fitting/life_raft', {'white': 'canister', 'metal': 'metal_dark', 'band': 'red'},
           'Life-raft canister in its cradle (stonecutter).')
    m.box((0, 0, 0), (16, 1, 16), 'metal')
    for x in (3, 11):
        m.box((x, 1, 3), (x + 2, 4, 13), 'metal')
    m.prism((9, 8), 4.8, 0.5, 15.5, 'white', axis='x')
    for x in (4, 11):
        m.prism((9, 8), 4.95, x, x + 1, 'band', axis='x')
    out.append(m)

    m = _m('fitting/capstan', {'metal': 'metal_haze', 'dark': 'metal_dark', 'deck': 'deck_plate'},
           'Anchor capstan (daylight detector).')
    m.box((0, 0, 0), (16, 1, 16), 'deck')
    m.prism((8, 8), 6, 1, 3, 'dark')
    m.prism((8, 8), 3.6, 3, 9, 'metal')
    m.prism((8, 8), 5.2, 9, 11, 'dark')
    m.prism((8, 8), 2.2, 11, 12, 'metal')
    out.append(m)

    m = _m('fitting/binnacle', {'wood': 'wood', 'brass': 'brass', 'card': 'compass', 'red': 'red', 'green': 'green'},
           'Compass binnacle (brewing stand).')
    m.prism((8, 8), 4.5, 0, 1.5, 'wood')
    m.prism((8, 8), 2.8, 1.5, 10, 'wood')
    m.prism((8, 8), 4, 10, 12.5, 'brass')
    m.box((4.8, 12.5, 4.8), (11.2, 12.9, 11.2), 'brass', faces={'up': 'card'})
    m.elements[-1]['faces']['up']['uv'] = [0, 0, 16, 16]
    m.box((1.6, 9.6, 6.8), (4, 12, 9.2), 'red')                # quadrantal spheres
    m.box((12, 9.6, 6.8), (14.4, 12, 9.2), 'green')
    out.append(m)

    m = _m('fitting/satcom_dome', {'white': 'dome', 'metal': 'metal_dark'}, 'Satellite dome (heavy core).')
    m.prism((8, 8), 3, 0, 2, 'metal')
    m.prism((8, 8), 5, 2, 8, 'white')
    m.prism((8, 8), 4.2, 8, 10.2, 'white')
    m.prism((8, 8), 2.6, 10.2, 11.6, 'white')
    out.append(m)

    m = _m('fitting/strip_light', {'glow': 'tube_glow', 'metal': 'metal_dark'}, 'Fluorescent tube (end rod).')
    m.prism((8, 8), 2, 0, 1.5, 'metal')
    m.prism((8, 8), 1.3, 1.5, 14.5, 'glow')
    m.prism((8, 8), 2, 14.5, 16, 'metal')
    out.append(m)

    m = _m('fitting/radar_repeater', {'metal': 'metal_dark', 'plate': 'metal_haze', 'screen': 'scope_small',
                                      'keys': 'console_top'},
           'Radar repeater on a pedestal (lectern); the screen faces the reader.')
    m.box((0, 0, 0), (16, 2, 16), 'metal')
    m.box((4.5, 2, 5), (11.5, 11, 12), 'plate')
    m.box((1, 11, 2.5), (15, 15, 14.5), 'plate', faces={'up': 'screen'}, rot=('x', -22.5, (8, 11, 8)))
    m.elements[-1]['faces']['up']['uv'] = [0, 0, 16, 16]
    m.box((3, 9, 1.2), (13, 11, 3.5), 'metal', faces={'up': 'keys', 'north': 'keys'})
    out.append(m)

    m = _m('fitting/funnel_cap', {'steel': 'soot', 'band': 'boot_black', 'grate': 'grating_dark'},
           'Funnel cap that smokes (soul campfire). A shovel puts it out; flint and steel lights it.')
    m.box((0, 0, 0), (16, 1, 16), 'steel', faces={'up': 'grate'})
    for f, t in (((0, 1, 0), (16, 9, 1.5)), ((0, 1, 14.5), (16, 9, 16)), ((0, 1, 1.5), (1.5, 9, 14.5)), ((14.5, 1, 1.5), (16, 9, 14.5))):
        m.box(f, t, 'steel')
    for f, t in (((-0.5, 7, -0.5), (16.5, 9.5, 1)), ((-0.5, 7, 15), (16.5, 9.5, 16.5)), ((-0.5, 7, 1), (1, 9.5, 15)), ((15, 7, 1), (16.5, 9.5, 15))):
        m.box(f, t, 'band')
    m.box((1.5, 5.5, 7.5), (14.5, 6.5, 8.5), 'band')
    m.box((7.5, 5.5, 1.5), (8.5, 6.5, 14.5), 'band')
    out.append(m)

    m = _m('fitting/bollard', {'metal': 'metal_dark', 'top': 'black'}, 'Mooring bollard (flower pot).')
    m.prism((8, 8), 4, 0, 1, 'metal')
    m.prism((8, 8), 2.4, 1, 6, 'metal')
    m.prism((8, 8), 3.4, 6, 8, 'metal')
    out.append(m)

    m = _m('fitting/fire_extinguisher', {'red': 'red', 'metal': 'metal_dark', 'label': 'white'},
           'Fire extinguisher on a wall bracket (tripwire hook).')
    m.box((6, 3, 15.2), (10, 13, 16), 'metal')
    m.prism((8, 13), 2.1, 1.5, 10.5, 'red')
    m.box((6.6, 4.5, 10.85), (9.4, 7.5, 11), 'label', skip=('south',))
    m.box((7.2, 10.5, 12.2), (8.8, 12.2, 13.8), 'metal')
    m.box((7, 12.2, 10.2), (9, 12.9, 13.6), 'metal')
    m.box((9.6, 4, 12.4), (10.4, 11.4, 13.2), 'metal')         # hose
    out.append(m)

    m = _m('fitting/floodlight', {'case': 'metal_dark', 'glass': 'floodlight'},
           "Floodlight that gives light (jack o'lantern); shines toward you when you place it.")
    _cube(m, 'case')
    m.box((0, 0, -1), (16, 16, 0), 'case', faces={'north': 'glass'})
    out.append(m)

    for kind in ('road_wheel', 'drive_sprocket'):
        m = _m(f'vehicle/{kind}', {'wheel': kind, 'track': 'track'}, 'Tank running gear; put a row along each side of the hull.')
        _cube(m, 'track', north='wheel', south='wheel')
        for face in ('up', 'down'):
            m.elements[0]['faces'][face]['rotation'] = 90
        out.append(m)

    out += build_part_models()
    for m in out:                                              # lamps, screens and the reactor core glow
        m.glow('glass', 'lens', 'glow', 'screen')
    return out


def _ring(m, tex, z0, z1, inset=0.0):
    """A square ring round the front or back opening, standing off the block face."""
    a, b, w = inset, 16 - inset, 1.75
    m.box((a, a, z0), (b, a + w, z1), tex)
    m.box((a, b - w, z0), (b, b, z1), tex)
    m.box((a, a + w, z0), (a + w, b - w, z1), tex)
    m.box((b - w, a + w, z0), (b, b - w, z1), tex)


def block_json(m):
    """A block model: vanilla block display settings, and faces on the block's edge culled as usual."""
    m.settle()
    edge = {'north': (2, 0), 'south': (2, 16), 'west': (0, 0), 'east': (0, 16), 'down': (1, 0), 'up': (1, 16)}
    for e in m.elements:
        if 'rotation' in e:
            continue
        for face, spec in e['faces'].items():
            axis, at = edge[face]
            v = e['from'][axis] if face in ('north', 'west', 'down') else e['to'][axis]
            if v == at:
                spec['cullface'] = face
    data = {'parent': 'minecraft:block/block', 'textures': dict(m.textures), 'elements': m.elements}
    data['textures'].setdefault('particle', next(iter(m.textures.values())))
    lo, hi = m.bounds()
    if hi[1] > 24:                                     # tall models: shrink the inventory icon to fit
        k = 0.625 * 16 / hi[1]
        data['display'] = {'gui': {'rotation': [30, 225, 0], 'translation': [0, round(-(hi[1] / 2 - 8) * k, 2), 0],
                                   'scale': [round(k, 4)] * 3}}
    return data


def _variants(model, prop='facing', table=None):
    out = {}
    for value, r in table.items():
        v = {'model': model}
        v.update(r)
        out[f'{prop}={value}'] = v
    return {'variants': out}


SIX_WAYS = {'north': {}, 'east': {'y': 90}, 'south': {'y': 180}, 'west': {'y': 270}, 'up': {'x': 270}, 'down': {'x': 90}}
CRAFTER_WAYS = {
    'down_east': {'x': 90, 'y': 90}, 'down_north': {'x': 90}, 'down_south': {'x': 90, 'y': 180}, 'down_west': {'x': 90, 'y': 270},
    'east_up': {'y': 90}, 'north_up': {}, 'south_up': {'y': 180}, 'west_up': {'y': 270},
    'up_east': {'x': 270, 'y': 270}, 'up_north': {'x': 270, 'y': 180}, 'up_south': {'x': 270}, 'up_west': {'x': 270, 'y': 90},
}

# Hull numbers: a note block shows the character for its note, and right-clicking steps to the next one.
HULL_CHARACTERS = [(c, 'haze') for c in '0123456789'] + [(c, 'navyblue') for c in '0123456789'] + [(c, 'haze') for c in 'RDFLP']

# Glazed terracotta: pictures that turn with the block. (colour, name, texture, texture for the sides or None = same)
PICTURE_BLOCKS = [
    ('white', 'US Star (WW2)', 'insignia_us_star', None),
    ('gray', 'US Star (modern, low visibility)', 'insignia_us_star_lowvis', None),
    ('red', 'Soviet Red Star', 'insignia_red_star', None),
    ('light_blue', 'British Roundel', 'insignia_roundel', None),
    ('blue', 'French Roundel', 'insignia_french_roundel', None),
    ('black', 'German Cross', 'insignia_cross', None),
    ('pink', 'Japanese Roundel', 'insignia_hinomaru', None),
    ('purple', 'Chinese Star and Bars', 'insignia_star_and_bars', None),
    ('light_gray', 'Deck Marking: White Line', 'marking_white_line', 'flight_deck'),
    ('orange', 'Deck Marking: Yellow Line', 'marking_yellow_line', 'flight_deck'),
    ('cyan', 'Deck Marking: White Corner', 'marking_white_corner', 'flight_deck'),
    ('yellow', 'Deck Marking: Yellow Corner', 'marking_yellow_corner', 'flight_deck'),
    ('green', 'Deck Marking: White Quarter Circle', 'marking_arc', 'flight_deck'),
    ('lime', 'Deck Marking: Helipad H', 'marking_helipad', 'flight_deck'),
    ('magenta', 'Deck Marking: Red and White Foul Line', 'marking_foul_line', 'flight_deck'),
    ('brown', 'Deck Tie-down Point', 'marking_tie_down', 'flight_deck'),
]

# Vanilla block -> block model shown for it.
SHAPES = {
    'lodestone': 'control/helm', 'blast_furnace': 'engine/boiler', 'smoker': 'engine/diesel', 'dropper': 'engine/turbine',
    'beacon': 'engine/reactor', 'crafter': 'engine/piston', 'dispenser': 'engine/jet',
    'lightning_rod': 'fitting/whip_antenna', 'grindstone': 'fitting/searchlight', 'stonecutter': 'fitting/life_raft',
    'daylight_detector': 'fitting/capstan', 'brewing_stand': 'fitting/binnacle', 'heavy_core': 'fitting/satcom_dome',
    'end_rod': 'fitting/strip_light', 'lectern': 'fitting/radar_repeater', 'soul_campfire': 'fitting/funnel_cap',
    'flower_pot': 'fitting/bollard', 'tripwire_hook': 'fitting/fire_extinguisher', 'copper_lantern': 'fitting/deck_lamp',
}


PART_BLOCKS = {
    'amethyst_cluster': 'vehicle/ship_propeller', 'large_amethyst_bud': 'vehicle/rudder',
    'medium_amethyst_bud': 'vehicle/aircraft_propeller', 'small_amethyst_bud': 'vehicle/sonar_dome',
}
BUTTONS = {
    'cherry_button': 'fitting/landing_gear', 'pale_oak_button': 'fitting/valve', 'bamboo_button': 'fitting/loudspeaker',
    'crimson_button': 'fitting/alarm', 'warped_button': 'fitting/telephone', 'acacia_button': 'fitting/gauge',
    'jungle_button': 'fitting/clock', 'mangrove_button': 'fitting/cleat',
}
CANDLES = {'yellow': 'cargo/shells', 'green': 'cargo/ammo_cans', 'lime': 'cargo/jerry_cans', 'white': 'cargo/mugs',
           'red': 'cargo/fire_buckets', 'orange': 'cargo/cones'}
BEDS = {'gray': 'bunk', 'green': 'cot'}
SHAPES.update(PART_BLOCKS)
SHAPES.update(BUTTONS)
SHAPES.update({f'{c}_candle': f'{t}_4' for c, t in CANDLES.items()})
SHAPES.update({'jack_o_lantern': 'fitting/floodlight', 'beehive': 'vehicle/road_wheel', 'bee_nest': 'vehicle/drive_sprocket',
               'waxed_exposed_copper_lantern': 'fitting/deck_lamp_red', 'waxed_weathered_copper_lantern': 'fitting/deck_lamp_green',
               'waxed_oxidized_copper_lantern': 'fitting/deck_lamp_blue', 'waxed_exposed_lightning_rod': 'fitting/flagpole_us',
               'waxed_weathered_lightning_rod': 'fitting/flagpole_uk', 'waxed_oxidized_lightning_rod': 'fitting/flagpole_jp'})


def vanilla_overrides():
    """Files to write under assets/minecraft/, as {path: json}."""
    files = {}

    def model(name, parent):
        files[f'models/block/{name}.json'] = {'parent': f'{B}{parent}'}

    def item(name, target):
        files[f'items/{name}.json'] = {'model': {'type': 'minecraft:model', 'model': f'{B}{target}'}}

    model('lodestone', 'control/helm')
    for n in ('blast_furnace', 'blast_furnace_on'):
        model(n, 'engine/boiler')
    for n in ('smoker', 'smoker_on'):
        model(n, 'engine/diesel')
    model('beacon', 'engine/reactor')
    for n in ('dropper', 'dispenser'):                 # these can point up and down too
        target = SHAPES[n]
        model(n, target)
        files[f'blockstates/{n}.json'] = _variants(B + target, table=SIX_WAYS)
    for n in ('crafter', 'crafter_crafting', 'crafter_triggered', 'crafter_crafting_triggered'):
        model(n, 'engine/piston')

    for age in AGES:
        model(f'{age}copper_lantern', 'fitting/deck_lamp')
        model(f'{age}copper_lantern_hanging', 'fitting/deck_lamp_hanging')
        model(f'{age}lightning_rod', 'fitting/whip_antenna')
        item(f'{age}copper_lantern', 'fitting/deck_lamp')
    item('waxed_copper_lantern', 'fitting/deck_lamp')
    model('lightning_rod_on', 'fitting/whip_antenna')
    model('grindstone', 'fitting/searchlight')
    model('stonecutter', 'fitting/life_raft')
    for n in ('daylight_detector', 'daylight_detector_inverted'):
        model(n, 'fitting/capstan')
    model('heavy_core', 'fitting/satcom_dome')
    model('end_rod', 'fitting/strip_light')
    model('lectern', 'fitting/radar_repeater')
    model('flower_pot', 'fitting/bollard')
    item('flower_pot', 'fitting/bollard')
    for n in ('', '_attached', '_attached_on', '_on'):
        model(f'tripwire_hook{n}', 'fitting/fire_extinguisher')
    item('tripwire_hook', 'fitting/fire_extinguisher')
    files['blockstates/brewing_stand.json'] = {'variants': {'': {'model': B + 'fitting/binnacle'}}}
    item('brewing_stand', 'fitting/binnacle')
    files['blockstates/soul_campfire.json'] = {'variants': {'': {'model': B + 'fitting/funnel_cap'}}}
    item('soul_campfire', 'fitting/funnel_cap')

    # Vehicle parts, wall fittings, cargo and beds (parts_blocks.py).
    for block, target in PART_BLOCKS.items():
        model(block, target)
        item(block, target)
    for block, target in BUTTONS.items():
        states = {}
        for face, x, back in (('floor', 0, 0), ('wall', 90, 0), ('ceiling', 180, 180)):
            for facing, y in (('north', 0), ('east', 90), ('south', 180), ('west', 270)):
                v = {'model': B + target}
                if x:
                    v['x'] = x
                if (y + back) % 360:
                    v['y'] = (y + back) % 360
                states[f'face={face},facing={facing}'] = v
        files[f'blockstates/{block}.json'] = {'variants': states}
        item(block, target)
    counts = ('one_candle', 'two_candles', 'three_candles', 'four_candles')
    for colour, target in CANDLES.items():
        for i, count in enumerate(counts, 1):
            for lit in ('', '_lit'):
                model(f'{colour}_candle_{count}{lit}', f'{target}_{i}')
        item(f'{colour}_candle', f'{target}_4')
    for colour, target in BEDS.items():
        for part in ('head', 'foot'):
            model(f'{colour}_bed_{part}', f'furniture/{target}_{part}')
    model('jack_o_lantern', 'fitting/floodlight')
    for n in ('empty', 'honey'):
        model(f'beehive_{n}', 'vehicle/road_wheel')
        model(f'bee_nest_{n}', 'vehicle/drive_sprocket')

    vanilla, _, _ = waxed.files()
    files.update(vanilla)
    vanilla, _ = extra_blocks.files()
    files.update(vanilla)

    # The controls the plugin hands to a pilot: a stick that carries this name. Other sticks stay sticks.
    files['items/stick.json'] = {'model': {
        'type': 'minecraft:select', 'property': 'minecraft:custom_model_data', 'index': 0,
        'cases': [{'when': 'combinedarms:controls', 'model': {'type': 'minecraft:model', 'model': 'combinedarms:item/control/controls'}}],
        'fallback': {'type': 'minecraft:model', 'model': 'minecraft:item/stick'},
    }}

    # Pictures: upright on all four sides, turning with the block on top.
    for colour, _, tex, side in PICTURE_BLOCKS:
        s = B + (side or tex)
        files[f'models/block/{colour}_glazed_terracotta.json'] = {
            'parent': 'minecraft:block/cube',
            'textures': {'particle': s, 'up': B + tex, 'down': B + (side or tex), 'north': s, 'south': s, 'east': s, 'west': s},
        }

    # Hull numbers.
    states = {}
    for note, (ch, base) in enumerate(HULL_CHARACTERS):
        states[f'note={note}'] = {'model': f'{B}hull/{base}_{ch.lower()}'}
    files['blockstates/note_block.json'] = {'variants': states}
    files['models/block/note_block.json'] = {
        'parent': 'minecraft:block/cube',
        'textures': {'particle': B + 'hull_haze_1', 'up': B + 'hull_haze_plain', 'down': B + 'hull_haze_plain',
                     'north': B + 'hull_haze_1', 'south': B + 'hull_haze_1', 'east': B + 'hull_haze_2', 'west': B + 'hull_haze_2'},
    }
    return files


def hull_number_models():
    """{model path under combinedarms/models/block: json} for the hull characters."""
    out = {}
    for ch, base in HULL_CHARACTERS:
        t = f'{B}hull_{base}_{ch.lower()}'
        plain = f'{B}hull_{base}_plain'
        out[f'hull/{base}_{ch.lower()}'] = {
            'parent': 'minecraft:block/cube',
            'textures': {'particle': plain, 'up': plain, 'down': plain, 'north': t, 'south': t, 'east': t, 'west': t},
        }
    return out
