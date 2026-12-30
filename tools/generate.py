"""Builds the Combined Arms resource pack from code.

Run from the repository root:  python3 tools/generate.py
It rewrites pack/ (the resource pack itself), models.json (what the plugin needs to know) and MATERIALS.md.
"""
import json
import os
import shutil
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blocks  # noqa: E402
import ship_textures as st  # noqa: E402
import textures as tx  # noqa: E402
from models import build_models  # noqa: E402
from weapons import build_more_models  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACK = os.path.join(ROOT, 'pack')
PACK_FORMAT = 97          # Minecraft Java 26.3
NAMESPACE = 'combinedarms'

# Material families: vanilla block, its shapes' name stem (None = no shapes), naval name, texture.
# Rarely used, mostly crafted-only blocks, so the normal building blocks (concrete, wool, terracotta,
# wood) keep their look. Slabs, stairs, walls and fences of these blocks change with them.
FAMILIES = [
    ('polished_tuff', 'polished_tuff', 'Haze Gray Paint', lambda: tx.paint(tx.HAZE_GRAY, 'haze')),
    ('end_stone_bricks', 'end_stone_brick', 'Light Gray Paint', lambda: tx.paint(tx.LIGHT_GRAY, 'lightgray')),
    ('polished_blackstone_bricks', 'polished_blackstone_brick', 'Deck Gray Paint', lambda: tx.paint(tx.DECK_GRAY, 'deckgray')),
    ('polished_cinnabar', 'polished_cinnabar', 'Ocean Gray Paint', lambda: tx.paint(st.OCEAN_GRAY, 'oceangray')),
    ('mud_bricks', 'mud_brick', 'Navy Blue Paint', lambda: tx.paint(tx.NAVY_BLUE, 'navyblue')),
    ('nether_bricks', 'nether_brick', 'Boot-top Black Paint', lambda: tx.paint(tx.BOOT_BLACK, 'bootblack')),
    ('resin_bricks', 'resin_brick', 'Hull Red Paint', lambda: tx.paint(tx.HULL_RED, 'hullred')),
    ('red_nether_bricks', 'red_nether_brick', 'Olive Drab Paint', lambda: tx.paint(tx.OLIVE_DRAB, 'olivedrab')),
    ('sulfur_bricks', 'sulfur_brick', 'Forest Green Paint', lambda: tx.paint(st.FOREST_GREEN, 'forestgreen')),
    ('polished_sulfur', 'polished_sulfur', 'Desert Tan Paint', lambda: tx.paint(st.DESERT_TAN, 'deserttan')),
    ('crimson_planks', 'crimson', 'Camo Brown Paint', lambda: tx.paint(st.CAMO_BROWN, 'camobrown')),
    ('oxidized_cut_copper', 'oxidized_cut_copper', 'Zinc Chromate Primer', lambda: tx.paint(st.CHROMATE, 'chromate')),
    ('purpur_block', 'purpur', 'Bare Aluminum', lambda: st.aluminum()),
    ('tuff_bricks', 'tuff_brick', 'Deck Plate', lambda: tx.deck_plate()),
    ('polished_blackstone', 'polished_blackstone', 'Flight Deck', lambda: st.nonskid()),
    ('mangrove_planks', 'mangrove', 'Teak Deck', lambda: tx.teak()),
    ('cinnabar_bricks', 'cinnabar_brick', 'Linoleum Deck', lambda: st.linoleum()),
    ('bamboo_mosaic', 'bamboo_mosaic', 'Interior Deck Tile', lambda: st.deck_tile()),
    ('warped_planks', 'warped', 'Interior Bulkhead', lambda: st.bulkhead(st.SEAFOAM, 'bulkhead')),
    ('prismarine_bricks', 'prismarine_brick', 'Corrugated Steel', lambda: st.corrugated()),
    ('dark_prismarine', 'dark_prismarine', 'Rusted Steel', lambda: st.rust()),
]

