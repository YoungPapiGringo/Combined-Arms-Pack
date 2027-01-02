"""What the plugin's weapons need to know about their models: weapon-models.json, copied into the plugin.

WEAPONS says, for every weapon that goes on a vehicle, what it does and what comes out of it. From the finished models this file
works out where its muzzles, tubes and racks are, and makes the extra models the firing animations use (in items/state/):

- a rack with one bomb or missile less for every one that has gone (`stores` in wing_weapons.py and naval.py)
- barrels that spin, a few steps of a turn
- guns drawn in one piece with their post, split so that only the gun is raised

How hard a weapon hits, how fast it fires, what it weighs and what it costs is not here but in the plugin's weapons.yml.
"""
import copy
import math

from models import Model, fit

NS = 'combinedarms:'

# action   gun, missile, torpedo, bomb, charge (sinks and goes off under water), beam, jam, sound, decoy
# shot     the munition model it fires. called: its name, where that model's own name would be wrong
# guide    missiles: air (aircraft and missiles), sea (skims the waves), cruise (flies high, then dives), point (straight at the target),
#          drone (slow and nimble), none (a rocket: goes where it was pointed). bombs: none or point. torpedoes: none or home.
# turn     degrees it can turn to either side; 180 is all the way round. up: how far it can look down and up.
# volley   all: every barrel fires in turn on one trigger pull. one: one barrel, tube or store at a time.
# aim      the way it leaves: front, up (deck cells), back (racks at the stern), down (bombs)
# size     how big the flash is, in blocks. sound: mg, auto, gun, heavy, rocket, tube, drop, hum, horn, rail
# kick     how far the barrel jumps back, in blocks
# strike   for weapons against aircraft that also carry cruise missiles: sent to coordinates, they fire what this other weapon fires
# arc      artillery: always fired this steeply, in degrees; how hard the round is thrown decides how far it goes
# seat     where the gunner's seat is, from the turning point: [side, height, ahead]; it turns with the weapon. None: no seat
# points   where the shots come out, in the model's own units. Left out: found from the front of the barrel, the attach points or the stores
TOP = 'top'                                     # sit on the roof, over the middle
FIXED = dict(turn=12, up=(-10, 20))             # guns that go in a turret or a wing built from blocks
HANGS = dict(turn=30, up=(-60, 30))             # under a wing: the shot steers itself; it only has to be roughly ahead


def r4(v):
    return [round(float(x), 4) + 0.0 for x in v]


def tubes(xs, ys, z):
    return [(x, y, z) for y in ys for x in xs]


