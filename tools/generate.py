"""Builds the Combined Arms resource pack from code.

Run from the repository root:  python3 tools/generate.py
It rewrites pack/ (the resource pack itself), models.json (what the plugin needs to know), MATERIALS.md and MODELS.md.
"""
import json
import os
import shutil
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import aircraft  # noqa: E402
import base_blocks as bb  # noqa: E402
import blocks  # noqa: E402
import camouflage  # noqa: E402
import controls  # noqa: E402
import effects  # noqa: E402
import engine_blocks  # noqa: E402
import extra_blocks  # noqa: E402
import extra_models  # noqa: E402
import field_textures as ft  # noqa: E402
import land  # noqa: E402
import model_menu  # noqa: E402
import weapons  # noqa: E402
import munitions  # noqa: E402
import naval  # noqa: E402
import part_textures  # noqa: E402
import plating  # noqa: E402
import hull_font  # noqa: E402
import radar_screen  # noqa: E402
import radars  # noqa: E402
import sensors  # noqa: E402
import ship_blocks as sb  # noqa: E402
import ship_textures as st  # noqa: E402
import skins  # noqa: E402
import sizes  # noqa: E402
import textures as tx  # noqa: E402
import wake  # noqa: E402
import waxed  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACK = os.path.join(ROOT, 'pack')
PACK_FORMAT = 97          # Minecraft Java 26.3
NAMESPACE = 'combinedarms'

_camo = {}


def camo_piece(pattern, piece):
    if pattern not in _camo:
        _camo[pattern] = camouflage.draw(pattern)
    return _camo[pattern][piece]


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
    ('crimson_planks', 'crimson', 'Earth Brown Paint', lambda: tx.paint(st.CAMO_BROWN, 'camobrown')),
    ('polished_diorite', 'polished_diorite', 'Ghost Gray Paint', lambda: tx.paint(ft.GHOST_GRAY, 'ghostgray')),
    ('cobbled_deepslate', 'cobbled_deepslate', 'Sky Blue Paint', lambda: tx.paint(plating.SKY, 'skyblue')),
    ('polished_andesite', 'polished_andesite', 'Stealth Superstructure', lambda: sb.stealth_panel()),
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
    ('polished_deepslate', 'polished_deepslate', 'Submarine Tiles', lambda: ft.anechoic()),
    ('polished_granite', 'polished_granite', 'Bunker Concrete', lambda: ft.bunker_concrete()),
    ('mossy_stone_bricks', 'mossy_stone_brick', 'Sandbags', lambda: ft.sandbags()),
    ('cherry_planks', 'cherry', 'Dock Planks', lambda: ft.dock_planks()),
    ('pale_oak_planks', 'pale_oak', 'White Wall Panel', lambda: bb.wall_panel()),
    ('poplar_planks', 'poplar', 'Green Metal Roof', lambda: bb.metal_roof((66, 104, 80), 'green_roof')),
    ('acacia_planks', 'acacia', 'Red Metal Roof', lambda: bb.metal_roof((142, 56, 44), 'red_roof')),
    ('jungle_planks', 'jungle', 'Khaki Stucco', lambda: bb.stucco()),
    ('deepslate_tiles', 'deepslate_tile', 'Winter Camo', lambda: camo_piece('winter', 0)),
    ('deepslate_bricks', 'deepslate_brick', 'Urban Camo', lambda: camo_piece('urban', 0)),
    ('prismarine', 'prismarine', 'Sea Blue Camo', lambda: camo_piece('sea_blue', 0)),
]

# Single blocks: vanilla block(s), naval name, {vanilla texture: drawing}.
# Copper that ages looks the same at every age. The waxed ages have looks of their own (waxed.py).
def _ages(block):
    return [a + block for a in blocks.AGES] + ['waxed_' + block]


