"""The model kit: everything the plugin's model menu needs from the pack.

- catalogue(): model-catalogue.json, copied into the plugin. Which models there are, sorted the way the showcase is; the parts
  each one is put together from; how big it is; and how it sits (on the floor, under a block, against a wall).
- icons(): one picture-model for every weapon made of two parts, so the menu shows it whole.
- markers and buttons: the frame round the center block, the arrow that shows the front, the kit itself and the menu's buttons.

A new model turns up in the menu by itself once it is in preview.ASSEMBLIES and in a section of showcase/catalogue.py.
"""
import json
import math
import os
import re
import sys

import numpy as np
from PIL import Image, ImageDraw

import preview as pv
import skins
from models import Model, fit

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'showcase'))
import catalogue as sections  # noqa: E402

NAMESPACE = 'combinedarms'
SIZES = 'ca_v3'          # the same mark the world's own commands put on a model (showcase/datapack.py)

# The menu's rows, by section title. Nine to a row; the last row of the window holds the buttons.
ROWS = [
    ['Modern ship guns', 'Modern ship close-in defence', 'Modern ship missile launchers', 'Modern torpedo tubes and anti-submarine weapons', 'Modern ship missiles, torpedoes and mines', 'Modern ship radars',
     'Seats for transport aircraft', 'Cargo ramps, bay doors and side doors'],
    ['WW2 ship guns', 'WW2 ship anti-aircraft guns', 'WW2 torpedoes, depth charges and catapults', 'WW2 ship ammunition', 'WW2 ship radars and directors', 'Submarine gear', 'Deck gear', 'Controls you hold',
     'Crew (every role has four faces)'],
    ['Modern aircraft weapons', 'Modern weapons that hang under a wing', 'Modern air-launched missiles, rockets and drones', 'Modern aircraft bombs', 'WW2 aircraft guns and racks', 'WW2 weapons that hang under a wing',
     'WW2 aircraft bombs, rockets and torpedoes', 'Rotors, propellers and aircraft parts', 'Landing gear, small to large'],
    ['Modern tank weapons', 'Modern tank and artillery ammunition', 'WW2 tank weapons', 'Modern base air defence', 'Modern base guns and launchers', 'WW2 base weapons', 'Modern base radars', 'WW2 base radars',
     'Battle effects (one picture per moment)'],
    ['Hangar bay', 'Flight deck', 'Medical bay', 'Base', 'Airfield', 'Office and headquarters', 'Military cargo', 'Civilian cargo', 'Port and dockyard'],
]
TITLES = {'Modern torpedo tubes and anti-submarine weapons': 'Modern ship torpedo tubes and anti-submarine', 'Modern ship missiles, torpedoes and mines': 'Modern ship missiles, torpedoes, mines',
          'WW2 torpedoes, depth charges and catapults': 'WW2 ship torpedo tubes and depth charges', 'Modern weapons that hang under a wing': 'Modern under-wing bombs and missiles',
          'Modern air-launched missiles, rockets and drones': 'Modern aircraft missiles, rockets, drones', 'WW2 weapons that hang under a wing': 'WW2 under-wing bombs and rockets',
          'WW2 aircraft bombs, rockets and torpedoes': 'WW2 aircraft bombs, rockets, torpedoes', 'Modern tank and artillery ammunition': 'Modern tank and artillery ammunition', 'Controls you hold': 'Controls and hatches',
          'Crew (every role has four faces)': 'Crew', 'Battle effects (one picture per moment)': 'Smoke, fire and splashes', 'Landing gear, small to large': 'Landing gear', 'Seats for transport aircraft': 'Transport aircraft seats', 'Cargo ramps, bay doors and side doors': 'Cargo ramps and bay doors', 'Base': 'Base fittings', 'Airfield': 'Airfield fittings'}