WEAPONS = {
    # ------------------------------------------------------------ modern ship guns
    '5in_gun': dict(action='gun', shot='shell', size=2.2, sound='gun', kick=0.55, up=(-12, 65), seat=TOP),
    '57_mm_gun': dict(action='gun', shot='shell', size=1.3, sound='gun', kick=0.35, up=(-10, 77), seat=TOP),
    '76_mm_gun': dict(action='gun', shot='shell', size=1.6, sound='gun', kick=0.4, up=(-12, 80), seat=TOP),
    'twin_130_mm_gun': dict(action='gun', shot='shell', size=2.3, sound='gun', kick=0.55, up=(-12, 75), seat=TOP, volley='all'),
    '155_mm_stealth_gun': dict(action='gun', shot='shell', size=2.6, sound='heavy', kick=0.7, up=(-5, 65), seat=TOP),
    'railgun': dict(action='gun', shot='tank_sabot', called='Railgun dart', size=2.4, sound='rail', kick=0.4, up=(-5, 45), seat=TOP),
    '30_mm_gun': dict(action='gun', shot='tracer', size=0.7, sound='auto', kick=0.12, up=(-15, 65), seat=TOP),
    '25_mm_deck_gun': dict(action='gun', shot='tracer', size=0.65, sound='auto', kick=0.12, up=(-15, 60), seat=TOP),
    'twin_50_machine_guns': dict(action='gun', shot='tracer', size=0.45, sound='mg', kick=0.05, up=(-20, 65), seat=(0, 0.75, -1.05)),
    'remote_machine_gun': dict(action='gun', shot='tracer', size=0.45, sound='mg', kick=0.05, up=(-20, 60), seat=TOP, split=(range(11, 21), (7, 11.8, 10))),
    'grenade_machine_gun': dict(action='gun', shot='shell', called='Grenade', size=0.5, sound='tube', kick=0.08, up=(-20, 60), seat=(0, 0.75, -1.3), split=(range(9, 99), (8, 15.5, 8.5))),
    # ------------------------------------------------------------ modern close-in defence
    'ciws': dict(action='gun', shot='tracer', size=0.8, sound='auto', up=(-25, 85), seat=TOP, spin=(6, 8, 8.4)),
    '30_mm_close_in_gun': dict(action='gun', shot='tracer', size=0.9, sound='auto', up=(-25, 85), seat=TOP, spin=(6, 8, 8)),
    '30_mm_gatling': dict(action='gun', shot='tracer', size=0.9, sound='auto', kick=0.05, up=(-12, 85), seat=TOP),
    '35_mm_anti_air_gun': dict(action='gun', shot='tracer', size=0.8, sound='auto', kick=0.12, up=(-15, 85), seat=TOP),
    'gun_and_missile_close_in_system': dict(action='gun', shot='tracer', size=0.8, sound='auto', kick=0.05, up=(-10, 85), seat=TOP, volley='all'),
    'missile_close_in_system': dict(action='missile', shot='shoulder_fired_missile', called='Small air-defense missile', guide='air', size=0.8, sound='rocket', up=(-25, 80), seat=TOP,
                                    points=[(x, 10, -9) for x in (5.4, 7.1, 8.9, 10.6)] + [(x, 8, -9) for x in (6.2, 8, 9.8)] + [(x, 6, -9) for x in (5.4, 7.1, 8.9, 10.6)]),
    'laser': dict(action='beam', shot='tracer', size=0.6, sound='hum', up=(-20, 85), seat=TOP, points=[(8, 8, 0)]),
    'microwave_weapon': dict(action='jam', shot='drone_attack', size=0.6, sound='hum', up=(-15, 70), seat=TOP, points=[(8, 17, 1)]),
    'drone_jammer': dict(action='jam', shot='drone_attack', size=0.6, sound='hum', up=(-15, 80), seat=TOP, points=[(8, 17, 3.4)]),
    'acoustic_hailer': dict(action='sound', shot='tracer', size=0.6, sound='horn', up=(-20, 40), seat=(0, 0.75, -1.1), points=[(8, 19, 5.6)]),
    'decoy_launcher': dict(action='decoy', shot='flare', size=0.6, sound='tube', aim='up', turn=0, up=(0, 0)),
    'turning_decoy_launcher': dict(action='decoy', shot='flare', size=0.6, sound='tube', up=(0, 0), seat=TOP, tilt=26, points=[(x, y, -1) for y in (15, 11) for x in (5, 8, 11)]),
    # ------------------------------------------------------------ modern missile launchers
    'vertical_launcher_8_cells': dict(action='missile', strike='armored_missile_box', shot='sam', guide='air', size=1.8, sound='rocket', aim='up', turn=0, up=(0, 0), hatch=1.0),
    'deck_edge_vertical_launcher': dict(action='missile', strike='armored_missile_box', shot='medium_air_defence_missile', guide='air', size=1.4, sound='rocket', aim='up', turn=0, up=(0, 0), hatch=0.9,
                                        points=[(7, 2.6, z) for z in (-8, 2.6, 13.2, 23.8)]),
    'large_vertical_launcher': dict(action='missile', shot='missile_hypersonic', guide='cruise', size=2.6, sound='rocket', aim='up', turn=0, up=(0, 0), hatch=1.8, points=[(8, 3, z) for z in (-7, 8, 23)]),
    'eight_cell_missile_launcher': dict(action='missile', shot='medium_air_defence_missile', guide='air', size=1.2, sound='rocket', up=(-5, 80), seat=TOP, points=tubes((-3.6, -0.9, 16.9, 19.6), (10.8, 5.6), -13)),
    'point_defence_missiles': dict(action='missile', shot='medium_air_defence_missile', guide='air', size=1.1, sound='rocket', up=(-10, 80), seat=TOP),
    'twin_arm_launcher': dict(action='missile', shot='medium_air_defence_missile', guide='air', size=1.5, sound='rocket', up=(-10, 85), seat=TOP, carries=True),
    'anti_ship_missile_launcher': dict(action='missile', shot='missile', guide='sea', size=1.6, sound='rocket', turn=0, up=(0, 0)),
    'strike_missile_launcher': dict(action='missile', shot='naval_strike_missile', guide='sea', size=1.5, sound='rocket', turn=0, up=(0, 0), tilt=14, points=[(x, y, -13) for y in (12.8, 6.8) for x in (4.3, 11.7)]),
    'armored_missile_box': dict(action='missile', shot='cruise_missile', guide='cruise', size=1.7, sound='rocket', turn=0, up=(5, 45), rest=0, points=[(x, y, -15) for y in (10.8, 6.2) for x in (4.1, 11.9)]),
    'heavy_missile_tubes': dict(action='missile', shot='supersonic_anti_ship_missile', guide='sea', size=2.6, sound='rocket', turn=0, up=(12, 25)),
    'drone_launcher': dict(action='missile', shot='drone_attack', guide='drone', size=0.8, sound='tube', turn=0, up=(0, 0), tilt=26, shrink=0.45, points=tubes((3, 6.3, 9.7, 13), (13, 9.6, 6), -9)),
    # ------------------------------------------------------------ modern torpedoes and anti-submarine weapons
    'triple_torpedo_tubes': dict(action='torpedo', shot='torpedo_light', guide='home', size=0.9, sound='tube', up=(0, 0), turn=100),
    'heavy_torpedo_tubes': dict(action='torpedo', shot='torpedo', guide='home', size=1.2, sound='tube', turn=0, up=(0, 0), points=[(4.4, 5.6, -14.4), (11.6, 5.6, -14.4)]),
    'anti_submarine_rockets': dict(action='charge', shot='asw_rocket', size=1.0, sound='rocket', up=(0, 65), seat=TOP, volley='all'),
    'anti_submarine_rocket_box': dict(action='missile', shot='rocket_thrown_torpedo', guide='cruise', size=1.5, sound='rocket', up=(5, 80), seat=TOP, points=tubes((2.6, 6.2, 9.8, 13.4), (10.7, 5.7), -12), drops='torpedo_light'),
    'torpedo_door': dict(action='torpedo', shot='torpedo', guide='home', size=1.0, sound='tube', turn=0, up=(0, 0)),
    'ballistic_missile_hatch': dict(action='missile', shot='submarine_launched_missile', guide='cruise', size=3.0, sound='rocket', aim='up', turn=0, up=(0, 0), points=[(8, 2, 8)]),
    # ------------------------------------------------------------ WW2 ship guns
    '16in_triple_turret': dict(action='gun', shot='shell_heavy', size=5.0, sound='heavy', kick=1.3, up=(-5, 45), seat=TOP, volley='all'),
    '15in_twin_turret': dict(action='gun', shot='shell_heavy', size=4.6, sound='heavy', kick=1.2, up=(-5, 30), seat=TOP, volley='all'),
    'twin_turret': dict(action='gun', shot='shell_heavy', called='Heavy naval shell', size=3.2, sound='heavy', kick=0.8, up=(-5, 60), seat=TOP, volley='all'),
    'twin_5in_38': dict(action='gun', shot='shell', size=2.1, sound='gun', kick=0.45, up=(-12, 80), seat=TOP, volley='all'),
    'casemate_gun': dict(action='gun', shot='shell', size=2.2, sound='gun', kick=0.4, turn=50, up=(-7, 20)),
    'submarine_deck_gun': dict(action='gun', shot='shell', size=1.6, sound='gun', kick=0.4, up=(-10, 30), seat=(0.55, 0.8, -0.9)),
    # ------------------------------------------------------------ WW2 anti-aircraft guns
    'quad_40_mm': dict(action='gun', shot='tracer', size=0.9, sound='auto', kick=0.25, up=(-10, 85), seat=(0, 1.5, -1.3), volley='all'),
    'eight_barrel_pom_pom': dict(action='gun', shot='tracer', size=0.8, sound='auto', kick=0.2, up=(-10, 80), seat=(0, 1.4, -1.5), volley='all'),
    'quad_20_mm': dict(action='gun', shot='tracer', size=0.6, sound='auto', kick=0.1, up=(-10, 85), seat=(0, 1.0, -1.2), volley='all'),
    'triple_25_mm': dict(action='gun', shot='tracer', size=0.65, sound='auto', kick=0.12, up=(-10, 80), seat=(0, 0.9, -1.1), volley='all'),
    '20_mm_cannon': dict(action='gun', shot='tracer', size=0.6, sound='auto', kick=0.1, up=(-10, 85), seat=(0, 0.8, -1.35)),
    # ------------------------------------------------------------ WW2 torpedoes and depth charges
    'quintuple_torpedo_tubes': dict(action='torpedo', shot='torpedo', guide='none', size=1.2, sound='tube', up=(0, 0), seat=(0, 2.7, -0.6)),
    'hedgehog': dict(action='charge', shot='hedgehog_round', size=0.8, sound='tube', turn=0, up=(0, 0), tilt=48, volley='all'),
    'depth_charge_rack': dict(action='charge', shot='depth_charge', size=0.0, sound='drop', aim='back', turn=0, up=(0, 0), points=[(8, 6, 30)] * 4),
    'depth_charge_thrower': dict(action='charge', shot='depth_charge', size=1.0, sound='tube', turn=0, up=(0, 0), tilt=45, points=[(8, 14.5, -0.5)]),
    # ------------------------------------------------------------ modern aircraft
    'gun_pod': dict(action='gun', shot='tracer', size=0.8, sound='auto', **FIXED),
    'rocket_pod': dict(action='missile', shot='folding_fin_rocket', guide='none', size=0.7, sound='rocket', points=[(8, 8, -8)] * 19, shrink=0.6, **FIXED),
    'missile_rail': dict(action='missile', shot='aam', guide='air', size=0.9, sound='rocket', points=[(8, 4, 6)], hides=1, **HANGS),
    'quad_launcher': dict(action='missile', shot='laser_guided_light_missile', guide='point', size=0.8, sound='rocket', carries=True, **HANGS),
    'chin_turret': dict(action='gun', shot='tracer', size=0.7, sound='auto', kick=0.08, turn=110, up=(-60, 15)),
    'door_gun': dict(action='gun', shot='tracer', size=0.5, sound='mg', turn=70, up=(-60, 30), seat=(0, 0.6, -1.1), split=(range(4, 99), (8, 9.6, 12)), spin=(3, 8, 10.4)),
    'wingtip_missile_rail': dict(action='missile', shot='aam', guide='air', size=0.9, sound='rocket', **HANGS),
    'radar_missile_on_a_pylon': dict(action='missile', shot='radar_air_to_air_missile', guide='air', size=1.0, sound='rocket', **HANGS),
    'two_short_range_missiles_on_a_twin_rail': dict(action='missile', shot='aam', guide='air', size=0.9, sound='rocket', **HANGS),
    'two_radar_missiles_on_a_twin_rack': dict(action='missile', shot='radar_air_to_air_missile', guide='air', size=1.0, sound='rocket', **HANGS),
    '500_lb_bomb_on_a_pylon': dict(action='bomb', shot='bomb', guide='none', sound='drop', aim='down', **HANGS),
    'three_500_lb_bombs_on_a_triple_rack': dict(action='bomb', shot='bomb', guide='none', sound='drop', aim='down', **HANGS),
    'six_500_lb_bombs_on_a_long_rack': dict(action='bomb', shot='bomb', guide='none', sound='drop', aim='down', **HANGS),
    '500_lb_laser_guided_bomb_on_a_pylon': dict(action='bomb', shot='laser_guided_bomb', guide='point', sound='drop', aim='down', **HANGS),
    '2_000_lb_satellite_guided_bomb_on_a_pylon': dict(action='bomb', shot='satellite_guided_bomb', guide='point', sound='drop', aim='down', **HANGS),
    'four_small_winged_bombs_on_a_smart_rack': dict(action='bomb', shot='small_winged_bomb', guide='point', sound='drop', aim='down', **HANGS),
    'cluster_bomb_on_a_pylon': dict(action='bomb', shot='bomb_cluster', guide='none', sound='drop', aim='down', scatters=True, **HANGS),
    'anti_ship_missile_on_a_pylon': dict(action='missile', shot='missile', guide='sea', size=1.4, sound='rocket', **HANGS),
    'anti_radar_missile_on_a_pylon': dict(action='missile', shot='anti_radar_missile', guide='point', size=1.2, sound='rocket', **HANGS),
    'cruise_missile_on_a_heavy_pylon': dict(action='missile', shot='stealth_cruise_missile', guide='cruise', size=1.3, sound='rocket', **HANGS),
    'three_tv_guided_missiles_on_a_launcher': dict(action='missile', shot='tv_guided_missile', guide='point', size=1.0, sound='rocket', **HANGS),
    'three_light_missiles_on_a_launcher': dict(action='missile', shot='laser_guided_light_missile', guide='point', size=0.8, sound='rocket', **HANGS),
    'two_rocket_pods_on_one_pylon': dict(action='missile', shot='folding_fin_rocket', guide='none', size=0.7, sound='rocket', shrink=0.6, points=[(3, 8.6, -8), (13, 8.6, -8)] * 19, **FIXED),
    'light_torpedo_on_a_helicopter_pylon': dict(action='torpedo', shot='torpedo_light', guide='home', size=0.0, sound='drop', aim='down', **HANGS),
    'rotary_launcher_with_eight_missiles': dict(action='missile', shot='cruise_missile', guide='cruise', size=1.3, sound='rocket', **HANGS),
    'jamming_pod_on_a_pylon': dict(action='jam', shot='sam', size=0.5, sound='hum', turn=60, up=(-60, 60), points=[(8, 8.4, -23)]),
    # ------------------------------------------------------------ WW2 aircraft
    'wing_gun': dict(action='gun', shot='tracer', size=0.45, sound='mg', kick=0.04, **FIXED),
    'ball_turret': dict(action='gun', shot='tracer', size=0.45, sound='mg', kick=0.04, up=(-90, 10), volley='all'),
    'tail_turret': dict(action='gun', shot='tracer', size=0.45, sound='mg', kick=0.04, turn=60, up=(-45, 45), volley='all'),
    '500_lb_bomb_on_a_wing_rack_ww2': dict(action='bomb', shot='bomb', guide='none', sound='drop', aim='down', **HANGS),
    '1_000_lb_bomb_on_a_belly_rack_ww2': dict(action='bomb', shot='bomb', guide='none', sound='drop', aim='down', **HANGS),
    'four_small_bombs_in_a_row_ww2': dict(action='bomb', shot='bomb_small', guide='none', sound='drop', aim='down', **HANGS),
    'bomb_bay_rack_with_eight_bombs_ww2': dict(action='bomb', shot='bomb', guide='none', sound='drop', aim='down', **HANGS),
    'four_5in_rockets_under_a_wing_ww2': dict(action='missile', shot='rocket', guide='none', size=0.9, sound='rocket', **FIXED),
    'three_rocket_tubes_ww2': dict(action='missile', shot='rocket', guide='none', size=0.9, sound='rocket', points=[(5.4, 12.4, -16), (10.6, 12.4, -16), (8, 9.4, -16)], **FIXED),
    'big_aircraft_rocket_ww2': dict(action='missile', shot='heavy_aircraft_rocket_ww2', guide='none', size=1.3, sound='rocket', **FIXED),
    'aircraft_torpedo_on_its_crutch_ww2': dict(action='torpedo', shot='torpedo_aerial', guide='none', size=0.0, sound='drop', aim='down', **HANGS),
    'tank_busting_cannon_under_a_wing_ww2': dict(action='gun', shot='tank_shell', called='Armor-piercing shell', size=1.0, sound='gun', **FIXED),
    # ------------------------------------------------------------ tanks
    '120_mm_tank_gun': dict(action='gun', shot='tank_sabot', size=2.0, sound='gun', kick=0.6, turn=15, up=(-10, 20)),
    '125_mm_tank_gun': dict(action='gun', shot='tank_sabot', size=2.0, sound='gun', kick=0.6, turn=15, up=(-6, 15)),
    '155_mm_tank_howitzer': dict(action='gun', shot='tank_shell', called='155 mm shell', size=2.4, sound='heavy', kick=0.8, turn=15, up=(-3, 70), arc=58),
    'tank_autocannon': dict(action='gun', shot='tracer', size=0.7, sound='auto', kick=0.12, turn=15, up=(-10, 50)),
    'twin_35_mm_tank_guns': dict(action='gun', shot='tracer', size=0.8, sound='auto', kick=0.15, turn=15, up=(-10, 85), volley='all'),
    'roof_machine_gun': dict(action='gun', shot='tracer', size=0.45, sound='mg', kick=0.05, up=(-20, 65), seat=(0, 0.5, -1.0), split=(range(4, 99), (8, 9, 12))),
    '75_mm_tank_gun': dict(action='gun', shot='tank_shell', size=1.6, sound='gun', kick=0.45, turn=15, up=(-10, 25)),
    '88_mm_tank_gun': dict(action='gun', shot='tank_shell', size=1.9, sound='gun', kick=0.55, turn=15, up=(-8, 15)),
    # ------------------------------------------------------------ artillery: on the ground, on a truck or on a deck
    'modern_howitzer': dict(action='gun', shot='tank_shell', called='155 mm shell', size=2.4, sound='heavy', kick=0.7, up=(-3, 70), arc=58),
    'howitzer': dict(action='gun', shot='tank_shell', called='105 mm shell', size=1.9, sound='gun', kick=0.5, up=(-3, 65), arc=56),
    'heavy_mortar': dict(action='gun', shot='mortar_round', size=1.0, sound='tube', up=(40, 80), arc=68),
    'mortar': dict(action='gun', shot='mortar_round', size=0.7, sound='tube', up=(0, 0), arc=66, points=[(8, 21, 3)]),
    'rocket_artillery': dict(action='missile', shot='artillery_rocket', guide='none', size=1.8, sound='rocket', up=(0, 60), arc=50, volley='all', shrink=0.8),
    'six_tube_rocket_launcher': dict(action='missile', shot='rocket', called='Artillery rocket', guide='none', size=1.3, sound='rocket', up=(0, 60), arc=48, volley='all',
                                     points=[(8, 12, -10), (11.5, 10, -10), (11.5, 6, -10), (8, 4, -10), (4.5, 6, -10), (4.5, 10, -10)]),
}

