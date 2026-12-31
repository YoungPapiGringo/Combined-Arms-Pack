"""Real sizes. One block is one metre, so every model is scaled to the size of the real thing.

H, W and L are the height, width and length in metres of the whole model. A part that elevates on a mount names the
mount in `on`: it gets as thick as the mount grew, and its own length.
"""

SIZES = {
    # modern ship weapons
    'naval/gun_5in_mount': dict(H=2.9),                                # Mk 45
    'naval/gun_5in_barrel': dict(on='naval/gun_5in_mount', L=7.0),
    'naval/gun_76mm_mount': dict(H=2.3),                               # OTO 76/62
    'naval/gun_76mm_barrel': dict(on='naval/gun_76mm_mount', L=4.7),
    'naval/ciws_mount': dict(H=4.7),                                   # Phalanx
    'naval/ciws_barrels': dict(on='naval/ciws_mount', L=4.0),
    'naval/gatling_30mm_mount': dict(H=1.85),                          # AK-630
    'naval/gatling_30mm_barrels': dict(on='naval/gatling_30mm_mount', L=2.3),
    'naval/gun_30mm_mount': dict(H=2.2),
    'naval/gun_30mm_barrel': dict(on='naval/gun_30mm_mount', L=3.4),
    'naval/railgun_mount': dict(L=6.2),
    'naval/railgun_barrel': dict(on='naval/railgun_mount', L=10.0),
    'naval/laser_mount': dict(H=2.6),
    'naval/laser_head': dict(on='naval/laser_mount'),
    'naval/sam_launcher_mount': dict(H=2.3),                           # RAM, about 3.4 m with its box
    'naval/sam_launcher_box': dict(on='naval/sam_launcher_mount', L=3.2),
    'naval/twin_arm_mount': dict(H=2.4),
    'naval/twin_arm_rails': dict(on='naval/twin_arm_mount', L=4.4),
    'naval/ssm_launcher': dict(L=4.8),                                 # Harpoon canisters
    'naval/heavy_ssm_tubes': dict(L=11.5),                             # P-500 class
    'naval/torpedo_tubes_triple': dict(L=3.4),                         # Mk 32
    'naval/asw_rocket_mount': dict(H=1.8),                             # RBU-6000
    'naval/asw_rocket_launcher': dict(on='naval/asw_rocket_mount', L=2.4),
    'naval/decoy_launcher': dict(H=1.4),                               # Mk 36
    'naval/vls_8cell': dict(L=3.9),                                    # Mk 41 module
    'naval/vls_hatch': dict(on='naval/vls_8cell'),
    # WW2 ship weapons
    'naval/triple_turret_16in': dict(W=11.6),                          # Iowa class
    'naval/triple_turret_16in_barrels': dict(on='naval/triple_turret_16in', L=16.0),
    'naval/twin_turret_15in': dict(W=9.6),
    'naval/twin_turret_15in_barrels': dict(on='naval/twin_turret_15in', L=14.5),
    'naval/twin_turret_ww2': dict(W=6.0),                              # cruiser 8-inch
    'naval/twin_turret_ww2_barrels': dict(on='naval/twin_turret_ww2', L=8.6),
    'naval/gun_5in38_twin': dict(H=3.1),
    'naval/gun_5in38_twin_barrels': dict(on='naval/gun_5in38_twin', L=4.8),
    'naval/casemate_gun': dict(H=2.4),
    'naval/aa_40mm_quad_mount': dict(W=3.6),                           # Bofors
    'naval/aa_40mm_quad_barrels': dict(on='naval/aa_40mm_quad_mount', L=4.0),
    'naval/pom_pom_mount': dict(W=3.9),
    'naval/pom_pom_barrels': dict(on='naval/pom_pom_mount', L=3.3),
    'naval/aa_20mm_mount': dict(H=1.9),                                # Oerlikon
    'naval/aa_20mm_barrel': dict(on='naval/aa_20mm_mount', L=2.5),
    'naval/aa_20mm_quad_mount': dict(H=1.9),
    'naval/aa_20mm_quad_barrels': dict(on='naval/aa_20mm_quad_mount', L=2.8),
    'naval/aa_25mm_triple_mount': dict(H=1.4),
    'naval/aa_25mm_triple_barrels': dict(on='naval/aa_25mm_triple_mount', L=2.6),
    'naval/torpedo_tubes_quint': dict(L=7.8),
    'naval/hedgehog': dict(W=2.0),
    'naval/depth_charge_rack': dict(L=4.2),
    'naval/catapult': dict(W=2.4, L=19.0),
    # submarine and deck gear
    'naval/deck_gun_mount': dict(H=1.4),
    'naval/deck_gun_barrel': dict(on='naval/deck_gun_mount', L=4.0),
    'submarine/periscope': dict(H=4.4),
    'submarine/snorkel': dict(H=4.2),
    'submarine/sensor_mast': dict(H=4.2),
    'naval/searchlight_mount': dict(H=1.9),
    'naval/searchlight_lamp': dict(on='naval/searchlight_mount'),
    'naval/rhib': dict(L=7.2),
    'naval/lifeboat': dict(L=8.2),
    'naval/crane_mount': dict(H=4.8),
    'naval/crane_jib': dict(on='naval/crane_mount', L=12.0),
    'naval/anchor': dict(H=2.2),
    # sensors
    'sensor/radar_base': dict(H=1.0),
    'sensor/radar_air_search': dict(W=7.3),                            # SPS-49
    'sensor/radar_navigation': dict(W=2.5),
    'sensor/radar_phased_array': dict(W=3.7),                          # SPY-1
    'sensor/radar_ww2': dict(H=5.0),                                   # SK "bedspring"
    'sensor/gun_director_ww2': dict(W=4.6),                            # Mk 37
    'sensor/fire_control_modern': dict(H=3.2),                         # SPG-62
    'sensor/radar_long_range': dict(W=8.2),
    'sensor/camera_turret': dict(H=0.55),
    'sensor/radar_trailer': dict(H=5.2),
    # aircraft
    'aircraft/main_rotor': dict(factor=1.12),                          # 16.4 m across, SH-60
    'aircraft/tail_rotor': dict(H=3.35),
    'aircraft/propeller_three_blade': dict(factor=0.83),               # 3.8 m across
    'aircraft/drop_tank': dict(W=0.85, L=5.0),
    'aircraft/targeting_pod': dict(W=0.33, L=2.4),
    'aircraft/gun_pod': dict(W=0.55, L=3.6),
    'aircraft/bomb_rack': dict(L=1.9),
    'aircraft/quad_launcher': dict(L=1.6),
    'aircraft/tail_turret': dict(W=1.5),
    'aircraft/tail_turret_guns': dict(on='aircraft/tail_turret', L=1.9),
    'aircraft/ball_turret': dict(W=1.35),
    'aircraft/ball_turret_guns': dict(on='aircraft/ball_turret', L=1.9),
    'aircraft/chin_turret': dict(W=0.9),
    'aircraft/chin_gun': dict(L=1.9),
    # tank turrets and base weapons
    'tank/turret_modern': dict(W=3.65),                                # M1
    'tank/gun_modern': dict(on='tank/turret_modern', L=5.7),
    'tank/turret_dome': dict(W=2.9),                                   # T-72
    'tank/gun_125mm': dict(on='tank/turret_dome', L=5.8),
    'tank/turret': dict(W=2.5),                                        # M4
    'tank/gun': dict(on='tank/turret', L=4.2),
    'tank/turret_heavy_ww2': dict(W=2.8),                              # Tiger
    'tank/gun_88mm': dict(on='tank/turret_heavy_ww2', L=5.4),
    'tank/turret_ifv': dict(W=2.2),
    'tank/autocannon': dict(on='tank/turret_ifv', L=3.0),
    'tank/turret_aa': dict(W=2.5),                                     # Gepard
    'tank/aa_guns': dict(on='tank/turret_aa', L=4.4),
    'tank/turret_howitzer': dict(W=3.4),
    'tank/gun_155mm': dict(on='tank/turret_howitzer', L=7.4),
    'base/flak_mount': dict(H=2.3),
    'base/flak_barrel': dict(on='base/flak_mount', L=5.3),
    'base/quad_50_mount': dict(H=1.6),
    'base/quad_50_guns': dict(on='base/quad_50_mount', L=2.1),
    'base/howitzer_carriage': dict(H=1.85),
    'base/howitzer_barrel': dict(on='base/howitzer_carriage', L=4.6),
    'base/coastal_gun_mount': dict(H=3.4),
    'base/coastal_gun_barrel': dict(on='base/coastal_gun_mount', L=11.5),
    'base/sam_battery_mount': dict(factor=1.35),                       # Patriot
    'base/sam_battery_launcher': dict(on='base/sam_battery_mount', L=6.0),
    'base/atgm_launcher': dict(H=1.25),
    'base/bunker_gun': dict(W=2.6),
    # munitions
    'munition/shell_heavy': dict(L=1.85),                              # 16-inch
    'munition/missile': dict(L=4.7),                                   # Harpoon
    'munition/atgm': dict(L=1.4),
    'munition/aam': dict(L=3.0),                                       # Sidewinder
    'munition/missile_heavy': dict(L=10.0),                            # P-700
    'munition/cruise_missile': dict(L=5.6),                            # Tomahawk
    'munition/torpedo_light': dict(L=2.7),                             # Mk 54
    'munition/hedgehog_round': dict(L=1.15),
    'munition/depth_charge': dict(H=0.72),
    'munition/bomb_small': dict(L=1.0),
    'munition/bomb_heavy': dict(L=6.0),                                # Tallboy
    'munition/bomb_cluster': dict(L=2.3),
    'munition/drone_attack': dict(L=3.5),                              # Shahed-136
    'munition/drone_recon': dict(W=14.0),                              # Predator
    'munition/mortar_round': dict(L=0.55),
    'munition/tank_sabot': dict(L=1.2),
    'munition/sonobuoy': dict(H=0.92),
    'munition/land_mine': dict(W=0.38),
}


def _grown(info, key, metres):
    axis = 'WHL'.index(key)
    lo, hi = info['bounds']
    return metres / ((hi[axis] - lo[axis]) * info['scale'][axis] / 16.0)


def apply(models):
    """Rescales the entries of models.json. models: {'combinedarms:<path>': entry}."""
    known = {k.split(':', 1)[1] for k in models}
    unknown = set(SIZES) - known
    assert not unknown, f'sizes for models that do not exist: {unknown}'
    thick = {}
    for path, size in SIZES.items():                                  # mounts come before what sits on them
        info = models['combinedarms:' + path]
        if 'factor' in size:
            across = along = size['factor']
        elif 'on' in size:
            across = thick[size['on']]
            along = _grown(info, 'L', size['L']) if 'L' in size else across
        else:
            key = next(k for k in 'HWL' if k in size)
            across = along = _grown(info, key, size[key])
            if key != 'L' and 'L' in size:
                along = _grown(info, 'L', size['L'])
        thick[path] = across
        s = info['scale']
        info['scale'] = [round(s[0] * across, 3), round(s[1] * across, 3), round(s[2] * along, 3)]