# Single blocks: vanilla block(s), naval name, {vanilla texture: drawing}.
_grates = [f'{w}{a}copper_grate' for w in ('', 'waxed_') for a in blocks.AGES]
_bars = [f'{w}{a}copper_bars' for w in ('', 'waxed_') for a in blocks.AGES]
_chains = [f'{w}{a}copper_chain' for w in ('', 'waxed_') for a in blocks.AGES]
_bulbs = [f'{w}{a}copper_bulb' for w in ('', 'waxed_') for a in blocks.AGES]
SINGLES = [
    (['chiseled_tuff'], 'Riveted Hull Plate', {'chiseled_tuff': lambda: tx.hull_plate(),
                                               'chiseled_tuff_top': lambda: tx.hull_plate('hull_plate_top')}),
    (['netherite_block'], 'Armor Plate', {'netherite_block': lambda: st.armor_plate()}),
    (['cracked_polished_blackstone_bricks'], 'Weathered Haze Gray',
     {'cracked_polished_blackstone_bricks': lambda: st.rust_streaks(tx.HAZE_GRAY, 'haze')}),
    (['cracked_nether_bricks'], 'Weathered Black Hull', {'cracked_nether_bricks': lambda: st.rust_streaks(tx.BOOT_BLACK, 'bootblack')}),
    (['chiseled_resin_bricks'], 'Weathered Hull Red', {'chiseled_resin_bricks': lambda: st.rust_streaks(tx.HULL_RED, 'hullred')}),
    (['chiseled_polished_blackstone'], 'Porthole', {'chiseled_polished_blackstone': lambda: tx.porthole()}),
    (['tinted_glass'], 'Bridge Window', {'tinted_glass': lambda: tx.bridge_glass()}),
    (['chiseled_tuff_bricks'], 'Ventilation Grille', {'chiseled_tuff_bricks': lambda: tx.vent(),
                                                      'chiseled_tuff_bricks_top': lambda: tx.vent('vent_top')}),
    (_grates, 'Deck Grating', {f'{a}copper_grate': lambda: tx.grating() for a in blocks.AGES}),
    (['honeycomb_block'], 'Hazard Stripes', {'honeycomb_block': lambda: tx.hazard()}),
    (['chiseled_sulfur'], 'Danger Sign', {'chiseled_sulfur': lambda: st.danger_sign()}),
    (['quartz_bricks'], 'White Interior Panel', {'quartz_bricks': lambda: st.panel_white()}),
    (['purpur_pillar'], 'Pipe Bundle', {'purpur_pillar_side': lambda: st.pipes('side'), 'purpur_pillar_top': lambda: st.pipes('end')}),
    (['bone_block'], 'Cable Tray', {'bone_block_side': lambda: st.cables('side'), 'bone_block_top': lambda: st.cables('end')}),
    (['chiseled_cinnabar'], 'Fire Station', {'chiseled_cinnabar': lambda: st.fire_station()}),
    (['chiseled_nether_bricks'], 'Switchboard', {'chiseled_nether_bricks': lambda: st.switchboard()}),
    (['target'], 'Control Console', {'target_side': lambda: tx.console('side'), 'target_top': lambda: tx.console('top')}),
    (['loom'], 'Radar Console', {f'loom_{p}': (lambda p=p: st.radar_console(p)) for p in ('front', 'side', 'top', 'bottom')}),
    (['jukebox'], 'Radio Set', {'jukebox_side': lambda: st.radio('side'), 'jukebox_top': lambda: st.radio('top')}),
    (['cartography_table'], 'Chart Table', {'cartography_table_top': lambda: st.chart_table('top'),
                                            'cartography_table_side1': lambda: st.chart_table('side'),
                                            'cartography_table_side2': lambda: st.chart_table('side'),
                                            'cartography_table_side3': lambda: st.chart_table('side')}),
    (['smithing_table'], 'Workbench', {'smithing_table_top': lambda: st.workbench('top'),
                                       'smithing_table_front': lambda: st.workbench('front'),
                                       'smithing_table_side': lambda: st.workbench('side'),
                                       'smithing_table_bottom': lambda: st.workbench('side')}),
    (['fletching_table'], 'Ammunition Crate', {'fletching_table_top': lambda: st.ammo_crate('top'),
                                               'fletching_table_front': lambda: st.ammo_crate('front'),
                                               'fletching_table_side': lambda: st.ammo_crate('side')}),
    (['dried_kelp_block'], 'Electrical Cabinet', {f'dried_kelp_{p}': (lambda p=p: tx.cabinet(p)) for p in ('side', 'top', 'bottom')}),
    (['sea_lantern'], 'Light Fitting', {'sea_lantern': lambda: tx.light()}),
    (_bulbs, 'Switched Deck Light', {f'{a}copper_bulb{s}': (lambda s=s: st.deck_light('lit' in s, 'powered' in s))
                                     for a in blocks.AGES for s in ('', '_lit', '_powered', '_lit_powered')}),
    (['ochre_froglight'], 'White Light Panel', {f'ochre_froglight_{p}': lambda: st.light_panel((255, 248, 226), 'panel_w') for p in ('side', 'top')}),
    (['pearlescent_froglight'], 'Red Light Panel', {f'pearlescent_froglight_{p}': lambda: st.light_panel((232, 40, 34), 'panel_r') for p in ('side', 'top')}),
    (['verdant_froglight'], 'Green Light Panel', {f'verdant_froglight_{p}': lambda: st.light_panel((46, 206, 98), 'panel_g') for p in ('side', 'top')}),
    (['iron_door'], 'Watertight Door (redstone)', {'iron_door_top': lambda: tx.watertight_door('top'),
                                                   'iron_door_bottom': lambda: tx.watertight_door('bottom')}),
    (['crimson_door'], 'Watertight Door (opens by hand)', {'crimson_door_top': lambda: st.wheel_door('top'),
                                                           'crimson_door_bottom': lambda: st.wheel_door('bottom')}),
    (['warped_door'], 'Cabin Door (opens by hand)', {'warped_door_top': lambda: st.cabin_door('top'),
                                                     'warped_door_bottom': lambda: st.cabin_door('bottom')}),
    (['iron_trapdoor'], 'Watertight Hatch (redstone)', {'iron_trapdoor': lambda: tx.hatch()}),
    (['crimson_trapdoor'], 'Watertight Hatch (opens by hand)', {'crimson_trapdoor': lambda: st.wheel_hatch()}),
    (['warped_trapdoor'], 'Grating Hatch (opens by hand)', {'warped_trapdoor': lambda: st.grate_hatch()}),
    (_bars, 'Guard Rail', {f'{a}copper_bars': lambda: st.guard_rail() for a in blocks.AGES}),
    (_chains, 'Rigging Wire', {f'{a}copper_chain': lambda: st.rigging() for a in blocks.AGES}),
    (['glow_lichen'], 'Life Ring', {'glow_lichen': lambda: st.life_ring()}),
    (['resin_clump'], 'Rust Stain', {'resin_clump': lambda: st.rust_stain()}),
    (['sculk_vein'], 'Cargo Net', {'sculk_vein': lambda: st.cargo_net()}),
]