# The shop's pages: where each sits in the window, its name, the weapon on its picture, and what is in it.
SHOP = [
    (1, 'Modern ship guns', '5in_gun', '5in_gun 57_mm_gun 76_mm_gun twin_130_mm_gun 155_mm_stealth_gun railgun 30_mm_gun 25_mm_deck_gun twin_50_machine_guns remote_machine_gun grenade_machine_gun'),
    (2, 'Close-in defense', 'ciws', 'ciws 30_mm_close_in_gun 30_mm_gatling 35_mm_anti_air_gun gun_and_missile_close_in_system missile_close_in_system laser microwave_weapon drone_jammer acoustic_hailer decoy_launcher turning_decoy_launcher'),
    (3, 'Air-defense missiles', 'point_defence_missiles', 'vertical_launcher_8_cells deck_edge_vertical_launcher eight_cell_missile_launcher point_defence_missiles twin_arm_launcher'),
    (4, 'Anti-ship and cruise missiles', 'anti_ship_missile_launcher', 'anti_ship_missile_launcher strike_missile_launcher armored_missile_box heavy_missile_tubes large_vertical_launcher drone_launcher ballistic_missile_hatch'),
    (5, 'Torpedoes and anti-submarine', 'triple_torpedo_tubes', 'triple_torpedo_tubes heavy_torpedo_tubes torpedo_door anti_submarine_rockets anti_submarine_rocket_box'),
    (10, 'WW2 ship guns', '16in_triple_turret', '16in_triple_turret 15in_twin_turret twin_turret twin_5in_38 casemate_gun submarine_deck_gun'),
    (11, 'WW2 anti-aircraft guns', 'quad_40_mm', 'quad_40_mm eight_barrel_pom_pom quad_20_mm triple_25_mm 20_mm_cannon'),
    (12, 'WW2 torpedoes and depth charges', 'depth_charge_rack', 'quintuple_torpedo_tubes hedgehog depth_charge_rack depth_charge_thrower'),
    (19, 'Aircraft guns and rocket pods', 'chin_turret', 'gun_pod chin_turret door_gun rocket_pod two_rocket_pods_on_one_pylon'),
    (20, 'Missiles under a wing', 'three_tv_guided_missiles_on_a_launcher', 'missile_rail wingtip_missile_rail two_short_range_missiles_on_a_twin_rail radar_missile_on_a_pylon two_radar_missiles_on_a_twin_rack quad_launcher three_light_missiles_on_a_launcher '
     'three_tv_guided_missiles_on_a_launcher anti_radar_missile_on_a_pylon anti_ship_missile_on_a_pylon cruise_missile_on_a_heavy_pylon rotary_launcher_with_eight_missiles light_torpedo_on_a_helicopter_pylon jamming_pod_on_a_pylon'),
    (21, 'Bombs under a wing', 'three_500_lb_bombs_on_a_triple_rack', '500_lb_bomb_on_a_pylon three_500_lb_bombs_on_a_triple_rack six_500_lb_bombs_on_a_long_rack 500_lb_laser_guided_bomb_on_a_pylon 2_000_lb_satellite_guided_bomb_on_a_pylon '
     'four_small_winged_bombs_on_a_smart_rack cluster_bomb_on_a_pylon'),
    (22, 'WW2 aircraft guns', 'ball_turret', 'wing_gun ball_turret tail_turret tank_busting_cannon_under_a_wing_ww2'),
    (23, 'WW2 bombs, rockets and torpedoes', 'four_5in_rockets_under_a_wing_ww2', '500_lb_bomb_on_a_wing_rack_ww2 1_000_lb_bomb_on_a_belly_rack_ww2 four_small_bombs_in_a_row_ww2 bomb_bay_rack_with_eight_bombs_ww2 four_5in_rockets_under_a_wing_ww2 '
     'three_rocket_tubes_ww2 big_aircraft_rocket_ww2 aircraft_torpedo_on_its_crutch_ww2'),
    (28, 'Tank guns', '120_mm_tank_gun', '120_mm_tank_gun 125_mm_tank_gun tank_autocannon twin_35_mm_tank_guns roof_machine_gun'),
    (29, 'WW2 tank guns', '88_mm_tank_gun', '75_mm_tank_gun 88_mm_tank_gun'),
    (30, 'Artillery', 'modern_howitzer', '155_mm_tank_howitzer modern_howitzer howitzer heavy_mortar mortar rocket_artillery six_tube_rocket_launcher'),
]
SPIN_STEPS = 4