_grates, _bars, _chains, _bulbs = (_ages(b) for b in ('copper_grate', 'copper_bars', 'copper_chain', 'copper_bulb'))
SINGLES = [
    (['chiseled_tuff'], 'Riveted Hull Plate', {'chiseled_tuff': lambda: tx.hull_plate(),
                                               'chiseled_tuff_top': lambda: tx.hull_plate('hull_plate_top')}),
    (['netherite_block'], 'Armor Plate', {'netherite_block': lambda: st.armor_plate()}),
    (['cracked_polished_blackstone_bricks'], 'Weathered Haze Gray',
     {'cracked_polished_blackstone_bricks': lambda: st.rust_streaks(tx.HAZE_GRAY, 'haze')}),
    (['cracked_nether_bricks'], 'Weathered Black Hull', {'cracked_nether_bricks': lambda: st.rust_streaks(tx.BOOT_BLACK, 'bootblack')}),
    (['chiseled_resin_bricks'], 'Weathered Hull Red', {'chiseled_resin_bricks': lambda: st.rust_streaks(tx.HULL_RED, 'hullred')}),
    (['chiseled_polished_blackstone'], 'Porthole (cover closed)', {'chiseled_polished_blackstone': lambda: plating.porthole_closed()}),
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
    (['pale_oak_door'], 'Modern Watertight Door (opens by hand)', {'pale_oak_door_top': lambda: sb.modern_door('top'), 'pale_oak_door_bottom': lambda: sb.modern_door('bottom')}),
    (['poplar_door'], 'Blast Door (opens by hand)', {'poplar_door_top': lambda: sb.blast_door('top'), 'poplar_door_bottom': lambda: sb.blast_door('bottom')}),
    (['pale_oak_trapdoor'], 'Flush Deck Hatch (opens by hand)', {'pale_oak_trapdoor': lambda: sb.flush_hatch()}),
    (['poplar_trapdoor'], 'Launch Cell Lid (opens by hand)', {'poplar_trapdoor': lambda: sb.cell_lid()}),
    (['jungle_door'], 'Glass Office Door (opens by hand)', {'jungle_door_top': lambda: bb.office_door('top'), 'jungle_door_bottom': lambda: bb.office_door('bottom')}),
    (['acacia_door'], 'Security Door (opens by hand)', {'acacia_door_top': lambda: bb.security_door('top'), 'acacia_door_bottom': lambda: bb.security_door('bottom')}),
    (['acacia_trapdoor'], 'Manhole Cover (opens by hand)', {'acacia_trapdoor': lambda: bb.manhole()}),
    (['jungle_trapdoor'], 'Roof Vent (opens by hand)', {'jungle_trapdoor': lambda: bb.roof_vent()}),
    (['redstone_lamp'], 'Office Ceiling Light (redstone)', {'redstone_lamp': lambda: bb.ceiling_light(False), 'redstone_lamp_on': lambda: bb.ceiling_light(True)}),
    (['barrel'], 'Supply Drum (holds items)', {'barrel_side': lambda: bb.drum('side'), 'barrel_top': lambda: bb.drum('top'), 'barrel_top_open': lambda: bb.drum('open'), 'barrel_bottom': lambda: bb.drum('bottom')}),
    (['iron_trapdoor'], 'Watertight Hatch (redstone)', {'iron_trapdoor': lambda: tx.hatch()}),
    (['crimson_trapdoor'], 'Watertight Hatch (opens by hand)', {'crimson_trapdoor': lambda: st.wheel_hatch()}),
    (['warped_trapdoor'], 'Grating Hatch (opens by hand)', {'warped_trapdoor': lambda: st.grate_hatch()}),
    (_bars, 'Guard Rail', {f'{a}copper_bars': lambda: st.guard_rail() for a in blocks.AGES}),
    (_chains, 'Rigging Wire', {f'{a}copper_chain': lambda: st.rigging() for a in blocks.AGES}),
    (['brown_stained_glass', 'brown_stained_glass_pane'], 'Bridge Window (lets light in)',
     {'brown_stained_glass': lambda: tx.bridge_glass('bridge_pane'), 'brown_stained_glass_pane_top': lambda: tx.solid(tx.GUNMETAL, 'pane_edge', 0.03, 0.015)}),
    *((([f'{c}_stained_glass', f'{c}_stained_glass_pane'], name,
        {f'{c}_stained_glass': draw, f'{c}_stained_glass_pane_top': plating.glass_edge})) for c, name, draw in (
            ('light_gray', 'Porthole', lambda: plating.porthole_open()),
            ('magenta', 'White Porthole', lambda: plating.porthole_open((222, 226, 226), 'white')),
            ('purple', 'Aircraft Canopy', lambda: plating.canopy()),
            ('pink', 'Hangar Window', lambda: plating.factory_window()),
            ('orange', 'Gold-tinted Bridge Window', lambda: sb.gold_glass()),
            ('cyan', 'Frameless Window', lambda: sb.frameless_glass()),
            ('gray', 'Bulletproof Glass', lambda: bb.bulletproof()),
            ('white', 'Frosted Office Glass', lambda: bb.frosted()),
            ('light_blue', 'Curtain Wall Glass', lambda: bb.curtain_wall()),
            ('black', 'One-way Glass', lambda: bb.one_way()))),
    (['bamboo_block'], 'Dock Piling', {'bamboo_block': lambda: ft.piling('side'), 'bamboo_block_top': lambda: ft.piling('end')}),
    (['stripped_bamboo_block'], 'Steel Girder', {'stripped_bamboo_block': lambda: ft.girder('side'), 'stripped_bamboo_block_top': lambda: ft.girder('end')}),
    (['cobweb'], 'Barbed Wire', {'cobweb': lambda: ft.barbed_wire()}),
    (['glow_lichen'], 'Life Ring', {'glow_lichen': lambda: st.life_ring()}),
    (['resin_clump'], 'Rust Stain', {'resin_clump': lambda: st.rust_stain()}),
    (['sculk_vein'], 'Cargo Net', {'sculk_vein': lambda: st.cargo_net()}),
]

