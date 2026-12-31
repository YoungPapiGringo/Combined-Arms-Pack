"""More base weapons and base radars."""
from spec import model

W, R = 'base_weapons_more', 'base_radars'
TRAILER = '''b 0 5 -14 16 7.4 28 ol; xx 3 14.8 3.1 -2.4 0.4 ty front=wo; xx 3 21.8 3.1 -2.4 0.4 ty front=wo
b 7 5.4 -20 9 7 -14 md; bb 0.4 0 -11 2 5 -9 md; bb 0 0 -12 2.6 0.8 -8 md; bb 0.4 0 26 2 5 27.6 md; '''


def build():
    out = []

    def gun(name, label, notes, spec, size, second=None, key=None, up=0):
        model(out, 'base/' + name, notes, spec, size, (W, label, 'base/' + second if second else None, key, up))

    def part(name, on, notes, spec, pivot, folder='base/', **size):
        model(out, folder + name, notes, spec, dict(on=folder + on, **size), pivot=pivot)

    def radar(name, label, notes, spec, size, second=None, key=None, up=0):
        model(out, 'sensor/' + name, notes, spec, size, (R, label, 'sensor/' + second if second else None, key, up))

    # ------------------------------------------------------------ air defence
    gun('interceptor_launcher', 'Interceptor battery', 'Trailer launcher with four packs of slim interceptor missiles.', TRAILER + '''y 8 14 6 7.4 9 md; b 1 9 8 15 13 24 oh; at box 8 12 22''',
        dict(L=9.0), 'interceptor_box', 'box', 38)
    part('interceptor_box', 'interceptor_launcher', 'The four packs.', '''
        bb 0 4 -14 7.8 11.8 26 tp; bb 0 12.2 -14 7.8 20 26 tp; bb -0.3 3.8 -15 8 20.2 -14 ol; bb 0.4 4.4 -15.1 7.4 11.4 -15 tube_cover; p north; bb 0.4 12.6 -15.1 7.4 19.6 -15 tube_cover; p north
        b -0.4 3.6 0 16.4 20.4 1.4 ol; b -0.4 3.6 16 16.4 20.4 17.4 ol''', (8, 8, 24), L=6.6)
    gun('ciws_trailer', 'Land close-in gun', 'Close-in gun on a trailer that shoots down rockets and mortar rounds.', TRAILER + '''b 1 7.4 16 15 15 27 oh; y 8 2 7.4 7.4 9.4 ol; b 3 9.4 -2 13 14 7 oh; bb 2.6 13 -0.4 4.4 23 5.6 ol; b 4.4 14 2.6 11.6 20 7 md
        y 8 2.6 4.3 23 32 wh; dome 8 2.6 4.3 32 4 wh; b 4.6 21.6 -1 11.4 23.4 6 ol; at barrels 8 17.4 1.6''', dict(L=7.6), 'ciws_trailer_barrels', 'barrels', 20)
    part('ciws_trailer_barrels', 'ciws_trailer', 'Six 20 mm barrels.', '''
        b 6 6.2 9 10 10 20 md; z 8 5 2.4 13 21 oh; z 8 8 0.55 -8 9 br; zz 6.9 8.7 0.45 -8 9 br; zz 6.9 7.3 0.45 -8 9 br; z 8 8 1.8 -7 -6 md front=bo; z 8 8 1.8 0 1 md; z 8 8 1.8 7 8 md''', (8, 8, 16), L=2.9)
    gun('sam_vertical', 'Vertical missile battery', 'Long-range missiles in four upright tubes that launch straight up.', TRAILER + '''b 1 7.4 -12 15 14 -2 oh; b 1 7.4 16 15 10 26 md
        yy 4 18 3.6 8 46 ol; yy 4 25.4 3.6 8 46 ol; yy 4 18 3.8 44.6 46.4 md; yy 4 25.4 3.8 44.6 46.4 md; b 0 22 14.4 16 24 29 md; b 0 36 14.4 16 38 29 md; b 6.6 10 13 9.4 34 15 md''', dict(L=8.0))
    gun('sam_short_range', 'Short-range missile box', 'Vertical boxes of small fast missiles, for guarding a base.', '''
        b -2 0 -2 18 2 18 md; bb -1 2 -1 7.6 28 7.6 oh; bb -1 2 8.4 7.6 28 17 oh; bb -1.2 26 -1.2 7.8 29 7.8 ol; bb -1.2 26 8.2 7.8 29 17.2 ol
        bb -0.6 29 -0.6 7.2 29.2 7.2 hazard_part; bb -0.6 29 8.8 7.2 29.2 16.6 hazard_part; bb -1.3 10 1 -1 16 6 yl; b 2 4 -1.6 6 9 -1 md''', dict(H=3.2))
    gun('manpads_post', 'Shoulder missile post', 'Twin shoulder-type anti-air missiles on a tripod with a seat.', '''
        tripod 8 7 8 58 1.4 md; y 8 8 1.4 0 13 ol; b 7.2 6 8 8.8 7.6 16 md; b 5 13 6 11 15 10 ol; bb 2 14 7 5 15 9 md; at tubes 8 17 8; b 5 6 13 11 7 18 leather; ''', dict(H=1.6), 'manpads_tubes', 'tubes', 22)
    part('manpads_tubes', 'manpads_post', 'Two missile tubes and the sight.', '''
        zz 4 8 1.3 -14 16 np; zz 4 8 1.6 -15 -12.6 md front=cv; zz 4 8 1.6 14 16.4 md; b 3 7 2 13 8.6 6 md; b 6.4 9 2 9.6 12 7 md north=lens; bb 5.4 3.6 6 6.6 7 7.4 grip''', (8, 8, 8), L=1.7)
    gun('laser_station', 'Laser defence station', 'Containerised laser that burns down drones.', '''
        b -4 0 -8 20 1.4 28 md; b -4 1.4 -8 20 18 28 tp east=th west=th; bb -4.2 1.4 -8.2 -3 18 -7 tp; bb -4.2 1.4 27 -3 18 28.2 tp; y 8 4 7 18 20 md; b 2.4 20 -1 13.6 27 9 th; y 8 4 4.6 27 28 md
        bb 0.6 20 0 2.6 31 8 tp; z 8 28.6 4.6 -5 10 th front=lens; z 8 28.6 5 -5.6 -3.6 md front=lens; b 6 18 18 16 23 26 fan_part; bb -4.3 6 4 -4 14 16 fan_part''', dict(L=6.1))
    # ------------------------------------------------------------ missiles and rockets
    gun('ballistic_launcher', 'Ballistic missile launcher', 'Truck-bed launcher that raises one long missile.', TRAILER + '''b 0 7.4 -14 16 10 28 ol; bb 0 7.4 22 3 16 27 ol; at arm 8 13 25''', dict(L=9.4), 'ballistic_launcher_arm', 'arm', 62)
    part('ballistic_launcher_arm', 'ballistic_launcher', 'Raising arm with its missile.', '''
        b 5 3 -12 11 5 28 md; bb 3 4 -10 5 6 -8 md; bb 3 4 6 5 6 8 md; bb 3 4 22 5 6 24 md; z 8 9 3.6 -6 26 tp; nose 8 9 3.6 -15.6 -6 tp 6; z 8 9 3.8 8 8.8 bk; z 8 9 2.6 26 28 ex; fins 8 9 3 7 21 26 ol x''', (8, 5, 25), L=8.6)
    gun('coastal_missile_launcher', 'Coastal missile launcher', 'Anti-ship missiles on a trailer behind the beach.', TRAILER + '''b 1 7.4 -13 15 14 -4 oh; y 8 14 6 7.4 9 md; b 2 9 6 14 12 24 ol; at tubes 8 13 22''', dict(L=8.4), 'coastal_missile_tubes', 'tubes', 24)
    part('coastal_missile_tubes', 'coastal_missile_launcher', 'Four launch canisters.', '''
        bb 0.4 4 -14 7.6 11 28 oh; bb 0.4 11.6 -14 7.6 18.6 28 oh; bb 0.2 3.8 -15 7.8 18.8 -14 ol; bb 0.8 4.4 -15.1 7.2 10.6 -15 cv; p north; bb 0.8 12 -15.1 7.2 18.2 -15 cv; p north; b 0 3.6 -4 16 19 -2.6 md; b 0 3.6 16 16 19 17.4 md''', (8, 6, 24), L=6.4)
    gun('rocket_launcher_ww2', 'Six-tube rocket launcher', 'WW2 towed rocket launcher with six barrels in a ring.', '''
        xx 4.5 10.5 4.5 -3.2 -0.6 ty front=wheel_gray;  bb 3 1 14 5 3 32 pp @y,-14,4,2,14; x 4.5 10.5 1 -1 17 md; b 5 4 8 11 9 13 pp; at tubes 8 11 10''', dict(L=2.6), 'rocket_launcher_ww2_tubes', 'tubes', 28)
    part('rocket_launcher_ww2_tubes', 'rocket_launcher_ww2', 'The ring of six tubes.', '''
        z 8 12 1.8 -10 14 pp front=bo; z 8 4 1.8 -10 14 pp front=bo; zz 4.5 10 1.8 -10 14 pp front=bo; zz 4.5 6 1.8 -10 14 pp front=bo; z 8 8 4.6 -6 -4.6 md; z 8 8 4.6 8 9.4 md''', (8, 8, 6), L=1.5)
    gun('silo', 'Missile silo', 'Armoured doors over a buried missile, half open.', '''
        b -14 0 -14 30 1.6 30 concrete_part; ringy 8 8 15 1.6 3 3 hazard_part; y 8 8 12.4 1.6 1.8 bo; y 8 8 4.4 1.7 7 tp; dome 8 8 4.4 7 6 tp; b -14 3 -5 -3 6 21 md; b 19 3 -5 30 6 21 md; bb -14 6 -4 -4 6.6 20 hazard_part
        bb -14 1.6 -8 -2 3 -6 md; bb -14 1.6 22 -2 3 24 md''', dict(W=8.0))
    # ------------------------------------------------------------ guns
    gun('howitzer_modern_carriage', 'Modern howitzer', 'Lightweight towed 155 mm howitzer.', '''
        y 8 4 8 0 1.4 md; b 3 1.4 -2 13 6 10 ol; bb -1 0 -14 1.4 2 2 ol @y,-24,0,1,2; bb 1 0 12 4 2 32 ol @y,-10,3,1,12; xx 5.4 9 5.4 -5 -1.4 ty front=wo; bb 3 6 1 5 14 8 ol; at barrel 8 12.6 5''',
        dict(L=5.2), 'howitzer_modern_barrel', 'barrel', 28)
    part('howitzer_modern_barrel', 'howitzer_modern_carriage', 'Barrel, recoil cylinders and breech.', '''
        z 8 8 1.3 -13 20 np; z 8 8 2 -16 -13 md front=bo; z 8 8 1.8 8 22 np; b 5.8 5.8 22 10.2 10.2 27 md; zz 5 9.4 0.9 -2 21 md; zz 6 5.6 0.8 -6 18 ol''', (8, 8, 16), L=6.8)
    gun('mortar_heavy', 'Heavy mortar', '120 mm mortar with its big baseplate and two-legged stand.', '''
        y 8 16 7 0 1.4 md; y 8 16 1.8 1.4 3 md; bb 6.9 -3.6 1.8 8 14 2.9 md @z,-26,7.4,14,2.4; b 6.4 12.6 1.4 9.6 15 3.6 md; b 9.6 11 1.8 12 12.6 3.2 ol; at tube 8 2.4 16''', dict(H=1.05), 'mortar_heavy_tube', 'tube', 40)
    part('mortar_heavy_tube', 'mortar_heavy', 'The tube; it turns about its foot.', '''
        z 8 8 1.5 -14 16 np front=bo; z 8 8 1.8 -14.8 -12.8 md front=bo; z 8 8 1.8 14 16.4 md; z 8 8 1.75 -2 -0.6 md''', (8, 8, 16), L=1.9)
    gun('grenade_launcher_tripod', 'Grenade launcher post', 'Automatic grenade launcher on a tripod.', '''
        tripod 8 8 8 55 1.4 md; b 6 6.6 5 10 9 11 md; b 5.4 9 1 10.6 13 16 np; z 8 11 1.2 -8 1 br; z 8 11 1.4 -9 -7.4 br; b 10.6 8 4 15 13 10 ol; bb 5.4 10 16 6.6 13 17.6 grip''', dict(H=1.5))
    gun('machine_gun_tripod', 'Heavy machine gun post', '.50 calibre machine gun on a tripod.', '''
        tripod 8 8 8 58 1.4 md; b 6.6 6.6 6 9.4 9.4 10 md; b 6.4 9.4 0 9.6 13 16 md; z 8 11.4 0.6 -14 0 br; z 8 11.4 0.9 -6 0 md; b 9.6 8.4 4 14 12.6 9 ol; bb 5.6 10.4 16 6.8 13.4 18 grip''', dict(H=1.6))
    gun('recoilless_rifle', 'Recoilless rifle', '106 mm recoilless rifle on a tripod.', '''
        tripod 8 9 8 50 1.4 ol; b 6 8 6 10 12 11 ol; z 8 13.4 1.4 -15 18 np front=bo; z 8 13.4 2.4 18 27 md; z 8 13.4 1.8 27 29 md back=ns; z 8 16.6 0.7 0 12 md; b 10 13 8 12 17 11 md north=lens''', dict(L=3.4))
    gun('sentry_gun', 'Sentry gun', 'Automatic gun on a post that watches a gate.', '''
        b 2 0 2 14 1.4 14 md; y 8 8 2.4 1.4 14 ol; b 3 14 4 13 17 12 ol; b 4 17 3 12 23 14 oh; z 6.4 20 0.8 -9 3 br; z 6.4 20 1.2 -10.4 -8 br; b 9 18 2.6 11.4 21 3 lens; b 12 17 5 16 23 11 ol; b 9 23 6 11 25 8 yl; y 10 7 0.4 25 32 md''', dict(H=1.9))
    gun('searchlight_ww2', 'Anti-air searchlight', 'Big WW2 searchlight on wheels.', '''
        b -2 3 -2 18 5 18 pp; xx 3 0 3 -3.4 -1 ty front=wheel_gray; xx 3 16 3 -3.4 -1 ty front=wheel_gray; y 8 8 5 5 7 md; bb -2 7 6 0 19 10 pp; at lamp 8 17 8''', dict(H=2.4), 'searchlight_ww2_lamp', 'lamp', 35)
    part('searchlight_ww2_lamp', 'searchlight_ww2', 'The lamp; it shines in the dark.', '''
        z 8 8 7.6 0 12 pp; z 8 8 8 -1 1 md; z 8 8 7 -1.3 -1 lamp_warm; z 8 8 5 12 14 md; z 8 8 2 14 16 md; b 6 15 3 10 17 9 md; glow lamp_warm''', (8, 8, 7), H=1.9)
    # ------------------------------------------------------------ field gear
    gun('drone_catapult', 'Drone catapult', 'Rail that throws scouting drones into the air.', '''
        b 2 0 -4 14 1 26 md; bb 2 1 -3 3.6 14 -1.4 ol; bb 2 1 20 3.6 6 21.6 ol; b 6 5 -14 10 7 30 ol @x,16,8,5,22; bb 5 7 -14 6 7.8 30 ml @x,16,8,5,22; b 5.4 7.8 14 10.6 9.4 19 yl @x,16,8,5,22; b 4 1 6 12 6 14 oh''', dict(L=5.0))
    gun('barrage_balloon', 'Barrage balloon', 'Tethered balloon that keeps low-flying planes away.', '''
        z 8 30 7 0 22 al; nose 8 30 7 -8 0 al 5; boat 8 30 7 22 32 al 5; b 7.4 34 22 8.6 44 34 al; bb -1 25 22 5 26.2 33 al @z,-24,5,25.6,27; b 7.7 1 7.7 8.3 23.4 8.3 rope; b 3 0 3 13 3 13 md; x 3 8 2.4 4 12 rope; bb 7 22 0 7.3 24 1 md''', dict(L=9.6))
    # ------------------------------------------------------------ radars
    radar('radar_aesa_truck', 'Air-defence radar', 'Folding flat-panel radar on a trailer.', TRAILER + '''b 1 7.4 -12 15 16 0 oh; y 8 14 6 7.4 10 md; at panel 8 12 14''', dict(L=9.0), 'radar_aesa_panel', 'panel', 0)
    part('radar_aesa_panel', 'radar_aesa_truck', 'The panel; turn it to search.', '''
        b -4 6 5 20 30 8 ol north=af @x,-12,8,6,6.5; b -3 7 8 19 29 10 oh @x,-12,8,6,6.5; b 4 0 5 12 8 11 ol; bb 2 2 10 4 20 11.6 md @x,-24,3,2,11; b 0 30 5.4 16 31 7.6 md @x,-12,8,6,6.5''', (8, 0, 8), 'sensor/', H=4.2)
    radar('radar_wall', 'Early-warning array', 'Huge flat radar on a tower that never needs to turn.', '''
        b -14 0 -4 30 2 30 concrete_part; b -12 2 1.2 28 9 28 dm; b -12 9 3.8 28 16 28 dm; b -12 16 6.4 28 23 28 dm; b -12 23 9 28 30 28 dm; b -12 30 11.6 28 37 28 dm; b -12 37 14.2 28 44 28 dm
        b -12 2 -1.4 28 47 1.2 gp @x,20,8,2,0; b -9 5 -1.8 25 44 -1.4 af @x,20,8,2,0; p north; b -12 44 15 28 45.6 28.4 gp; b 4 2 28 12 12 29 md; bb -8 26 27.9 0 34 28.4 fan_part; y 20 22 0.6 45 53 rd''', dict(H=12.0))
    radar('radar_mast', 'Low-flyer radar', 'Radar on a tall mast that sees missiles skimming the ground.', TRAILER + '''b 1 7.4 -12 15 15 -2 oh; b 4 7.4 11 12 46 19 lt; bb 3.6 7.4 10.6 4.6 47 11.6 ol; bb 3.6 7.4 18.4 4.6 47 19.4 ol; b 3.8 19.6 10.8 12.2 20.4 19.2 ol; b 3.8 32.6 10.8 12.2 33.4 19.2 ol; b 3 46 10 13 48 20 md; at head 8 48 15''', dict(H=10.0), 'radar_mast_head', 'head', 0)
    part('radar_mast_head', 'radar_mast', 'The turning head.', '''
        b 6 0 6 10 4 10 md; b -6 3 6 22 13 9 ol north=ad south=oh @x,10,8,3,8; b -5 13 6.4 21 14 8.4 md @x,10,8,3,8; b -2 4 9 18 11 11 ol @x,10,8,3,8''', (8, 0, 8), 'sensor/', W=4.4)
    radar('radar_tracking_dish', 'Missile tracking dish', 'Large dish that follows one target closely.', '''
        y 8 8 11 0 2 concrete_part; y 8 8 7 2 9 dm; y 8 8 8 9 11 gp; bb -1 11 4 2.4 27 12 gp; b 2.4 11 5 13.6 15 11 md; at dish 8 23 8''', dict(H=6.2), 'radar_tracking_dish_head', 'dish', 22)
    part('radar_tracking_dish_head', 'radar_tracking_dish', 'The dish and its feed horn.', '''
        z 8 8 12 0 1.6 dm front=mm; z 8 8 9 1.6 3.6 dm; z 8 8 5.6 3.6 6 dm; b 4 4 6 12 12 12 gp; ring 8 8 12.6 -2.6 0.4 1.2 dm; z 8 8 1.4 -11 -8 md; b 7.6 8.4 -9 8.4 9.2 0.4 ml @x,24,8,8.8,-9; bb 1.6 7.6 -8.6 2.4 8.4 0.4 ml @y,-26,2,8,0.4''', (8, 8, 7), 'sensor/', W=5.0)
    radar('radar_height_finder', 'Height-finding radar', 'Tall nodding dish that measures how high a plane flies.', '''
        y 8 8 8 0 2 concrete_part; y 8 8 6 2 8 dm; b 2 8 3 14 11 13 gp; bb 1 11 6 3.4 22 11 gp; at dish 8 20 8''', dict(H=4.6), 'radar_height_finder_dish', 'dish', 8)
    part('radar_height_finder_dish', 'radar_height_finder', 'The nodding dish.', '''
        b 4 -14 4 12 30 5 mm; p north; bb 3.4 -14 2.6 4.4 30 5.4 gp; b 3.4 29.4 2.6 12.6 30.6 5.4 gp; b 3.4 -14.6 2.6 12.6 -13.4 5.4 gp; b 6 0 5 10 16 9 gp; b 7.4 7.4 -8 8.6 8.6 4 ml; b 6.8 6.8 -10 9.2 9.2 -8 md; bb 6 -8 5 7 24 7 gp''', (8, 8, 8), 'sensor/', H=6.0)
    radar('radar_wurzburg', 'WW2 giant dish radar', 'Lattice dish that guided flak and night fighters.', '''
        y 8 8 9 0 2 concrete_part; y 8 8 6 2 10 pp; b 2 10 3 14 18 14 pp; bb 0 14 6 2 24 11 pp; b 5 11 14 11 17 18 pp; at dish 8 22 7''', dict(H=5.6), 'radar_wurzburg_dish', 'dish', 18)
    part('radar_wurzburg_dish', 'radar_wurzburg', 'The dish.', '''
        z 8 8 13 0 1 lt front=mm; ring 8 8 13.6 -2 0.6 1.2 pp; b -4 7.4 1 20 8.6 3 pp; b 7.4 -4 1 8.6 20 3 pp; z 8 8 4 1 5 pp; z 8 8 0.7 -11 0 md; bb 4 7.4 -11 8 8.6 -10 md''', (8, 8, 4), 'sensor/', W=7.0)
    radar('radar_freya', 'WW2 early-warning radar', 'Tall frame of dipoles on a turning cabin.', '''
        y 8 8 8 0 2 md; b 1 2 2 15 12 14 pp; b 3 12 5 13 16 11 pp; b -1 16 3 17 28 4 dipoles @x,9,8,15,7; p north; b -1 30 3 17 42 4 dipoles @x,9,8,15,7; p north; bb -2 14 3.6 -0.8 44 6 pp @x,9,8,15,7; b -2 28.4 3.6 18 29.6 6 pp @x,9,8,15,7; b -2 43 3.6 18 44.2 6 pp @x,9,8,15,7; b -2 14 3.6 18 15.2 6 pp @x,9,8,15,7; bb 1 15 12 2.4 31 13.2 pp @x,-10,1.7,15,12.6''', dict(H=7.6))
    radar('radar_yagi', 'Long-wave radar', 'Rows of long aerials that can spot stealthy aircraft.', '''
        b 2 0 2 14 2 14 md; y 8 8 2 2 22 ol; b -14 22 7 30 24 9 ol; b -14 32 7 30 34 9 ol; b 7 22 7 9 36 9 ol
        bb -12 22.4 -8 -11.4 23.4 16 ml; bb -6 22.4 -8 -5.4 23.4 16 ml; bb 0 22.4 -8 0.6 23.4 16 ml; bb 6 22.4 -8 6.6 23.4 16 ml; bb -12 32.4 -8 -11.4 33.4 16 ml; bb -6 32.4 -8 -5.4 33.4 16 ml; bb 0 32.4 -8 0.6 33.4 16 ml; bb 6 32.4 -8 6.6 33.4 16 ml
        b -14 25.6 -6 30 26 -5.6 ml; b -14 25.6 -1 30 26 -0.6 ml; b -14 25.6 4 30 26 4.4 ml; b -14 20.4 -6 30 20.8 -5.6 ml; b -14 20.4 -1 30 20.8 -0.6 ml; b -14 20.4 4 30 20.8 4.4 ml''', dict(W=9.0))
    radar('radome_tower', 'Radome tower', 'White golf-ball dome on a steel tower.', '''
        bb 1 0 1 3 26 3 gp; bb 1 0 13 3 26 15 gp; b 1.6 2 1.6 14.4 25 14.4 lt; b -2 26 -2 18 28 18 md; y 8 8 8 28 30 gp; y 8 8 9.4 30 33 dm; y 8 8 11 33 40 dm; dome 8 8 11 40 9 dm; y 8 8 11.15 36 36.4 gp; bb 0.4 8 0.4 3.6 9 3.6 md''', dict(H=12.0))
    radar('radar_airport', 'Airfield radar', 'Orange lattice radar that guides aircraft in to land.', '''
        b 2 0 2 14 2 14 concrete_part; b 4 2 4 12 20 12 lt; bb 3.6 2 3.6 4.6 20 4.6 or; bb 3.6 2 11.4 4.6 20 12.4 or; b 2 20 2 14 22 14 md; y 8 8 3 22 25 dm; at dish 8 25 8''', dict(H=6.4), 'radar_airport_dish', 'dish', 0)
    part('radar_airport_dish', 'radar_airport', 'The turning dish.', '''
        b 6 0 6 10 5 10 md; b -8 5 7 24 15 8 mm @x,14,8,4,8; p north; b -8 4 6 24 5.4 8.6 or @x,14,8,4,8; b -8 14.6 6 24 16 8.6 or @x,14,8,4,8; bb -8.6 4 6 -7.4 16 8.6 or @x,14,8,4,8; b 7.4 2 -6 8.6 3.2 7 or; b 6.4 3.2 -8 9.6 6 -5 dm @x,14,8,4.6,-6.5; b -8 17 6.6 24 19 8 dm @x,14,8,4,8''', (8, 0, 8), 'sensor/', W=6.4)
    radar('radar_horizon', 'Over-the-horizon array', 'Line of tall aerials that sees far past the horizon.', '''
        b -15 0 5 31 1.4 11 concrete_part; bb -14 1.4 7.4 -12.8 36 8.6 or; bb -7 1.4 7.4 -5.8 36 8.6 dm; bb 0 1.4 7.4 1.2 36 8.6 or; b 7.4 1.4 7.4 8.6 36 8.6 dm; b -15 14 7.8 31 14.6 8.2 ml; b -15 24 7.8 31 24.6 8.2 ml; b -15 34 7.8 31 34.6 8.2 ml
        b -14 1.4 11 30 30 11.4 mm''', dict(W=14.0))
    radar('sat_dish_ground', 'Satellite ground station', 'Large communications dish aimed at the sky.', '''
        b 0 0 0 16 2 16 concrete_part; b 4 2 4 12 14 12 dm; bb 2.4 10 5 4 19 11 gp; z 8 20 11 -3 -1.6 dm @no; b 7 14 6 9 20 12 gp'''.replace('z 8 20 11 -3 -1.6 dm @no; ', '') + '''; at dish 8 18 8''', dict(H=4.4), 'sat_dish_ground_dish', 'dish', 38)
    part('sat_dish_ground_dish', 'sat_dish_ground', 'The dish.', '''
        z 8 8 13 0 1.4 dm; ring 8 8 13.6 -2.4 0.6 1.2 dm; z 8 8 9 1.4 3.4 dm; z 8 8 5 3.4 7 gp; b 7.6 7.6 -11 8.4 8.4 0 ml; z 8 8 1.6 -12 -10 md; bb 1 7.6 -10 1.8 8.4 0 ml @y,-32,1.4,8,0''', (8, 8, 7), 'sensor/', W=6.0)
    radar('comms_tower', 'Communications tower', 'Lattice tower with dishes, panels and a red light.', '''
        b 0 0 0 16 1.6 16 concrete_part; b 2.4 1.6 2.4 13.6 16 13.6 lt; bb 2 1.6 2 3 16 3 dm; bb 2 1.6 13 3 16 14 dm; b 4 16 4 12 32 12 lt; bb 3.6 16 3.6 4.5 32 4.5 or; bb 3.6 16 11.5 4.5 32 12.4 or; b 5.4 32 5.4 10.6 46 10.6 lt; bb 5 32 5 5.8 46 5.8 dm; bb 5 32 10.2 5.8 46 11 dm; b 2 16 2 14 17 14 md; b 3.4 32 3.4 12.6 33 12.6 md; z 8 27 3.4 1 3.4 dm; x 38 8 2.6 11 13 dm; bb 2.6 35 6 4 42 10 dm; y 8 8 0.5 46 56 ml; y 8 8 1 56 57.4 rd; glow rd''', dict(H=14.0))
    return out
