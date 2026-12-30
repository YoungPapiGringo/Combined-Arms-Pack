"""Waxed copper: about 30 blocks that share vanilla's copper textures but never age.

Giving each its own model leaves plain copper alone (it keeps its look and still ages) and adds four
families with stairs and slabs, plus walls, doors, fences, lights, chains and flagpoles.
Taking the wax off with an axe turns one back into ordinary copper.
"""

C = 'combinedarms:block/'
M = 'minecraft:block/'

# (vanilla block, texture, naval name)
FAMILIES = [
    ('waxed_cut_copper', 'camo_woodland', 'Woodland Camo'),
    ('waxed_exposed_cut_copper', 'camo_desert', 'Desert Camo'),
    ('waxed_weathered_cut_copper', 'camo_splinter', 'Splinter Camo'),
    ('waxed_oxidized_cut_copper', 'camo_dazzle', 'Dazzle Camo'),
]
CUBES = [
    ('waxed_weathered_chiseled_copper', 'camo_navy', 'Navy Digital Camo'),
    ('waxed_copper_block', 'container_red', 'Container Wall (red)'),
    ('waxed_exposed_copper', 'container_blue', 'Container Wall (blue)'),
    ('waxed_weathered_copper', 'container_green', 'Container Wall (green)'),
    ('waxed_oxidized_copper', 'container_gray', 'Container Wall (gray)'),
    ('waxed_chiseled_copper', 'container_door', 'Container Door'),
    ('waxed_exposed_chiseled_copper', 'asphalt', 'Runway Asphalt'),
    ('waxed_oxidized_chiseled_copper', 'tarp', 'Canvas Tarpaulin'),
    ('waxed_exposed_copper_grate', 'lattice', 'Lattice Mast'),
    ('waxed_weathered_copper_grate', 'camo_netting', 'Camouflage Netting'),
    ('waxed_oxidized_copper_grate', 'safety_grating', 'Safety Grating (yellow)'),
]
BULBS = [
    ('waxed_exposed_copper_bulb', 'red', 'Switched Red Light'),
    ('waxed_weathered_copper_bulb', 'green', 'Switched Green Light'),
    ('waxed_oxidized_copper_bulb', 'blue', 'Switched Blue Light'),
]
LANTERNS = [
    ('waxed_exposed_copper_lantern', 'red', 'Port Light (red)'),
    ('waxed_weathered_copper_lantern', 'green', 'Starboard Light (green)'),
    ('waxed_oxidized_copper_lantern', 'blue', 'Signal Lamp (blue)'),
]
BARS = [
    ('waxed_exposed_copper_bars', 'chain_link', 'Chain-link Fence'),
    ('waxed_weathered_copper_bars', 'canvas_rail', 'Guard Rail (canvas)'),
    ('waxed_oxidized_copper_bars', 'razor_fence', 'Razor-wire Fence'),
]
CHAINS = [
    ('waxed_exposed_copper_chain', 'anchor_chain', 'Anchor Chain'),
    ('waxed_weathered_copper_chain', 'rope', 'Mooring Rope'),
    ('waxed_oxidized_copper_chain', 'hose', 'Fuel Hose'),
]
RODS = [
    ('waxed_exposed_lightning_rod', 'us', 'Flagpole (United States)'),
    ('waxed_weathered_lightning_rod', 'uk', 'Flagpole (Royal Navy)'),
    ('waxed_oxidized_lightning_rod', 'jp', 'Flagpole (Japan)'),
]
DOORS = [
    ('waxed_copper_door', 'armored_door', 'Armored Door'),
    ('waxed_exposed_copper_door', 'white_door', 'White Cabin Door'),
    ('waxed_weathered_copper_door', 'fire_door', 'Fire Door'),
    ('waxed_oxidized_copper_door', 'hangar_door', 'Hangar Door'),
]
TRAPDOORS = [
    ('waxed_copper_trapdoor', 'scuttle', 'Deck Scuttle'),
    ('waxed_exposed_copper_trapdoor', 'skylight', 'Skylight'),
    ('waxed_weathered_copper_trapdoor', 'hoist_hatch', 'Ammunition Hoist Hatch'),
    ('waxed_oxidized_copper_trapdoor', 'shutter', 'Window Shutter'),
]
ALL = FAMILIES + CUBES + BULBS + LANTERNS + BARS + CHAINS + RODS + DOORS + TRAPDOORS