# Blocks that get a new shape (tools/blocks.py), with their naval names.
SHAPED = [
    (_ages('lightning_rod'), 'Whip Antenna'),
    (_ages('copper_lantern'), 'Deck Lamp'),
    (['jack_o_lantern'], 'Floodlight'),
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
    (['amethyst_cluster'], 'Ship Propeller'),
    (['large_amethyst_bud'], 'Ship Rudder'),
    (['small_amethyst_bud'], 'Sonar Dome'),
    (['medium_amethyst_bud'], 'Aircraft Propeller'),
    (['cherry_button'], 'Landing Gear (medium)'),
    (['birch_button'], 'Landing Gear (tail wheel)'),
    (['poplar_button'], 'Landing Gear (nose, two wheels)'),
    (['dark_oak_button'], 'Landing Gear (large)'),
    (['spruce_button'], 'Landing Gear (heavy, four wheels)'),
    (['beehive'], 'Tank Road Wheel'),
    (['bee_nest'], 'Tank Drive Sprocket'),
    (['pale_oak_button'], 'Valve'),
    (['acacia_button'], 'Pressure Gauge'),
    (['jungle_button'], 'Ship Clock'),
    (['bamboo_button'], 'Loudspeaker'),
    (['crimson_button'], 'Alarm Button'),
    (['warped_button'], 'Ship Telephone'),
    (['mangrove_button'], 'Mooring Cleat'),
    (['yellow_candle'], 'Gun Shells (1 to 4)'),
    (['green_candle'], 'Ammunition Cans (1 to 4)'),
    (['lime_candle'], 'Fuel Cans (1 to 4)'),
    (['red_candle'], 'Fire Buckets (1 to 4)'),
    (['orange_candle'], 'Traffic Cones (1 to 4)'),
    (['white_candle'], 'Coffee Mugs (1 to 4)'),
    (['gray_bed'], 'Crew Bunk'),
    (['green_bed'], 'Field Cot'),
]

# Storage with a new skin: real shulker boxes and copper chests.
CHESTS = [f'{w}{a}copper_chest' for w in ('', 'waxed_') for a in blocks.AGES]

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
    'polished_andesite': 'stairs slab',
    **{wood: 'stairs slab pressure_plate' for wood in ('pale_oak', 'poplar', 'acacia', 'jungle')},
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
    'crimson': 'stairs slab fence fence_gate pressure_plate',
    'oxidized_cut_copper': 'stairs slab',
    'purpur': 'stairs slab',
    'tuff_brick': 'stairs slab wall',
    'polished_blackstone': 'stairs slab wall button pressure_plate',
    'mangrove': 'stairs slab fence fence_gate pressure_plate',
    'cinnabar_brick': 'stairs slab wall',
    'bamboo_mosaic': 'stairs slab',
    'warped': 'stairs slab fence fence_gate pressure_plate',
    'polished_diorite': 'stairs slab',
    'polished_deepslate': 'stairs slab wall',
    'polished_granite': 'stairs slab',
    'mossy_stone_brick': 'stairs slab wall',
    'cherry': 'stairs slab fence fence_gate pressure_plate',
    'prismarine_brick': 'stairs slab',
    'dark_prismarine': 'stairs slab',
    'cobbled_deepslate': 'stairs slab wall',
    'deepslate_tile': 'stairs slab wall',
    'deepslate_brick': 'stairs slab wall',
    'prismarine': 'stairs slab wall',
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
    # third batch
    'orange': lambda: tx.flat((226, 104, 34), 'm_orange'),
    'white': lambda: tx.flat((226, 228, 226), 'm_white'),
    'boot_black': lambda: tx.flat((34, 36, 39), 'm_boot_black', 0.04, 0.02),
    'boat_gray': lambda: tx.flat((96, 104, 108), 'm_boat', 0.03, 0.015),
    'laser_glass': lambda: ft.laser_glass(),
    'lens': lambda: st.lens(),
    'nozzle': lambda: ft.nozzle(),
    'array_face_dark': lambda: tx.solid((58, 62, 66), 'm_array_dark', 0.04, 0.06),
    'rust_plate': lambda: st.rust('m_rust'),
    'green': lambda: tx.metal(st.FOREST_GREEN, 'm_green'),
    'green_plain': lambda: tx.metal(st.FOREST_GREEN, 'm_green_plain', seams=False),
    'barrel_green': lambda: tx.metal(st.FOREST_GREEN, 'm_barrel_green', seams=False),
    'panzer': lambda: tx.metal((92, 96, 94), 'm_panzer'),
    'panzer_plain': lambda: tx.metal((92, 96, 94), 'm_panzer_plain', seams=False),
    'barrel_panzer': lambda: tx.metal((92, 96, 94), 'm_barrel_panzer', seams=False),
    'fx_wake': lambda: ft.wake(),
    'fx_rotor_blur': lambda: ft.rotor_blur(),
}
MODEL_TEXTURES.update(part_textures.TEXTURES)
MODEL_TEXTURES.update(radar_screen.TEXTURES)
# Effects that play once: one texture per frame. The flame loops, as an animation strip.
for _name, _draw in (('explosion', ft.explosion), ('smoke', ft.smoke), ('muzzle_flash', ft.muzzle_flash), ('splash', ft.splash)):
    for _i in range(effects.FRAMES[_name]):
        MODEL_TEXTURES[f'fx_{_name}_{_i + 1}'] = lambda d=_draw, i=_i: d()[i]