def fronts(elements):
    """The middles of the barrels' front ends: everything that ends at (almost) the very front, gathered into groups."""
    front = min(e['from'][2] for e in elements)
    groups = []
    for e in elements:
        if e['from'][2] > front + 0.4 or 'rotation' in e and e['rotation']['axis'] != 'z':
            continue
        x0, y0, x1, y1 = e['from'][0], e['from'][1], e['to'][0], e['to'][1]
        for g in groups:
            if x0 < g[2] + 0.3 and x1 > g[0] - 0.3 and y0 < g[3] + 0.3 and y1 > g[1] - 0.3:
                g[:] = [min(g[0], x0), min(g[1], y0), max(g[2], x1), max(g[3], y1)]
                break
        else:
            groups.append([x0, y0, x1, y1])
    return [((g[0] + g[2]) / 2, (g[1] + g[3]) / 2, front) for g in sorted(groups, key=lambda g: (-g[1], g[0]))]


def middle(elements):
    lo = [min(e['from'][i] for e in elements) for i in range(3)]
    hi = [max(e['to'][i] for e in elements) for i in range(3)]
    return tuple((lo[i] + hi[i]) / 2 for i in range(3))


def leaned(point, degrees, about):
    """Where a point of a box ends up that was tipped back about x."""
    a = math.radians(degrees)
    y, z = point[1] - about[1], point[2] - about[2]
    return point[0], about[1] + math.cos(a) * y - math.sin(a) * z, about[2] + math.sin(a) * y + math.cos(a) * z