TURN = {'east': 0, 'south': 90, 'west': 180, 'north': 270}
ROD_WAYS = {'up': {}, 'down': {'x': 180}, 'north': {'x': 90}, 'east': {'x': 90, 'y': 90}, 'south': {'x': 90, 'y': 180}, 'west': {'x': 90, 'y': 270}}


def _state(model, x=0, y=0, lock=False):
    out = {'model': model}
    if x % 360:
        out['x'] = x % 360
    if y % 360:
        out['y'] = y % 360
    if lock and len(out) > 1:
        out['uvlock'] = True
    return out


def stairs_states(model):
    """All 40 stair states. Upside-down corners and left-hand corners sit a quarter turn on."""
    out = {}
    for facing, turn in TURN.items():
        for half in ('bottom', 'top'):
            for shape in ('straight', 'inner_left', 'inner_right', 'outer_left', 'outer_right'):
                kind = '' if shape == 'straight' else '_' + shape.split('_')[0]
                y = turn
                if half == 'bottom' and shape.endswith('left'):
                    y -= 90
                if half == 'top' and shape.endswith('right'):
                    y += 90
                out[f'facing={facing},half={half},shape={shape}'] = _state(model + '_stairs' + kind, 180 if half == 'top' else 0, y, True)
    return {'variants': out}


def door_states(model):
    out = {}
    for facing, turn in TURN.items():
        for half, part in (('lower', 'bottom'), ('upper', 'top')):
            for hinge in ('left', 'right'):
                out[f'facing={facing},half={half},hinge={hinge},open=false'] = _state(f'{model}_{part}_{hinge}', 0, turn)
                out[f'facing={facing},half={half},hinge={hinge},open=true'] = _state(f'{model}_{part}_{hinge}_open', 0, turn + (90 if hinge == 'left' else 270))
    return {'variants': out}


def trapdoor_states(model):
    out = {}
    for facing, turn in TURN.items():
        for half in ('bottom', 'top'):
            out[f'facing={facing},half={half},open=false'] = _state(f'{model}_{half}')
            out[f'facing={facing},half={half},open=true'] = _state(f'{model}_open', 0, turn + 90)
    return {'variants': out}


def bars_states(model):
    """How vanilla puts bars together: a post, an end cap for a single arm, and one panel per arm."""
    def when(*on):
        return {d: 'true' if d in on else 'false' for d in ('east', 'north', 'south', 'west')}
    parts = [{'apply': {'model': model + '_post_ends'}}, {'apply': {'model': model + '_post'}, 'when': when()}]
    for arm, part, y in (('north', '_cap', 0), ('east', '_cap', 90), ('south', '_cap_alt', 0), ('west', '_cap_alt', 90)):
        parts.append({'apply': _state(model + part, 0, y), 'when': when(arm)})
    for arm, part, y in (('north', '_side', 0), ('east', '_side', 90), ('south', '_side_alt', 0), ('west', '_side_alt', 90)):
        parts.append({'apply': _state(model + part, 0, y), 'when': {arm: 'true'}})
    return {'multipart': parts}


