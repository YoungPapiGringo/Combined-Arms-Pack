"""More submarine and deck gear."""
from spec import model

S, D = 'sub_gear', 'deck_gear'


def build():
    out = []

    def sub(name, label, notes, spec, size, *rest):
        model(out, 'submarine/' + name, notes, spec, size, (S, label, *rest))

    def deck(name, label, notes, spec, size, *rest):
        model(out, 'naval/' + name, notes, spec, size, (D, label, *rest))

    # ------------------------------------------------------------ submarine
    sub('photonics_mast', 'Camera mast', 'Modern periscope: a mast with day, night and laser cameras.', '''
        y 8 8 3 0 6 md; y 8 8 2 6 34 gp; b 5.4 34 4.6 10.6 42 11.4 gh; y 8 8 2.4 42 44 dm; b 6.2 35 4.4 9.8 37.6 4.6 gl; b 6.8 38.6 4.4 9.2 40.8 4.6 lens; b 5.2 36 6 5.4 40 10 md''', dict(H=4.0))
    sub('comms_mast', 'Communications mast', 'Radio mast with a satellite ball on top.', '''
        y 8 8 3 0 6 md; y 8 8 1.8 6 32 gp; y 8 8 3 32 36 gp; dome 8 8 3.2 36 5 dm; bb 4.4 14 7.6 6.2 15 8.4 md; bb 4 10 7.7 4.6 30 8.3 ml''', dict(H=4.2))
    sub('radar_mast', 'Submarine radar mast', 'Small folding search radar.', '''
        y 8 8 3 0 6 md; y 8 8 1.8 6 30 gp; b 6 30 6 10 33 10 gh; b -1 33 6.4 17 37 9.4 gp north=ad''', dict(H=3.6))
    sub('towed_array_reel', 'Towed sonar reel', 'Winch drum holding hundreds of metres of listening cable.', '''
        b 0 0 0 16 1.4 16 md; bb 0 1.4 5 1.4 11 11 gp; x 9 8 6.8 1.4 2.6 gh; x 9 8 6.8 13.4 14.6 gh; x 9 8 5.2 2.6 13.4 bk; x 9 8 1 0 16 md; x 9 8 5.5 4 4.6 md; x 9 8 5.5 7 7.6 md; x 9 8 5.5 10 10.6 md
        b 15 7 6 18 11 10 yl; b 5 1.4 -3 11 3 0 md; z 8 5 0.8 -6 4 bk''', dict(H=2.4))
    sub('bow_plane', 'Bow plane', 'Folding diving plane for the bow or sail.', '''
        x 8 8 2.4 -2 2 md; b 1 7 3 20 9 13 bk; b 2 7.4 1.6 20 8.6 3 bk; b 1 7.4 13 19 8.6 15 bk; b 1 6.8 12.6 20 9.2 13 md''', dict(W=3.0))
    sub('missile_hatch', 'Ballistic missile hatch', 'Round deck hatch, open over its launch tube.', '''
        y 8 8 11 0 1.6 bk; y 8 8 9.2 1.6 1.9 cv; y 8 8 8.2 1.7 2 bo; b 3 0.6 17.6 13 3.4 20.4 md
        z 8 13.6 9.8 18.6 20.4 bk front=ns; z 8 13.6 7.6 17.8 18.6 md; b 5.4 2 18 10.6 6 20.8 md''', dict(W=2.9))
    sub('escape_hatch', 'Escape hatch', 'Escape trunk hatch with its white rescue ring.', '''
        y 8 8 11 0 0.7 bk; y 8 8 8.4 0.7 1 wh; y 8 8 7 0.8 1.6 bk; y 8 8 5.6 1.6 3 md; b 7.4 3 3.6 8.6 3.8 12.4 ml; b 3.6 3 7.4 12.4 3.8 8.6 ml; b 6.4 1.6 13 9.6 3.6 15 md''', dict(W=1.6))
    sub('torpedo_rack', 'Torpedo room rack', 'Two-high loading rack with four torpedoes.', '''
        bb -3 0 -6 -1.8 22 -4.6 yl; bb -3 0 20 -1.8 22 21.4 yl; b -3 1 -6 19 2 -4.6 md; b -3 1 20 19 2 21.4 md; b -3 11 -6 19 12 -4.6 md; b -3 11 20 19 12 21.4 md
        zz 3 5.2 3.2 -14 26 np; zz 3 15.2 3.2 -14 26 np; zz 3 5.2 2.4 -16 -14 mg; zz 3 15.2 2.4 -16 -14 mg; zz 3 5.2 2.2 26 30 md; zz 3 15.2 2.2 26 30 md; zz 3 5.2 3.3 -9 -8 yl; zz 3 15.2 3.3 -9 -8 yl''', dict(L=5.8))
    sub('pump_jet', 'Pump-jet', 'Shrouded propulsor for a quiet modern submarine.', '''
        z 8 8 2.4 -8 16 bk; boat 8 8 2.4 16 22 md; fins 8 8 2 9.6 4 7 ml; fins 8 8 2 9.6 4 7 ml x; z 8 8 3 3 8 md
ring 8 8 11 0 13 1.4 bk; ring 8 8 10.4 13 16 1.4 bk; fins 8 8 2 10 10 12.4 md x; ring 8 8 11.2 0.6 1.6 1.4 md''', dict(W=4.4), None, None, 0)
    sub('sonar_sphere', 'Bow sonar sphere', 'Ball of listening elements for inside the bow.', '''
        y 8 8 4 0 3 md; y 8 8 6.4 3 5 lg; y 8 8 8.6 5 8 lg; y 8 8 9.6 8 14 lg; y 8 8 8.6 14 17 lg; y 8 8 6.4 17 19 lg; y 8 8 3.6 19 20 md
        y 8 8 9.75 9 9.4 bk; y 8 8 9.75 12.6 13 bk; y 8 8 8.75 6.2 6.6 bk; y 8 8 8.75 15.4 15.8 bk'''.replace('lg', 'dots_part'), dict(H=3.6))
    sub('dry_deck_shelter', 'Dry-deck shelter', 'Hangar on a submarine deck for divers and their mini-sub.', '''
        z 8 9 7.4 -14 24 bk; z 8 9 6.2 -15 -14 md; z 8 9 5 -15.6 -15 bk; boat 8 9 7.4 24 30 bk 4; z 8 9 7.7 -13 -12 md; z 8 9 7.7 4 5 md; z 8 9 7.7 22 23 md; b 1 0 -10 15 3 22 bk; y 8 14 3 15 18 bk; bb 6.4 5 -15.8 7 13 -15.6 ml''', dict(L=11.0))
    sub('mini_sub', 'Diver delivery mini-sub', 'Small wet submarine that carries divers.', '''
        z 8 6 4.4 -10 18 bk; nose 8 6 4.4 -15 -10 bk 3; boat 8 6 4.4 18 25 bk 4; b 5 9.6 -8 11 11.4 0 gl; b 5 9.6 4 11 10.6 14 md; b 1 5.6 -8 15 6.4 -5 bk; fins 8 6 2 6 21 24 md; z 8 6 0.8 25 26 md; fins 8 6 0.6 2.6 26 26.6 br x
        bb 2.6 9 -6 3.8 10 12 ml''', dict(L=6.7))
    # ------------------------------------------------------------ deck
    deck('sonar_towed', 'Variable-depth sonar', 'Finned sonar body in its stern cradle.', '''
        b -2 0 2 18 1.6 24 md; bb -1.6 1.6 4 0 15 6 yl; bb -1.6 1.6 18 0 11 20 yl; b -1.6 14 4 17.6 16 6 yl; bb -1.4 13 5 -0.2 14.4 21 yl @x,14,-0.8,14,5
        z 8 8 3.4 -6 14 yl; nose 8 8 3.4 -10 -6 yl 3; boat 8 8 3.4 14 19 yl 3; fins 8 8 2 6 14 18 bk; b 7.6 11 -2 8.4 16 2 bk; x 18 5 2 3 13 md; b 7.6 14 -4 8.4 15 5 bk''', dict(L=5.0))
    deck('windlass', 'Anchor windlass', 'Chain wheel and drum that raise the anchor.', '''
        b 0 0 0 16 1.6 16 md; bb 1 1.6 5 3 11 11 gp; x 8 8 4.6 3 5 md; x 8 8 3.4 5 7.6 rd; x 8 8 4.6 7.6 9.6 md; x 8 8 1.4 -3 19 ml; x 8 8 3 -3 0.6 gp; x 8 8 3 15.4 19 gp; b 9.6 1.6 9 13 9 15.6 gh; b 5.4 6.6 -6 7.2 8.2 5 md; y 14 2 1 1.6 5 rd''', dict(W=2.8))
    deck('mooring_winch', 'Mooring winch', 'Winch with a drum of thick rope.', '''
        b 0 0 0 16 1.4 16 md; bb 1.4 1.4 4 2.6 12 12 gp; x 8 8 5.6 2.6 3.6 gp; x 8 8 5.6 10 11 gp; x 8 8 3.8 3.6 10 rope; b 11 1.4 4.4 15 9 13 gh; x 8 8 1.2 -2 2 ml; x 8 8 2.6 -2.4 0.6 gp; b 12 9 8 13 14 9 md; b 11.4 13.6 7.4 13.6 15 9.6 rd''', dict(W=2.2))
    deck('boat_davit', 'Boat davit', 'Crane arms that lower the ship’s boat over the side.', '''
        b -6 0 6 22 1 14 md; bb -5 1 8 -2.6 22 12 gh; bb -5 20 -8 -2.6 23 12 gh; bb -4.8 12 -1.4 -2.8 14 11 gh @x,-42,-3.8,13,11; bb -4.4 12 -7.4 -3.2 20 -6.8 bk; bb -5.2 10 -8.4 -2.4 12 -6 yl; b -2.6 16 9 18.6 17.6 11 gp; b 3 1 7 13 7 13 gp; x 8.6 10 2.4 3 13 md''', dict(H=4.6))
    deck('hose_reel', 'Fire hose reel', 'Red hose reel for a bulkhead or passageway.', '''
        b 1 0 13 15 16 14.4 gp; x 8 8 1 5 11 md; x 8 7.4 6.4 4.4 5.4 rd; x 8 7.4 6.4 10.6 11.6 rd; x 8 7.4 4.8 5.4 10.6 dm; b 7 1.6 1 9 3 4 md; b 6 2 0.4 10 2.8 1.2 yl; b 2 3 12 4 13 13 rd''', dict(H=1.0))
    deck('replenishment_post', 'Refuelling-at-sea post', 'Post, saddle and hose for passing fuel between ships.', '''
        b 2 0 2 14 1.4 14 md; b 5.6 1.4 6 10.4 46 10.6 gh; b 5 40 5 11 44 6 gp; bb 5 1.4 11 6.4 40 12 gp @x,9,5.7,40,11; b 3.4 30 1 12.6 32 6 yl; z 8 27 1.8 -14 6 bk; b 6.8 28.8 -12 9.2 33 -10.6 yl; b 6.8 28.8 -4 9.2 33 -2.6 yl; b 7.6 33 -14 8.4 33.6 6 ml
        z 8 27 2.4 5 7 rd; b 7 1.4 4.6 9 27 6 bk''', dict(H=7.0))
    deck('fire_monitor', 'Water cannon', 'Remote water and foam cannon for fire-fighting.', '''
        y 8 8 5 0 1 rd; y 8 8 2.6 1 9 rd; b 5 9 5 11 13 12 rd; z 8 12 2 -8 6 rd; z 8 12 2.8 -11 -8 md front=bo; x 11 9 3 3.4 5 ml; b 6.6 13 8 9.4 17 10 md''', dict(H=1.7))
    deck('vent_cowl', 'Cowl vent', 'Classic horn-shaped air vent.', '''
        y 8 8 4 0 1 md; y 8 8 3 1 12 dm; b 4.6 12 5 11.4 18 13 dm; z 8 16 5.6 1 5.4 dm front=bo; z 8 16 6 0.4 1.6 rd front=bo''', dict(H=1.8))
    deck('big_eyes', 'Lookout binoculars', 'Giant pedestal binoculars for the bridge wing.', '''
        y 8 8 5 0 1 md; y 8 8 1.8 1 14 gp; b 5.4 14 5.6 10.6 16 10.4 md; zz 5.4 18.6 2 -3 9 gh front=lens; zz 5.4 18.6 1.2 9 14 md back=ns; b 5.4 17.6 2 10.6 19.6 8 gh; bb 2 16 10 3.2 17 17 md; bb 3 16 10 5 17 11 md''', dict(H=1.55))
    deck('ships_bell', 'Ship’s bell', 'Brass bell on its bracket.', '''
        b 3 0 6 13 1 10 wd; bb 3.4 1 7.2 4.6 14 8.8 wd; b 3.4 14 7 12.6 15.4 9 wd; y 8 8 1 12.6 14 brass; y 8 8 2 11 12.6 brass; y 8 8 2.8 7.4 11 brass; y 8 8 3.6 6 7.4 brass; y 8 8 0.8 4.6 6 md; b 7.8 2 7.8 8.2 4.6 8.2 rope''', dict(H=0.8))
    deck('foghorn', 'Foghorn', 'Pair of trumpet horns for the mast.', '''
        y 8 8 4 0 1 md; y 8 8 1.6 1 6 gp; b 4 6 7 12 8 12 gp; zz 5 10 1 -4 11 brass; zz 5 10 1.8 -7 -4 brass; zz 5 10 2.6 -9 -7 brass front=bo; zz 5 10 1.8 9 12 md''', dict(H=0.8))
    deck('gangway', 'Gangway', 'Boarding ramp with rails and canvas sides.', '''
        b 2 0 -14 14 1.2 30 al; bb 1.6 1.2 -14 2.4 12 -13 ml; bb 1.6 1.2 0 2.4 12 1 ml; bb 1.6 1.2 14 2.4 12 15 ml; bb 1.6 1.2 29 2.4 12 30 ml; bb 1.6 11.4 -14 2.4 12.2 30 ml; bb 1.8 2.4 -13 2.2 10.6 29 dm
        b 2.6 1.2 -8 13.4 1.6 -7.4 md; b 2.6 1.2 -2 13.4 1.6 -1.4 md; b 2.6 1.2 4 13.4 1.6 4.6 md; b 2.6 1.2 10 13.4 1.6 10.6 md; b 2.6 1.2 16 13.4 1.6 16.6 md; b 2.6 1.2 22 13.4 1.6 22.6 md; x 0 -13 1.4 3 13 ty''', dict(L=6.0))
    deck('raft_rack', 'Life raft rack', 'Four raft canisters stacked at the rail.', '''
        b -4 0 1 20 1.4 15 md; bb -4 1.4 2 -3 18 3 gp; bb -4 1.4 13 -3 18 14 gp; b -4 9.6 2 20 10.4 14 gp
        x 5.6 8 4 -2.4 7 dm; x 5.6 8 4 9 18.4 dm; x 14.4 8 4 -2.4 7 dm; x 14.4 8 4 9 18.4 dm; x 5.6 8 4.2 1.6 2.4 or; x 5.6 8 4.2 13.4 14.2 or; x 14.4 8 4.2 1.6 2.4 or; x 14.4 8 4.2 13.4 14.2 or''', dict(W=3.2))
    deck('paravane', 'Paravane', 'WW2 winged float that cuts mine cables.', '''
        b 2 0 0 14 1 3 wd; b 2 0 13 14 1 16 wd; z 8 6 2.6 -4 18 rd; nose 8 6 2.6 -8 -4 yl 3; boat 8 6 2.6 18 23 rd 3; b -4 5.6 -1 20 6.4 4 gp; bb -4.6 3 -1 -4 9 4 gp; fins 8 6 1.4 5 20 23 gp''', dict(L=2.8))
    deck('cable_reel', 'Cable reel', 'Reel of degaussing or shore-power cable.', '''
        bb 2 0 2 3 1.4 14 md; bb 2 1 7 3 9 9 md; x 8.6 8 7.4 3 4.2 yl; x 8.6 8 7.4 11.8 13 yl; x 8.6 8 5.6 4.2 11.8 bk; x 8.6 8 1.2 1.6 14.4 ml''', dict(H=1.3))
    deck('satcom_dome_large', 'Large satellite dome', 'Big white dome on a short tower, for broadband at sea.', '''
        y 8 8 6 0 1.4 md; y 8 8 4.6 1.4 7 gp; y 8 8 6 7 8 md; y 8 8 7.4 8 11 dm; y 8 8 8.6 11 17 dm; dome 8 8 8.6 17 8 dm; y 8 8 8.75 13.6 14 gp; b 6 2 3 10 6.6 3.6 md''', dict(H=3.4))
    deck('deck_locker', 'Deck locker', 'Steel locker with double doors for deck gear.', '''
        b 0 0 3 16 1 15 md; b 0 1 3 16 16 15 gh; b 0.6 1.6 2.6 7.8 15.4 3 gp; b 8.2 1.6 2.6 15.4 15.4 3 gp; b 6.4 7 2 7.2 10 2.6 md; b 8.8 7 2 9.6 10 2.6 md; b 2 12 2.4 6.4 14 2.6 rd; b 9.6 12 2.4 14 14 2.6 yl''', dict(H=1.3))
    deck('signal_flags', 'Signal flag hoist', 'Line of signal flags to run up from a halyard.', '''
        y 8 8 1.2 0 1 md; b 7.7 1 7.7 8.3 34 8.3 rope; b 0 2 7.9 8 17 8.1 signal_flags; p north; pm south; b 0 17.6 7.9 8 32.6 8.1 signal_flags; p north; pm south''', dict(H=3.6))
    deck('smoke_float', 'Smoke float', 'Drops from the rail and lays a smoke screen.', '''
        b 1 0 3 15 1 13 md; bb 1 1 5 2 6 11 md; x 7 8 4.2 2 14 gp; x 7 8 4.4 4 5 or; x 7 8 4.4 11 12 or; y 8 8 1.4 11 13.4 md; x 7 8 2 14 15.4 md''', dict(W=1.4))
    return out
