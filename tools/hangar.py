"""Hangar bay and flight deck: for aircraft carriers and amphibious assault ships."""
from spec import model

G, F = 'hangar', 'flight_deck'


def build():
    out = []

    def add(name, label, notes, spec, size, group=G, *rest):
        model(out, 'hangar/' + name, notes, spec, size, (group, label, *rest))

    # ------------------------------------------------------------ vehicles and carts
    add('tow_tractor', 'Tow tractor', 'Low yellow tractor that pulls aircraft around the deck.', '''
        b 0 2.4 -10 16 8 22 yellow_metal; b 0 8 -10 16 9.4 2 yellow_metal; b 1 8 14 15 10 22 yellow_metal; b 1.6 6 3 14.4 8.2 13.6 bk; bb 2.4 8 9 6.8 13 11 leather; bb 2.4 7.6 5 6.8 9 10 leather; b 9.6 9 2 13 12 3 bk; y 11.4 4 1.6 11.4 12.2 bk
        xx 3 -4 3.2 -0.6 2.4 ty front=wy; xx 3 16 3.2 -0.6 2.4 ty front=wy; bb 1 4 -10.6 4 6.4 -10 lamp_warm; b 5 3 -12 11 4.6 -10 md; b 6.4 3 22 9.6 5 26 md; y 14 18 0.6 10 14 md; y 14 18 1.2 14 16 or; b 0 2.6 21.9 16 5 22.4 hz; glow lamp_warm''', dict(L=3.4))
    add('bomb_cart', 'Bomb cart', 'Trolley that carries bombs and missiles to the aircraft.', '''
        b 1 4 -10 15 5.4 26 yellow_metal; xx 2.4 -5 2.4 -1 1 ty front=wy; xx 2.4 21 2.4 -1 1 ty front=wy; b 7 4 -18 9 5 -10 md; b 5 4.4 -20 11 5.4 -18 grip; b 1 5.4 -4 15 7 -2 md; b 1 5.4 16 15 7 18 md; bb 1 7 -4 2.6 9 -2 md; bb 1 7 16 2.6 9 18 md''', dict(L=2.6))
    add('bomb_loader', 'Weapons loader', 'Lift truck that raises a bomb to the wing.', '''
        b 2 2 2 14 9 24 yellow_metal; xx 3 5 3 -0.6 2 ty front=wy; xx 3 20 3 -0.6 2 ty front=wy; bb 2 2 -14 4 4 2 yellow_metal; xx 1.6 -12 1.6 1.6 4.4 ty; bb 4 6 -12 5.6 8 10 ol @x,24,4.8,7,10; b 3 11.6 -15 13 13 -2 md; bb 3.4 13 -14 5 14.6 -3 md
        b 4 9 18 12 14 23 leather; b 9.6 9 12 10.6 13 13 grip; b 2 9 2.4 14 10.4 8 hz''', dict(L=3.2))
    add('tool_chest', 'Tool chest', 'Red rolling tool chest.', '''
        bb 0 0 3 1.8 1.8 4.8 ty; bb 0 0 11.2 1.8 1.8 13 ty; b -1 1.8 3 17 12 13 rd north=drawers_red; p north; b -1.4 12 2.6 17.4 13 13.4 bk; b 0 13 5 16 17 13 rd; b 0 13.6 4.7 16 16.4 5 st; b 17 9 4 18.4 10 12 st; b 2 13 3 6 14 4.6 yl; b 9 13 3 9.8 13.6 5 ml''', dict(H=1.15))
    add('aircraft_jack', 'Aircraft jack', 'Tripod jack that lifts an aircraft off its wheels.', '''
        tripod 8 15 8 40 1.6 yellow_metal; y 8 8 2.6 1 15 yellow_metal; y 8 8 1.6 15 22 ml; y 8 8 2.2 22 23.4 md; y 8 8 6.6 3 3.8 yellow_metal; b 10 5 7 16 5.8 8 grip''', dict(H=2.0))
    add('work_stand', 'Work stand', 'Wheeled platform with steps for working on aircraft.', '''
        bb -2 0 4 -0.6 1.8 5.8 ty; bb -2 0 24.2 -0.6 1.8 26 ty; bb -1.6 1.8 4 -0.4 20 5.2 yl; bb -1.6 1.8 24.8 -0.4 20 26 yl; b -1.6 18.6 4 17.6 20 26 lt; b -1.6 18.4 4 17.6 18.6 26 md; bb -1.6 31 4 -0.8 32 26 yl; bb -1.6 20 4 -0.8 31 4.8 yl; bb -1.6 20 25.2 -0.8 31 26 yl; b -1.6 31 25.2 17.6 32 26 yl
        b 0 15 0.4 16 16 4 md; b 0 11 -3 16 12 0.6 md; b 0 7 -6.6 16 8 -3 md; b 0 3 -10 16 4 -6.4 md; bb -0.6 1 -11 0.6 19 -9.6 yl @x,48,0,1,-10.3''', dict(H=3.0))
    add('engine_stand', 'Engine stand', 'Jet engine out of its aircraft, on a transport stand.', '''
        b 0 1.8 -10 16 3 26 yellow_metal; bb 0 0 -9 1.6 1.8 -7 ty; bb 0 0 23 1.6 1.8 25 ty; bb 0 3 -6 2 9 -4 yellow_metal; bb 0 3 18 2 9 20 yellow_metal
        z 8 10.4 5.4 -13 -2 al front=fan_part; z 8 10.4 4.4 -2 12 st; z 8 10.4 4.9 2 3.4 md; z 8 10.4 4.9 8 9.4 md; z 8 10.4 3.6 12 20 ex; z 8 10.4 4.2 20 29 md back=bo; bb 2.4 6 -1 4 7.4 11 pi; bb 3 13.6 0 4.6 15 10 brass; b 6 14.6 1 10 16.4 8 md''', dict(L=4.4))
    add('fire_truck', 'Deck fire truck', 'Small fire truck with a foam cannon.', '''
        b 0 2.6 -10 16 9 24 red_metal; xx 3 -4 3.2 -0.6 2.4 ty front=wheel_gray; xx 3 17 3.2 -0.6 2.4 ty front=wheel_gray; b 0 9 8 16 14 24 red_metal; b 1.6 9 1 6.6 13.6 3 leather; b 1.6 9 -2 6.6 10.4 3 leather; y 4 -4.4 1.6 11 11.8 bk; b 0 9 -10 16 11 -6 red_metal
        y 10 14 1.4 14 16 md; z 10 16.6 1.2 4 16 st front=bo; bb 1 4 -10.6 4 6.4 -10 lamp_warm; bb -0.3 10 10 0 13 22 st; b 2 14 18 6 16 22 dm; y 13.4 20 1 14 16 or; b 0 3 23.9 16 5.4 24.4 hz; glow lamp_warm''', dict(L=3.6))
    add('forklift', 'Forklift', 'Forklift for the hangar and stores.', '''
        b 1 2 2 15 10 24 yl; b 2 10 16 14 13 24 bk; xx 3 5 3 -0.4 2.4 ty front=wy; xx 3 20 3 -0.4 2.4 ty front=wy; b 4.6 10 11 11.4 12 17 leather; b 4.6 12 16 11.4 18 17.4 leather; y 8 7 1.8 13 13.8 bk; bb 1 10 4 2 26 5 bk; bb 1 13 21 2 26 22 bk; b 1 25.6 4 15 26.6 22 bk
        bb 3 1 -1 4.6 28 1 md; b 3 26.8 -1 13 28 1 md; b 3 12 -1.4 13 13.4 -0.8 md; b 2 1.6 -2 14 7 -1 md; bb 3.4 1 -16 5.4 2 -1.6 ml''', dict(L=3.3))
    add('fuel_cart', 'Fuel cart', 'Tank and hose reel for refuelling aircraft.', '''
        b 0 3 -10 16 4.4 26 md; xx 2.6 -5 2.6 -1 1 ty front=wy; xx 2.6 20 2.6 -1 1 ty front=wy; z 8 9.6 5.4 -9 15 st; z 8 9.6 5.7 -4 -3 md; z 8 9.6 5.7 9 10 md; y 8 2 1.8 15 16.6 md; b 0 4.4 16 16 13 26 yl; x 9 21 3.6 -1 0 rd; x 9 21 3 -0.8 -1.8 bk'''.replace('-0.8 -1.8', '-2 -1') + '''; b 7 3 -17 9 4 -10 md; bb 2.4 8 15.9 6 11 16.2 screen; b 0 4.6 25.9 16 7 26.3 hz''', dict(L=3.3))
    add('power_cart', 'Power cart', 'Generator cart that starts an aircraft’s engines.', '''
        b 1 3 0 15 13 20 yellow_metal; xx 2.6 4 2.6 -0.4 1.6 ty front=wy; xx 2.6 16 2.6 -0.4 1.6 ty front=wy; bb 0.8 5 2 1 11 9 fan_part; b 3 7 -0.3 13 12 0 screen; y 11 16 1.2 13 16 ex; b 7 3 -8 9 4 0 md; b 5 3.4 -9.4 11 4.4 -8 grip; b 3 13 3 9 14 12 md; x 14.6 8 0.8 3 13 bk''', dict(L=2.0))
    add('hoist', 'Engine hoist', 'Rolling gantry with a chain hoist.', '''
        bb -8 0 -4 -6 2 20 md; bb -8.2 0 -5 -5.8 1.6 -3 ty; bb -8.2 0 19 -5.8 1.6 21 ty; bb -7.8 2 7 -6.2 34 9 yl; bb -7.6 2.6 7.3 -6.4 28 8.7 yl @x,24,-7,28,8; bb -7.5 2.6 7.3 -6.5 28 8.7 yl @x,-24,-7,28,8; b -9 34 6.6 25 37 9.4 yl; b 5 31 6 11 34.4 10 rd; b 7.6 20 7.6 8.4 31 8.4 bk; b 6.6 17 7.4 9.4 20 8.6 md''', dict(H=3.8))
    add('helicopter_dolly', 'Helicopter dolly', 'Low powered dolly that moves a helicopter into its hangar.', '''
        b -2 1 0 18 3.4 18 yellow_metal; b 1 3.4 3 15 5 15 md; b 3 5 5 13 5.6 13 grip; bb -2.6 0 2 -1 2.6 5 ty; bb -2.6 0 13 -1 2.6 16 ty; b 7 1.4 -14 9 2.6 0 md; b 4 2 -16 12 3 -14 grip; b -2 3.4 15.6 18 4.4 18 hz''', dict(L=2.2))
    # ------------------------------------------------------------ racks and stores
    add('missile_rack', 'Missile rack', 'Wheeled rack holding six missiles.', '''
        b -2 1.8 -8 18 3 24 yellow_metal; bb -2 0 -7 -0.4 1.8 -5 ty; bb -2 0 21 -0.4 1.8 23 ty; bb -2 3 -4 -0.8 22 -2.8 yellow_metal; bb -2 3 18.8 -0.8 22 20 yellow_metal; b -2 9 -4 18 10 -2.8 md; b -2 9 18.8 18 10 20 md; b -2 16 -4 18 17 -2.8 md; b -2 16 18.8 18 17 20 md
        zz 3 5.4 1.6 -10 26 ms; zz 3 12.4 1.6 -10 26 ms; zz 3 19.4 1.6 -10 26 ms; zz 3 5.4 1.1 -13 -10 md; zz 3 12.4 1.1 -13 -10 md; zz 3 19.4 1.1 -13 -10 md
        bb 2.8 2.6 21 3.2 8.2 25 mg; bb 2.8 9.6 21 3.2 15.2 25 mg; bb 2.8 16.6 21 3.2 22.2 25 mg; bb 0.2 5.2 21 5.8 5.6 25 mg; bb 0.2 12.2 21 5.8 12.6 25 mg; bb 0.2 19.2 21 5.8 19.6 25 mg''', dict(L=3.6))
    add('bomb_rack_cart', 'Bomb pallet', 'Pallet with four bombs strapped down.', '''
        b -1 0 -6 17 2 22 wd; bb -0.4 2 -3 16.4 3 -1.4 wd'''.replace('bb -0.4', 'b -0.4') + '''; b -0.4 2 17 16.4 3 18.6 wd; zz 4 6 3 -4 16 bg; nose 4 6 3 -9 -4 bg 3; nose 12 6 3 -9 -4 bg 3; boat 4 6 3 16 20 bg 3; boat 12 6 3 16 20 bg 3; zz 4 6 3.15 -3 -2 yl; zz 4 12 3 -4 16 bg; nose 4 12 3 -9 -4 bg 3; nose 12 12 3 -9 -4 bg 3
        boat 4 12 3 16 20 bg 3; boat 12 12 3 16 20 bg 3; zz 4 12 3.15 -3 -2 yl; b -0.6 15 4 16.6 15.4 5.4 or; bb -0.6 2 4 -0.2 15.4 5.4 or''', dict(L=2.6))
    add('drop_tank_rack', 'Fuel tank rack', 'Two drop tanks on a storage rack.', '''
        bb -2 0 -4 -0.8 20 -2.8 yl; bb -2 0 18 -0.8 20 19.2 yl; b -2 1 -4 18 2 -2.8 yl; b -2 1 18 18 2 19.2 yl; b -2 11 -4 18 12 -2.8 yl; b -2 11 18 18 12 19.2 yl; bb -2 1 -2.8 -0.8 2 18 yl
        z 8 6 3.8 -10 24 gp; nose 8 6 3.8 -15 -10 gp 4; boat 8 6 3.8 24 30 gp 4; z 8 16 3.8 -10 24 gp; nose 8 16 3.8 -15 -10 gp 4; boat 8 16 3.8 24 30 gp 4; z 8 6 3.9 7 7.6 md; z 8 16 3.9 7 7.6 md''', dict(L=5.0))
    add('chock', 'Wheel chocks', 'Pair of yellow chocks on a rope.', '''
        bb 1 0 3 15 2 5 yl'''.replace('bb 1 0 3 15', 'b 1 0 3 15') + '''; b 1 0 11 15 2 13 yl; b 1 1 4 15 4 5.4 yl; b 1 1 10.6 15 4 12 yl; bb 0.4 1 4 1 2 12 rope; b 4 0.2 2.9 6 2 13.1 bk; b 10 0.2 2.9 12 2 13.1 bk''', dict(W=0.6))
    add('chain_rack', 'Tie-down rack', 'Wall rack of aircraft tie-down chains.', '''
        b 0 6 14.6 16 16 16 yl; b 0 13 12 16 14.4 14.6 md; b 1.4 1 12.6 2.6 13 13.6 ml; b 4.2 3 12.6 5.4 13 13.6 ml; b 7 0.6 12.6 8.2 13 13.6 ml; b 9.8 2.4 12.6 11 13 13.6 ml; b 12.6 1 12.6 13.8 13 13.6 ml
        b 1 0 12.2 3 1.6 14 or; b 3.8 2 12.2 5.8 3.6 14 or; b 6.6 0 12.2 8.6 1.6 14 or; b 9.4 1.4 12.2 11.4 3 14 or; b 12.2 0 12.2 14.2 1.6 14 or''', dict(W=1.0))
    add('cargo_pallet', 'Cargo pallet', 'Air-cargo pallet under a net.', '''
        b -4 0 -4 20 1 20 al; b -3 1 -3 19 14 19 pallet_goods; b -1 14 -1 13 18 12 pallet_goods; bb -4 1 6 -3.2 1.6 10 or''', dict(W=2.4))
    add('ready_room_chair', 'Ready-room chair', 'Leather briefing seat for pilots.', '''
        b 3 0 3 13 1 13 md; b 6 1 6 10 5 10 md; b 2 5 2 14 8 13 leather; b 2 8 11 14 21 14 leather @x,-8,8,8,12.5; b 4 20 11 12 24 13.4 leather @x,-8,8,8,12.5; bb 0.6 5 3 2.4 11 13 leather; b 0 11 2 6 11.8 9 wd; b 4 21 10.7 12 23.4 11 wh @x,-8,8,8,12.5''', dict(H=1.3))
    # ------------------------------------------------------------ on the flight deck
    add('landing_aid', 'Optical landing aid', 'Lights that show a pilot the right path down to the deck.', '''
        b 0 0 2 16 1.4 16 md; b 6 1.4 6 10 10 12 gp; bb -14 13 8 1 16 10 gp; bb -13 13.6 7.7 1 15.4 8 bk; bb -12 13.8 7.4 -10 15.2 7.8 green_lamp; bb -9 13.8 7.4 -7 15.2 7.8 green_lamp; bb -6 13.8 7.4 -4 15.2 7.8 green_lamp; bb -3 13.8 7.4 -1 15.2 7.8 green_lamp
        b 4 7 6 12 24 11 gp north=landing_lens; p north; bb 1 6 8 3.4 23 10 gp; bb 1.4 20 7.7 3 22 8 red_lamp; bb 1.4 8 7.7 3 10 8 red_lamp; glow landing_lens green_lamp red_lamp''', dict(W=5.0), F)
    add('blast_deflector', 'Jet blast deflector', 'Raised deck panel that throws jet exhaust upward.', '''
        b -15 0 -13 31 1 12 md; bb -15 0.6 -11 0.4 1.8 11 scorched @x,-50,-7,1.2,-11; b 0.8 0.6 -11 15.2 1.8 11 scorched @x,-50,8,1.2,-11; bb -12 1 9 -10 16 10.4 ml @x,-35,-11,1,9.7; b 7 1 9 9 16 10.4 ml @x,-35,8,1,9.7; b -15 0.9 -13 31 1.4 -11.6 hz''', dict(W=11.0), F)
    add('catapult_shuttle', 'Catapult shuttle', 'The hook in the deck slot that launches aircraft.', '''
        b 5 0 -16 11 0.7 32 md; b 7.2 0.6 -16 8.8 0.9 32 bk; b 5.4 0.7 4 10.6 2 13 yellow_metal; b 6.6 2 5 9.4 4 10 yellow_metal; b 6.6 4 4 9.4 4.8 7 yellow_metal; b 7 1 1 9 1.8 4 st''', dict(L=4.0), F)
    add('arresting_wire', 'Arresting wire', 'Wire across the deck that stops a landing aircraft. Set several in a row.', '''
        bb -16 0 5 -10 1 11 yellow_metal; bb -14 1 6.4 -11 2.4 9.6 md; x 1.8 8 0.5 -12 28 rope; bb -4 0.6 7 -3 1.4 9 md; bb 3 0.6 7 4 1.4 9 md''', dict(W=16.0), F)
    add('lso_platform', 'Landing officer’s platform', 'Railed platform with a console for the landing officer.', '''
        b -6 0 -2 22 1 22 lt; b -6 -0.4 -2 22 0 22 md; bb -6 1 -2 -5 13 -1 yl; bb -6 1 21 -5 13 22 yl; b -6 12 21 22 13 22 yl; bb -6 12 -2 -5 13 22 yl; b -6 6 21 22 6.8 22 yl; b 2 1 0 14 12 6 gh; b 2 12 0 14 15 7 gh south=screen; b 1 1 21.6 15 16 22.4 bk; bb -4 1 12 0 9 16 leather; b 17 15 0 18 24 1 yl; b 18 17 0.2 26 23 0.8 or'''.replace('b 17 15 0 18 24 1 yl; b 18 17 0.2 26 23 0.8 or', 'y 19 2 0.4 1 26 md; b 19 20 1.8 25 25 2.2 or'), dict(W=3.4), F)
    add('crash_crane', 'Crash crane', 'Mobile crane that lifts wrecked aircraft off the deck.', '''
        b -2 4 -8 18 11 26 yellow_metal; xx 5 0 5 -5 -1 ty front=wy; xx 5 19 5 -5 -1 ty front=wy; b 2 11 16 14 18 26 yellow_metal; b 3 11 6 9 20 14 gl; b 3 20 6 9 21 14 yellow_metal; bb 3 15 -14 5 18 24 yellow_metal @x,26,4,16.5,22; b 3 15 -14 13 18 -12 yellow_metal @x,26,8,16.5,22; b 7.6 14 -11 8.4 31 -10.2 bk; b 6.4 10 -12 9.6 14 -9.4 rd; b -2 4.4 25.9 18 7 26.4 hz''', dict(L=9.0), F)
    add('deck_tractor_bar', 'Tow bar', 'Bar that links a tractor to an aircraft’s nose wheel.', '''
        b 7 1.6 -15 9 3.4 24 yl; x 1.6 6 1.6 3 5 ty; x 1.6 6 1.6 11 13 ty; b 5 2 5.4 11 3 6.6 md; bb 4 1.6 24 7 3.4 26 md @y,-26,7,2,25; bb 2.6 1.6 25.6 4 3.4 31 md; z 8 2.5 1.5 -16 -15 md; b 7 1.8 -4 9 3.6 0 rd; b 7 1.8 10 9 3.6 14 rd''', dict(L=4.2), F)
    # ------------------------------------------------------------ craft of an amphibious ship
    add('landing_craft', 'Landing craft', 'Ramped boat that carries a tank or troops to the beach.', '''
        b -5 -4 -12 21 0 30 gp; b -4 0 -13 20 1 24 md; bb -5 0 -13 -3 8 30 gh; bb -5.4 7 -13 -2.6 8 30 bk; b -3 0 -14.4 19 9 -13.4 gp @x,-8,8,0,-13.4; b -2 1 -14.8 18 8 -14.2 lt @x,-8,8,0,-13.4; b -5 0 24 21 9 30 gh; b 11 9 23 19 17 29 gh north=screen; b 10.6 17 22.6 19.4 18 29.4 gp; y 18 27 0.4 18 26 md; b 3 -5 26 5 -3 31 md; b 11 -5 26 13 -3 31 md; bb -5.3 -1 -10 -5 0 28 red_metal'''.replace('lt @x,-8', 'md @x,-8'), dict(L=14.0), G)
    add('hovercraft', 'Landing hovercraft', 'Hovercraft that rides over the surf with vehicles on board.', '''
        b -7 0 -14 23 4 30 bk; b -6 3 -13 22 5.4 29 gp; b -1 5.4 -13 17 6 29 md; bb -6 5.4 -9 -1.4 11 24 gh; bb -5 11 -8 -2 14 -3 gh north=gl; b -1 5.4 -14 17 10 -13 gp @x,-24,8,5.4,-13; zz -3.4 15.4 5 21 26 md front=fan_part back=fan_part; ring -3.4 15.4 5.4 20 27 0.8 gp; ring 19.4 15.4 5.4 20 27 0.8 gp; bb -4 9 27 -2.8 21 30 gp; b -7.4 1 -14.4 23.4 1.8 30.4 md; y -3.4 -5 0.4 14 19 md''', dict(L=17.0), G)
    return out
