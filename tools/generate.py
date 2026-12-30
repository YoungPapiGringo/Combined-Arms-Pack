"""Builds the Combined Arms resource pack from code.

Run from the repository root:  python3 tools/generate.py
It rewrites pack/ (the resource pack itself) and models.json (what the plugin needs to know).
"""
import json
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import textures as tx  # noqa: E402
from models import build_models  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACK = os.path.join(ROOT, 'pack')
PACK_FORMAT = 97          # Minecraft Java 26.3
NAMESPACE = 'combinedarms'

# Vanilla block texture -> (naval material name, texture). Rarely used, mostly crafted-only blocks, so
# normal building blocks keep their look. The values sheet's Materials tab lists these for the owner.
MATERIALS = [
    ('polished_tuff', 'Haze gray paint (modern US Navy)', lambda: tx.paint(tx.HAZE_GRAY, 'haze')),
    ('polished_blackstone_bricks', 'Deck gray paint', lambda: tx.paint(tx.DECK_GRAY, 'deckgray')),
    ('mud_bricks', 'Navy blue paint (WW2 Measure 21)', lambda: tx.paint(tx.NAVY_BLUE, 'navyblue')),
    ('end_stone_bricks', 'Light gray paint', lambda: tx.paint(tx.LIGHT_GRAY, 'lightgray')),
    ('resin_bricks', 'Hull red (below the waterline)', lambda: tx.paint(tx.HULL_RED, 'hullred')),
    ('nether_bricks', 'Black (boot-top and dark hulls)', lambda: tx.paint(tx.BOOT_BLACK, 'bootblack')),
    ('red_nether_bricks', 'Olive drab (tanks and vehicles)', lambda: tx.paint(tx.OLIVE_DRAB, 'olivedrab')),
    ('tuff_bricks', 'Anti-slip steel deck plate', lambda: tx.deck_plate()),
    ('chiseled_tuff', 'Riveted hull plate (side)', lambda: tx.hull_plate()),
    ('chiseled_tuff_top', 'Riveted hull plate (top)', lambda: tx.hull_plate('hull_plate_top')),
    ('chiseled_tuff_bricks', 'Ventilation grille (side)', lambda: tx.vent()),
    ('chiseled_tuff_bricks_top', 'Ventilation grille (top)', lambda: tx.vent('vent_top')),
    ('iron_trapdoor', 'Watertight hatch', lambda: tx.hatch()),
    ('iron_door_top', 'Watertight door (top half)', lambda: tx.watertight_door('top')),
    ('iron_door_bottom', 'Watertight door (bottom half)', lambda: tx.watertight_door('bottom')),
    ('copper_grate', 'Deck grating', lambda: tx.grating()),
    ('exposed_copper_grate', 'Deck grating (same, so it never changes colour)', lambda: tx.grating()),
    ('weathered_copper_grate', 'Deck grating (same)', lambda: tx.grating()),
    ('oxidized_copper_grate', 'Deck grating (same)', lambda: tx.grating()),
    ('target_side', 'Control console (side)', lambda: tx.console('side')),
    ('target_top', 'Control console (top)', lambda: tx.console('top')),
    ('dried_kelp_side', 'Electrical cabinet (side)', lambda: tx.cabinet('side')),
    ('dried_kelp_top', 'Electrical cabinet (top)', lambda: tx.cabinet('top')),
    ('dried_kelp_bottom', 'Electrical cabinet (bottom)', lambda: tx.cabinet('bottom')),
    ('sea_lantern', 'Light fitting', lambda: tx.light()),
    ('honeycomb_block', 'Hazard stripes', lambda: tx.hazard()),
    ('chiseled_polished_blackstone', 'Porthole', lambda: tx.porthole()),
    ('tinted_glass', 'Bridge window glass', lambda: tx.bridge_glass()),
    ('mangrove_planks', 'Teak deck planks', lambda: tx.teak()),
    ('white_glazed_terracotta', 'US star insignia', lambda: tx.insignia('us_star')),
    ('red_glazed_terracotta', 'Soviet red star insignia', lambda: tx.insignia('red_star')),
    ('light_blue_glazed_terracotta', 'RAF roundel', lambda: tx.insignia('roundel')),
    ('black_glazed_terracotta', 'German cross insignia', lambda: tx.insignia('cross')),
    ('pink_glazed_terracotta', 'Japanese roundel', lambda: tx.insignia('hinomaru')),
]

# Textures used by the models (assets/combinedarms/textures/item/<name>.png).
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
    'torpedo': lambda: tx.band((52, 56, 60), (160, 150, 40), 'm_torpedo', at=(14, 16)),
    'torpedo_nose': lambda: tx.flat((150, 40, 36), 'm_torpedo_nose'),
    'missile': lambda: tx.band((222, 224, 222), (190, 40, 40), 'm_missile', at=(8, 10)),
    'missile_nose': lambda: tx.flat((70, 74, 78), 'm_missile_nose'),
    'bomb': lambda: tx.band((80, 88, 40), tx.HAZARD_YELLOW, 'm_bomb', at=(6, 8)),
    'bomb_nose': lambda: tx.flat((66, 72, 34), 'm_bomb_nose'),
    'cooling_jacket': lambda: tx.jacket(),
}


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

    block_dir = os.path.join(PACK, 'assets', 'minecraft', 'textures', 'block')
    for block, _, make in MATERIALS:
        write_png(os.path.join(block_dir, block + '.png'), make())

    tex_dir = os.path.join(PACK, 'assets', NAMESPACE, 'textures', 'item')
    for name, make in MODEL_TEXTURES.items():
        write_png(os.path.join(tex_dir, name + '.png'), make())

    manifest = {'namespace': NAMESPACE, 'pack_format': PACK_FORMAT, 'units_per_block': 16,
                'forward': '-Z', 'entity_origin': [8, 8, 8],
                'about': 'An item display entity draws the model with model point entity_origin at the '
                         'entity\'s position. scale is the suggested display scale; pivot is the point a '
                         'turret turns or a barrel elevates about; attach names where another part sits.',
                'models': {}, 'materials': {}}
    for m in build_models():
        for var, texture in m.textures.items():
            name = texture.split('/')[-1]
            assert name in MODEL_TEXTURES, (m.id, var, texture)
        write_json(os.path.join(PACK, 'assets', NAMESPACE, 'models', 'item', m.id + '.json'), m.to_json())
        write_json(os.path.join(PACK, 'assets', NAMESPACE, 'items', m.id + '.json'),
                   {'model': {'type': 'minecraft:model', 'model': f'{NAMESPACE}:item/{m.id}'}})
        lo, hi = m.bounds()
        manifest['models'][f'{NAMESPACE}:{m.id}'] = {
            'kind': m.kind, 'scale': list(m.scale), 'pivot': list(m.pivot), 'attach': m.attach,
            'bounds': [lo, hi], 'notes': m.notes}
    for block, material, _ in MATERIALS:
        manifest['materials'][f'minecraft:{block}'] = material
    write_json(os.path.join(ROOT, 'models.json'), manifest)
    print(f"pack written: {len(MATERIALS)} block textures, {len(MODEL_TEXTURES)} model textures, "
          f"{len(manifest['models'])} models")


if __name__ == '__main__':
    main()