FACE = {'Modern ship missile launchers': 'Anti-ship missile launcher', 'Modern ship radars': 'Air-search radar', 'WW2 ship radars and directors': 'WW2 gun director', 'Submarine gear': 'Bow sonar sphere', 'Deck gear': 'Anchor',
        'Modern weapons that hang under a wing': 'Three 500 lb bombs on a triple rack', 'WW2 weapons that hang under a wing': 'Four 5-inch rockets under a wing (WW2)', 'Rotors, propellers and aircraft parts': 'Propeller, 4 blades',
        'Landing gear, small to large': 'Jet fighter main gear', 'Cargo ramps, bay doors and side doors': 'Cargo ramp, 3 wide', 'Modern aircraft bombs': 'Laser-guided bomb', 'Modern base radars': 'Air-defence radar', 'Medical bay': 'Hospital bed', 'Base': 'Guard booth', 'Airfield': 'Windsock',
        'Port and dockyard': 'Channel buoy (red)', 'WW2 aircraft bombs, rockets and torpedoes': 'bomb', 'WW2 ship ammunition': 'depth charge', 'Modern ship close-in defence': 'CIWS', 'Hangar bay': 'Tow tractor',
        'Flight deck': 'Crash crane', 'Civilian cargo': 'Pallet of boxes', 'Modern aircraft weapons': 'Rocket pod', 'Modern ship missiles, torpedoes and mines': 'missile', 'WW2 base weapons': 'Anti-aircraft gun',
        'Modern tank and artillery ammunition': 'tank shell', 'Battle effects (one picture per moment)': 'explosion 4', 'Modern air-launched missiles, rockets and drones': 'TV-guided missile'}

# Things whose label in the showcase is short: what the menu calls them.
NAMES = {'shell': 'Naval gun shell', 'shell heavy': 'Battleship shell', 'tank shell': 'Tank shell, high-explosive', 'tank sabot': 'Tank shell, armor-piercing dart', 'tracer': 'Tracer round', 'mortar round': 'Mortar round',
         'rocket': 'Aircraft rocket (WW2)', 'artillery rocket': 'Guided artillery rocket', 'atgm': 'Anti-tank missile (in flight)', 'aam': 'Short-range air-to-air missile', 'sam': 'Ship air-defence missile', 'missile': 'Anti-ship missile',
         'missile heavy': 'Very large anti-ship missile', 'missile hypersonic': 'Hypersonic missile', 'cruise missile': 'Cruise missile', 'torpedo': 'Heavy torpedo', 'torpedo light': 'Light torpedo',
         'torpedo aerial': 'Aircraft torpedo (WW2)', 'asw rocket': 'Anti-submarine rocket', 'hedgehog round': 'Hedgehog bomb', 'depth charge': 'Depth charge', 'bomb': 'General-purpose bomb (WW2)', 'bomb small': 'Small bomb (WW2)',
         'bomb heavy': 'Very large bomb (WW2)', 'bomb cluster': 'Cluster bomb', 'glide bomb': 'Glide bomb', 'drone attack': 'Attack drone', 'drone recon': 'Reconnaissance drone', 'naval mine': 'Naval mine', 'land mine': 'Anti-tank mine',
         'sonobuoy': 'Sonar buoy', 'flare': 'Countermeasure flare', 'Ship controls': 'Control stick'}
CONTROLS = {'Ship controls': 'control/controls', 'Cockpit controls': 'control/cockpit', 'Tank controls': 'control/tank_controls', 'Launcher hatch': 'naval/vls_hatch', 'Smoke canister': 'munition/smoke_canister'}
EFFECTS = [f'explosion {i}' for i in range(1, 7)] + [f'smoke {i}' for i in range(1, 5)] + [f'muzzle flash {i}' for i in range(1, 4)] + [f'splash {i}' for i in range(1, 5)] + ['rocket flame', 'rotor disc', 'propeller disc', 'wake']

# How a model sits when nobody says otherwise. The rest stand on the floor.
WALL = ('naval/casemate_gun', 'naval/anchor', 'submarine/torpedo_door', 'sensor/radar_phased_array', 'aircraft/wing_gun', 'aircraft/tail_turret', 'aircraft/propeller', 'aircraft/propeller_three_blade', 'aircraft/jet_nozzle',
        'tank/gun', 'tank/gun_modern', 'tank/gun_125mm', 'tank/gun_88mm', 'tank/gun_155mm', 'tank/autocannon', 'tank/aa_guns', 'effect/propeller_disc')
