"""Fourth batch: blocks that get looks of their own without a new shape.

Camouflage comes as a cube (with stairs and slabs where the vanilla block has them) and a second block that carries the
pattern's other three pieces, one for each way it can lie. Mixing the two at random hides the block grid.
"""
import waxed

C = 'combinedarms:block/'
M = 'minecraft:block/'

# pattern: (naval name, cube, does the cube need its own model here, shapes to do here, block with the other pieces)
# Cubes with False are done elsewhere: in waxed.py, or by replacing the vanilla texture in generate.FAMILIES.
CAMO = {
    'woodland': ('Woodland Camo', 'waxed_cut_copper', False, (), 'crimson_hyphae'),
    'desert': ('Desert Camo', 'waxed_exposed_cut_copper', False, (), 'stripped_crimson_hyphae'),
    'splinter': ('Splinter Camo', 'waxed_weathered_cut_copper', False, (), 'stripped_crimson_stem'),
    'dazzle': ('Dazzle Camo', 'waxed_oxidized_cut_copper', False, (), 'warped_hyphae'),
    'navy_digital': ('Navy Digital Camo', 'waxed_weathered_chiseled_copper', False, (), 'stripped_warped_hyphae'),
    'winter': ('Winter Camo', 'deepslate_tiles', False, (), 'stripped_warped_stem'),
    'three_tone': ('Three-tone Camo', 'smooth_red_sandstone', True, ('stairs', 'slab'), 'polished_basalt'),
    'sea_blue': ('Sea Blue Camo', 'prismarine', False, (), 'mangrove_wood'),
    'urban': ('Urban Camo', 'deepslate_bricks', False, (), 'stripped_mangrove_wood'),
    'woodland_digital': ('Woodland Digital Camo', 'chiseled_deepslate', True, (), 'cherry_wood'),
    'desert_digital': ('Desert Digital Camo', 'cut_red_sandstone', True, ('slab',), 'stripped_cherry_wood'),
    'tiger': ('Tiger Stripe Camo', 'cracked_deepslate_tiles', True, (), 'dead_bubble_coral_block'),
}
MIX = ' (mix)'                                   # what the second block's name ends in

# (vanilla block, naval name, {face: texture}); 'side' covers what isn't named
CUBES = [
    ('dead_tube_coral_block', 'Welded Hull Plate', {'side': 'welded_hull'}),
    ('dead_brain_coral_block', 'Waterline Stripe', {'side': 'waterline', 'up': 'waterline_top', 'down': 'waterline_bottom'}),
    ('dead_fire_coral_block', 'Worn Flight Deck', {'side': 'worn_flight_deck'}),
    ('dead_horn_coral_block', 'Hull Insulation', {'side': 'insulation'}),
    ('cracked_deepslate_bricks', 'Reactive Armor', {'side': 'reactive_armor'}),
    ('chiseled_red_sandstone', 'Zimmerit Armor', {'side': 'zimmerit'}),
    ('raw_iron_block', 'Aircraft Panels', {'side': 'aircraft_panels'}),
    ('raw_copper_block', 'Stealth Coating', {'side': 'stealth'}),
    ('raw_gold_block', 'Computer Bank', {'side': 'computer_bank', 'up': 'computer_bank_top', 'down': 'computer_bank_top'}),
    ('shroomlight', 'Tactical Display (gives light)', {'side': 'tactical_display', 'up': 'tactical_display_top', 'down': 'tactical_display_top'}),
    ('packed_mud', 'Marston Mat', {'side': 'marston_mat'}),
    ('smooth_basalt', 'Hangar Floor', {'side': 'stained_concrete'}),
    ('chiseled_stone_bricks', 'Quay Stone', {'side': 'quay_stone'}),
    ('chiseled_quartz_block', 'First Aid Station', {'side': 'first_aid', 'up': 'first_aid_top', 'down': 'first_aid_top'}),
    ('cracked_stone_bricks', 'Worn Deck Gray', {'side': 'worn_deck'}),
    ('lapis_block', 'Locker Bank', {'side': 'lockers', 'up': 'lockers_top', 'down': 'lockers_top'}),
]
# (vanilla block, naval name, side, end): these lie the way you place them, like logs
PILLARS = [
    ('stripped_mangrove_log', 'Boat Planking', 'boat_planking', 'boat_planking_end'),
    ('stripped_cherry_log', 'Oil Drum', 'oil_drum', 'oil_drum_end'),
]
TIGER_MIX = 'dead_bubble_coral_block'            # no log left over, so this pattern has two pieces