# Blocks that get a new shape (tools/blocks.py), with their naval names.
SHAPED = [
    ([f'{w}{a}lightning_rod' for w in ('', 'waxed_') for a in blocks.AGES], 'Whip Antenna'),
    ([f'{w}{a}copper_lantern' for w in ('', 'waxed_') for a in blocks.AGES], 'Deck Lamp'),
    (['end_rod'], 'Strip Light'),
    (['grindstone'], 'Searchlight'),
    (['heavy_core'], 'Satellite Dome'),
    (['soul_campfire'], 'Funnel Cap (smokes)'),
    (['stonecutter'], 'Life Raft'),
    (['daylight_detector'], 'Anchor Capstan'),
    (['flower_pot'], 'Mooring Bollard'),
    (['brewing_stand'], 'Compass Binnacle'),
    (['lectern'], 'Radar Repeater'),
    (['tripwire_hook'], 'Fire Extinguisher'),
    (['note_block'], 'Hull Number (right-click to change)'),
]

# The blocks the plugin uses for the helm and engines. A plain one from the creative menu only looks
# like an engine, so its name says so; the plugin's own items carry their own names.
MACHINES = [
    ('lodestone', 'Helm (decorative)'), ('blast_furnace', 'Boiler (decorative)'), ('smoker', 'Diesel Engine (decorative)'),
    ('dropper', 'Gas Turbine (decorative)'), ('beacon', 'Nuclear Reactor (decorative)'),
    ('crafter', 'Piston Engine (decorative)'), ('dispenser', 'Jet Engine (decorative)'),
]