LEANS = {'strike_missile_launcher': (0, 5, 8), 'drone_launcher': (0, 4, 14), 'turning_decoy_launcher': (0, 8, 10)}


def piece(whole, elements):
    """A model file of some of another model's boxes, in the same place."""
    part = Model('state', whole.textures)
    part.elements = copy.deepcopy(elements)
    part.settle()
    data = {'textures': dict(whole.textures), 'elements': part.elements, 'display': {'gui': fit(part.elements)}}
    used = {f['texture'][1:] for e in elements for f in e['faces'].values()}
    data['textures'] = {k: v for k, v in data['textures'].items() if k in used}
    data['textures']['particle'] = next(iter(data['textures'].values()))
    return data


def spun(elements, count, x, y, step):
    """The thin barrels round (x, y), moved a part of the way to the next one."""
    angle = 2 * math.pi / count * step / SPIN_STEPS
    out = copy.deepcopy(elements)
    for e in out:
        cx, cy = (e['from'][0] + e['to'][0]) / 2, (e['from'][1] + e['to'][1]) / 2
        wide, long = max(e['to'][0] - e['from'][0], e['to'][1] - e['from'][1]), e['to'][2] - e['from'][2]
        far = math.hypot(cx - x, cy - y)
        if not 0.25 < far < 2.2 or wide > 1.6 or long < 6:
            continue
        nx, ny = x + math.cos(angle) * (cx - x) - math.sin(angle) * (cy - y), y + math.sin(angle) * (cx - x) + math.cos(angle) * (cy - y)
        for k in ('from', 'to'):
            e[k] = [round(e[k][0] + nx - cx, 4), round(e[k][1] + ny - cy, 4), e[k][2]]
        if 'rotation' in e:
            e['rotation']['origin'] = [round(e['rotation']['origin'][0] + nx - cx, 4), round(e['rotation']['origin'][1] + ny - cy, 4), e['rotation']['origin'][2]]
    return out


