"""More modern ship weapons. Written with spec.py; mounts turn about (8, 0, 8), second parts elevate about their pivot."""
from spec import model

G = 'weapons_modern'


def build():
    out = []

    def mount(name, label, notes, spec, size, second=None, key=None, up=0):
        model(out, 'naval/' + name, notes, spec, size, (G, label, 'naval/' + second if second else None, key, up))

    def part(name, on, notes, spec, pivot, **size):
        model(out, 'naval/' + name, notes, spec, dict(on='naval/' + on, **size), pivot=pivot)

    # ------------------------------------------------------------ guns
    mount('gun_57mm_mount', '57 mm gun', 'Fast-firing 57 mm gun in a faceted, radar-dodging house.', '''
        y 8 8 10 0 1.4 md; frustum -1 1.4 -4 17 10 21 3.6 gh top=gp; b 2.6 10 0 13.4 10.6 17.4 gp
        b 6 3.6 -3.7 10 9.4 -1.5 bk @x,24,8,3.6,-3.7; b 11 10.6 13 13 11.4 16 md; at barrel 8 6.4 0''', dict(H=2.1), 'gun_57mm_barrel', 'barrel', 14)
    part('gun_57mm_barrel', 'gun_57mm_mount', 'Barrel for the 57 mm gun.', '''
        z 8 8 1.5 14 26 md; z 8 8 0.8 -12 14 br; z 8 8 1.05 -15.8 -12 br; b 7.4 7.4 -15.9 8.6 8.6 -15.8 bo''', (8, 8, 24), L=3.9)
    mount('gun_155mm_stealth_mount', '155 mm stealth gun', 'Long, low gun house that hides its barrel when it stops firing.', '''
        y 8 8 11 0 1.2 md; frustum -1 1.2 -15 17 8 27 4.2 gh top=gp; frustum 3.4 8 -6 12.6 11 24 2 gp; b 6.4 3 -14.6 9.6 8.6 -10 bk @x,30,8,3,-14.6
        b 7 11 8 9 11.8 12 md; at barrel 8 6 -6''', dict(L=9.4), 'gun_155mm_stealth_barrel', 'barrel', 10)
    part('gun_155mm_stealth_barrel', 'gun_155mm_stealth_mount', 'Long 155 mm barrel.', '''
        b 6.4 6.4 22 9.6 9.6 31 md; z 8 8 1.05 -13 24 br; z 8 8 1.3 -15.8 -12.4 br; z 8 8 1.4 8 12 gp; b 7.2 7.2 -15.9 8.8 8.8 -15.8 bo''', (8, 8, 30), L=8.4)
    mount('gun_130mm_mount', 'Twin 130 mm gun', 'Cold War twin gun house: tall, rounded and heavy.', '''
        y 8 8 13 0 1.6 md; b -4 1.6 -6 20 11 26 gh up=gp; b -4 1.6 -9 20 10.4 -6 gh @x,20,8,1.6,-6; b -2 11 -3 18 14 24 gp
        b -2 10.8 -6 18 13.8 -3 gp @x,26,8,11,-3; bb -4 10.4 -4 -1.6 11.4 25 gp @z,-42,-4,11,10; bb 2.4 4.6 -9.6 5.6 10.6 -7 bk @x,20,4,1.6,-6
        b 1 14 12 5 15 16 md; b 11 14 8 14 15.6 11 md; at barrels 8 7.4 -5''', dict(W=4.6), 'gun_130mm_barrels', 'barrels', 12)
    part('gun_130mm_barrels', 'gun_130mm_mount', 'Pair of 130 mm barrels.', '''
        zz 4 8 1 -13 24 br; zz 4 8 1.25 -15.8 -12.6 br; zz 4 8 1.5 14 28 gp; bb 3.3 7.3 -15.9 4.7 8.7 -15.8 bo; b 2.4 6.4 24 13.6 9.6 30 md''', (8, 8, 28), L=7.0)
    mount('gun_35mm_mount', '35 mm anti-air gun', 'Compact gun that throws clouds of fragments at missiles and drones.', '''
        y 8 8 9 0 1.4 md; y 8 8 7.6 1.4 3 gp; frustum 0 3 1 16 13 19 4 gh top=gp; b 5.6 5 0.4 10.4 12 4 bk @x,20,8,5,0.4; b 6 13 8 10 14 13 md; at barrel 8 8.6 4''',
          dict(H=2.0), 'gun_35mm_barrel', 'barrel', 15)
    part('gun_35mm_barrel', 'gun_35mm_mount', 'Barrel for the 35 mm gun.', '''
        z 8 8 1.6 12 24 md; z 8 8 0.7 -14 12 br; z 8 8 1.3 -15.8 -13 md; b 7.4 7.4 -15.9 8.6 8.6 -15.8 bo''', (8, 8, 22), L=3.2)
    mount('gun_25mm_mount', '25 mm deck gun', 'Remote deck gun on a pedestal, with its own camera and ammunition box.', '''
        y 8 8 5 0 1 md; y 8 8 3 1 7 gp; b 2 7 4 14 9 13 gh; b 2 9 5 4.6 16 12 gp; b 11.4 9 5 14 16 12 gp; b 14 8.4 4 18 15 12 ol
        b -0.6 12 4.6 2 15.8 8.6 md north=lens; at barrel 8 12.4 8''', dict(H=2.3), 'gun_25mm_barrel', 'barrel', 10)
    part('gun_25mm_barrel', 'gun_25mm_mount', 'Chain gun for the 25 mm mount.', '''
        b 6 6 10 10 10 26 md; z 8 8 0.75 -13 10 br; z 8 8 1.1 -15.8 -12.6 br; b 7.4 7.4 -15.9 8.6 8.6 -15.8 bo; b 10 6.6 12 13 9 16 ol''', (8, 8, 18), L=3.0)
    mount('machine_gun_twin_mount', 'Twin .50 machine guns', 'Two heavy machine guns on a pintle, with a shield.', '''
        y 8 8 5 0 1 md; y 8 8 2 1 13 gp; b 5.6 13 6 10.4 15 11 md; bb -3 9 3 6 23 3.7 gp; b 6 9 3 10 13.6 3.7 gp; at guns 8 16.6 8''',
          dict(H=1.8), 'machine_gun_twin_guns', 'guns', 6)
    part('machine_gun_twin_guns', 'machine_gun_twin_mount', 'Pair of heavy machine guns.', '''
        bb 5 6.6 6 7 9.4 20 md; zz 6 8 0.55 -13 6 br; zz 6 8 0.8 -2 6 md; bb 1.6 6.2 9 5 10 14 ol; b 5 7.4 20 11 8.6 22 md; bb 5.4 8.2 22 6.6 9.2 25 grip''', (8, 8, 12), L=1.7)
    mount('machine_gun_remote', 'Remote machine gun', 'Machine gun on a small remote-controlled station.', '''
        y 8 8 5.6 0 1.4 md; y 8 8 3.6 1.4 6 gp; b 3 6 5 13 8 12 gh; b 3 8 6 5 15 11 gp; b 11 8 5 15 14.6 12 md north=lens; b 5.4 10 5 8.6 13.4 18 md
        z 7 11.8 0.6 -13 5 br; z 7 11.8 0.85 -14.4 -12.6 br; b 0 8.6 6 3 13 11 ol; b 5.8 15 7 9 15.8 10 dm''', dict(H=1.35))
    mount('grenade_launcher', 'Grenade machine gun', 'Automatic grenade launcher on a pintle.', '''
        y 8 8 5 0 1 md; y 8 8 1.9 1 13 gp; b 6 13 6 10 14.6 11 md; b 5.6 14.6 3 10.4 18.6 17 md; z 8 16.6 1.3 -7 3 br; z 8 16.6 1.5 -8 -6.4 br
        b 10.4 13.6 5 15 18 11 ol; b 6 15.6 17 10 17.4 18.6 bk; bb 5.4 15.4 18.6 6.6 18 20 grip''', dict(H=1.45))
    # ------------------------------------------------------------ close-in defence
    mount('ciws_30mm_mount', '30 mm close-in gun', 'Heavy close-in gun: a seven-barrel cannon under two radars.', '''
        y 8 8 11 0 1.4 md; y 8 8 9.6 1.4 3.4 gp; b 0 3.4 -1 16 7 19 gh up=gp; bb 0 7 3 3.4 19 15 gp; b 3.4 7 11 12.6 19 17 gh; b 3.4 17 2 12.6 21 16 gp
        z 8 19.2 3 -2 2 dm; z 8 19.2 1.4 -3.2 -2 md; y 8 10 1.2 21 24 md; b 1.4 24 8 14.6 27.4 11.6 dm; bb 3.6 21 3 6 23 6 md north=lens; at barrels 8 12 6''',
          dict(H=3.7), 'ciws_30mm_barrels', 'barrels', 8)
    part('ciws_30mm_barrels', 'ciws_30mm_mount', 'Seven-barrel 30 mm cannon.', '''
        z 8 8 2.7 10 22 gp; z 8 8 2.1 6 10 md; z 8 8 0.55 -12 6 br; zz 6.7 8 0.5 -12 6 br; zz 7.3 9.2 0.5 -12 6 br; zz 7.3 6.8 0.5 -12 6 br
        z 8 8 2.15 -12.4 -11 md front=bo; z 8 8 2.15 -3 -1.8 md''', (8, 8, 16), L=3.6)
    mount('ciws_missile_mount', 'Gun-and-missile close-in system', 'Two gatling guns and eight missiles on one mount.', '''
        y 8 8 11 0 1.4 md; y 8 8 9 1.4 4 gp; b 1 4 0 15 9 18 gh up=gp; b 4 9 5 12 18 15 gp; b 4.6 18 6 11.4 20 13 gh; z 8 14 2.6 3 5 dm; b 5 20 8.4 11 25 9.6 mm; y 8 9 1 20 21 md
        b 9.2 18.6 4.4 11 20.4 6 md north=lens; at arms 8 12 8''', dict(H=3.4), 'ciws_missile_arms', 'arms', 10)
    part('ciws_missile_arms', 'ciws_missile_mount', 'Guns and missile tubes that elevate together.', '''
        bb 1 6 4 4 10 16 gh; zz 1.6 7 1.7 -4 12 md; zz 1.6 7 1.3 -11 -4 br; zz 1.6 7 1.5 -11.6 -10.4 md front=bo
        zz -3.4 11.8 1.35 -9 14 ol front=cv; zz -0.4 11.8 1.35 -9 14 ol front=cv; zz -3.4 14.8 1.35 -9 14 ol front=cv; zz -0.4 14.8 1.35 -9 14 ol front=cv
        bb -5 10.2 -2 1.2 16.4 -0.6 md; bb -5 10.2 8 1.2 16.4 9.4 md''', (8, 8, 8), L=3.4)
    mount('ciws_rocket_mount', 'Missile close-in system', 'Eleven small missiles on a mount with its own white radar dome.', '''
        y 8 8 6.6 0 1.2 md; y 8 8 5.8 1.2 3.2 gh; b 3.2 3.2 3.4 12.8 6.4 13.4 gh up=gp; bb 2.4 6 5 4 16 11.6 gp; b 4 6.4 9.6 12 12 13.8 md; b 4.2 14 5.2 11.8 16.6 12.4 gp
        y 8 8.8 4.5 16.4 26 dm; dome 8 8.8 4.5 26 5 dm; at box 8 11 8''', dict(H=4.6), 'ciws_rocket_box', 'box', 12)
    part('ciws_rocket_box', 'ciws_rocket_mount', 'Box of eleven missiles.', '''
        b 4.4 5 -8 11.6 11.2 16 gh; b 4.2 4.8 -9 11.8 11.4 -8 md north=rocket_face; p north; b 4.2 4.8 4 11.8 11.4 5 gp''', (8, 8, 6), L=3.0)
    # ------------------------------------------------------------ missile launchers
    mount('sea_missile_launcher_mount', 'Eight-cell missile launcher', 'Turning box launcher for eight air-defence missiles.', '''
        y 8 8 8 0 1.4 md; y 8 8 5.4 1.4 6 gp; b 1 6 4 15 8.4 13 gh; bb -1.4 6 4.6 1.2 16 12 gp; y 8 8 2 8.4 9.4 md; at box 8 13 8''',
          dict(H=2.6), 'sea_missile_launcher_box', 'box', 18)
    part('sea_missile_launcher_box', 'sea_missile_launcher_mount', 'Eight missile cells in two blocks.', '''
        bb -5.6 3 -12 1 13.4 22 gh; bb -5.8 2.8 -13 1.2 13.6 -12 gp; b 1 6.4 -4 15 9.8 12 md
        bb -5.2 8.4 -13.1 0.6 13.2 -13 tube_cover; p north; bb -5.2 3.2 -13.1 0.6 8 -13 tube_cover; bb -5.8 2.8 8 1.2 13.6 9 gp''', (8, 8, 6), L=4.2)
    mount('strike_missile_launcher', 'Strike missile launcher', 'Four square canisters crossed on a low rack.', '''
        b 0 0 0 16 1 16 md; bb 0.4 1 1 2 6 3 md; bb 0.4 1 12 2 4 14 md
        b 1.4 4 -12 7.2 9.4 24 gh @x,14,4,5,8; b 1.2 3.8 -13 7.4 9.6 -12 gp @x,14,4,5,8; b 8.8 4 -12 14.6 9.4 24 gh @x,14,12,5,8; b 8.6 3.8 -13 14.8 9.6 -12 gp @x,14,12,5,8
        b 1.4 10 -12 7.2 15.4 24 gh @x,14,4,5,8; b 1.2 9.8 -13 7.4 15.6 -12 gp @x,14,4,5,8; b 8.8 10 -12 14.6 15.4 24 gh @x,14,12,5,8; b 8.6 9.8 -13 14.8 15.6 -12 gp @x,14,12,5,8
        b 0.8 9.4 0 15.2 10 2 md @x,14,8,5,8; b 0.8 9.4 14 15.2 10 16 md @x,14,8,5,8''', dict(L=4.6))
    mount('armored_box_launcher_base', 'Armored missile box', 'Armoured box that lifts to fire four cruise missiles.', '''
        b -2 0 -8 18 2 28 md; b -1 2 -6 17 4 27 gp; bb -1 4 20 1 9 26 gh; b 4 4 0 12 5 16 md; at box 8 7 23''', dict(L=7.2), 'armored_box_launcher_box', 'box', 24)
    part('armored_box_launcher_box', 'armored_box_launcher_base', 'The box itself, with its four muzzle doors.', '''
        b 0 4 -14 16 13 28 gh up=gp; b -0.2 3.8 -15 16.2 13.2 -14 gp; bb 0.6 8.7 -15.1 7.6 12.9 -15 tube_cover; p north; bb 0.6 4.1 -15.1 7.6 8.3 -15 tube_cover; b 7.6 4 -13 8.4 13.4 27 md
        bb -0.4 7 -4 0 10 0 md; bb -0.4 7 12 0 10 16 md''', (8, 6, 24), L=6.8)
    mount('asroc_launcher_mount', 'Anti-submarine rocket box', 'Eight-cell "matchbox" launcher for rocket-thrown torpedoes.', '''
        y 8 8 9 0 1.4 md; y 8 8 7 1.4 5 gp; b 0 5 3 16 7 15 gh; bb -2 5 5 0.4 14 13 gp; at box 8 11.4 8''', dict(H=2.3), 'asroc_launcher_box', 'box', 20)
    part('asroc_launcher_box', 'asroc_launcher_mount', 'Eight cells, two by four.', '''
        b 0.8 3.4 -11 15.2 13 21 gh; b 0.4 3 -12 15.6 13.4 -11 gp; bb 4.6 8.4 -12.1 7.8 13 -12 tube_cover; bb 1 8.4 -12.1 4.2 13 -12 tube_cover; bb 4.6 3.4 -12.1 7.8 8 -12 tube_cover; bb 1 3.4 -12.1 4.2 8 -12 tube_cover
        b 0.4 3 4 15.6 13.4 5 md; b 0.4 3 20 15.6 13.4 21.6 gp''', (8, 8, 6), L=4.9)
    mount('vls_large', 'Large vertical launcher', 'Three big deck cells for hypersonic missiles.', '''
        b -3 0 -15 19 1.4 31 gp; b -2.4 1.4 -14.4 18.4 1.8 30.4 md; y 8 -7 6.4 1.8 3 gh back=cell_hatch; y 8 8 6.4 1.8 3 gh back=cell_hatch; y 8 23 6.4 1.8 3 gh back=cell_hatch
        bb -2 1.8 -9 0.6 3.4 -5 md; bb -2 1.8 6 0.6 3.4 10 md; bb -2 1.8 21 0.6 3.4 25 md''', dict(L=7.4))
    mount('vls_side_4cell', 'Deck-edge vertical launcher', 'Four cells in a row for the edge of the deck.', '''
        b 2 0 -14 14 1.6 30 gp; b 3 1.6 -13 11 2.6 -3 cell_hatch; p up; b 3 1.6 -2.4 11 2.6 7.6 cell_hatch; p up; b 3 1.6 8.2 11 2.6 18.2 cell_hatch; p up; b 3 1.6 18.8 11 2.6 28.8 cell_hatch; p up
        b 11.4 1.6 -13 13.4 2.2 29 md''', dict(L=4.4))
    mount('torpedo_tubes_twin', 'Heavy torpedo tubes', 'Pair of fixed 533 mm tubes for wire-guided torpedoes.', '''
        zz 4.4 5.6 2.9 -14 26 gp front=cv; zz 4.4 5.6 3.2 -14.4 -12.6 md; zz 4.4 5.6 3.2 0 1.2 md; zz 4.4 5.6 3.2 14 15.2 md; zz 4.4 5.6 3.2 26 28 gh back=cv
        b 0 0 -8 16 2.4 -5 md; b 0 0 18 16 2.4 21 md; b 7 6 4 9 9 12 md; b 6.6 9 7 9.4 10.4 9.6 rd''', dict(L=7.2))
    mount('drone_launcher', 'Drone launcher', 'Rack of twelve tubes that launches a swarm of small drones.', '''
        b 1 0 2 15 1 16 md; bb 1.4 1 3 3 5 5 md; bb 1.4 1 13 3 3 15 md
        b 1 4 -8 15 15 18 gh @x,26,8,4,14; b 0.8 3.8 -9 15.2 15.2 -8 md north=rocket_face @x,26,8,4,14; p north; b 0.8 3.8 5 15.2 15.2 6 gp @x,26,8,4,14; b 4 15 4 12 16.4 10 md @x,26,8,4,14''', dict(H=1.9))
    # ------------------------------------------------------------ electronic and other
    mount('acoustic_device', 'Acoustic hailer', 'Dish that hails or drives off boats with sound.', '''
        y 8 8 5 0 1 md; y 8 8 1.8 1 12 gp; bb 1 12 7 2.4 22 9 md; b 1 12 7 15 13.4 9 md; z 8 19 6.4 5.6 7.6 bk front=rocket_face; z 8 19 5 7.6 9 md; z 8 19 2.4 9 10.6 gp''', dict(H=1.7))
    mount('drone_jammer', 'Drone jammer', 'Flat antenna panels that cut a drone off from its pilot.', '''
        y 8 8 6 0 1.4 md; y 8 8 3.6 1.4 8 gp; b 3 8 5 13 10 12 gh; bb 1 10 6 3 20 10 gp; b 3 11 3.4 13 23 5.4 ad @x,-8,8,11,5; b 3.4 11.4 5.4 12.6 22 8 gp @x,-8,8,11,5
        b 13 16 5 16.4 20 9 md north=lens; b 6.4 23 5 9.6 25 7.4 dm''', dict(H=2.4))
    mount('decoy_launcher_turning', 'Turning decoy launcher', 'Aims flares, chaff and decoys to either side.', '''
        y 8 8 7 0 1.4 md; y 8 8 4.6 1.4 6 gp; b 2 6 4 14 8 12 gh; b 2 8 0 14 18 14 gh @x,26,8,8,10; b 1.8 7.8 -1 14.2 18.2 0 md north=rocket_face @x,26,8,8,10; p north; bb 0.6 7 6 2 13 11 md''', dict(H=1.9))
    mount('microwave_emitter', 'Microwave weapon', 'Fries the electronics of drones and small boats.', '''
        y 8 8 9 0 1.4 md; y 8 8 7 1.4 5 gp; b 0 5 1 16 8 17 gh up=gp; bb 0 8 6 2.4 20 14 gp; b 2.4 9 1 13.6 25 4 ad @x,-10,8,9,4; b 2.8 9.6 4 13.2 24 8 gp @x,-10,8,9,4; b 3.4 8 9 12.6 17 16 gh
        b 6 25 4 10 26.4 8 md @x,-10,8,9,4''', dict(H=3.0))
    return out
