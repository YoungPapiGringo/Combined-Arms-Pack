"""Weapons already hanging on their pylon, rack or rail, ready to go under a wing or in a bomb bay.

Written in real size: 16 units are one metre. Everything hangs from its pivot, the point where the pylon meets the wing.
"""
from spec import model

TOP = 16                                   # the underside of the wing


def pylon(x=8, low=11.0, z0=-2, z1=20, w=0.8, paint='gp'):
    """A pylon from the wing down to `low`, with a sloped front and dark sway braces."""
    return f'''b {x - w} {low} {z0} {x + w} {TOP} {z1} {paint}; b {x - w * 0.8} {low + 1} {z0 - 2} {x + w * 0.8} {TOP} {z0} {paint}; b {x - w * 0.6} {low + 2.4} {z0 - 3.6} {x + w * 0.6} {TOP} {z0 - 2} {paint}
        b {x - w * 0.8} {low} {z1} {x + w * 0.8} {TOP - 1} {z1 + 1.6} {paint}; b {x - w - 0.4} {low - 0.5} {z0 + 5} {x + w + 0.4} {low + 0.4} {z0 + 6.6} md; b {x - w - 0.4} {low - 0.5} {z1 - 6.6} {x + w + 0.4} {low + 0.4} {z1 - 5} md'''


def aam(x, y, z=9):
    """Short-range missile, 3 m."""
    a, b = z - 24, z + 24
    return f'''z {x} {y} 1.05 {a + 4} {b - 1} ms; nose {x} {y} 1.05 {a} {a + 4} lens 2; z {x} {y} 1.1 {a + 13} {a + 14} yl; z {x} {y} 1.1 {a + 20} {a + 21} bk
        fins {x} {y} 0.9 3.4 {a + 6} {a + 9.6} ml x sweep=1.6; fins {x} {y} 0.9 4.6 {b - 9} {b - 1.5} ml x sweep=2; b {x - 0.7} {y - 0.7} {b - 1} {x + 0.7} {y + 0.7} {b - 0.9} ex'''


def aam_radar(x, y, z=9):
    """Radar missile, 3.7 m."""
    a, b = z - 29, z + 29
    return f'''z {x} {y} 1.42 {a + 9} {b - 1} mg; nose {x} {y} 1.42 {a} {a + 9} wh 5; z {x} {y} 1.47 {a + 14} {a + 15} yl; z {x} {y} 1.47 {a + 30} {a + 31} bk
        fins {x} {y} 1.2 4.2 {a + 26} {a + 32} ml x sweep=2.6; fins {x} {y} 1.2 4.8 {b - 7} {b - 1.5} ml x sweep=1.6; b {x - 0.9} {y - 0.9} {b - 1} {x + 0.9} {y + 0.9} {b - 0.9} ex'''


def bomb(x, y, z=9, half=17.5, r=2.2, paint='ol', guided=None):
    """A free-fall bomb. guided: 'laser' or 'gps' adds a seeker or strakes and a tail kit."""
    a, b = z - half, z + half
    k = half / 17.5
    out = f'''z {x} {y} {r} {a + 11 * k} {b - 12 * k} {paint}; nose {x} {y} {r} {a + 2 * k} {a + 11 * k} {paint} 5; z {x} {y} {r * 1.03} {a + 9 * k} {a + 10 * k} yl
        boat {x} {y} {r} {b - 12 * k} {b - 3 * k} {paint} 4'''
    if guided == 'laser':
        return out + f'''; z {x} {y} {r * 0.62} {a - 5 * k} {a + 3 * k} mg; z {x} {y} {r * 0.4} {a - 6.4 * k} {a - 5 * k} lens; fins {x} {y} {r * 0.5} {r * 2.3} {a - 2 * k} {a + 2 * k} mg x
        fins {x} {y} {r * 0.4} {r * 3.4} {b - 8 * k} {b} mg x sweep=2; z {x} {y} {r * 0.6} {b - 8 * k} {b} mg'''
    if guided == 'gps':
        return out + f'''; z {x} {y} {r * 0.75} {b - 9 * k} {b} mg; fins {x} {y} {r * 0.6} {r * 2.4} {b - 5 * k} {b} mg x sweep=2; z {x} {y} {r * 0.3} {a} {a + 2.4 * k} md
        fins {x} {y} {r * 0.9} {r * 1.45} {a + 11 * k} {b - 13 * k} mg x'''
    return out + f'; fins {x} {y} {r * 0.3} {r * 1.45} {b - 8 * k} {b} {paint} x; z {x} {y} {r * 0.35} {b - 5 * k} {b - 1 * k} {paint}; z {x} {y} {r * 0.3} {a + 0.6 * k} {a + 2.6 * k} md'


