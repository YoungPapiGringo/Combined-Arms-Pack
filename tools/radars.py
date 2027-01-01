"""What the plugin's radars need to know about their models: radar-models.json, copied into the plugin.

RADARS names every model that works as a radar and says how it moves while it is on. How far it sees, how small a thing it can
find, what it weighs and what it costs is not here but in the plugin's radars.yml.
"""

# moves    spin: round and round, `seconds` for one turn. follow: turns to the nearest thing it has found. nod: up and down.
# part     which part of the model moves: 0 is the mount, 1 the antenna on it. all: both, about the middle of the mount
# screen   its name on a radar screen, short and in capitals
RADARS = {
    'air_search_radar': dict(moves='spin', part=1, seconds=5, screen='AIR SEARCH'),
    'long_range_radar': dict(moves='spin', part=1, seconds=5, screen='LONG RANGE'),
    'navigation_radar': dict(moves='spin', part=1, seconds=2.5, screen='NAVIGATION'),
    'phased_array_panel': dict(screen='PHASED ARRAY'),
    'fire_control_radar': dict(moves='follow', part=0, screen='FIRE CONTROL'),
    'submarine_radar_mast': dict(moves='spin', part=0, seconds=3, screen='SUB MAST'),
    'sensor_mast': dict(screen='SENSOR MAST'),
    'ww2_radar': dict(moves='spin', part=1, seconds=10, screen='WW2 SEARCH'),
    'ww2_gun_director': dict(moves='follow', part=0, screen='GUN DIRECTOR'),
    # For bases: staff place these with the model kit.
    'ground_radar': dict(screen='GROUND RADAR'),
    'air_defence_radar': dict(moves='spin', part=1, seconds=6, screen='AIR DEFENSE'),
    'missile_tracking_dish': dict(moves='follow', part='all', screen='TRACKING DISH'),
    'height_finding_radar': dict(moves='nod', part=1, seconds=4, screen='HEIGHT FINDER'),
    'low_flyer_radar': dict(moves='spin', part=1, seconds=6, screen='LOW FLYER'),
    'airfield_radar': dict(moves='spin', part=1, seconds=5, screen='AIRFIELD'),
    'long_wave_radar': dict(moves='spin', part=0, seconds=12, screen='LONG WAVE'),
    'radome_tower': dict(screen='RADOME'),
    'ww2_giant_dish_radar': dict(moves='follow', part='all', screen='GIANT DISH'),
    'ww2_early_warning_radar': dict(moves='spin', part=0, seconds=12, screen='EARLY WARNING'),
}

# The shop's pages with radars that go on vehicles: where each sits in the window, its name, the radar on its picture, what is in it.
SHOP = [
    (6, 'Ship radars', 'air_search_radar', 'navigation_radar air_search_radar long_range_radar phased_array_panel fire_control_radar submarine_radar_mast sensor_mast'),
    (13, 'WW2 ship radars', 'ww2_radar', 'ww2_radar ww2_gun_director'),
]


def build(listed):
    """listed: the catalogue's models. Returns what the plugin reads."""
    for rid, r in RADARS.items():
        assert rid in listed, f'there is no model {rid}'
        assert r.get('part') in (None, 'all') or r['part'] < len(listed[rid]['parts']), rid
    groups = [{'slot': slot, 'name': name, 'icon': listed[icon]['icon'], 'models': ids.split()} for slot, name, icon, ids in SHOP]
    assert all(i in RADARS for g in groups for i in g['models'])
    return {'about': "Written by tools/generate.py in the Combined-Arms-Pack repository. Do not edit by hand. Distance, strength, weight and cost are in the plugin's radars.yml.",
            'groups': groups, 'models': RADARS}
