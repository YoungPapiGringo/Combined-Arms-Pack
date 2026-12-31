"""Medical bay: for hospital ships, carriers and assault ships."""
from spec import model

G = 'medical'
CASTORS = 'bb 1.4 0 -8 2.6 1.6 -6.8 ty; bb 1.4 0 22.8 2.6 1.6 24 ty; '


def build():
    out = []

    def add(name, label, notes, spec, size, *rest):
        model(out, 'medical/' + name, notes, spec, size, (G, label, *rest))

    add('bed', 'Hospital bed', 'Ward bed with rails and a raised head.', CASTORS + '''
        b 1 3 -9 15 4.4 25 st; bb 1.6 1.4 -8 2.4 3 -6.6 md; bb 1.6 1.4 22.6 2.4 3 24 md; b 0.6 5 -8.6 15.4 7.4 13 mt; b 0.6 5 13 15.4 7.4 25 mt @x,-28,8,5,13; b 1 7.4 -8.6 15 8.4 8 blue_cloth; b 3 10 17 13 11.8 23 dm @x,-28,8,5,13
        b 0.6 3 -10 15.4 10 -9 dm; b 0.6 4 25 15.4 17 26 dm; bb 0 7 -2 0.6 11 9 ml; b 4 11 -10.4 12 14.6 -10 vitals''', dict(L=2.1))
    add('stretcher', 'Stretcher', 'Folding canvas stretcher.', '''
        bb 2 3 -12 3 4 28 wd; b 3 3 -8 13 3.6 24 canvas; bb 2 0 -6 3 3 -5 md; bb 2 0 21 3 3 22 md; b 3 2 -5.6 13 2.6 -5 md; b 3 2 21 13 2.6 21.6 md; bb 1.8 2.8 -13.4 3.2 4.2 -10 grip; bb 1.8 2.8 26 3.2 4.2 29.4 grip''', dict(L=2.2))
    add('gurney', 'Gurney', 'Wheeled trolley for moving a patient.', CASTORS + '''
        bb 2 1.6 -7.4 2.8 10 -6.6 st @x,14,2,2,-7; bb 2 1.6 22.6 2.8 10 23.4 st @x,-14,2,2,23; b 1 9.6 -9 15 10.6 25 st; b 1.4 10.6 -8.6 14.6 12.6 24.6 or; b 1.6 12.6 -8.6 14.4 13 12 green_cloth; b 4 12.6 18 12 14 23.4 dm
        b 1.2 12 -1 14.8 13.6 0.6 bk; b 1.2 12 12 14.8 13.6 13.6 bk; bb 0.4 12 -4 1 15 14 ml; b 2 3 -4 14 4 20 md''', dict(L=2.0))
    add('operating_table', 'Operating table', 'Table on a single column with armrests.', '''
        b 2 0 1 14 1.4 15 st; b 5.4 1.4 5 10.6 9 11 md; b 1.6 9 -9 14.4 10.4 25 st; b 2 10.4 -8.6 14 12.2 4 leather; b 2 10.4 4.6 14 12.2 17 leather; b 4 10.4 17.6 12 12.2 24.6 leather; bb -6 10.6 11 2 11.8 14.4 leather; b 1.8 12.2 -8 14.2 12.6 11 green_cloth; b 9.4 3 11 11.4 6 13 grip''', dict(L=2.1))
    add('operating_light', 'Operating light', 'Ceiling lamp for the operating table; it hangs from the block above.', '''
        y 8 8 3 15 16 dm; y 8 8 0.8 9 15 ml; bb -4 8.6 7.4 8 9.6 8.6 ml; yy -3 8 0.8 5 9 ml; yy -3 8 5.4 3.4 5 dm; yy -3 8 4.6 3.1 3.4 lamp_warm; y 8 8 4 6.4 7.6 dm; y 8 8 3.2 6.1 6.4 lamp_warm; y 8 8 0.8 7.6 9 ml; glow lamp_warm''', dict(W=1.8), )
    add('iv_stand', 'Drip stand', 'Stand with two drip bags and a pump.', '''
        b 2 0.6 7.3 14 1.4 8.7 st; b 7.3 0.6 2 8.7 1.4 14 st; bb 1.6 0 7 3 1 9 ty; b 7 0 1.6 9 1 3 ty; b 7 0 13 9 1 14.4 ty; b 7.6 1 7.6 8.4 30 8.4 st; b 3 29.4 7.6 13 30.2 8.4 st; bb 2.6 23 7 5.4 29 8.8 glass_blue; bb 3.8 16 7.7 4.1 23 8 dm
        b 5 14 5 11 18 9 dm; b 5.6 15 4.8 10.4 17.4 5 vitals''', dict(H=1.9))
    add('monitor', 'Patient monitor', 'Heart and breathing monitor on a wheeled stand.', '''
        b 2 0.8 7 14 1.8 9 dm; b 7 0.8 2 9 1.8 14 dm; bb 1.6 0 7 3 1 9 ty; b 7 0 1.6 9 1 3 ty; b 7 0 13 9 1 14.4 ty; y 8 8 0.8 1.8 15 st; b 4 9 5 12 10 11 st; b 1.6 15 5.6 14.4 25 9 dm north=vitals; p north; b 5 17 9 11 23 10.6 md; bb 0.8 17 7 1.6 20 8 rd; glow vitals''', dict(H=1.6))
    add('ventilator', 'Ventilator', 'Breathing machine with its tubes.', '''
        bb 2 0 3 3.6 1.4 4.6 ty; bb 2 0 11.4 3.6 1.4 13 ty; b 2 1.4 3 14 11 13 dm; b 3 11 5 13 12 12 blue_cloth; b 2 12 4 14 22 9 dm north=vitals; p north; b 3 3 2.7 13 5.6 3 st; b 3 6.6 2.7 13 9.4 3 st; bb 4 9.8 1.6 5.4 11 3 md
        z 5 10.4 0.7 -5 2 dm; z 11 10.4 0.7 -5 2 dm; b 4.4 9.6 -6 11.6 11.2 -5 dm; glow vitals''', dict(H=1.5))
    add('ct_scanner', 'CT scanner', 'Ring scanner with its sliding table.', '''
        ring 8 14 13 4 16 6 dm; b -3 0 4 19 4 16 dm; ring 8 14 9.4 3.6 16.4 1 blue_cloth; b 4.6 0 -15 11.4 7 1 st; b 4 7 -16 12 8.4 24 dm; b 4.6 8.4 -15.6 11.4 9.4 22 leather; b 5.4 9.4 14 10.6 10.6 19 dm; bb -4 12 3 -1.6 17 4 screen; b 18.4 24 3.4 22 28 4 grip''', dict(W=2.3))
    add('xray_arm', 'X-ray arm', 'C-shaped X-ray arm on wheels.', '''
        b 3 1.4 12 13 14 26 dm; bb 2.6 0 13 4.4 2.4 15.4 ty; bb 2.6 0 23 4.4 2.4 25.4 ty; b 6.6 14 14 9.4 22 17 st; b 6.8 16 7 9.2 18 16 st; b 7 5 6 9 27 8 dm; b 7 25 -10 9 27 6 dm; b 7 3 -10 9 5 6 dm; b 7 24.6 4 9 27 8 dm @x,45,8,26,6
        y 8 -8 3.4 4.6 8 dm; y 8 -8 3 20 25 dm; y 8 -8 3.4 7.8 8.4 md; b 4 14 18 12 21 19.4 xray; p north; p south; b 4 11 25.8 12 13 27 grip''', dict(H=1.8))
    add('wheelchair', 'Wheelchair', 'Folding wheelchair.', '''
        xx 5 11 5 1 2.2 ty front=wheel_gray; xx 1.6 2 1.6 3 4 ty; b 3 6.4 3 13 7.6 13 blue_cloth; b 3 7.6 12.4 13 17 13.4 blue_cloth @x,8,8,7.6,13; bb 2.4 6 2 3.2 7 13 st; bb 2.4 10.4 3 3.4 11.6 12 leather; bb 2.4 2 1.6 3.2 11 2.6 st; bb 2.4 6 12.6 3.2 18 13.6 st; bb 2.2 17 13 3.4 18.2 17 grip; bb 4 1.4 -2.6 7.4 2 1 md''', dict(H=0.95))
    add('medicine_cabinet', 'Medicine cabinet', 'Glass-fronted cupboard for medicines.', '''
        b 0 0 6 16 1.4 16 md; b 0 1.4 6 16 9 16 dm; b 0 9 6 16 25 16 dm north=medicine; p north; b 0 25 5.6 16 26 16 st; b 0.8 2 5.7 7.6 8.4 6 st; b 8.4 2 5.7 15.2 8.4 6 st; b 6.4 4 5.2 7 6.4 5.7 md; b 9 4 5.2 9.6 6.4 5.7 md''', dict(H=1.9))
    add('crash_cart', 'Emergency trolley', 'Red drawer trolley with a defibrillator on top.', '''
        bb 2 0 2.6 3.6 1.6 4.2 ty; bb 2 0 11.8 3.6 1.6 13.4 ty; b 2 1.6 2.6 14 14 13.4 rd north=drawers_red; p north; b 1.6 14 2.2 14.4 15 13.8 st; b 3 15 5 11 20 11 dm; b 3.6 16 4.8 8 19.4 5 vitals; bb 4 20 7 5 21 9 md; b 4 20.8 7 12 21.6 9 md
        b 14 9 4 15.4 9.8 12 st; y 13 13 0.4 14 25 st; b 11.6 15 11.4 13.4 19 13 rd''', dict(H=1.35))
    add('blood_fridge', 'Blood fridge', 'Small fridge with labelled blood bags.', '''
        b 1 0 3 15 1 15 md; b 1 1 3 15 17 15 dm; b 2 3 2.8 14 15.4 3 glass_blue; b 2.6 9.4 2.6 13.4 10 2.8 st; bb 3 10 2.6 4.8 13.4 2.8 rd; bb 5.6 10 2.6 7.4 13.4 2.8 rd; bb 3 4 2.6 4.8 7.4 2.8 rd; bb 5.6 4 2.6 7.4 7.4 2.8 rd; b 14 6 2 14.8 12 3 st; b 5 17 5 11 18.4 13 st; b 4 15.6 2.8 12 16.8 3 first_aid_part''', dict(H=1.3))
    add('scrub_sink', 'Scrub sink', 'Steel sink where surgeons wash their hands.', '''
        b 0 7 3 16 13 16 st; b 1 12.4 4 15 13.1 14 md; b 0 13 14.6 16 25 16 st; bb 3.4 13 13 4.6 18 14.6 ml; bb 3.4 17 8.6 4.6 18 13.4 ml; bb 0.6 18 13.8 2.4 21 14.6 dm; b 6 0 9 10 7 15 st; b 2 1 5 6 2 8 md; b 10 1 5 14 2 8 md''', dict(W=1.1))
    add('dental_chair', 'Dentist chair', 'Dentist’s chair with lamp and tool arm.', '''
        b 2 0 0 14 1.6 18 md; b 5 1.6 5 11 6 13 dm; b 3 6 -6 13 8 13 blue_cloth; b 3 7 11 13 9 27 blue_cloth @x,-38,8,7,12; b 5 7.6 27 11 9.4 32 blue_cloth @x,-38,8,7,12; b 3.4 2 -9 12.6 4 -4 blue_cloth @x,-26,8,6,-6; bb 1.4 10 3 3 11 12 leather
        b 15 1.6 8 17 26 10 dm; b 9 25 8.4 17 26 9.6 dm; b 4 23 6 12 25 12 dm; b 5 22.8 7 11 23 11 lamp_warm; b 16 14 0 21 15 8 st; b 17 15 1 17.6 18 1.6 ml; b 19 15 1 19.6 18 1.6 ml; glow lamp_warm''', dict(H=1.8))
    add('oxygen_rack', 'Oxygen rack', 'Rack of green oxygen bottles.', '''
        b 0 0 4 16 1.4 12 md; y 2.8 8 2.2 1.4 17 green_plain; y 8 8 2.2 1.4 17 green_plain; y 13.2 8 2.2 1.4 17 green_plain; y 2.8 8 1.2 17 19 dm; y 8 8 1.2 17 19 dm; y 13.2 8 1.2 17 19 dm; y 2.8 8 0.7 19 21 brass; y 8 8 0.7 19 21 brass; y 13.2 8 0.7 19 21 brass
        b 0 7 5.4 16 8 10.6 md; b 0 13 5.4 16 14 10.6 md; bb 0 1.4 10.6 1 16 11.6 md''', dict(H=1.4))
    add('curtain', 'Ward curtain', 'Curtain on a rail to screen off a bed.', '''
        b -8 31 7.4 24 32 8.6 st; bb -8 0 7.4 -7 31 8.6 st; b -6 3 7.7 22 31 8.3 green_cloth''', dict(H=2.1))
    add('surgical_tray', 'Instrument tray', 'Wheeled tray of surgical tools.', '''
        b 3 0.8 7 13 1.8 9 st; b 3 0.8 3 4.6 1.8 13 st; b 2.8 0 2.8 4.8 1 4.4 ty; b 2.8 0 11.6 4.8 1 13.2 ty; b 11.4 0 7 13.2 1 9 ty; b 3 1.8 7.4 4 15 8.6 st; b 1 14 3 15 14.8 13 st; b 1.6 14.8 3.6 14.4 15.1 12.4 blue_cloth; b 3 15.1 5 3.5 15.4 11 ml; b 5 15.1 5 5.5 15.4 11 ml; b 7 15.1 5 7.8 15.4 10 ml; b 9.4 15.1 5 9.9 15.4 11 ml; y 12 9.4 1.6 15.1 16.4 st''', dict(H=1.05))
    return out