def files():
    """Returns ({path under assets/minecraft: json}, {path under combinedarms/models/block: json}, {icon name: ...})."""
    vanilla, models, icons = {}, {}, []

    def state(block, data):
        vanilla[f'blockstates/{block}.json'] = data

    def item(block, model):
        vanilla[f'items/{block}.json'] = {'model': {'type': 'minecraft:model', 'model': model}}

    def flat(block, icon):
        icons.append(icon)
        item(block, 'combinedarms:item/icon/' + icon)

    for block, tex, _ in FAMILIES:
        base = 'waxed/' + tex
        t = C + tex
        three = {'bottom': t, 'side': t, 'top': t}
        models[base] = {'parent': M + 'cube_all', 'textures': {'all': t}}
        for suffix, parent in (('_stairs', 'stairs'), ('_stairs_inner', 'inner_stairs'), ('_stairs_outer', 'outer_stairs'), ('_slab', 'slab'), ('_slab_top', 'slab_top')):
            models[base + suffix] = {'parent': M + parent, 'textures': three}
        state(block, {'variants': {'': {'model': C + base}}})
        state(block + '_stairs', stairs_states(C + base))
        state(block + '_slab', {'variants': {'type=bottom': {'model': C + base + '_slab'}, 'type=double': {'model': C + base}, 'type=top': {'model': C + base + '_slab_top'}}})
        item(block, C + base)
        item(block + '_stairs', C + base + '_stairs')
        item(block + '_slab', C + base + '_slab')

    for block, tex, _ in CUBES:
        models['waxed/' + tex] = {'parent': M + 'cube_all', 'textures': {'all': C + tex}}
        if tex == 'container_door':
            wall = C + 'container_red'
            models['waxed/' + tex] = {'parent': M + 'cube', 'textures': {'particle': C + tex, 'up': wall, 'down': wall, **{d: C + tex for d in ('north', 'south', 'east', 'west')}}}
        state(block, {'variants': {'': {'model': f'{C}waxed/{tex}'}}})
        item(block, f'{C}waxed/{tex}')

    for block, colour, _ in BULBS:
        for lit in ('off', 'on'):
            models[f'waxed/signal_{colour}_{lit}'] = {'parent': M + 'cube_all', 'textures': {'all': f'{C}signal_{colour}_{lit}'}}
        state(block, {'variants': {'lit=false': {'model': f'{C}waxed/signal_{colour}_off'}, 'lit=true': {'model': f'{C}waxed/signal_{colour}_on'}}})
        item(block, f'{C}waxed/signal_{colour}_on')

    for block, colour, _ in LANTERNS:
        state(block, {'variants': {'hanging=false': {'model': f'{C}fitting/deck_lamp_{colour}'}, 'hanging=true': {'model': f'{C}fitting/deck_lamp_{colour}_hanging'}}})
        item(block, f'{C}fitting/deck_lamp_{colour}')

    for block, tex, _ in BARS:
        for part in ('post_ends', 'post', 'cap', 'cap_alt', 'side', 'side_alt'):
            models[f'waxed/{tex}_{part}'] = {'parent': f'{M}template_bars_{part}', 'textures': {'bars': C + tex, 'edge': C + tex}}
        state(block, bars_states(f'{C}waxed/{tex}'))
        flat(block, tex)

    for block, tex, _ in CHAINS:
        models['waxed/' + tex] = {'parent': M + 'template_chain', 'textures': {'texture': C + tex}}
        state(block, {'variants': {'axis=x': _state(f'{C}waxed/{tex}', 90, 90), 'axis=y': _state(f'{C}waxed/{tex}'), 'axis=z': _state(f'{C}waxed/{tex}', 90)}})
        flat(block, tex)

    for block, country, _ in RODS:
        model = f'{C}fitting/flagpole_{country}'
        state(block, {'variants': {f'facing={k}': {'model': model, **v} for k, v in ROD_WAYS.items()}})
        item(block, model)

    for block, tex, _ in DOORS:
        for part in ('bottom', 'top'):
            for hinge in ('left', 'right'):
                for way in ('', '_open'):
                    models[f'waxed/{tex}_{part}_{hinge}{way}'] = {'parent': f'{M}door_{part}_{hinge}{way}', 'textures': {'bottom': f'{C}{tex}_bottom', 'top': f'{C}{tex}_top'}}
        state(block, door_states(f'{C}waxed/{tex}'))
        flat(block, tex)

    for block, tex, _ in TRAPDOORS:
        for part in ('bottom', 'top', 'open'):
            models[f'waxed/{tex}_{part}'] = {'parent': f'{M}template_trapdoor_{part}', 'textures': {'texture': C + tex}}
        state(block, trapdoor_states(f'{C}waxed/{tex}'))
        item(block, f'{C}waxed/{tex}_bottom')
    return vanilla, models, icons


def names():
    """{vanilla block: naval name}."""
    out = {}
    for block, _, name in ALL:
        out[block] = name
    for block, _, name in FAMILIES:
        out[block + '_stairs'] = name + ' Stairs'
        out[block + '_slab'] = name + ' Slab'
    return out