PREFIX = 'Naval '     # typing "naval" in the creative search lists everything
SHAPE_NAMES = {'stairs': 'Stairs', 'slab': 'Slab', 'wall': 'Wall', 'fence': 'Fence', 'fence_gate': 'Fence Gate',
               'button': 'Button', 'pressure_plate': 'Pressure Plate'}

# Shapes each family comes in (checked against Minecraft 26.3).
FAMILY_SHAPES = {(stem, shape) for stem, shapes in {
    'polished_tuff': 'stairs slab wall',
    'end_stone_brick': 'stairs slab wall',
    'polished_blackstone_brick': 'stairs slab wall',
    'polished_cinnabar': 'stairs slab wall',
    'mud_brick': 'stairs slab wall',
    'nether_brick': 'stairs slab wall fence',
    'resin_brick': 'stairs slab wall',
    'red_nether_brick': 'stairs slab wall',
    'sulfur_brick': 'stairs slab wall',
    'polished_sulfur': 'stairs slab wall',
    'crimson': 'stairs slab fence fence_gate button pressure_plate',
    'oxidized_cut_copper': 'stairs slab',
    'purpur': 'stairs slab',
    'tuff_brick': 'stairs slab wall',
    'polished_blackstone': 'stairs slab wall button pressure_plate',
    'mangrove': 'stairs slab fence fence_gate button pressure_plate',
    'cinnabar_brick': 'stairs slab wall',
    'bamboo_mosaic': 'stairs slab',
    'warped': 'stairs slab fence fence_gate button pressure_plate',
    'prismarine_brick': 'stairs slab',
    'dark_prismarine': 'stairs slab',
}.items() for shape in shapes.split()}

LANGUAGES = ('en_us', 'en_gb', 'en_ca', 'en_au', 'en_nz')