CENTER = ('aircraft/ball_turret', 'aircraft/tail_rotor', 'effect/rocket_flame', 'effect/muzzle_flash_1', 'effect/muzzle_flash_2', 'effect/muzzle_flash_3')
HANG = ('medical/operating_light',)
JOINS_AT_FRONT = ('aircraft/jet_nozzle',)                 # its front goes against the wall, not its back
SIDEWAYS = {'aircraft/tail_rotor': 90}                    # you look at the side of the tail when you put this on


def slug(name):
    return re.sub(r'_+', '_', re.sub(r'[^a-z0-9]+', '_', name.lower().replace('-inch', 'in'))).strip('_')


def american(words):
    for a, b in (('efence', 'efense'), ('fuelling', 'fueling'), ('arbour', 'arbor'), ('rmour', 'rmor')):
        words = words.replace(a, b)
    return words


def r4(v):
    return [round(float(x), 4) + 0.0 for x in v]


def entries():
    """{label: (label, mount, second part, attach point, elevation)}"""
    out = {}
    for items in pv.ASSEMBLIES.values():
        for e in items:
            out[e[0]] = tuple(e) + (None,) * (4 - len(e)) + ((0,) if len(e) < 5 else ())
    for label, mid in CONTROLS.items():
        out.setdefault(label, (label, mid, None, None, 0))
    for label in EFFECTS:
        out[label] = (label, 'effect/' + label.replace(' ', '_'), None, None, 0)
    return out


def _flip(v):
    return np.array([-v[0], v[1], -v[2]])


def _pitch(v, up):
    a = math.radians(up)
    c, s = math.cos(a), math.sin(a)
    return np.array([v[0], c * v[1] + s * v[2], -s * v[1] + c * v[2]])


def assemble(models, entry):
    """The parts of a model and the box round it, in blocks from the mount's pivot; the front is +z, as an entity faces."""
    _, mount, second, key, up = entry
    m = models[f'{NAMESPACE}:{mount}']

    def local(info, point):
        return _flip((np.array(point, float) - np.array(info['pivot'])) * np.array(info['scale']) / 16)

    parts, corners = [], []
    for mid, at, tilt in ((mount, np.zeros(3), 0.0),) + (((second, local(m, m['attach'][key]), float(up)),) if second else ()):
        info = models[f'{NAMESPACE}:{mid}']
        parts.append({'model': mid, 'at': r4(at), 'middle': r4(_flip((8 - np.array(info['pivot'], float)) * np.array(info['scale']) / 16)), 'scale': r4(info['scale']), 'up': tilt})
        lo, hi = info['bounds']
        corners += [at + _pitch(local(info, (x, y, z)), tilt) for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]
    p = np.array(corners)
    return parts, p.min(0), p.max(0)


def sitting(models, entry, lo, hi):
    """How it sits, and which of its own points goes on the floor, under the block above, against the wall and in the middle of the block."""
    mount = entry[1]
    pivot = models[f'{NAMESPACE}:{mount}']['pivot']
    raised = pivot[1] > 0
    under = pivot[1] >= 12 or mount in {e[1] for g in ('wing_modern', 'wing_ww2') for e in pv.ASSEMBLIES[g]}
    sits = 'wall' if mount in WALL else 'center' if mount in CENTER else 'hang' if mount in HANG or under and mount != 'naval/anchor' else 'floor'
    joint = pivot[2] >= 12 or mount in JOINS_AT_FRONT              # these are made to be pushed in as far as their pivot
    middle = 0.0 if 0 < pivot[1] <= 12 and not under else (lo[1] + hi[1]) / 2
    return sits, {'floor': r4([0, lo[1] - 0.01 if raised else -0.01, 0]), 'hang': r4([0, 0 if under else hi[1] + 0.01, 0]),
                  'wall': r4([0, middle, 0 if joint else lo[2] - 0.01]), 'center': r4([0, middle, 0])}