def bomb_ww2(x, y, z=9, half=12, r=2.9, paint='ol'):
    """A wartime bomb with a boxed tail."""
    a, b = z - half, z + half
    t = r * 1.02
    return f'''z {x} {y} {r} {a + 4.5} {b - 10} {paint}; nose {x} {y} {r} {a + 0.6} {a + 4.5} {paint} 4; boat {x} {y} {r} {b - 10} {b - 4.5} {paint} 4; z {x} {y} {r * 1.03} {a + 5} {a + 6} yl; z {x} {y} 0.5 {a - 0.6} {a + 1} md
        fins {x} {y} 0.5 {t} {b - 6.5} {b} {paint}; b {x - t} {y - t} {b - 3.4} {x + t} {y - t + 0.4} {b} {paint}; b {x - t} {y + t - 0.4} {b - 3.4} {x + t} {y + t} {b} {paint}
        b {x - t} {y - t} {b - 3.4} {x - t + 0.4} {y + t} {b} {paint}; b {x + t - 0.4} {y - t} {b - 3.4} {x + t} {y + t} {b} {paint}'''


def light(x, y, z=9, paint='ns'):
    """Light laser-guided missile, 1.7 m."""
    a, b = z - 13.5, z + 13.5
    return f'''z {x} {y} 1.42 {a + 3} {b - 0.8} {paint}; nose {x} {y} 1.42 {a} {a + 3} lens 2; z {x} {y} 1.47 {a + 6} {a + 6.7} yl; fins {x} {y} 1.2 2.6 {a + 4} {a + 6} md x; fins {x} {y} 1.2 3.4 {b - 5} {b - 1} md x sweep=1.4'''


def rocket_ww2(x, y, z=9):
    """Five-inch aircraft rocket, 1.7 m."""
    a, b = z - 14, z + 14
    return f'''z {x} {y} 1.05 {a + 2.4} {a + 8} ol; nose {x} {y} 1.05 {a} {a + 2.4} ol 2; z {x} {y} 0.95 {a + 8} {b} ml; fins {x} {y} 0.8 3 {b - 5} {b} ml x; z {x} {y} 1.1 {a + 8} {a + 8.8} yl
        b {x - 0.25} {y + 0.9} {z - 5} {x + 0.25} {TOP} {z - 3.4} md; b {x - 0.25} {y + 0.9} {z + 6} {x + 0.25} {TOP} {z + 7.6} md'''


def tubes(x, y, z0, z1, r, face='rocket_face', paint='gp'):
    """A rocket pod."""
    return f'''z {x} {y} {r} {z0} {z1} {paint}; b {x - r * 0.95} {y - r * 0.95} {z0 - 0.05} {x + r * 0.95} {y + r * 0.95} {z0 - 0.01} {face}; p north; z {x} {y} {r * 0.75} {z1} {z1 + 2.4} md'''