# Textures used by the item models (assets/combinedarms/textures/item/<name>.png).
MODEL_TEXTURES = {
    'console_side': lambda: tx.console('side', 'm_console'),
    'console_top': lambda: tx.console('top', 'm_console'),
    'hull_plate': lambda: tx.hull_plate('m_hull'),
    'wheel': tx.wheel_texture,
    'brass': lambda: tx.flat(tx.BRASS, 'm_brass', 0.05, 0.02),
    'instruments': lambda: tx.instruments(),
    'metal_dark': lambda: tx.metal(tx.GUNMETAL, 'm_dark'),
    'metal_light': lambda: tx.metal((178, 182, 184), 'm_light'),
    'grip': lambda: tx.grip(),
    'red': lambda: tx.flat((200, 30, 30), 'm_red'),
    'black': lambda: tx.flat((14, 14, 16), 'm_black'),
    'olive': lambda: tx.metal(tx.OLIVE_DRAB, 'm_olive'),
    'olive_plain': lambda: tx.metal(tx.OLIVE_DRAB, 'm_olive_plain', seams=False),
    'periscope': lambda: tx.periscope(),
    'firebox': lambda: tx.firebox(),
    'pipe': lambda: tx.pipe(),
    'engine_green': lambda: tx.metal((80, 104, 90), 'm_engine_green'),
    'grille': lambda: tx.grille((80, 104, 90)),
    'fan': lambda: tx.fan(),
    'reactor_body': lambda: tx.band((150, 155, 150), tx.HAZARD_YELLOW, 'm_reactor', at=(26, 32)),
    'reactor_window': lambda: tx.reactor_window(),
    'cylinder': lambda: tx.cylinder(),
    'exhaust': lambda: tx.exhaust(),
    'gun_haze': lambda: tx.metal(tx.HAZE_GRAY, 'm_gun_haze'),
    'gun_haze_plain': lambda: tx.metal(tx.HAZE_GRAY, 'm_gun_haze_plain', seams=False),
    'gun_ocean': lambda: tx.metal((93, 107, 115), 'm_gun_ocean'),
    'gun_ocean_plain': lambda: tx.metal((93, 107, 115), 'm_gun_ocean_plain', seams=False),
    'barrel': lambda: tx.barrel(),
    'barrel_olive': lambda: tx.band(tx.OLIVE_DRAB, tx.OLIVE_DRAB, 'm_barrel_olive', at=(0, 0)),
    'bore': lambda: tx.bore(),
    'blast_bag': lambda: tx.blast_bag(),
    'shell': lambda: tx.flat((120, 124, 120), 'm_shell', 0.03, 0.015),
    'copper': lambda: tx.flat((184, 110, 62), 'm_copper', 0.04, 0.02),
    'torpedo': lambda: tx.flat((52, 56, 60), 'm_torpedo', 0.04, 0.02),
    'torpedo_nose': lambda: tx.flat((150, 40, 36), 'm_torpedo_nose'),
    'missile': lambda: tx.flat((222, 224, 222), 'm_missile'),
    'missile_nose': lambda: tx.flat((70, 74, 78), 'm_missile_nose'),
    'bomb': lambda: tx.flat((80, 88, 40), 'm_bomb', 0.04, 0.02),
    'bomb_nose': lambda: tx.flat((66, 72, 34), 'm_bomb_nose'),
    'cooling_jacket': lambda: tx.jacket(),
    # second batch
    'dome': lambda: tx.flat((226, 229, 230), 'm_dome', 0.015, 0.008),
    'cell_hatch': lambda: st.cell_hatch(),
    'tube_cover': lambda: st.tube_mouth((198, 204, 206), 'm_tube_cover'),
    'tube_cover_round': lambda: st.cut_round(st.tube_mouth((198, 204, 206), 'm_tube_cover')),
    'tube_open': lambda: st.cut_round(st.tube_mouth(None, 'm_tube_open')),
    'rocket_face': lambda: st.cut_round(st.rocket_face()),
    'depth_charge': lambda: tx.flat((84, 91, 95), 'm_depth_charge', 0.05, 0.02),
    'depth_charge_end': lambda: st.tube_mouth((92, 98, 102), 'm_depth_charge_end'),
    'radar_mesh': lambda: st.mesh(),
    'array_face': lambda: st.array_face(),
    'aluminum': lambda: st.aluminum('m_aluminum'),
    'canopy_glass': lambda: st.canopy_glass(),
    'tan': lambda: tx.metal(st.DESERT_TAN, 'm_tan'),
    'tan_plain': lambda: tx.metal(st.DESERT_TAN, 'm_tan_plain', seams=False),
    'barrel_tan': lambda: tx.metal(st.DESERT_TAN, 'm_barrel_tan', seams=False),
    'sandbags': lambda: st.sandbags('m_sandbags'),
    'shell_heavy': lambda: tx.flat((62, 68, 74), 'm_shell_heavy', 0.03, 0.015),
    'yellow': lambda: tx.flat((222, 180, 40), 'm_yellow'),
    'tracer': lambda: tx.flat((255, 214, 120), 'm_tracer'),
    'rocket': lambda: tx.flat((206, 208, 204), 'm_rocket'),
    'missile_gray': lambda: tx.flat((176, 184, 188), 'm_missile_gray'),
    'bomb_gray': lambda: tx.flat((112, 122, 126), 'm_bomb_gray'),
    'mine': lambda: tx.flat((48, 52, 54), 'm_mine', 0.06, 0.03),
}