MODEL_TEXTURES['fx_rocket_flame'] = lambda: np.concatenate(ft.rocket_flame(), axis=0)
ANIMATED = {'fx_rocket_flame': 2}         # texture -> ticks per frame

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
BLOCK_TEXTURES.update({
    'yellow': MODEL_TEXTURES['yellow'],
    'olive_plain': MODEL_TEXTURES['olive_plain'],
    'orange': lambda: tx.flat((222, 96, 30), 'b_orange'),
    'sand': lambda: tx.flat((206, 186, 132), 'b_sand', 0.05, 0.05),
    'shell_body': lambda: tx.flat((112, 118, 116), 'b_shell', 0.03, 0.015),
    'can_side': lambda: ft.can(tx.OLIVE_DRAB, 'text', 'b_can'),
    'jerry_side': lambda: ft.can(tx.OLIVE_DRAB, 'x', 'b_jerry'),
    'bronze': lambda: ft.bronze(),
    'hull_red_plate': lambda: tx.metal(tx.HULL_RED, 'b_hull_red'),
    'valve_wheel': lambda: st.valve_wheel(),
    'dial': lambda: st.dial('b_dial'),
    'clock_face': lambda: st.dial('b_clock', clock=True),
    'blanket_gray': lambda: ft.blanket((96, 104, 112), 'b_blanket_gray'),
    'blanket_olive': lambda: ft.blanket((96, 100, 66), 'b_blanket_olive'),
    'tarp': lambda: ft.camo_tarp(),
    'lamp_red': lambda: st.lamp_glass('lamp_red', (214, 40, 34), (255, 120, 104)),
    'lamp_green': lambda: st.lamp_glass('lamp_green', (40, 180, 84), (140, 250, 170)),
    'lamp_blue': lambda: st.lamp_glass('lamp_blue', (52, 110, 226), (150, 196, 255)),
    'floodlight': lambda: ft.floodlight(),
    'track': lambda: ft.track(),
    'road_wheel': lambda: ft.running_gear('wheel'),
    'drive_sprocket': lambda: ft.running_gear('sprocket'),
    'container_red': lambda: ft.container_wall((150, 58, 44), 'box_red'),
    'container_blue': lambda: ft.container_wall((50, 84, 128), 'box_blue'),
    'container_green': lambda: ft.container_wall((66, 100, 72), 'box_green'),
    'container_gray': lambda: ft.container_wall((130, 136, 138), 'box_gray'),
    'container_door': lambda: ft.container_door(),
    'asphalt': lambda: ft.asphalt(),
    'lattice': lambda: ft.lattice(),
    'camo_netting': lambda: ft.camo_netting(),
    'safety_grating': lambda: ft.safety_grating(),
    'chain_link': lambda: ft.fence(),
    'razor_fence': lambda: ft.fence(razor=True),
    'canvas_rail': lambda: ft.canvas_rail(),
    'anchor_chain': lambda: ft.link_chain(),
    'rope': lambda: ft.rope(),
    'hose': lambda: ft.rope((46, 46, 48), 'hose', 6, 0.88),
    'scuttle': lambda: ft.scuttle(),
    'skylight': lambda: ft.skylight(),
    'hoist_hatch': lambda: ft.hoist_hatch(),
    'shutter': lambda: ft.shutter(),
})
for _k, (_, _, _, _, _mix) in extra_blocks.CAMO.items():
    for _i in range(2 if _mix == extra_blocks.TIGER_MIX else 4):
        BLOCK_TEXTURES[extra_blocks.camo_texture(_k, _i)] = lambda k=_k, i=_i: camo_piece(k, i)
