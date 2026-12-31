"""More missiles, bombs, rockets and torpedoes. Written with spec.py; all lie along z with the nose at -Z."""
from spec import model

C = (8, 8, 8)


def build():
    out = []

    def add(name, label, notes, spec, **size):
        model(out, 'munition/' + name, notes, spec, size, ('munitions', label), pivot=C, kind='munition')

    # ------------------------------------------------------------ air to air
    add('aam_radar', 'Radar air-to-air missile', 'Medium-range radar-guided air-to-air missile.', '''
        z 8 8 1.15 -8 30 ms; nose 8 8 1.15 -15 -8 wh; z 8 8 1.2 -4 -3.3 yl; z 8 8 1.2 18 18.7 bk
        fins 8 8 1 3.6 7 12 mg x sweep=2.5; fins 8 8 1 4 25 29.5 mg x sweep=1.5; b 7.2 7.2 30 8.8 8.8 30.05 ex''', L=3.66)
    add('aam_ramjet', 'Ramjet air-to-air missile', 'Long-range air-to-air missile with ramjet intakes.', '''
        z 8 8 1.15 -9 30 mg; nose 8 8 1.15 -15.5 -9 wh; z 8 8 1.2 -5 -4.4 yl
        bb 5.6 5.6 6 6.9 7.1 28 mg north=bk; fins 8 8 1 3.8 24 29.5 md x sweep=2; b 7.2 7.2 30 8.8 8.8 30.05 ex''', L=3.65)
    add('aam_heavy', 'Heavy air-to-air missile', 'Very long-range interceptor missile for big fighters.', '''
        z 8 8 2.2 -6 28 ms; nose 8 8 2.2 -14 -6 wh 5; z 8 8 2.25 -2 -1 yl; z 8 8 2.25 14 15 bk
        fins 8 8 2 4.2 6 23 mg x; fins 8 8 2 5.2 23.5 28 md x; b 6.6 6.6 28 9.4 9.4 28.05 ex''', L=4.0)
    # ------------------------------------------------------------ air to ground
    add('anti_radar_missile', 'Anti-radar missile', 'Homes in on enemy radars.', '''
        z 8 8 1.4 -8 30 ms; nose 8 8 1.4 -15.5 -8 mn; z 8 8 1.45 -3 -2.2 yl; z 8 8 1.45 20 21 bk
        fins 8 8 1.2 6.2 7 12 mg x sweep=3.5; fins 8 8 1.2 4 25 30 mg x; b 7 7 30 9 9 30.05 ex''', L=4.17)
    add('tv_missile', 'TV-guided missile', 'Short, stout air-to-ground missile with a glass nose.', '''
        z 8 8 2.8 -10 27 wh; z 8 8 2.5 -12.5 -10 md; z 8 8 1.9 -14 -12.5 lens; z 8 8 2.85 0 1 yl
        fins 8 8 2.6 6.6 9 23 mg x sweep=6; fins 8 8 2.6 5.6 24 27 md x; b 6 6 27 10 10 27.05 ex''', L=2.5)
    add('laser_missile', 'Laser-guided light missile', 'Helicopter missile with a laser seeker.', '''
        z 8 8 2.5 -9 28 ns; z 8 8 2.1 -12 -9 md; nose 8 8 1.8 -14.5 -12 lens 2; z 8 8 2.55 -3 -2 yl
        fins 8 8 2.2 4.2 -7.5 -4.5 md x; fins 8 8 2.2 5.6 21 27.5 md x; b 6.4 6.4 28 9.6 9.6 28.05 ex''', L=1.63)
    add('stealth_missile', 'Stealth cruise missile', 'Faceted, radar-dodging cruise missile with folding wings.', '''
        b 5 6.6 -9 11 9.6 28 mg; b 5.8 6 -7 10.2 10.4 27 mg; b 5.4 6.9 -12 10.6 9.4 -9 mg; b 6.2 7.2 -14 9.8 9.2 -12 mn; b 7 7.5 -15.3 9 8.9 -14 mn
        bb -6 8.4 4 5.4 8.8 7.6 mg @y,-14,5.4,8.6,6; bb 2.2 8 22 5.4 8.4 26 md @z,-14,5.4,8,24; b 7.8 10 21 8.2 14 26 md
        b 6.8 5.2 14 9.2 6.4 21 mg north=bk; b 6.4 6.9 28 9.6 9.4 28.05 ex; b 5 9.65 -4 11 9.7 -3.2 yl''', L=4.3)
    # ------------------------------------------------------------ ship and shore launched
    add('naval_strike_missile', 'Naval strike missile', 'Modern sea-skimming missile with a glass seeker.', '''
        z 8 8 1.9 -9 24 mg; nose 8 8 1.9 -14 -9 mn 3; b 7.2 7.4 -14.4 8.8 8.8 -13.4 lens; z 8 8 1.95 -5 -4 yl
        b 6.6 5.2 6 9.4 6.6 15 mg north=bk; bb -1 8.6 6 6.4 9 10 mg @y,-16,6.4,8.8,8; fins 8 8 1.6 4.8 20 24 md x
        z 8 8 1.8 24 31 ml; fins 8 8 1.6 4.2 28 31 md; b 6.8 6.8 31 9.2 9.2 31.05 ex''', L=4.0)
    add('supersonic_missile', 'Supersonic anti-ship missile', 'Big ramjet anti-ship missile with its intake in the nose.', '''
        z 8 8 2.1 -10 31 ms front=bk; z 8 8 2.25 -11 -9 gp; nose 8 8 1.3 -15.5 -10 mn 3; z 8 8 2.15 -5 -4 rd; z 8 8 2.15 16 17 bk
        fins 8 8 1.9 5.6 8 18 gp x sweep=5; fins 8 8 1.9 4.6 25 30 gp x sweep=2; b 6.6 6.6 31 9.4 9.4 31.05 ex''', L=8.4)
    add('interceptor', 'Two-stage interceptor', 'Ship-launched interceptor on a booster, for high targets.', '''
        z 8 8 1.25 -8 20 ms; nose 8 8 1.25 -15.8 -8 mn 5; z 8 8 1.3 -4 -3.4 yl; fins 8 8 1 2.7 -2 17 mg; fins 8 8 1 3.8 15 19 md
        z 8 8 1.9 20.5 31 gp; z 8 8 1.6 19.6 20.6 md; fins 8 8 1.7 4.2 27 30.5 md x; b 6.8 6.8 31 9.2 9.2 31.05 ex''', L=6.55)
    add('sam_medium', 'Medium air-defence missile', 'Packs four to a launch cell.', '''
        z 8 8 1.6 -8 30 mg; nose 8 8 1.6 -15.5 -8 mn; z 8 8 1.65 -3 -2.2 yl
        fins 8 8 1.4 3.1 2 21 md; fins 8 8 1.4 4.4 25 30 md; b 6.8 6.8 30 9.2 9.2 30.05 ex''', L=3.66)
    add('shoulder_missile', 'Shoulder-fired missile', 'Small heat-seeking missile fired by a soldier.', '''
        z 8 8 1.05 -11 30 ol; z 8 8 0.8 -13.5 -11 md; z 8 8 0.55 -14.6 -13.5 lens; fins 8 8 0.9 2.9 -9.5 -7.8 ml; fins 8 8 0.9 2.9 27 30 ml x''', L=1.52)
    add('ballistic_missile', 'Ballistic missile', 'Short-range ballistic missile, launched from a truck.', '''
        z 8 8 2.9 -2 28 np; nose 8 8 2.9 -15.8 -2 np 7; z 8 8 2.95 0 1 yl; z 8 8 2.95 12 12.8 bk; z 8 8 2.6 28 30 md
        fins 8 8 2.6 5.6 24 29 np sweep=3; b 6 6 30 10 10 30.05 ex''', L=7.3)
    add('submarine_missile', 'Submarine-launched missile', "Large missile for a submarine's vertical tubes.", '''
        z 8 8 4.4 -6 30 ms; nose 8 8 4.4 -13.5 -6 ms 5; z 8 8 0.5 -15.8 -13 md; z 8 8 4.45 6 7 bk; z 8 8 4.45 18 19 bk; z 8 8 4.45 -4 -3 yl
        z 8 8 3.4 30 31.5 md; b 6 6 31.5 10 10 31.55 ex''', L=10.0)
    add('asroc', 'Rocket-thrown torpedo', 'Carries a light torpedo to a distant submarine.', '''
        z 8 8 1.7 -7 13 torpedo; nose 8 8 1.7 -12 -7 torpedo_nose 3; z 8 8 1.75 -3 -2.2 yl; z 8 8 1.9 13 30 ms; z 8 8 1.95 13 14 md
        fins 8 8 1.7 4.4 25 30 md x sweep=1.5; b 6.8 6.8 30 9.2 9.2 30.05 ex''', L=4.9)
    add('rocket_torpedo', 'Supercavitating torpedo', 'Rocket torpedo that rides in its own bubble.', '''
        z 8 8 1.5 -9 30 torpedo; nose 8 8 1.5 -14.5 -9 ml 4; z 8 8 0.75 -15.6 -14.6 bk; z 8 8 1.55 -5 -4 rd; z 8 8 1.15 30 31.5 md; fins 8 8 1.3 2.6 24 28 md x; b 7.2 7.2 31.5 8.8 8.8 31.55 ex''', L=8.2)
    # ------------------------------------------------------------ bombs
    add('bomb_laser', 'Laser-guided bomb', 'General-purpose bomb with a laser seeker and pop-out wings.', '''
        z 8 8 2 -4 18 ol; nose 8 8 2 -8 -4 ol 2; z 8 8 1.1 -13 -7 bg; z 8 8 0.9 -14.6 -13 lens; z 8 8 1.35 -15.2 -14.4 md; z 8 8 2.05 -2 -1 yl
        fins 8 8 1 3.6 -12 -9 bg x; z 8 8 1.6 18 30 bg; fins 8 8 1.5 5.6 22 29 bg x sweep=2.5''', L=3.3)
    add('bomb_satellite', 'Satellite-guided bomb', 'General-purpose bomb with strakes and a guidance tail.', '''
        z 8 8 2.7 -5 20 bg; nose 8 8 2.7 -14 -5 bg 4; z 8 8 2.75 -3 -2 yl; z 8 8 2.75 2 13 md; fins 8 8 2.6 3.8 2 13 md x
        z 8 8 2.2 20 27 gp; boat 8 8 2.2 27 30 gp 2; fins 8 8 2 5.4 23.5 28 gp x sweep=1.5''', L=3.9)
    add('bomb_retarded', 'High-drag bomb', 'Its tail petals open to slow it, for low-level attacks.', '''
        z 8 8 2.8 -6 14 ol; nose 8 8 2.8 -13 -6 ol 4; z 8 8 2.85 -4 -3 yl; z 8 8 1.6 14 26 ml
        b 6.9 9.4 14 9.1 10 28 ml @x,-38,8,9.6,14; b 6.9 6 14 9.1 6.6 28 ml @x,38,8,6.4,14; bb 6 6.9 14 6.6 9.1 28 ml @y,38,6.4,8,14''', L=2.3)
    add('bomb_bunker', 'Bunker-buster bomb', 'Long, heavy and narrow, to punch through concrete.', '''
        z 8 8 1.7 -7 24 md; nose 8 8 1.7 -11 -7 md 3; z 8 8 0.9 -14.5 -10 bg; z 8 8 1.1 -15.4 -14.4 lens; z 8 8 1.75 -4 -3 yl
        fins 8 8 0.9 3 -13.5 -11.5 bg x; z 8 8 1.5 24 31 bg; fins 8 8 1.4 5.2 25 31 bg x''', L=5.7)
    add('bomb_fire', 'Fire bomb', 'Smooth finless canister that tumbles as it falls.', '''
        z 8 8 3.2 -4 20 al; nose 8 8 3.2 -14 -4 al 5; boat 8 8 3.2 20 30 al 5; z 8 8 3.25 -3 -2 rd; z 8 8 3.25 18 19 rd; b 7.2 11 2 8.8 11.8 6 md; b 7.2 11 10 8.8 11.8 14 md''', L=3.3)
    add('bomb_air_blast', 'Giant air-burst bomb', 'Enormous guided bomb pushed out of a cargo aircraft.', '''
        z 8 8 2.9 -8 24 or; nose 8 8 2.9 -14.5 -8 or 4; z 8 8 2.95 -5 -4 bk; bb -2 7.7 4 5.4 8.3 10 or; z 8 8 2.3 24 30 md
        b 7.4 10 25 8.6 15.4 26.4 mm; b 7.4 0.6 25 8.6 6 26.4 mm; bb 0.6 7.4 25 6 8.6 26.4 mm''', L=9.2)
    add('bomb_small_winged', 'Small winged bomb', 'Small precision bomb with a folding diamond wing.', '''
        z 8 8 1.8 -7 24 mg; nose 8 8 1.8 -14.5 -7 mn 4; z 8 8 1.85 -4 -3 yl; b 6.8 9.6 0 9.2 10.8 16 mg
        bb -6 10.4 3 8 10.8 5.4 mg @y,-24,8,10.6,4; bb -6 10.4 11 8 10.8 13.4 mg @y,24,8,10.6,12; fins 8 8 1.6 4.2 24 28 md x''', L=1.8)
    add('bomb_guided_ww2', 'Radio-guided bomb (WW2)', 'Heavy armour-piercing glide bomb steered by radio.', '''
        z 8 8 3.2 -6 12 pp; nose 8 8 3.2 -13.5 -6 pp 4; boat 8 8 3.2 12 22 pp 3; bb -4 7.6 1 5 8.4 8 pp @z,18,5,8,4; bb -4 7.6 1 5 8.4 8 pp @z,-18,5,8,4
        z 8 8 1.4 22 30 pp; b 1.5 11.6 23 14.5 12.2 29 pp; b 1.5 3.8 23 14.5 4.4 29 pp; bb 1.5 4 23 2.1 12 29 pp; b 7.7 4 25 8.3 12 29 md''', L=3.3)
    add('depth_bomb', 'Aerial depth bomb', 'Flat-nosed bomb dropped on submarines.', '''
        z 8 8 4 -8 14 op; z 8 8 3.4 -9.5 -8 md; z 8 8 4.05 -5 -4 yl; boat 8 8 4 14 20 op 2; fins 8 8 1.4 4.6 18 26 op x; z 8 8 1.4 20 26 op''', L=1.4)
    # ------------------------------------------------------------ rockets, flying bombs and drones
    add('rocket_heavy', 'Heavy aircraft rocket (WW2)', 'Bomb-sized rocket for attacking ships.', '''
        z 8 8 2 -8 28 ol; nose 8 8 2 -14.5 -8 ol 5; z 8 8 2.05 -5 -4 yl; fins 8 8 1.8 5.4 22 28 ml; b 6.6 6.6 28 9.4 9.4 28.05 ex''', L=3.1)
    add('rocket_fast', 'Folding-fin rocket', 'Fast 5-inch rocket fired from a pod.', '''
        z 8 8 0.95 -8 30 wh; nose 8 8 0.95 -14.5 -8 ol 3; z 8 8 1 -5.5 -4.8 yl; fins 8 8 0.8 3 27 30 ml x''', L=2.8)
    add('flying_bomb', 'Flying bomb (WW2)', 'Pulsejet cruise missile launched from a ramp.', '''
        z 8 8 2.3 -8 24 pp; nose 8 8 2.3 -14 -8 pp 4; boat 8 8 2.3 24 31 pp 3; z 8 8 0.5 -15.6 -14 ml; b -7 7.6 4 23 8.4 10.5 np
        b 1.5 8.4 25 14.5 8.9 29 np; z 8 13 1.7 9 31 pp front=mm back=ex; b 7.6 10 12 8.4 12 15 pp; b 7.6 9.6 25 8.4 12 29 pp''', L=8.3)
    add('drone_boat', 'Drone boat', 'Low, uncrewed attack boat with a camera mast.', '''
        b 3 2 -8 13 6 30 md; b 4 6 -4 12 7.6 28 gp; b 4 2 -11.5 12 5.8 -8 md; b 5.4 2 -14 10.6 5.6 -11.5 md; b 6.8 2 -15.8 9.2 5.2 -14 md
        b 5 7.6 6 11 10 20 gp; b 5 7.6 3 11 9.4 6 gp @x,30,8,7.6,6; y 8 22 0.5 10 16 md; b 6.9 15.5 20.8 9.1 17.6 23.2 dm north=lens; b 6 2 30 10 5 31.6 md
        bb 5.6 7.6 24 6 15 24.4 ml; at camera 8 16.5 21''', L=5.5)
    add('drone_quad', 'Quadcopter drone', 'Small camera or grenade drone.', '''
        b 5.5 7 5 10.5 9.4 11 md; b 6.4 6 3.8 9.6 8 5.4 md north=lens; b 1 8 7.4 15 8.7 8.6 md @y,45,8,8,8; b 1 8 7.4 15 8.7 8.6 md @y,-45,8,8,8
        yy 3 3 0.7 8.6 9.8 ml; yy 3 13 0.7 8.6 9.8 ml; bb -0.6 9.8 2.6 6.6 10 3.4 bk; bb -0.6 9.8 12.6 6.6 10 13.4 bk; bb 5 4.6 5 5.5 7 5.5 md; bb 5 4.6 10.5 5.5 7 11 md''', W=0.7)
    return out