# Textures used by the block models (assets/combinedarms/textures/block/<name>.png). Blocks and items
# have separate texture atlases, so anything a placed block shows has to live here.
BLOCK_TEXTURES = {n: MODEL_TEXTURES[n] for n in (
    'console_side', 'console_top', 'wheel', 'brass', 'metal_dark', 'hull_plate', 'firebox', 'pipe', 'engine_green', 'grille',
    'metal_light', 'fan', 'exhaust', 'reactor_body', 'reactor_window', 'cylinder', 'red', 'black', 'dome')}
BLOCK_TEXTURES.update({
    'compass': lambda: st.compass(),
    'metal_haze': lambda: tx.metal(tx.HAZE_GRAY, 'b_haze', seams=False),
    'lens': lambda: st.lens(),
    'lamp_glass': lambda: st.lamp_glass(),
    'canister': lambda: tx.flat((232, 232, 226), 'b_canister', 0.015, 0.008),
    'white': lambda: tx.flat((232, 234, 232), 'b_white'),
    'green': lambda: tx.flat((40, 140, 70), 'b_green'),
    'wood': lambda: tx.solid((112, 72, 40), 'b_wood', 0.06, 0.03),
    'deck_plate': lambda: tx.deck_plate('b_deck'),
    'tube_glow': lambda: st.tube_glow(),
    'scope_small': lambda: st.scope_small(),
    'soot': lambda: st.soot(),
    'boot_black': lambda: tx.flat(tx.BOOT_BLACK, 'b_black'),
    'grating_dark': lambda: st.grating_dark(),
    'flight_deck': lambda: st.nonskid(),
    'hull_haze_plain': lambda: st.base_paint('haze'),
    'hull_navyblue_plain': lambda: st.base_paint('navyblue'),
})
for _k in ('us_star', 'us_star_lowvis', 'red_star', 'roundel', 'french_roundel', 'cross', 'hinomaru', 'star_and_bars'):
    BLOCK_TEXTURES['insignia_' + _k] = lambda k=_k: st.insignia(k)
for _k in ('white_line', 'yellow_line', 'white_corner', 'yellow_corner', 'arc', 'helipad', 'foul_line', 'tie_down'):
    BLOCK_TEXTURES['marking_' + _k] = lambda k=_k: st.marking(k)
for _c, _base in blocks.HULL_CHARACTERS:
    BLOCK_TEXTURES[f'hull_{_base}_{_c.lower()}'] = lambda c=_c, b=_base: st.hull_character(c, b)


def write_png(path, array):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tx.to_image(array).save(path, optimize=True)


def write_json(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)
        f.write('\n')


def pack_icon():
    from PIL import Image, ImageDraw
    n = 128
    im = Image.new('RGBA', (n, n), (32, 44, 62, 255))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 88, n, n], fill=(40, 70, 96, 255))                     # sea
    d.polygon([(10, 80), (118, 80), (104, 96), (22, 96)], fill=tx.HAZE_GRAY + (255,))  # hull
    d.rectangle([44, 62, 84, 80], fill=tx.LIGHT_GRAY + (255,))              # superstructure
    d.rectangle([58, 44, 64, 62], fill=tx.LIGHT_GRAY + (255,))              # mast
    d.rectangle([20, 72, 36, 80], fill=tx.DECK_GRAY + (255,))               # gun
    d.rectangle([4, 75, 22, 77], fill=tx.DECK_GRAY + (255,))
    return im


def door_icon(top, bottom):
    """Inventory icon for a door: both halves, one above the other."""
    from PIL import Image
    im = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
    im.paste(tx.to_image(top).resize((16, 16), Image.BOX), (8, 0))
    im.paste(tx.to_image(bottom).resize((16, 16), Image.BOX), (8, 16))
    return np.asarray(im).astype(np.float64)


def vanilla_textures():
    """{vanilla block texture: drawing} for every retextured block."""
    out = {block: make for block, _, _, make in FAMILIES}
    for _, _, textures in SINGLES:
        assert not set(textures) & set(out), textures
        out.update(textures)
    return out