def camo_texture(pattern, piece):
    """Name of a piece's texture. The first keeps the name the earlier versions used."""
    first = {'navy_digital': 'camo_navy'}.get(pattern, 'camo_' + pattern)
    return first if piece == 0 else f'camo_{pattern}_{piece + 1}'


def files():
    """({path under assets/minecraft: json}, {path under combinedarms/models/block: json})."""
    vanilla, models = {}, {}

    def state(block, variants):
        vanilla[f'blockstates/{block}.json'] = {'variants': variants}

    def item(block, model):
        vanilla[f'items/{block}.json'] = {'model': {'type': 'minecraft:model', 'model': model}}

    def cube(path, texture):
        models[path] = {'parent': M + 'cube_all', 'textures': {'all': C + texture}}
        return C + path

    for pattern, (_, block, own, shapes, mix) in CAMO.items():
        base = 'camo/' + pattern
        t = C + camo_texture(pattern, 0)
        if own:
            whole = cube(base, camo_texture(pattern, 0))
            state(block, {'': {'model': whole}})
            item(block, whole)
        three = {'bottom': t, 'side': t, 'top': t}
        if 'stairs' in shapes:
            for suffix, parent in (('_stairs', 'stairs'), ('_stairs_inner', 'inner_stairs'), ('_stairs_outer', 'outer_stairs')):
                models[base + suffix] = {'parent': M + parent, 'textures': three}
            vanilla[f'blockstates/{block}_stairs.json'] = waxed.stairs_states(C + base)
            item(block + '_stairs', C + base + '_stairs')
        if 'slab' in shapes:
            for suffix, parent in (('_slab', 'slab'), ('_slab_top', 'slab_top')):
                models[base + suffix] = {'parent': M + parent, 'textures': three}
            state(block + '_slab', {'type=bottom': {'model': C + base + '_slab'}, 'type=double': {'model': C + base}, 'type=top': {'model': C + base + '_slab_top'}})
            item(block + '_slab', C + base + '_slab')
        pieces = [cube(f'{base}_{k + 1}', camo_texture(pattern, k)) for k in ((1,) if mix == TIGER_MIX else (1, 2, 3))]
        if mix == TIGER_MIX:
            state(mix, {'': {'model': pieces[0]}})
        else:
            state(mix, {'axis=y': {'model': pieces[0]}, 'axis=x': {'model': pieces[1]}, 'axis=z': {'model': pieces[2]}})
        item(mix, pieces[0])

    for block, _, faces in CUBES:
        side = C + faces['side']
        path = 'cube/' + faces['side']
        if len(faces) == 1:
            cube(path, faces['side'])
        else:
            models[path] = {'parent': M + 'cube_bottom_top', 'textures': {'side': side, 'top': C + faces['up'], 'bottom': C + faces['down']}}
        state(block, {'': {'model': C + path}})
        item(block, C + path)

    for block, _, side, end in PILLARS:
        path = 'cube/' + side
        models[path] = {'parent': M + 'cube_column', 'textures': {'side': C + side, 'end': C + end}}
        models[path + '_flat'] = {'parent': M + 'cube_column_horizontal', 'textures': {'side': C + side, 'end': C + end}}
        state(block, {'axis=y': {'model': C + path}, 'axis=x': {'model': C + path + '_flat', 'x': 90, 'y': 90}, 'axis=z': {'model': C + path + '_flat', 'x': 90}})
        item(block, C + path)
    return vanilla, models


def names():
    """{vanilla block: naval name}."""
    out = {}
    for name, block, own, shapes, mix in CAMO.values():
        if own:
            out[block] = name
        for shape in shapes:
            out[f'{block}_{shape}'] = f'{name} {shape.capitalize()}'
        out[mix] = name + MIX
    for block, name, *_ in CUBES + PILLARS:
        out[block] = name
    return out