def build(models, sizes, listed):
    """models: {id: finished Model}, sizes: models.json's entries, listed: the catalogue's models.

    Returns what the plugin reads, and {path under items/: model file} for the extra models."""
    out, extra = {}, {}
    munitions = {m['parts'][0]['model']: mid for mid, m in listed.items() if m['parts'] and m['parts'][0]['model'].startswith('munition/')}
    for wid, w in WEAPONS.items():
        entry = listed[wid]
        last = 0 if w.get('hides') else len(entry['parts']) - 1
        parts = [models[p['model']] for p in entry['parts']]
        frame, info = parts[last], sizes[NS + entry['parts'][last]['model']]

        def local(point, pivot=None, scale=info['scale'], own=info['pivot']):
            p = [(point[i] - (pivot or own)[i]) * scale[i] / 16 for i in range(3)]
            return r4([-p[0], p[1], -p[2]])
        stores = [frame.elements[a:b] for a, b in frame.stores]
        given = w.get('points')
        hinge = None
        if given and wid in LEANS:
            given = [leaned(p, w['tilt'], LEANS[wid]) for p in given]
        elif not given and stores:
            given = [middle(s) for s in stores]
        elif not given and [k for k in frame.attach if k[:4] in ('tube', 'cell', 'rail', 'miss')]:
            given = [p for _, p in sorted(frame.attach.items(), key=lambda kv: (len(kv[0]), kv[0]))]
        elif not given:
            given = fronts(frame.elements)
        if 'split' in w:
            which, hinge = w['split']
            gun = [e for i, e in enumerate(frame.elements) if i in which]
            extra[f'state/{wid}_mount'] = piece(frame, [e for i, e in enumerate(frame.elements) if i not in which])
            extra[f'state/{wid}_gun'] = piece(frame, gun)
        if 'spin' in w:                                               # a gatling fires from its middle, whichever barrel is up
            given = [(w['spin'][1], w['spin'][2], given[0][2])]
        mount = sizes[NS + entry['parts'][0]['model']]
        lo, hi = ([(mount['bounds'][k][i] - mount['pivot'][i]) * mount['scale'][i] / 16 for i in range(3)] for k in (0, 1))
        data = {'action': w['action'], 'shot': next(m for m in listed if m == w['shot'] or listed[m]['parts'] and listed[m]['parts'][0]['model'] == 'munition/' + w['shot']),
                'points': [local(p, hinge) for p in given], 'size': w.get('size', 0), 'sound': w['sound'],
                'turn': w.get('turn', 180), 'up': list(w['up']), 'body': r4([(lo[0] + hi[0]) / -2, lo[1], (lo[2] + hi[2]) / -2, hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]])}
        turns, one = data['turn'] > 0 or list(w['up']) != [0, 0], last == 0
        # What moves when it aims: the barrel on its mount, the whole thing, only from side to side, or nothing (racks, pods, deck cells)
        data['moves'] = 'none' if not turns or w.get('hides') or one and hinge is None and entry['sits'] == 'hang' else \
            'barrel' if not one or hinge else 'whole' if entry['sits'] == 'wall' and wid != 'casemate_gun' else 'turns'
        for k in ('guide', 'aim', 'volley', 'kick', 'tilt', 'shrink', 'hatch', 'scatters', 'called', 'strike', 'arc'):
            if k in w:
                data[k] = w[k]
        if 'drops' in w:
            data['drops'] = munitions['munition/' + w['drops']]
        if w.get('seat') == TOP:
            data['seat'] = r4([0, max(hi[1], entry['parts'][last]['at'][1] + 0.6) + 0.25, 0])
        elif 'seat' in w:
            data['seat'] = list(w['seat'])
        if hinge:
            data['split'] = {'mount': f'state/{wid}_mount', 'gun': f'state/{wid}_gun', 'at': local(hinge), 'middle': local((8, 8, 8), hinge)}
        if w.get('hides'):
            data['states'] = ['']
            data['state_part'] = 1
        elif stores:
            keep = [i for i in range(len(frame.elements)) if not any(a <= i < b for a, b in frame.stores)]
            data['states'] = []
            for left in range(len(stores)):
                kept = [frame.elements[i] for i in range(len(frame.elements)) if i in keep or any(a <= i < b for a, b in frame.stores[:left])]
                path = f'state/{wid}_{left}'
                extra[path] = piece(frame, kept)
                data['states'].append(path)
            data['state_part'] = last
            data['points'].reverse()                                  # the last one listed goes first
        if w.get('carries'):
            data['carries'] = [local(p) for _, p in sorted(frame.attach.items())]
        if 'spin' in w:
            count, x, y = w['spin']
            base = [e for i, e in enumerate(frame.elements) if 'split' not in w or i in w['split'][0]]
            data['spin'] = []
            for step in range(1, SPIN_STEPS):
                path = f'state/{wid}_spin_{step}'
                extra[path] = piece(frame, spun(base, count, x, y, step))
                data['spin'].append(path)
        out[wid] = data
    shown = [i for _, _, _, ids in SHOP for i in ids.split()]
    assert sorted(shown) == sorted(WEAPONS), set(shown) ^ set(WEAPONS)
    pages = [{'slot': slot, 'name': name, 'icon': listed[icon]['icon'], 'models': ids.split()} for slot, name, icon, ids in SHOP]
    about = 'Written by tools/generate.py in the Combined-Arms-Pack repository. Do not edit by hand. Damage, weight and cost are in the plugin\'s weapons.yml.'
    return {'about': about, 'groups': pages, 'models': out}, extra