BLOCK_TEXTURES.update({
    'welded_hull': lambda: plating.welded_hull(),
    'waterline': lambda: plating.waterline(),
    'waterline_top': lambda: tx.paint(tx.HAZE_GRAY, 'haze'),
    'waterline_bottom': lambda: tx.paint(tx.BOOT_BLACK, 'bootblack'),
    'worn_flight_deck': lambda: plating.worn_flight_deck(),
    'worn_deck': lambda: plating.worn_deck(),
    'insulation': lambda: plating.insulation(),
    'reactive_armor': lambda: plating.reactive_armor(),
    'zimmerit': lambda: plating.zimmerit(),
    'aircraft_panels': lambda: plating.aircraft_panels(),
    'stealth': lambda: plating.stealth(),
    'computer_bank': lambda: plating.computer_bank('side'),
    'computer_bank_top': lambda: plating.computer_bank('top'),
    'tactical_display': lambda: plating.tactical_display('side'),
    'tactical_display_top': lambda: plating.tactical_display('top'),
    'marston_mat': lambda: plating.marston_mat(),
    'stained_concrete': lambda: plating.stained_concrete(),
    'quay_stone': lambda: plating.quay_stone(),
    'first_aid': lambda: plating.first_aid(),
    'first_aid_top': lambda: st.panel_white(),
    'lockers': lambda: plating.lockers(),
    'lockers_top': lambda: tx.flat((116, 128, 134), 'b_lockers_top', 0.03, 0.015),
    'boat_planking': lambda: plating.boat_planking('side'),
    'boat_planking_end': lambda: plating.boat_planking('end'),
    'oil_drum': lambda: plating.oil_drum('side'),
    'oil_drum_end': lambda: plating.oil_drum('end'),
})
for _k, _c in (('red', (230, 52, 40)), ('green', (52, 206, 98)), ('blue', (72, 136, 244))):
    BLOCK_TEXTURES[f'signal_{_k}_off'] = lambda c=_c: st.deck_light(False, False, 'signal', c)
    BLOCK_TEXTURES[f'signal_{_k}_on'] = lambda c=_c: st.deck_light(True, False, 'signal', c)
for _k in ('us', 'uk', 'jp'):
    BLOCK_TEXTURES['flag_' + _k] = lambda k=_k: ft.flag(k)
DOOR_PICTURES = {
    'armored_door': ft.armored_door,
    'white_door': lambda part: ft.plain_door(part, (222, 226, 226), 'white_door'),
    'fire_door': lambda part: ft.plain_door(part, (172, 40, 34), 'fire_door', stripe=(232, 232, 226), louvre=False),
    'hangar_door': lambda part: ft.plain_door(part, (96, 106, 112), 'hangar_door', stripe='hazard', window=False, louvre=False),
}
for _k, _draw in DOOR_PICTURES.items():
    for _part in ('top', 'bottom'):
        BLOCK_TEXTURES[f'{_k}_{_part}'] = lambda d=_draw, part=_part: d(part)

# Flat inventory icons for the waxed doors, fences and chains.
BLOCK_TEXTURES['gear_tyre'] = part_textures.tire
BLOCK_TEXTURES['gear_wheel'] = lambda: part_textures.wheel((150, 156, 160))
for _more in (engine_blocks.TEXTURES, sb.TEXTURES, bb.TEXTURES):
    assert not set(_more) & set(BLOCK_TEXTURES), set(_more) & set(BLOCK_TEXTURES)
    BLOCK_TEXTURES.update(_more)