def write(path, data):
    """One model to a line, so a change is easy to see."""
    def line(v):
        return json.dumps(v, ensure_ascii=False)
    with open(path, 'w', encoding='utf-8') as f:
        f.write('{\n' + ''.join(f'  {line(k)}: {line(v)},\n' for k, v in data.items() if k not in ('groups', 'models')))
        f.write('  "groups": [\n' + ',\n'.join('    ' + line(g) for g in data['groups']) + '\n  ],\n')
        f.write('  "models": {\n' + ',\n'.join(f'    {line(k)}: {line(v)}' for k, v in data['models'].items()) + '\n  }\n}\n')


def groups():
    listed = {s[0]: s for s in sections.SHIPS + sections.AIRCRAFT + sections.GROUND + sections.GEAR + sections.BASES}
    assert sorted(listed) == sorted(t for row in ROWS for t in row), set(listed) ^ {t for row in ROWS for t in row}
    for r, row in enumerate(ROWS):
        for c, title in enumerate(row):
            yield r * 9 + c, title, listed[title][1:]


def labels(what):
    return EFFECTS if what[0] == 'effects' else [n.strip() for n in what[-1].split(';')]


def catalogue(models):
    """What the plugin reads."""
    known, out, listing = entries(), {}, []
    for slot, title, what in groups():
        ids = []
        if what[0] == 'crew':
            for role, (name, _) in skins.ROLES.items():
                for face in range(1, 5):
                    mid = f'{role}_{face}'
                    ids.append(mid)
                    out[mid] = {'name': f'{name}, face {face}', 'icon': 'kit/person', 'skin': f'entity/crew/{mid}', 'parts': [], 'box': [-0.3, 0, -0.3, 0.3, 1.8, 0.3], 'sits': 'floor',
                                'floor': [0, 0, 0], 'hang': [0, 1.8, 0], 'wall': [0, 0.9, -0.3], 'center': [0, 0.9, 0]}
            icon = 'kit/person'
        else:
            for label in labels(what):
                entry = known[label]
                mid = slug(label)
                ids.append(mid)
                assert mid not in out, mid
                parts, lo, hi = assemble(models, entry)
                sits, points = sitting(models, entry, lo, hi)
                out[mid] = {'name': american(NAMES.get(label, label[0].upper() + label[1:])), 'icon': 'kit/' + mid if entry[2] else entry[1], 'parts': parts, 'box': r4(list(lo) + list(hi)), 'sits': sits, **points}
                if entry[1] in JOINS_AT_FRONT:
                    out[mid]['backwards'] = True
                if entry[1] in SIDEWAYS:
                    out[mid]['turn'] = SIDEWAYS[entry[1]]
                if entry[1].startswith(('effect/explosion', 'effect/smoke')):
                    out[mid]['billboard'] = True
                if entry[1].startswith('effect/') and not entry[1].startswith(('effect/smoke', 'effect/splash', 'effect/wake', 'effect/rotor', 'effect/prop')) or label in ('flare', 'tracer'):
                    out[mid]['bright'] = True
            icon = out[slug(FACE.get(title, labels(what)[0]))]['icon']
        listing.append({'slot': slot, 'name': american(TITLES.get(title, title)), 'icon': icon, 'models': ids})
    return {'about': 'Written by tools/generate.py in the Combined-Arms-Pack repository. Do not edit by hand.', 'sizes': SIZES, 'groups': listing, 'models': out}


# ---------------------------------------------------------------- pictures of two-part weapons