def build():
    out = []

    def add(name, label, notes, spec, group='wing_modern', **size):
        model(out, 'aircraft/' + name, notes, spec, size, (group, label), pivot=(8, TOP, 8))

    def old(*args, **size):
        add(*args, group='wing_ww2', **size)

    # ------------------------------------------------------------ modern
    add('pylon_wing', 'Empty wing pylon', 'Bare pylon. Hang any bomb, missile, pod or tank under it.', pylon() + '; at store 8 9 9', L=1.7)
    add('pylon_missile_radar', 'Radar missile on a pylon', 'One medium-range missile on its launcher.', pylon(low=12) + '; b 7.3 11 -8 8.7 12 24 md\n' + aam_radar(8, 9.4), L=3.66)
    add('rail_twin_short', 'Two short-range missiles on a twin rail', 'A pylon with a rail on either side.', pylon(low=10) + '''
        bb 3.4 11.6 -4 4.6 13 22 md; bb 4.6 11.8 4 7.4 12.8 14 gp\n''' + aam(4, 10.2) + '\n' + aam(12, 10.2), L=3.0)
    add('rail_twin_radar', 'Two radar missiles on a twin rack', 'Two medium-range missiles side by side.', pylon(low=10) + '''
        bb 2.4 11.4 -6 3.6 12.8 24 md; bb 3.6 11.6 3 7.4 12.6 15 gp\n''' + aam_radar(3, 9.7) + '\n' + aam_radar(13, 9.7), L=3.66)
    add('rail_wingtip', 'Wingtip missile rail', 'Goes on the very end of a wing. Its pivot is the inner side.', 'b 7.2 13.6 -10 8.8 16 26 gp; b 7.4 14 -13 8.6 15.6 -10 gp; b 7.3 12.9 -7 8.7 13.6 23 md\n' + aam(8, 11.6), L=3.0)
    add('pylon_bomb', '500 lb bomb on a pylon', 'One general-purpose bomb.', pylon(low=11.6) + '\n' + bomb(8, 9.3), L=2.2)
    add('rack_triple_bombs', 'Three 500 lb bombs on a triple rack', 'One below, one on either side.', pylon(low=12.6) + '; b 6.6 9.6 -4 9.4 12.6 22 gp; b 7 9.8 -6 9 12.2 -4 md\n' + bomb(8, 7.2) + '\n' + bomb(4.2, 10.8) + '\n' + bomb(11.8, 10.8), L=2.2)
    add('rack_six_bombs', 'Six 500 lb bombs on a long rack', 'Two groups of three, one behind the other.', pylon(low=12.6, z0=-4, z1=22) + '; b 6.6 9.6 -24 9.4 12.6 42 gp; nose 8 11.1 1.6 -28 -24 gp 3\n'
        + '\n'.join(bomb(x, y, z) for z in (-9, 27) for x, y in ((8, 7.2), (4.2, 10.8), (11.8, 10.8))), L=4.5)
    add('pylon_bomb_guided', '2,000 lb satellite-guided bomb on a pylon', 'Heavy bomb with strakes and a guided tail.', pylon(low=12.6, z1=24) + '\n' + bomb(8, 8.8, 9, 30, 3.66, 'ol', 'gps'), L=3.9)
    add('pylon_bomb_laser', '500 lb laser-guided bomb on a pylon', 'Seeker on the nose, big wings on the tail.', pylon(low=11.6) + '\n' + bomb(8, 9.3, 9, 17.5, 2.2, 'ol', 'laser'), L=3.3)
    add('rack_small_bombs', 'Four small winged bombs on a smart rack', 'Lets one pylon hit four targets.', pylon(low=12.8) + '; b 5.4 11 -8 10.6 12.8 26 mg; b 5.8 11.2 -10 10.2 12.6 -8 md\n' + '\n'.join(
        f'''z {x} {y} 1.5 -4 21 mg; nose {x} {y} 1.5 -8 -4 mg 4; z {x} {y} 1.55 -1 -0.2 yl; fins {x} {y} 1.1 3 17 20.6 md x; b {x - 1.4} {y + 1.3} 0 {x + 1.4} {y + 1.8} 17 ml''' for x, y in ((5.8, 9.2), (10.2, 9.2), (4.6, 12.4), (11.4, 12.4))), L=1.95)
    add('pylon_cluster', 'Cluster bomb on a pylon', 'Opens in the air and scatters bomblets.', pylon(low=12.2) + '''
        z 8 9 3.2 -5 20 wh; nose 8 9 3.2 -9.5 -5 md 3; z 8 9 3.25 -3 -2 yl; z 8 9 3.25 9 9.6 md; z 8 9 2.4 20 27 mg; fins 8 9 1.8 4.6 20 27 mg x sweep=2; bb 4.75 8.8 -4 4.95 9.2 19 md''', L=2.33)
    add('pylon_antiship', 'Anti-ship missile on a pylon', 'Sea-skimming missile with folded-out wings.', pylon(low=12.4, z1=24) + '''
        z 8 9.4 2.75 -13 37 ms; nose 8 9.4 2.75 -21 -13 mn 5; z 8 9.4 2.8 -9 -7.8 yl; z 8 9.4 2.8 24 25 bk; b 6.8 5.8 14 9.2 7 24 mg north=bk
        fins 8 9.4 2.4 7.4 12 21 mg x sweep=4; fins 8 9.4 2.4 5.6 31 36 mg x sweep=2; b 6.4 7.8 37 9.6 11 37.1 ex''', L=3.85)
    add('pylon_antiradar', 'Anti-radar missile on a pylon', 'Flies down the beam of an enemy radar.', pylon(low=12, z1=24) + '; b 7.2 10.9 -8 8.8 12 26 md\n' + '''
        z 8 8.8 2.05 -12 40 ms; nose 8 8.8 2.05 -25 -12 mn 6; z 8 8.8 2.1 -6 -5 yl; z 8 8.8 2.1 22 23 bk; fins 8 8.8 1.8 9 4 11 mg x sweep=5; fins 8 8.8 1.8 6 33 40 mg x; b 6.8 7.6 40 9.2 10 40.1 ex''', L=4.17)
    add('pylon_cruise', 'Cruise missile on a heavy pylon', 'Stealthy long-range missile, wings folded.', pylon(low=13.4, z0=-6, z1=28, w=1.1) + '''
        b 4.4 7.6 -16 11.6 13 40 mg; b 5.4 6.8 -14 10.6 13.4 38 mg; b 5 8.2 -23 11 12.4 -16 mg; b 6 8.8 -29 10 11.8 -23 mn; b 6.8 9.4 -32 9.2 11.2 -29 mn
        b 5 13.02 0 11 13.4 30 md; bb 1.4 9.6 32 4.4 10.1 40 md; b 7.8 13 33 8.2 17 41 md; b 6.4 6 20 9.6 7.6 34 mg north=bk; b 6 8.6 40 10 12 41 ex; b 4.35 9.8 -8 11.65 10.4 -7 yl''', L=5.1)
    add('launcher_tv_triple', 'Three TV-guided missiles on a launcher', 'One pylon, three short, stout missiles.', pylon(low=12.6) + '; b 6.8 10 -8 9.2 12.6 26 md; bb 2.2 11.6 0 7 12.4 18 gp\n' + '\n'.join(
        f'''z {x} {y} 2.4 -7 28 wh; z {x} {y} 2 -10 -7 md; z {x} {y} 1.5 -11.6 -10 lens; z {x} {y} 2.45 2 3 yl; fins {x} {y} 2.1 5.4 12 25 mg x sweep=5; fins {x} {y} 2.1 4.6 25.6 28 md x''' for x, y in ((8, 7), (1.6, 8.8), (14.4, 8.8))), L=2.5)
    add('launcher_light_triple', 'Three light missiles on a launcher', 'Small laser-guided missiles for tanks and boats.', pylon(low=12.8) + '; b 6.6 11.4 -4 9.4 12.8 20 md; bb 3.6 11.8 0 6.6 12.6 16 md\n' + light(8, 9.6, 8, 'mg') + '\n' + light(4, 10, 8, 'mg') + '\n' + light(12, 10, 8, 'mg'), L=1.75)
    add('pods_rocket_twin', 'Two rocket pods on one pylon', 'Thirty-eight unguided rockets.', pylon(low=12) + '; bb 3 11.6 4 7.4 12.6 16 gp\n' + tubes(3, 8.6, -8, 22, 3.1) + '\n' + tubes(13, 8.6, -8, 22, 3.1), L=2.1)
    add('pod_jammer', 'Jamming pod on a pylon', 'Blinds radars. The little propeller makes its power.', pylon(low=12.6, z1=24) + '''
        z 8 8.4 4 -14 34 mg; z 8 8.4 3.2 -19 -14 mg; nose 8 8.4 2 -23 -19 md 2; b 7.7 3.8 -20.4 8.3 13 -19.8 ml @z,20,8,8.4,-20; b 7.7 3.8 -20.4 8.3 13 -19.8 ml @z,-45,8,8.4,-20
        boat 8 8.4 4 34 44 mg 4; b 5.2 3.4 -8 10.8 5 30 bk; z 8 8.4 4.05 -10 -9 yl''', L=4.7)
    add('pod_refuel', 'Refuelling pod on a pylon', 'Trails a hose with a basket to fill other aircraft.', pylon(low=13, z1=24) + '''
        z 8 8.4 4.4 -18 38 wh; nose 8 8.4 4.4 -28 -18 wh 5; boat 8 8.4 4.4 38 45 md 3; z 8 8.4 0.6 45 58 bk; z 8 8.4 2.4 58 61 md front=ml back=ml; z 8 8.4 4.45 -12 -10 yl; z 8 8.4 4.45 30 31.4 rd''', L=5.6)
    add('pylon_torpedo', 'Light torpedo on a helicopter pylon', 'With its parachute pack on the tail.', 'b 6 13.4 0 10 16 18 gp; b 5.4 12.6 3 10.6 13.4 5 md; b 5.4 12.6 13 10.6 13.4 15 md\n' + '''
        z 8 9.8 2.6 -8 24 torpedo; nose 8 9.8 2.6 -13 -8 torpedo_nose 3; z 8 9.8 2.65 -4 -3 yl; z 8 9.8 2.65 14 15 md; z 8 9.8 2.3 24 32 op; fins 8 9.8 1.8 3.4 26 31 md x''', L=2.8)
    ring = ((8, 1.6), (12.6, 3.4), (14.4, 8), (12.6, 12.6), (8, 14.4), (3.4, 12.6), (1.6, 8), (3.4, 3.4))
    add('launcher_rotary', 'Rotary launcher with eight missiles', 'Turns inside a bomber’s bomb bay and drops them one by one.', 'z 8 8 2.4 -34 46 md; z 8 8 5 -36 -33 ml; z 8 8 5 45 48 ml; b 7 13 -36 9 16 -33 md; b 7 13 45 9 16 48 md\n' + '\n'.join(
        f'''z {x} {y} 2 -24 34 mg; nose {x} {y} 2 -30 -24 mn 3; z {x} {y} 2.05 -18 -17 yl; boat {x} {y} 2 34 40 md 2''' for x, y in ring), L=5.3)

    # ------------------------------------------------------------ Second World War
    rack = 'b 7 {low} 2 9 16 15 {paint}; b 7.3 {low} -0.5 8.7 16 2 {paint}; b 5.6 {low} 4 10.4 {top} 5.2 md; b 5.6 {low} 11.8 10.4 {top} 13 md'
    old('rack_bomb_ww2', '500 lb bomb on a wing rack (WW2)', 'For fighters and fighter-bombers.', rack.format(low=13, top=13.8, paint='ol') + '\n' + bomb_ww2(8, 10), L=1.5)
    old('rack_bomb_heavy_ww2', '1,000 lb bomb on a belly rack (WW2)', 'With the arm that swings it clear of the propeller.', rack.format(low=14, top=14.8, paint='gp') + '; bb 4.2 10 -6 4.8 10.8 10 md\n' + bomb_ww2(8, 10.2, 9, 14, 3.8, 'ol'), L=1.75)
    old('rack_four_small_ww2', 'Four small bombs in a row (WW2)', 'Under-wing rack of 50 kg bombs.', 'b -8 14.6 5 24 16 13 pp; ' + '; '.join(f'b {x - 0.7} 12.6 7 {x + 0.7} 14.6 11 md' for x in (-5, 3.6, 12.4, 21)) + '\n' + '\n'.join(bomb_ww2(x, 11, 9, 8.8, 1.6, 'bg') for x in (-5, 3.6, 12.4, 21)), L=1.1)
    old('rockets_four_ww2', 'Four 5-inch rockets under a wing (WW2)', 'On short stubs, so they hardly slow the aircraft.', '\n'.join(rocket_ww2(x, 12) for x in (-4, 4, 12, 20)), L=1.73)
    old('tubes_rocket_ww2', 'Three rocket tubes (WW2)', 'Cluster of infantry rocket tubes under a wing.', 'b 5 13.2 -6 11 16 -4 md; b 5 13.2 20 11 16 22 md; b 3.4 10.4 -6.4 12.6 14 -3.6 ol; b 3.4 10.4 19.6 12.6 14 22.4 ol\n' + '\n'.join(
        f'ring {x} {y} 1.7 -16 32 0.35 ol; z {x} {y} 1.2 -13 -12 md' for x, y in ((5.4, 12.4), (10.6, 12.4), (8, 9.4))), L=3.0)
    old('rocket_big_ww2', 'Big aircraft rocket (WW2)', 'Twelve-inch rocket that sinks ships.', rack.format(low=12.6, top=13.4, paint='gp') + '''
        z 8 10 2.4 -9 20 ol; nose 8 10 2.4 -16 -9 ol 5; z 8 10 2.2 20 33 ml; fins 8 10 2 6.4 25 33 ml x; z 8 10 2.45 -7 -6 yl''', L=3.1)
    old('torpedo_crutch_ww2', 'Aircraft torpedo on its crutch (WW2)', 'Goes under the belly of a torpedo bomber. The wooden tail breaks off in the water.', 'b 6.4 14.6 0 9.6 16 20 gp; bb 3.4 11 2 4 16 4 md; bb 3.4 11 16 4 16 18 md; b 3.6 5.6 2.4 12.4 6.2 3.4 md; b 3.6 5.6 16.4 12.4 6.2 17.4 md\n' + '''
        z 8 10.2 4.5 -14 24 torpedo; nose 8 10.2 4.5 -24 -14 torpedo_nose 4; z 8 10.2 4.55 -8 -7 yl; boat 8 10.2 4.5 24 33 torpedo 4; fins 8 10.2 2 4.6 28 35 md; b 2.4 4.6 30 13.6 15.8 31 wd; b 4 6.2 27 12 14.2 41 wd''', L=4.1)
    old('cannon_gondola_ww2', 'Tank-busting cannon under a wing (WW2)', 'Long 37 mm gun in its own pod.', 'b 7 13 2 9 16 14 pp; b 4.8 9.4 -6 11.2 13 20 pp; nose 8 11.2 2.4 -11 -6 pp 3; boat 8 11.2 2.4 20 26 pp 3; z 8 11.2 0.7 -34 -10 br; z 8 11.2 1.2 -38 -34 md front=bo; b 2.6 10.6 3 13.4 11.6 9 br', L=3.8)
    old('tank_drop_ww2', 'Drop tank on a wing rack (WW2)', 'Fuel for the long way there. Dropped before the fight.', rack.format(low=13.8, top=14.6, paint='al') + '''
        z 8 9.6 4 -4 22 al; nose 8 9.6 4 -16 -4 al 6; boat 8 9.6 4 22 34 al 6; z 8 9.6 4.1 8 9.4 md; b 3.9 9.4 -14 12.1 9.8 32 ml; b 7.3 13.2 -2 8.7 14.4 0 rd''', L=3.3)
    old('rack_bomb_bay_ww2', 'Bomb-bay rack with eight bombs (WW2)', 'Two ladders of 500 lb bombs. Fill a bomber’s bay with a few of them.', '; '.join(f'b 7.4 {y} {z} 8.6 {y + 1} {z + 1.4} md' for y in range(-14, 16, 8) for z in (2, 14)) + '; b 7.4 -16 2 8.6 16 3.4 ol; b 7.4 -16 14 8.6 16 15.4 ol; b 2 15 1 14 16 16.4 ol\n' + '\n'.join(
        bomb_ww2(x, y) for x in (4, 12) for y in (11.4, 3.4, -4.6, -12.6)), H=2.1)
    return out
