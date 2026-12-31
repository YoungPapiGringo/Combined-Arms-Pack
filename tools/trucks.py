"""Vehicles for ports, bases and streets, as scenery: military and civilian. Front is -Z."""
from spec import model

M, C = 'vehicles_military', 'vehicles_civil'


def wheels(r, x0, x1, hub, *zs):
    return '; '.join(f'xx {r} {z} {r} {x0} {x1} ty front={hub} back={hub}' for z in zs) + '; '


def build():
    out = []

    def army(name, label, notes, spec, size):
        model(out, 'vehicle/' + name, notes, spec, size, (M, label))

    def civil(name, label, notes, spec, size):
        model(out, 'vehicle/' + name, notes, spec, size, (C, label))

    # ------------------------------------------------------------ military
    army('jeep', 'WW2 jeep', 'Open four-wheel-drive car.', wheels(4, -1, 2.4, 'wo', -7, 16) + '''
        b 1.6 4 -12 14.4 9 24 oh; b 0.4 7.6 -11 15.6 9 -2.6 ol; b 0.4 7.6 12 15.6 9 21 ol; b 3 5 -12.6 13 9.4 -12 grille; bb 2.4 7 -12.7 4.4 9 -12.4 lamp_warm; b 2 9 1 14 9.6 2 ol; b 2 9.6 1 14 15.4 1.6 md; b 2.8 10.2 0.9 13.2 14.8 1.7 gl
        bb 3 9 7 6.4 11 11 leather; bb 3 11 10.4 6.4 15 11.4 leather; b 3 9 16 13 11 20 leather; b 1.6 9 22 14.4 10.4 24 ol; z 9.6 11 4.4 24 26.4 ty back=wo; x 12 4 1.8 3.4 4 bk; b 2 3 -14 14 4.4 -13 md; bb 1.6 9 -11.4 3 9.6 -3 ol''', dict(L=3.4))
    army('light_truck', 'Armoured 4x4', 'Modern armoured patrol car with a roof gun ring.', wheels(4.6, -1.4, 2.4, 'wo', -9, 19) + '''
        b 0 4.6 -15 16 12 28 tp; b -0.6 9 -14 16.6 12.4 -3 th; b 0.6 12 -3 15.4 20 19 tp; b 1.4 12.6 -3.8 14.6 19 -3 gl @x,16,8,12.6,-3.4; bb 0.4 14 -1 0.7 19 6 gl; bb 0.4 14 8 0.7 19 16 gl; b 1 12 19 15 15 28 th; b 4 20 3 12 21 12 md; y 8 7.6 4.6 21 22 tp
        b 2 6 -15.6 14 11 -15 grille; bb 1 8 -15.7 3 10 -15.2 lamp_warm; b 0 3.6 -16.4 16 5.4 -15 md; b 0 3.6 28 16 5.4 29.4 md; y 2 26 0.4 14 30 md; bb -0.6 8 -1 0 11 17 th''', dict(L=4.9))
    army('cargo_truck', 'Army cargo truck', 'Six-wheeled truck with a canvas cover.', wheels(4.2, -0.6, 2.6, 'wo', -10, 14, 24) + '''
        b 1.4 4 -15 14.6 6.4 31 md; b 0.6 6 -16 15.4 12 -6 oh; b 0.6 6 -6 15.4 19 1 oh; b 1.4 13 -6.6 14.6 18 -6 gl; bb 0.3 13 -4.6 0.6 18 0 gl; b 3 7 -16.4 13 11.6 -16 grille; bb 1 7 -16.5 2.8 9 -16 lamp_warm; b 0 4 -17.4 16 6 -16 md
        b -0.4 6.4 2 16.4 8 32 ol; b -0.4 8 2 16.4 12 32 oh; b 0 12 2.4 16 21 31.6 cn; b 1 21 2.6 15 22.4 31.4 cn; b 1.4 9 31.6 14.6 21 32.1 bk; x 14 1.4 0.1 0 1 md; y 0.4 1.4 0.7 8 22 ex''', dict(L=7.0))
    army('truck_ww2', 'WW2 truck', 'Six-wheeled truck of 1944 with a round bonnet.', wheels(4, -0.4, 2.2, 'wo', -9, 15, 24) + '''
        b 2 4 -14 14 6 31 md; b 4 6 -15 12 13 -4 ol; b 3.6 13 -14 12.4 14 -4 ol; b 4.4 6.4 -15.4 11.6 12.4 -15 grille; bb 0 8 -13 3.4 9 -5 ol; bb 1 9.4 -13 3 11.6 -11 lamp_warm; b 1.4 6 -4 14.6 20 3 oh; b 2.4 14 -4.4 13.6 18.6 -4 gl; bb 1.1 14 -2.6 1.4 18.6 2 gl; b 1 20 -4.4 15 21 3.4 cn
        b 0 6 4 16 8 32 ol; bb 0 8 4 0.8 13 32 oh; b 0 8 4 16 13 4.8 oh; b 0 8 31.2 16 13 32 oh; b 0.4 13 4.4 15.6 21 31.6 cn; b 2 21 4.6 14 23 31.4 cn; b 2 9 31.8 14 21 32.2 bk''', dict(L=6.6))
    army('fuel_truck', 'Fuel truck', 'Truck with a fuel tank, for aircraft and tanks.', wheels(4.2, -0.6, 2.6, 'wo', -10, 14, 24) + '''
        b 1.4 4 -15 14.6 6.4 31 md; b 0.6 6 -16 15.4 12 -6 oh; b 0.6 6 -6 15.4 19 1 oh; b 1.4 13 -6.6 14.6 18 -6 gl; bb 0.3 13 -4.6 0.6 18 0 gl; b 3 7 -16.4 13 11.6 -16 grille; bb 1 7 -16.5 2.8 9 -16 lamp_warm; b 0 4 -17.4 16 6 -16 md
        z 8 13.4 7 3 28 ol; z 8 13.4 7.3 9 10 md; z 8 13.4 7.3 20 21 md; b 5 20 6 11 21 26 lt; y 8 12 1.6 20 22 md; y 8 20 1.6 20 22 md; b 0 6.4 28 16 14 32 ol; b 1.4 7 32 14.6 13 32.3 screen; bb -0.5 9 12 0.6 11 18 hz; x 9 30 2 -1 0 rd''', dict(L=7.2))
    army('missile_truck', 'Heavy transporter', 'Eight-wheeled truck that carries long missiles.', wheels(3.4, -1, 2, 'wo', -11, -3, 16, 24) + '''
        b 0 3.6 -16 16 6 32 md; b -0.6 5 -16 16.6 14 -7 oh; b 0 9.4 -16.6 16 13.6 -16 gl; bb -0.9 9.4 -14 -0.6 13.4 -9 gl; b 1 6 -16.6 15 8.4 -16 grille; bb 0 6 -16.8 1.8 7.6 -16.4 lamp_warm; b 0 6 -6 16 12 0 ol; b 2 6 1 14 7.4 32 ol
        z 8 11.4 4.2 -4 28 tp; nose 8 11.4 4.2 -13 -4 tp 5; z 8 11.4 4.4 6 6.8 bk; z 8 11.4 3 28 31 ex; b 1 6 2 15 10 4 ol; b 1 6 22 15 10 24 ol''', dict(L=11.5, thin=0.82))
    army('tractor_trailer', 'Tank transporter', 'Heavy tractor with a low trailer for tanks.', wheels(3, 0, 2.2, 'wo', -13, -6, -1) + wheels(2.4, -1, 1.6, 'wo', 18, 23, 28) + '''
        b 1.4 3 -16 14.6 5 2 md; b 0.4 4.6 -16 15.6 15 -8 tp; b 1 9.6 -16.6 15 14 -16 gl; bb 0.1 9.6 -14.4 0.4 14 -10 gl; b 2 5 -16.6 14 8.6 -16 grille; bb 0.8 5.6 -16.8 2 7.4 -16.4 lamp_warm; bb 1 5 -8 3 17 -6.6 ex; b 1 5 -6 15 7 3 tp
        b 0 7 -1 16 8.6 8 th; b -1 5 8 17 6.4 32 th; bb -1 6.4 8 0 7 32 yl; b 0 5.6 31 16 6.4 34 hz; bb 1 1.6 32 5 6 33.4 md @x,-20,3,6,32.6''', dict(L=12.5, thin=0.76))
    army('ambulance_army', 'Army ambulance', 'Box-bodied ambulance.', wheels(4, -0.4, 2.4, 'wo', -9, 20) + '''
        b 1.4 4 -14 14.6 6 28 md; b 0.6 6 -15 15.4 11 -5 oh; b 0.6 6 -5 15.4 17 0 oh; b 1.4 11.6 -5.6 14.6 16.4 -5 gl; b 3 6.6 -15.4 13 10.6 -15 grille; bb 1 7 -15.5 2.8 9 -15 lamp_warm; b -1 6 0 17 21 29 oh; bb -1.3 10 9 -1 18 19 first_aid_part; b 4 14 -0.3 12 20 0 first_aid_part; b 2 7 28.8 14 19 29.3 ol; bb 0 21 1 3 22.6 3 or''', dict(L=5.4))
    army('comms_truck', 'Command truck', 'Truck with a command cabin, masts and a satellite dish.', wheels(4.2, -0.6, 2.6, 'wo', -10, 14, 24) + '''
        b 1.4 4 -15 14.6 6.4 31 md; b 0.6 6 -16 15.4 12 -6 tp; b 0.6 6 -6 15.4 18 0 tp; b 1.4 12.4 -6.6 14.6 17.4 -6 gl; b 3 7 -16.4 13 11.6 -16 grille; bb 1 7 -16.5 2.8 9 -16 lamp_warm; b -0.6 6.4 1 16.6 21 32 th; bb -0.9 10 6 -0.6 17 12 fan_part; bb -0.9 9 20 -0.6 18 26 md; y 4 28 0.6 21 44 md; y 12 28 0.6 21 40 md; y 4 28 1.2 44 45 md
        y 8 10 2 21 24 md; disc 8 28 5.4 6 7.4 dm @x,34,8,28,8; b 7.6 27.6 1 8.4 28.4 6 md @x,34,8,28,8''', dict(L=7.2))
    army('bulldozer', 'Bulldozer', 'Tracked bulldozer for airfields and building sites.', '''
        bb -2 0 -8 2.4 8 22 ty; bb -2.2 1.4 -6 2.6 6.6 20 md; b 2.4 3 -8 13.6 11 20 yellow_metal; b 3.4 11 -7 12.6 14 5 yellow_metal; b 3 11 6 13 23 17 yellow_metal; b 3.4 15 5.6 12.6 22 6 gl; bb 2.7 15 7 3 22 16 gl; b 4.4 6 -8.6 11.6 13 -8 grille
        b -5 -0.6 -16 21 9 -14 yellow_metal; b -5 -1 -16.6 21 1 -15.6 st; bb -1 2 -15 0.6 4 4 md; y 6 -2 0.8 14 21 ex; b 4 3 20 12 6 26 md; b 7 0 25 9 7 27 md''', dict(L=5.2))
    # ------------------------------------------------------------ civilian
    civil('semi_tractor', 'Lorry tractor', 'Tractor unit for container trailers.', wheels(4.4, 0, 2.8, 'wheel_gray', -10, 14, 24) + '''
        b 1.6 4.4 -14 14.4 6.6 30 md; b 0 5 -16 16 24 -1 red_metal; b 0.8 14 -16.6 15.2 21 -16 gl; bb -0.3 14 -13 0 21 -6 gl; b 2 6 -16.5 14 13 -16 grille; bb 0.4 6 -16.6 2 8 -16.2 lamp_warm; b 0 24 -13 16 27 -2 red_metal @x,-14,8,24,-2; b 0 3.4 -17 16 5.6 -16 chrome; bb 0 6 -0.6 1.6 25 1 chrome; b 2 6.6 6 14 8.6 24 md; b 4 8.6 12 12 9.4 22 bk; bb -0.4 4.6 0 2.4 9 8 chrome''', dict(L=6.2))
    civil('container_trailer', 'Container trailer', 'Skeletal trailer with a 12-metre container.', wheels(2, 0, 1.6, 'wheel_gray', 18, 22.4, 26.8) + '''
        bb 4 3 -16 5.4 4.4 32 md; b 1 4 -14 15 4.8 -12 md; b 1 4 0 15 4.8 2 md; b 1 4 28 15 4.8 30 md; b 1 4.8 -16 15 15 32 ribs_blue up=blue_metal; b 1.6 5.2 32 14.4 14.8 32.3 blue_metal; b 7.8 5 32.2 8.2 14.8 32.6 md; bb 4 5 32.2 4.4 14.8 32.6 ml; bb 2 0 -6 3 4 -5 md; bb 1.6 0 -6.6 3.4 0.4 -4.4 md; b 2 2.6 31.6 14 3.6 32.2 hz''', dict(L=12.4, thin=0.64))
    civil('flatbed_trailer', 'Flat trailer', 'Flat trailer for steel, timber or tanks.', wheels(2, 0, 1.6, 'wheel_gray', 18, 22.4, 26.8) + 'bb 4 3 -16 5.4 4.4 32 md; b 0.6 4.4 -16 15.4 5.6 32 wood; b 0.4 4.2 -16 0.6 5.8 32 red_metal; b 15.4 4.2 -16 15.6 5.8 32 red_metal; b 0.6 5.6 -16 15.4 11 -15.4 red_metal; bb 2 0 -6 3 4 -5 md; bb 1.6 0 -6.6 3.4 0.4 -4.4 md; b 2 2.6 31.6 14 3.6 32.2 hz', dict(L=12.4, thin=0.64))
    civil('reach_stacker', 'Container stacker', 'Big port truck that lifts containers.', wheels(4, -3, 1.4, 'wy', -7) + wheels(3, -1, 2, 'wy', 22) + '''
        b 1.4 4 -8 14.6 10 28 yellow_metal; b 1 10 18 15 14 28 yellow_metal; b 3 10 5 9 20 13 gl; b 3 20 5 9 21 13 yellow_metal; b 9.6 13 -14 13 17 24 yellow_metal @x,24,11.3,15,23; b 10 13.4 -22 12.6 16.6 -8 md @x,24,11.3,15,23; b -8 21 -22 24 23 -18 yellow_metal; bb -8 19 -22 -6.4 21 -18 md; b 9 23 -21.6 14 28 -18.4 md; b 1 5 28 15 9 28.4 hz''', dict(L=11.0))
    civil('car', 'Car', 'Family car.', wheels(3.2, 0, 2, 'wheel_gray', -7, 17) + 'b 0.4 3 -13 15.6 8 24 blue_metal; b 1.4 8 -2 14.6 13 17 gl; b 1.8 13 0 14.2 13.8 15 blue_metal; bb 1.2 8 -2.2 1.9 13.6 -1.4 blue_metal; bb 1.2 8 7 1.8 13.6 8 blue_metal; b 1 8 16 15 9 23 blue_metal; bb 1.2 5 -13.3 4 7 -13 lamp_warm; bb 1.2 5.4 24 4 7 24.3 rd; b 5 4 -13.3 11 6.6 -13 grille; b 0.2 2.6 -13.6 15.8 4 -12.6 md; b 0.2 2.6 23.6 15.8 4 24.6 md; b 5.6 4.4 24 10.4 6 24.4 wh', dict(L=4.4))
    civil('van', 'Delivery van', 'White van.', wheels(3.2, 0, 2, 'wheel_gray', -9, 19) + 'b 0.4 3 -14 15.6 9 27 white_metal; b 0.4 9 -5 15.6 19 27 white_metal; b 0.8 9 -9 15.2 17 -4 gl @x,28,8,9,-9; bb 0.1 10 -4 0.4 16 3 gl; bb 1 5.4 -14.3 3.6 7.4 -14 lamp_warm; bb 0.4 5 27 2 9 27.3 rd; b 4 4.4 -14.3 12 7 -14 grille; b 0.2 2.6 -14.6 15.8 4 -13.6 md; b 0.2 2.6 26.6 15.8 4 27.6 md; b 7.8 4 27 8.2 18 27.2 md; bb 0.2 11 6 0.4 13 26 blue_metal', dict(L=5.4))
    civil('pickup', 'Airfield pickup', 'Yellow follow-me truck with a light bar.', wheels(3.4, 0, 2, 'wheel_gray', -8, 18) + 'b 0.4 3.4 -14 15.6 9 25 yellow_metal; b 1.2 9 -3 14.8 15 8 gl; b 1.4 15 -1.4 14.6 16 7 yellow_metal; bb 1 9 -3.2 1.8 15.4 -2.4 yellow_metal; b 1 9 8 15 15.6 9 yellow_metal; b 1.6 8 9 14.4 9.2 24.4 bk; bb 0.4 9 9 1.4 11 25 yellow_metal; b 0.4 9 24 15.6 11 25 hz; b 3 16 2 13 17.6 4 or; bb 1 5.6 -14.3 3.6 7.6 -14 lamp_warm; b 5 4.6 -14.3 11 7.4 -14 grille; b 0.2 3 -14.6 15.8 4.4 -13.6 md; b 0.2 3 24.8 15.8 4.4 25.8 md', dict(L=5.0))
    civil('dump_truck', 'Dump truck', 'Tipper for sand and rubble.', wheels(4.2, -0.4, 2.6, 'wy', -10, 14, 23.4) + 'b 1.4 4 -15 14.6 6.4 30 md; b 0.4 6 -16 15.6 19 -5 orange_metal; b 1 12.6 -16.5 15 18 -16 gl; bb 0.1 12.6 -14 0.4 18 -8 gl; b 2.4 6.6 -16.4 13.6 11.4 -16 grille; bb 0.8 6.6 -16.6 2.2 8.6 -16.2 lamp_warm; b -0.4 7.4 -3 16.4 9 31 orange_metal; bb -0.4 9 -3 0.8 17 31 orange_metal; b -0.4 9 -3 16.4 19 -1.6 orange_metal; b -0.4 9 29.8 16.4 16 31 orange_metal; b 0.8 9 -1.6 15.2 15 29.8 sacks; b 0 19 -9 16 20 -1.6 orange_metal', dict(L=7.4))
    civil('excavator', 'Excavator', 'Tracked digger.', 'bb -2 0 -8 3 6 18 ty; bb -2.2 1.2 -6 3.2 4.8 16 md; b 3 2.4 0 13 6 10 md; y 8 5 4 6 7.4 md; b -1 7.4 -4 17 13 18 yellow_metal; b 0 13 6 16 16 18 yellow_metal; b -0.6 13 -5 6 22 5 gl; b -0.6 22 -5 6 23 5 yellow_metal; b 8 10 -20 11.4 14 0 yellow_metal @x,42,9.7,11,-1; b 8.2 6 -19 11.2 24 -16 yellow_metal; b 6.6 2 -20 12.8 8 -15 md; bb 6.6 1 -20.4 7.6 3 -19 ml; b 1 9 18 15 13 18.4 hz', dict(L=7.4))
    civil('fire_engine', 'Fire engine', 'Large fire engine with a ladder.', wheels(4.2, -0.2, 2.6, 'wheel_gray', -10, 18) + 'b 0.6 4 -16 15.4 7 32 md; b 0 5.6 -16 16 20 -4 red_metal; b 0.8 12 -16.6 15.2 19 -16 gl; bb -0.3 12 -14 0 19 -6 gl; b 0 6 -4 16 19 32 red_metal; bb -0.3 7 0 0 17 28 st; bb -0.4 17.4 -4 0 18.4 32 white_metal; b 2 6.4 -16.5 14 11 -16 grille; bb 0.6 6.6 -16.7 2 8.6 -16.2 lamp_warm; b 1 20 -14 15 21.4 -11 lamp_blue; bb 4 19.4 -8 5 21 32 ml; b 5 19.8 -7 11 20.4 31 lt; b 0 6 32 16 9 32.3 hz; glow lamp_blue', dict(L=8.4))
    civil('mobile_crane', 'Mobile crane', 'Road crane with its boom raised.', wheels(3.6, -0.6, 2, 'wy', -11, -4, 14, 22) + 'b 0.6 3.6 -15 15.4 8 30 yellow_metal; b 1 8 -15 8 16 -7 yellow_metal; b 1.6 10 -15.5 7.4 15 -15 gl; b 0.7 10 -14 1 15 -9 gl; b 2 8 6 14 14 22 yellow_metal; b 9 10 2 14 18 8 gl; b 4 12 -18 8 16 22 yellow_metal @x,38,6,14,20; b 4.6 12.6 -34 7.4 15.4 -16 yl @x,38,6,14,20; b 2.4 14 18 13.6 18 24 md; bb -4 4 -14 0.6 5.4 -12 yl; bb -4 0 -14 -2.4 5 -12 md; bb -4 4 27 0.6 5.4 29 yl; bb -4 0 27 -2.4 5 29 md; b 5.8 20 -23.4 6.2 47 -23 bk; b 5 17 -24.4 7 20 -22 rd', dict(L=11.0))
    civil('yard_tractor', 'Port tractor', 'Small tractor that pulls trailers around the docks.', wheels(3.8, 0, 2.4, 'wheel_gray', -8, 14) + 'b 1 4 -13 15 7 20 white_metal; b 1 7 -13 9 19 -3 white_metal; b 1.6 11 -13.4 8.4 18 -13 gl; bb 0.8 11 -11 1 18 -5 gl; b 9 7 -13 15 11 -3 white_metal; b 2 5 -13.4 14 8 -13 grille; bb 1.2 7.6 -13.6 2.6 9 -13.2 lamp_warm; b 3 7 4 13 9 18 md; b 5 9 8 11 10 16 bk; b 3 19 -10 7 20.6 -8 or; b 1 4.4 20 15 6.6 20.4 hz', dict(L=5.2))
    return out