def whole(models, load, entry):
    """Both parts of a weapon in one model, level, shrunk to fit."""
    _, mount, second, key, _ = entry
    m, s = models[f'{NAMESPACE}:{mount}'], models[f'{NAMESPACE}:{second}']
    joint = (np.array(m['attach'][key], float) - m['pivot']) * m['scale']
    textures, boxes = {}, []
    for tag, mid, info, at in (('a', mount, m, np.zeros(3)), ('b', second, s, joint)):
        data = load(mid)
        textures.update({f'{tag}_{k}': v for k, v in data['textures'].items() if k != 'particle'})

        def move(p, info=info, at=at):
            return (np.array(p, float) - info['pivot']) * info['scale'] + at
        for e in data['elements']:
            e = {**e, 'from': move(e['from']), 'to': move(e['to']), 'faces': {f: {**spec, 'texture': f'#{tag}_{spec["texture"][1:]}'} for f, spec in e['faces'].items()}}
            if 'rotation' in e:
                e['rotation'] = {**e['rotation'], 'origin': move(e['rotation']['origin'])}
            boxes.append(e)
    lo, hi = np.min([e['from'] for e in boxes], 0), np.max([e['to'] for e in boxes], 0)
    k, mid = 44 / max(hi - lo), (lo + hi) / 2
    for e in boxes:
        for name in ('from', 'to'):
            e[name] = r4((e[name] - mid) * k + 8)
        if 'rotation' in e:
            e['rotation']['origin'] = r4((e['rotation']['origin'] - mid) * k + 8)
    out = Model('kit/' + slug(entry[0]), textures)
    out.elements = [{**e, 'from': list(e['from']), 'to': list(e['to'])} for e in boxes]
    out.settle()                                                   # where the parts share a surface, one goes a hair behind the other
    textures['particle'] = next(iter(textures.values()))
    return {'textures': textures, 'elements': out.elements, 'display': {'gui': fit(out.elements)}}


# ---------------------------------------------------------------- markers, the kit and the buttons

def marker_models():
    """The frame round the center block and the arrow that points to the front. Shown at full brightness."""
    bars, lo, hi, w = [], -0.15, 16.15, 0.55
    for axis in range(3):
        for a in (lo, hi - w):
            for b in (lo, hi - w):
                f, t = [0.0] * 3, [0.0] * 3
                others = [k for k in range(3) if k != axis]
                f[axis], t[axis] = lo + (w if axis != 1 else 0), hi - (w if axis != 1 else 0)
                f[others[0]], t[others[0]] = a, a + w
                f[others[1]], t[others[1]] = b, b + w
                if axis == 1:
                    f[1], t[1] = lo + w, hi - w
                if axis == 0:
                    f[0], t[0] = lo, hi
                bars.append({'from': r4(f), 'to': r4(t), 'faces': {k: {'uv': [0, 0, 1, 1], 'texture': '#frame'} for k in ('north', 'south', 'east', 'west', 'up', 'down')}})
    frame = {'textures': {'frame': f'{NAMESPACE}:item/kit/frame', 'particle': f'{NAMESPACE}:item/kit/frame'}, 'elements': bars}
    arrow = {'textures': {'arrow': f'{NAMESPACE}:item/kit/arrow', 'particle': f'{NAMESPACE}:item/kit/arrow'},
             'elements': [{'from': [0, 7.9, 0], 'to': [16, 8.1, 16], 'faces': {'up': {'uv': [0, 0, 16, 16], 'texture': '#arrow'}, 'down': {'uv': [0, 16, 16, 0], 'texture': '#arrow'}}}]}
    out = {'kit/frame': frame, 'kit/arrow': arrow}
    for name in SIGHTS:                                            # a flat picture that always faces the gunner
        out[f'kit/{name}'] = {'textures': {'sight': f'{NAMESPACE}:item/kit/{name}', 'particle': f'{NAMESPACE}:item/kit/{name}'},
                              'elements': [{'from': [0, 0, 7.99], 'to': [16, 16, 8.01], 'faces': {k: {'uv': [0, 0, 16, 16], 'texture': '#sight'} for k in ('north', 'south')}}]}
    return out


SIGHTS = ('sight_ready', 'sight_turning', 'sight_no', 'sight_lock')      # on target, still turning, can't reach it, locked on something
INK, PAPER, GREEN, AMBER, RED, BLUE, STEEL = (24, 28, 34), (236, 240, 244), (92, 214, 110), (250, 190, 60), (232, 82, 70), (96, 170, 240), (150, 160, 172)