def names():
    """{language key: naval name}, so the creative search and tooltips use the naval names."""
    out = {}

    def add(block, name):
        out[f'block.minecraft.{block}'] = PREFIX + name

    for block, stem, name, _ in FAMILIES:
        add(block, name)
        for shape, label in SHAPE_NAMES.items():
            if (stem, shape) in FAMILY_SHAPES:
                add(f'{stem}_{shape}', f'{name} {label}')
        if block == 'oxidized_cut_copper':            # the waxed block shares the texture
            add('waxed_' + block, name)
            for shape in ('stairs', 'slab'):
                add(f'waxed_{stem}_{shape}', f'{name} {SHAPE_NAMES[shape]}')
    for group in (SINGLES, SHAPED):
        for entry in group:
            for block in entry[0]:
                add(block, entry[1])
    for block, name in MACHINES:
        add(block, name)
    for colour, name, _, _ in blocks.PICTURE_BLOCKS:
        add(f'{colour}_glazed_terracotta', name)
    out['item.minecraft.resin_clump'] = out['block.minecraft.resin_clump']
    return out


def materials_page():
    """MATERIALS.md: every changed block, by naval name, for builders."""
    def plain(block):
        return block.replace('_', ' ').capitalize()

    out = ['# Naval materials', '',
           'Every vanilla block this pack changes. In game, type **naval** in the creative menu\'s search to see them all,',
           'or part of a name, such as "haze" or "deck".', '',
           '*Written by `tools/generate.py`; edit the lists there, not here.*', '',
           '## Paints, plates and decks', '', '| Naval name | Vanilla block | Also comes as |', '| --- | --- | --- |']
    for block, stem, name, _ in FAMILIES:
        shapes = [SHAPE_NAMES[s].lower() for s in SHAPE_NAMES if (stem, s) in FAMILY_SHAPES]
        out.append(f'| {name} | {plain(block)} | {", ".join(shapes)} |')
    out += ['', '## Single blocks', '', '| Naval name | Vanilla block |', '| --- | --- |']
    out += [f'| {name} | {plain(ids[0])}{" (every copper age)" if len(ids) > 1 else ""} |' for ids, name, _ in SINGLES]
    out += ['', '## Ship fittings (new shapes)', '', '| Naval name | Vanilla block |', '| --- | --- |']
    out += [f'| {name} | {plain(ids[0])}{" (every copper age)" if len(ids) > 1 else ""} |' for ids, name in SHAPED]
    out += ['', '## Insignia and deck markings', '',
            'Glazed terracotta. Insignia stand upright on all four sides; on top, the picture turns with the way you face when you place it.',
            '', '| Picture | Vanilla block |', '| --- | --- |']
    out += [f'| {name} | {plain(c)} glazed terracotta |' for c, name, _, _ in blocks.PICTURE_BLOCKS]
    out += ['', '## Hull numbers', '',
            'Place a **note block** and right-click it to step through 25 characters:',
            'white 0-9 on haze gray, then 0-9 on navy blue, then the pennant letters R, D, F, L and P on haze gray.', '',
            '## Helm and engines', '',
            'These blocks look like the Combined Arms helm and engines. A plain one from the creative menu is only decoration;',
            'the working ones come from the plugin (`/ca helm give`, `/ca engine give`).', '',
            '| Shown as | Vanilla block |', '| --- | --- |']
    out += [f'| {name.split(" (")[0]} | {plain(block)} |' for block, name in MACHINES]
    with open(os.path.join(ROOT, 'MATERIALS.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')


def main():
    if os.path.exists(PACK):
        shutil.rmtree(PACK)
    os.makedirs(PACK)
    write_json(os.path.join(PACK, 'pack.mcmeta'), {
        'pack': {
            'description': 'Combined Arms: naval materials, vehicle parts and weapons',
            'min_format': PACK_FORMAT,
            'max_format': PACK_FORMAT,
        }
    })
    pack_icon().save(os.path.join(PACK, 'pack.png'))
    vanilla = os.path.join(PACK, 'assets', 'minecraft')
    ours = os.path.join(PACK, 'assets', NAMESPACE)

    # Vanilla blocks: new textures, new shapes, new names.
    retextured = vanilla_textures()
    for block, make in retextured.items():
        write_png(os.path.join(vanilla, 'textures', 'block', block + '.png'), make())
    for door, draw in (('iron_door', tx.watertight_door), ('crimson_door', st.wheel_door), ('warped_door', st.cabin_door)):
        write_png(os.path.join(vanilla, 'textures', 'item', door + '.png'), door_icon(draw('top'), draw('bottom')))
    write_png(os.path.join(vanilla, 'textures', 'item', 'resin_clump.png'), st.rust_stain())
    for a in blocks.AGES:
        write_png(os.path.join(vanilla, 'textures', 'item', f'{a}copper_chain.png'), st.rigging_icon())
    for path, data in blocks.vanilla_overrides().items():
        write_json(os.path.join(vanilla, path), data)
    language = names()
    for code in LANGUAGES:
        write_json(os.path.join(vanilla, 'lang', code + '.json'), language)

    # Block models used by those overrides.
    for name, make in BLOCK_TEXTURES.items():
        write_png(os.path.join(ours, 'textures', 'block', name + '.png'), make())
    block_models = blocks.build_block_models()
    for m in block_models:
        for var, texture in m.textures.items():
            assert texture.split('/')[-1] in BLOCK_TEXTURES, (m.id, var, texture)
        write_json(os.path.join(ours, 'models', 'block', m.id + '.json'), blocks.block_json(m))
    for path, data in blocks.hull_number_models().items():
        write_json(os.path.join(ours, 'models', 'block', path + '.json'), data)

    # Item models: weapons, sensors, munitions and vehicle parts the plugin shows with display entities.
    item_models = build_models() + build_more_models()
    used = {t.split('/')[-1] for m in item_models for t in m.textures.values()}
    for name in sorted(used):
        write_png(os.path.join(ours, 'textures', 'item', name + '.png'), MODEL_TEXTURES[name]())
    manifest = {'namespace': NAMESPACE, 'pack_format': PACK_FORMAT, 'units_per_block': 16,
                'forward': '-Z', 'entity_origin': [8, 8, 8],
                'about': 'An item display entity draws the model with model point entity_origin at the '
                         'entity\'s position. scale is the suggested display scale; pivot is the point a '
                         'turret turns or a barrel elevates about; attach names where another part sits. '
                         'materials gives the naval name of every vanilla block the pack changes, and '
                         'block_models the vanilla blocks that get a new shape.',
                'models': {}, 'block_models': {f'minecraft:{b}': f'{NAMESPACE}:block/{m}' for b, m in blocks.SHAPES.items()},
                'materials': {k.split('.', 1)[1].replace('minecraft.', 'minecraft:'): v[len(PREFIX):]
                              for k, v in language.items() if k.startswith('block.')}}
    for m in item_models:
        assert f'{NAMESPACE}:{m.id}' not in manifest['models'], m.id
        write_json(os.path.join(ours, 'models', 'item', m.id + '.json'), m.to_json())
        write_json(os.path.join(ours, 'items', m.id + '.json'),
                   {'model': {'type': 'minecraft:model', 'model': f'{NAMESPACE}:item/{m.id}'}})
        lo, hi = m.bounds()
        manifest['models'][f'{NAMESPACE}:{m.id}'] = {
            'kind': m.kind, 'scale': list(m.scale), 'pivot': list(m.pivot), 'attach': m.attach,
            'bounds': [lo, hi], 'notes': m.notes}
    write_json(os.path.join(ROOT, 'models.json'), manifest)
    materials_page()
    print(f"pack written: {len(retextured)} vanilla textures, {len(block_models)} block models, "
          f"{len(BLOCK_TEXTURES)} block and {len(used)} item model textures, "
          f"{len(manifest['models'])} item models, {len(language)} names")


if __name__ == '__main__':
    main()