ICONS = {k: (lambda d=d: door_icon(d('top'), d('bottom'))) for k, d in DOOR_PICTURES.items()}
ICONS.update({
    'chain_link': BLOCK_TEXTURES['chain_link'], 'razor_fence': BLOCK_TEXTURES['razor_fence'], 'canvas_rail': BLOCK_TEXTURES['canvas_rail'],
    'anchor_chain': lambda: ft.coil_icon((112, 116, 120), 'i_chain'), 'rope': lambda: ft.coil_icon((186, 160, 110), 'i_rope'),
    'hose': lambda: ft.coil_icon((58, 58, 60), 'i_hose'),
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
    for group in (SINGLES, SHAPED):
        for entry in group:
            for block in entry[0]:
                add(block, entry[1])
    for block, name in MACHINES:
        add(block, name)
    for colour, name, _, _ in blocks.PICTURE_BLOCKS:
        add(f'{colour}_glazed_terracotta', name)
    for block, name in {**waxed.names(), **extra_blocks.names()}.items():
        assert f'block.minecraft.{block}' not in out, block
        add(block, name)
    for block in CHESTS:
        add(block, 'Steel Footlocker')
    for colour in skins.CARGO_COLOURS:
        add(f'{colour}_shulker_box', f'Shipping Box ({colour.replace("_", " ")})')
    out['block.minecraft.brown_stained_glass_pane'] = PREFIX + 'Bridge Window Pane'
    for colour in ('light_gray', 'magenta', 'purple', 'pink', 'orange', 'cyan', 'gray', 'white', 'light_blue', 'black'):
        out[f'block.minecraft.{colour}_stained_glass_pane'] += ' Pane'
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
    out += ['', '## Camouflage', '',
            'Each pattern has a main block and a **mix** block. Mix the two at random and the shapes run on from block to block.',
            'The mix block shows a different piece for each way it lies (up, east-west, north-south), so place it against different sides.', '',
            '| Pattern | Main block | Also comes as | Mix block |', '| --- | --- | --- | --- |']
    stems = {block: stem for block, stem, _, _ in FAMILIES}
    for pattern, (name, block, own, shapes, mix) in extra_blocks.CAMO.items():
        also = shapes if own else [s for s in ('stairs', 'slab', 'wall') if (stems.get(block), s) in FAMILY_SHAPES] or (['stairs', 'slab'] if any(block == f[0] for f in waxed.FAMILIES) else [])
        out.append(f'| {name} | {plain(block)} | {", ".join(also)} | {plain(mix)} |')
    out += ['', '## More hull, deck, aircraft, tank and base surfaces', '', '| Naval name | Vanilla block |', '| --- | --- |']
    out += [f'| {name} | {plain(block)} |' for block, name, *_ in extra_blocks.CUBES + extra_blocks.PILLARS]
    out += ['', '## Modern ship building', '', '| Naval name | Vanilla block | Also comes as |', '| --- | --- | --- |']
    out += [f'| {name} | {plain(block)} | |' for block, name, *_ in extra_blocks.SHIP_CUBES + extra_blocks.SHIP_PILLARS]
    out += [f'| {name} | {plain(block)} | {", ".join(shapes)} |' for block, name, _, shapes in extra_blocks.SHIP_SHAPED]
    out += ['', '## Modern bases, ports and airfields', '', '| Naval name | Vanilla block | Also comes as |', '| --- | --- | --- |']
    out += [f'| {name} | {plain(block)} | |' for block, name, *_ in extra_blocks.BASE_CUBES + extra_blocks.BASE_PILLARS + bb.FENCES + bb.GATES]
    out += [f'| {name} | {plain(block)} | {", ".join(shapes)} |' for block, name, _, shapes in extra_blocks.BASE_SHAPED]
    out += ['', '## Containers, fences, doors and flags (waxed copper)', '',
            'Waxed copper never ages, so each age has its own look. Plain copper keeps its normal look.', '',
            '| Naval name | Vanilla block |', '| --- | --- |']
    out += [f'| {name}{" (+ stairs, slab)" if (block, tex, name) in waxed.FAMILIES else ""} | {plain(block)} |' for block, tex, name in waxed.ALL]
    out += ['', '## Storage', '', '| Naval name | Vanilla block |', '| --- | --- |',
            '| Shipping Box (16 colours) | Dyed shulker boxes |', '| Steel Footlocker | Copper chest (every age) |']
    out += ['', '## Ship fittings, vehicle parts and cargo (new shapes)', '', '| Naval name | Vanilla block |', '| --- | --- |']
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


def models_page(manifest):
    """MODELS.md: every item model and crew role, for whoever works on the plugin."""
    out = ['# Models for the plugin', '',
           'Ids are `combinedarms:<path>`, put on an item with the `item_model` component and shown with an item display.',
           '`models.json` has each model\'s scale (life size: one block is one metre, from `tools/sizes.py`), the point it turns about, and where parts attach.', '',
           '**An item display turns its item half round,** so a model\'s front (−Z here) points the way the entity faces. `showcase/displays.py` has the working sums for placing a mount and the part that elevates on it.', '',
           '*Written by `tools/generate.py`; edit the models, not this page.*']
    titles = {'naval': 'Ship weapons, boats and deck gear', 'submarine': 'Submarines', 'sensor': 'Radars and directors', 'aircraft': 'Aircraft and helicopters',
              'tank': 'Tank guns', 'base': 'Base defence', 'hangar': 'Hangar bay and flight deck', 'medical': 'Medical bay', 'cargo': 'Cargo, civil and military', 'airfield': 'Airfield', 'port': 'Port and dockyard', 'office': 'Office and headquarters', 'munition': 'Munitions', 'effect': 'Battle effects', 'control': 'Controls', 'screen': 'Radar screens'}
    for group, title in titles.items():
        out += ['', f'## {title}', '', '| Path | What it is | Width × height × length, m | Attach points |', '| --- | --- | --- | --- |']
        for mid, info in manifest['models'].items():
            path = mid.split(':', 1)[1]
            if path.startswith(group + '/'):
                lo, hi = info['bounds']
                size = ' × '.join(f'{(hi[i] - lo[i]) * info["scale"][i] / 16:.1f}' for i in range(3))
                out.append(f'| `{path}` | {info["notes"]} | {size} | {", ".join(info["attach"])} |')
    out += ['', '## Crew skins', '',
            'Seventeen roles, four faces each. On a mannequin, set the profile to `{texture: "combinedarms:entity/crew/<role>_<1-4>", model: "wide"}`.',
            '', '| Role | Who |', '| --- | --- |']
    out += [f'| `{role}` | {name} |' for role, name in manifest['crew']['roles'].items()]
    with open(os.path.join(ROOT, 'MODELS.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')


def keep_sounds():
    """The sounds have a tool of their own, tools/sounds.py, that takes a while. What it made stays."""
    kept = {}
    for folder, _, files in os.walk(os.path.join(PACK, 'assets', NAMESPACE)):
        for name in files:
            path = os.path.join(folder, name)
            if name.endswith('.ogg') or name == 'sounds.json':
                with open(path, 'rb') as f:
                    kept[path] = f.read()
    return kept


def main():
    sounds = keep_sounds()
    if os.path.exists(PACK):
        shutil.rmtree(PACK)
    os.makedirs(PACK)
    for path, data in sounds.items():
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'wb') as f:
            f.write(data)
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
    for door, draw in (('iron_door', tx.watertight_door), ('crimson_door', st.wheel_door), ('warped_door', st.cabin_door), ('pale_oak_door', sb.modern_door), ('poplar_door', sb.blast_door), ('jungle_door', bb.office_door), ('acacia_door', bb.security_door)):
        write_png(os.path.join(vanilla, 'textures', 'item', door + '.png'), door_icon(draw('top'), draw('bottom')))
    write_png(os.path.join(vanilla, 'textures', 'item', 'resin_clump.png'), st.rust_stain())
    for a in blocks.AGES:
        write_png(os.path.join(vanilla, 'textures', 'item', f'{a}copper_chain.png'), st.rigging_icon())
    for path, data in blocks.vanilla_overrides().items():
        write_json(os.path.join(vanilla, path), data)
    language = names()
    for code in LANGUAGES:
        write_json(os.path.join(vanilla, 'lang', code + '.json'), language)

    # Copper blocks (asphalt, camouflage, containers) ring like bells underfoot; they get stone's footsteps instead.
    write_json(os.path.join(vanilla, 'sounds.json'), {
        f'block.copper.{what}': {'replace': True, 'sounds': [f'{sound}/stone{i}' for i in range(1, count + 1)], 'subtitle': f'subtitles.block.generic.{line}'}
        for what, line, sound, count in (('step', 'footsteps', 'step', 6), ('fall', 'fall', 'step', 6), ('hit', 'hit', 'step', 6), ('break', 'break', 'dig', 4), ('place', 'place', 'dig', 4))})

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
    _, waxed_models, icons = waxed.files()
    for path, data in {**waxed_models, **extra_blocks.files()[1]}.items():
        write_json(os.path.join(ours, 'models', 'block', path + '.json'), data)
    for name in icons:
        write_png(os.path.join(ours, 'textures', 'item', 'icon', name + '.png'), ICONS[name]())
        write_json(os.path.join(ours, 'models', 'item', 'icon', name + '.json'),
                   {'parent': 'minecraft:item/generated', 'textures': {'layer0': f'{NAMESPACE}:item/icon/{name}'}})

    # The live radar's font.
    for name, picture in radar_screen.font_pictures().items():
        write_png(os.path.join(ours, 'textures', 'font', name + '.png'), picture)
    write_json(os.path.join(ours, 'font', 'radar.json'), radar_screen.font())
    hull_font.write(os.path.join(PACK, 'assets'), os.path.join(ROOT, 'hull-faces.json'))
    for name, picture in wake.pictures().items():
        write_png(os.path.join(ours, 'textures', 'font', name + '.png'), picture)
    write_json(os.path.join(ours, 'font', 'wake.json'), wake.font())
    # Under a smoothly sailing ship lie blocks that hold people up. Two kinds have no invisible form in the game: half
    # blocks (a slab nobody can get) and something to climb (vines so old that they don't grow on).
    write_json(os.path.join(ours, 'models', 'block', 'nothing.json'), {'textures': {'particle': 'combinedarms:block/hull_frames'}})
    write_json(os.path.join(vanilla, 'blockstates', 'petrified_oak_slab.json'), {'variants': {f'type={t}': {'model': 'combinedarms:block/nothing'} for t in ('bottom', 'top', 'double')}})
    write_json(os.path.join(vanilla, 'blockstates', 'weeping_vines.json'), {'variants': {f'age={n}': {'model': 'combinedarms:block/nothing' if n == 25 else 'minecraft:block/weeping_vines'} for n in range(26)}})

    # Storage and crew: textures that wrap round Minecraft's own shapes.
    for colour, rgb in skins.CARGO_COLOURS.items():
        write_png(os.path.join(vanilla, 'textures', 'entity', 'shulker', f'shulker_{colour}.png'), skins.cargo_box(rgb, 'cargo_' + colour))
    for age in ('', '_exposed', '_weathered', '_oxidized'):
        for half, suffix in ((None, ''), ('left', '_left'), ('right', '_right')):
            write_png(os.path.join(vanilla, 'textures', 'entity', 'chest', f'copper{age}{suffix}.png'), skins.locker(half))
    crew = skins.crew()
    for name, picture in crew.items():
        write_png(os.path.join(ours, 'textures', 'entity', 'crew', name + '.png'), picture)

    # Item models: weapons, sensors, munitions and vehicle parts the plugin shows with display entities.
    item_models = [m for part in (controls, naval, sensors, aircraft, land, munitions, effects, extra_models, radar_screen) for m in part.build()]
    used = {t.split('/')[-1] for m in item_models for t in m.textures.values()}
    for name in sorted(used):
        write_png(os.path.join(ours, 'textures', 'item', name + '.png'), MODEL_TEXTURES[name]())
        if name in ANIMATED:
            write_json(os.path.join(ours, 'textures', 'item', name + '.png.mcmeta'), {'animation': {'frametime': ANIMATED[name]}})
    manifest = {'namespace': NAMESPACE, 'pack_format': PACK_FORMAT, 'units_per_block': 16,
                'forward': '-Z', 'entity_origin': [8, 8, 8],
                'about': 'An item display entity draws the model with model point entity_origin at the '
                         'entity\'s position. scale is the suggested display scale; pivot is the point a '
                         'turret turns or a barrel elevates about; attach names where another part sits. '
                         'materials gives the naval name of every vanilla block the pack changes, and '
                         'block_models the vanilla blocks that get a new shape.',
                'crew': {'texture': f'{NAMESPACE}:entity/crew/<role>_<1-4>', 'model': 'wide', 'roles': {k: v[0] for k, v in skins.ROLES.items()}},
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
    sizes.apply(manifest['models'])
    write_json(os.path.join(ROOT, 'models.json'), manifest)

    # The model kit: the plugin's menu, whole pictures of two-part weapons, and the placing markers.
    listed = model_menu.catalogue(manifest['models'])
    model_menu.write(os.path.join(ROOT, 'model-catalogue.json'), listed)
    armed, states = weapons.build({m.id: m for m in item_models}, manifest['models'], listed['models'])
    model_menu.write(os.path.join(ROOT, 'weapon-models.json'), armed)
    model_menu.write(os.path.join(ROOT, 'radar-models.json'), radars.build(listed['models']))
    kit = model_menu.marker_models()
    for name, picture in model_menu.pictures().items():
        write_png(os.path.join(ours, 'textures', 'item', 'kit', name + '.png'), np.asarray(picture, dtype=float))
        kit.setdefault('kit/' + name, model_menu.flat(name))
    written = {f'{NAMESPACE}:{m.id}': m for m in item_models}
    for entry in model_menu.entries().values():
        if entry[2]:
            kit['kit/' + model_menu.slug(entry[0])] = model_menu.whole(manifest['models'], lambda mid: written[f'{NAMESPACE}:{mid}'].to_json(), entry)
    kit.update(states)
    for path, data in kit.items():
        write_json(os.path.join(ours, 'models', 'item', path + '.json'), data)
        write_json(os.path.join(ours, 'items', path + '.json'), {'model': {'type': 'minecraft:model', 'model': f'{NAMESPACE}:item/{path}'}})
    materials_page()
    models_page(manifest)
    print(f"pack written: {len(retextured)} vanilla textures, {len(block_models)} block models, "
          f"{len(BLOCK_TEXTURES)} block and {len(used)} item model textures, "
          f"{len(manifest['models'])} item models, {len(crew)} crew skins, {len(language)} names")


if __name__ == '__main__':
    main()