def _tile():
    p = Image.new('RGBA', (32, 32))
    d = ImageDraw.Draw(p)
    d.rounded_rectangle((1, 1, 30, 30), 5, (*INK, 255), (*STEEL, 255))
    return p, d


def _arc_arrow(d, colour, clockwise=True):
    d.arc((8, 8, 23, 23), 200 if clockwise else 60, 120 if clockwise else 340, colour, 3)
    d.polygon([(8, 17), (4, 11), (13, 11)] if clockwise else [(23, 17), (18, 11), (27, 11)], colour)


def _cube(d, x, y, colour, s=8):
    d.rectangle((x, y, x + s, y + s), colour)


def pictures():
    """{name: 32x32 picture}"""
    out = {}

    def tile(name, draw):
        p, d = _tile()
        draw(d)
        out[name] = p
    tile('back', lambda d: d.polygon([(6, 16), (17, 6), (17, 12), (26, 12), (26, 20), (17, 20), (17, 26)], PAPER))
    tile('previous', lambda d: d.polygon([(9, 16), (20, 6), (20, 26)], AMBER))
    tile('next', lambda d: d.polygon([(23, 16), (12, 6), (12, 26)], AMBER))
    tile('search', lambda d: (d.ellipse((6, 6, 20, 20), None, PAPER, 3), d.line((19, 19, 26, 26), PAPER, 4)))
    tile('recent', lambda d: (d.ellipse((6, 6, 25, 25), None, PAPER, 2), d.line((16, 16, 16, 9), PAPER, 2), d.line((16, 16, 21, 18), PAPER, 2)))
    tile('undo', lambda d: (d.arc((7, 10, 25, 28), 180, 30, AMBER, 3), d.polygon([(3, 19), (13, 19), (8, 11)][::-1], AMBER)))
    tile('hand', lambda d: d.polygon([(10, 5), (10, 24), (14, 20), (17, 27), (21, 25), (18, 19), (24, 19)], PAPER))
    tile('tune', lambda d: [(d.line((6, y, 26, y), STEEL, 2), d.rectangle((x - 2, y - 3, x + 2, y + 3), BLUE)) for x, y in ((11, 9), (21, 16), (15, 23))])
    tile('floor', lambda d: (d.rectangle((5, 22, 26, 25), STEEL), _cube(d, 11, 12, GREEN, 9)))
    tile('hang', lambda d: (d.rectangle((5, 6, 26, 9), STEEL), _cube(d, 11, 10, GREEN, 9)))
    tile('wall', lambda d: (d.rectangle((6, 5, 9, 26), STEEL), _cube(d, 10, 11, GREEN, 9)))
    tile('center', lambda d: (d.rectangle((6, 6, 25, 25), None, STEEL, 2), _cube(d, 11, 11, GREEN, 9)))
    tile('follow', lambda d: (d.ellipse((5, 9, 26, 22), None, PAPER, 2), d.ellipse((12, 12, 19, 19), BLUE)))
    tile('locked', lambda d: (d.arc((10, 5, 21, 18), 180, 360, PAPER, 3), d.rectangle((8, 14, 23, 26), AMBER), d.rectangle((15, 18, 16, 22), INK)))
    tile('move', lambda d: (d.line((16, 6, 16, 26), BLUE, 3), d.line((6, 16, 26, 16), BLUE, 3), [d.polygon(q, BLUE) for q in ([(16, 3), (11, 9), (21, 9)], [(16, 29), (11, 23), (21, 23)], [(3, 16), (9, 11), (9, 21)], [(29, 16), (23, 11), (23, 21)])]))
    tile('copy', lambda d: (d.rectangle((7, 6, 18, 19), STEEL), d.rectangle((13, 12, 24, 25), PAPER, INK)))
    tile('remove', lambda d: (d.line((8, 8, 23, 23), RED, 4), d.line((23, 8, 8, 23), RED, 4)))
    tile('help', lambda d: (d.arc((10, 6, 21, 17), 180, 80, PAPER, 3), d.line((16, 16, 16, 20), PAPER, 3), d.rectangle((15, 23, 17, 25), PAPER)))
    tile('person', lambda d: (d.ellipse((11, 6, 20, 15), PAPER), d.pieslice((6, 16, 25, 36), 180, 360, BLUE)))
    arrow = Image.new('RGBA', (32, 32))
    d = ImageDraw.Draw(arrow)
    d.polygon([(16, 1), (29, 15), (21, 15), (21, 30), (10, 30), (10, 15), (2, 15)], (*GREEN, 255), (16, 60, 26, 255))
    out['arrow'] = arrow
    out['frame'] = Image.new('RGBA', (32, 32), (*AMBER, 255))
    kit = Image.new('RGBA', (32, 32))
    d = ImageDraw.Draw(kit)
    d.ellipse((2, 2, 29, 29), (*STEEL, 255), (60, 66, 74, 255), 2)
    d.ellipse((6, 6, 25, 25), (18, 52, 88, 255), (96, 170, 240, 255), 1)
    for a, b in (((16, 4), (16, 9)), ((16, 22), (16, 27)), ((4, 16), (9, 16)), ((22, 16), (27, 16))):
        d.line((a, b), (*PAPER, 255), 2)
    d.polygon([(16, 7), (20, 16), (12, 16)], (*AMBER, 255))
    d.polygon([(16, 25), (20, 16), (12, 16)], (*PAPER, 255))
    d.rectangle((15, 15, 16, 16), (*INK, 255))
    out['compass'] = kit
    for name, colour in zip(SIGHTS, (GREEN, AMBER, RED, GREEN)):
        p = Image.new('RGBA', (32, 32))
        d = ImageDraw.Draw(p)
        if name == 'sight_lock':                                   # a box round what the missile will follow
            for x0, y0, x1, y1 in ((1, 1, 9, 1), (1, 1, 1, 9), (22, 1, 30, 1), (30, 1, 30, 9), (1, 30, 9, 30), (1, 22, 1, 30), (22, 30, 30, 30), (30, 22, 30, 30)):
                d.line((x0, y0, x1, y1), (*colour, 255), 2)
            d.polygon([(16, 11), (20, 16), (16, 20), (11, 16)], None, (*colour, 255))
        else:
            d.ellipse((5, 5, 26, 26), None, (*colour, 255), 1)
            for a, b in (((16, 1), (16, 10)), ((16, 21), (16, 30)), ((1, 16), (10, 16)), ((21, 16), (30, 16))):
                d.line((a, b), (*colour, 255), 1)
            d.rectangle((15, 15, 16, 16), (*colour, 255))
        out[name] = p
    control = Image.new('RGBA', (32, 32))                          # the gunner's handset
    d = ImageDraw.Draw(control)
    d.rounded_rectangle((3, 5, 28, 27), 3, (58, 66, 60, 255), (28, 32, 30, 255), 1)
    d.rectangle((6, 8, 21, 24), (14, 40, 30, 255), (8, 20, 16, 255))
    d.ellipse((9, 11, 18, 20), None, (*GREEN, 255), 1)
    d.line((14, 9, 14, 23), (*GREEN, 255), 1)
    d.line((7, 16, 20, 16), (*GREEN, 255), 1)
    for y, c in ((9, RED), (14, AMBER), (19, STEEL)):
        d.rectangle((23, y, 26, y + 3), (*c, 255))
    out['fire_control'] = control
    tile('coin', lambda d: (d.ellipse((6, 6, 25, 25), AMBER, (150, 96, 20)), d.rectangle((14, 11, 17, 20), (150, 96, 20))))
    tile('trigger', lambda d: (d.ellipse((7, 7, 24, 24), None, RED, 2), d.line((16, 3, 16, 12), RED, 2), d.line((16, 19, 16, 28), RED, 2), d.line((3, 16, 12, 16), RED, 2), d.line((19, 16, 28, 16), RED, 2)))
    return out


def flat(name):
    return {'parent': 'minecraft:item/generated', 'textures': {'layer0': f'{NAMESPACE}:item/kit/{name}'}}
