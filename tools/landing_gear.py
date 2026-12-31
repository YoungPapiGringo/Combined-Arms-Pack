"""Landing gear in many sizes. The models hang from the point they turn about, at the top of the leg."""
from spec import model

G = 'landing_gear'


def build():
    out = []

    def gear(name, label, notes, spec, size, top):
        model(out, 'aircraft/gear_' + name, notes, spec, size, (G, label), pivot=(8, top, 8))

    gear('tail', 'Tail wheel', 'Small castoring tail wheel for propeller planes.', '''
        b 6 14 5 10 15.4 11 md; y 8 8 1 8 14 ml; b 6.4 3 9 7.2 9 11 al @x,-14,6.8,9,9; b 8.8 3 9 9.6 9 11 al @x,-14,9.2,9,9; b 6.4 7.6 6.8 9.6 9 10.4 md
        x 3.4 11.4 3.4 6.9 9.1 ty front=wheel_gray back=wheel_gray''', dict(H=0.7), 15.4)
    gear('light', 'Light aircraft wheel', 'Fixed leg with a streamlined wheel cover.', '''
        b 6 22 5 10 23.4 12 md; b 7.2 6 7 8.8 22 10.6 dm; x 4.2 8 4.2 6.6 9.4 ty front=wheel_gray back=wheel_gray; b 5.6 4 1.6 10.4 8.6 15 dm; b 6 5 -0.6 10 7.8 1.6 dm; b 6.2 4.6 15 9.8 7.4 18.6 dm; b 6.8 5 18.6 9.2 6.6 20.6 rd''', dict(H=1.1), 23.4)
    gear('fighter_ww2', 'WW2 fighter gear', 'One big wheel on a straight leg, with the cover plate that closes the wing.', '''
        b 5.6 28 5 10.4 30 11 md; y 8 8 1.5 16 28 ml; y 8 8 1 6 16 st; b 7.4 14 9 8.6 17 12 md @x,40,8,16,9.6; b 7.4 8 9 8.6 11 12.4 md @x,-40,8,9,9.6; b 5.6 5 7.2 8 6.6 8.8 md
        x 5.6 8 5.6 8 11 ty front=wheel_gray back=wheel_gray; b 5.2 4 3.4 5.8 27 12.6 al; b 5.8 26 7 7 27 9 md; b 5.8 12 7 7 13 9 md''', dict(H=1.9), 30)
    gear('bomber_ww2', 'WW2 bomber gear', 'Tall double leg with one huge tyre.', '''
        b 0 40 4 16 43 12 md; bb 1.6 10 6.6 4 40 9.4 ml; bb 2 20 9 3.6 38 10.8 md @x,-24,2.8,20,9.4; b 4 26 7 12 27.6 9 md; b 4 34 7 12 35.6 9 md; b 4 17.6 7 12 19 9 md
        x 9 8 9 5 11 ty front=wheel_gray back=wheel_gray; x 9 8 1.4 1.6 14.4 st; bb 4 21 7 5.4 26 9 md @z,-30,4.7,23,8''', dict(H=3.0), 43)
    gear('nose_carrier', 'Carrier nose gear', 'Twin-wheel nose gear with the launch bar that hooks to the catapult.', '''
        b 5 28 5 11 30.4 11 md; y 8 8 2 16 28 dm; y 8 8 1.2 5 16 st; b 6 14 9.4 10 16 14 md; b 7 16 10 9 28 11.6 dm @x,-26,8,16,10.8; b 4.4 18 5.4 7 21 7 lamp_warm; b 9 18 5.4 11.6 21 7 lamp_warm
        xx 4 8 4 4 6.6 ty front=wheel_gray back=wheel_gray; x 4 8 1.2 6 10 md; b 6.8 3.4 -5 9.2 4.8 7 rd @x,-12,8,4,7; b 6 2.4 -7.4 10 4 -4.4 md; b 5 24 3.6 11 26 5 hz; glow lamp_warm''', dict(H=1.8), 30.4)
    gear('jet_main', 'Jet fighter main gear', 'Trailing arm with a single wheel.', '''
        b 5 26 4 11 28.4 12 md; y 8 7 2 12 26 dm; b 6.4 9 5 9.6 13 9 md; b 6.8 6 7 9.2 9 16 dm @x,-18,8,8.6,7; y 8 13 1 8 20 st; b 7 18 9 9 20 14 md; b 9 5.4 11.6 11 7 13.2 md
        x 5.4 13 5.4 10.4 14 ty front=wheel_gray back=wheel_gray; b 3.6 8 3 4.2 27 13 dm; b 4.2 22 7 6 23.4 9 md''', dict(H=1.55), 28.4)
    gear('jet_twin', 'Large jet main gear', 'Two wheels side by side, for bombers and patrol planes.', '''
        b 3 38 3 13 41 13 md; y 8 8 2.4 18 38 dm; y 8 8 1.5 7 18 st; b 7 18 10 9 38 12 dm @x,-18,8,20,11; b 6.4 13 10 9.6 18 13.4 md @x,32,8,16,10; b 6.4 8 10 9.6 13 13.4 md @x,-32,8,10,10
        x 6.4 8 1.4 1 15 md; xx 6.4 8 6.4 0.6 4.8 ty front=wheel_gray back=wheel_gray; bb 2 24 5 2.8 39 12 dm; bb 5.6 30 7 7 31.4 9 yl''', dict(H=2.4), 41)
    gear('bogie_four', 'Four-wheel bogie', 'Two pairs of wheels on a beam, for airliners and big bombers.', '''
        b 2 40 2 14 43.4 14 md; y 8 8 2.6 20 40 dm; y 8 8 1.7 8 20 st; b 6.4 5 -5 9.6 8.6 21 dm; b 7 20 11 9 40 13 dm @x,-20,8,21,12; b 6.8 14 11 9.2 20 14 md @x,34,8,18,11
        x 6 -3 1.2 1 15 md; x 6 19 1.2 1 15 md; xx 6 -3 6 0.4 4.8 ty front=wheel_gray back=wheel_gray; xx 6 19 6 0.4 4.8 ty front=wheel_gray back=wheel_gray; bb 5 9 -2 6 10.4 18 rd; bb 4.6 28 7 6 29.6 9 yl''', dict(H=2.9), 43.4)
    gear('bogie_six', 'Six-wheel bogie', 'Three pairs of wheels, for the heaviest transports.', '''
        b 1 40 1 15 43.4 15 md; y 8 8 3 20 40 dm; y 8 8 2 8 20 st; b 6.2 5 -12 9.8 8.8 28 dm; b 6.8 20 12 9.2 40 14 dm @x,-20,8,21,13; b 6.8 14 11.4 9.2 20 14.4 md @x,34,8,18,11
        x 5.6 -9.4 1.2 1 15 md; x 5.6 8 1.2 1 15 md; x 5.6 25.4 1.2 1 15 md; xx 5.6 -9.4 5.6 0 4.6 ty front=wheel_gray back=wheel_gray; xx 5.6 8 5.6 0 4.6 ty front=wheel_gray back=wheel_gray; xx 5.6 25.4 5.6 0 4.6 ty front=wheel_gray back=wheel_gray
        bb 4.6 26 7 6 27.6 9 yl; bb 4.6 33 7 6 34.6 9 yl''', dict(H=3.1), 43.4)
    gear('helicopter', 'Helicopter wheel', 'Short sprung leg with one wheel.', '''
        b 5 17 4 11 19 12 md; b 6.6 7 5 9.4 17 8 ol @x,-16,8,17,6.5; y 8 11 1.2 8 17 st; b 6.4 5 8 9.6 8 14 md; b 9 4.4 11 10.4 5.8 12.4 md; x 5 11.6 5 9.8 13.4 ty front=wheel_gray back=wheel_gray''', dict(H=1.05), 19)
    gear('skids', 'Helicopter skids', 'Pair of skids with their cross tubes. Goes under the middle of a light helicopter.', '''
        bb -9 0.6 -14 -7.2 2.4 26 md; bb -9 1.6 -17 -7.2 3.4 -13 md @x,-24,-8,2.4,-13.6; bb -8.8 2 -4 -7.4 11 -2.6 md @z,-22,-8,2,-3.3; bb -8.8 2 15 -7.4 11 16.4 md @z,-22,-8,2,15.7; b -5 9.6 -4 21 11 -2.6 md; b -5 9.6 15 21 11 16.4 md
        b 6 11 -4.6 10 12.4 17 gp; bb -10 2.4 4 -6 3 8 grip''', dict(L=3.6), 12.4)
    gear('float', 'Seaplane float', 'One float; a seaplane needs two, side by side.', '''
        b 3 0.4 -6 13 6 20 al; b 4 -1 -4 12 0.4 12 al; b 3.6 1 -11 12.4 6 -6 al; b 5 2.4 -15 11 6 -11 al; b 4 2 20 12 6 26 al; b 5.6 3.4 26 10.4 6 31 al; b 3.6 6 -10 12.4 6.6 24 gp; b 7.6 3 30 8.4 9 33.6 rd; bb 4 6.6 -1 5.4 22 1.4 al; bb 4 6.6 13 5.4 22 15.4 al; b 3.4 21 -2 12.6 22.6 16.4 md
        bb 4.2 8 2 5.2 23 3.4 ml @x,-42,4.7,8,2.7; bb 2.9 3 -4 3.05 3.8 18 rd''', dict(L=7.5), 22.6)
    return out
