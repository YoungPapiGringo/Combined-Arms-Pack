"""Control parts and the controls item the pilot holds. See models.py for the conventions."""
from kit import T
from models import Model
from spec import model


def build():
    out = []

    # Both consoles face the person using them (+Z) and are a little smaller than a block.
    model(out, 'control/cockpit', 'Aircraft cockpit: screens facing the pilot, a green head-up display, stick and throttle.', '''
        b 1.5 0 2.5 14.5 7.5 9 md south=cockpit_panel; p south
        b 2 7.5 3 14 9.6 9.4 bk @x,-14,8,7.5,9.4                # coaming, tipped toward the pilot
        b 5.2 9.2 4 10.8 10.4 8.2 md; bb 5.2 10.2 5.2 5.7 14.6 6 ml @x,-12,5.4,10.2,5.6
        b 5.4 10.4 5.6 10.6 15.2 5.75 hud @x,-12,8,10.4,5.7; p south; p north
        bb 1.5 0 9 4 3.4 15 md up=bk; b 2.2 3.4 11 3.2 4 14 bk; b 2.2 4 11.6 3.2 6 12.6 ml; b 1.9 5.6 11.2 3.5 6.8 13 rd    # side consoles, throttle
        b 12.6 3.4 10.4 13.6 3.9 13.8 yl
        b 7.2 0 11.4 8.8 0.8 13 bk; b 7.6 0.8 11.8 8.4 5 12.6 md; b 7 4.6 11.2 9 8.4 13.2 grip; b 7.5 8.4 11.8 8.5 8.9 12.8 rd
        glow hud''', dict(H=1.18), pivot=(8, 0, 8), kind='block')

    model(out, 'control/tank_controls', 'Tank driver: sight screen facing the driver, vision blocks and two steering levers.', '''
        b 2 0 3 14 7.5 9 oh south=tank_panel; p south
        b 1.5 7.5 2.5 14.5 8.6 9.5 ol
        b 6 8.6 3.5 10 11.6 7 ol south=gl north=gl; bb 2 8.6 3.8 5 10.8 6.6 ol south=gl north=gl
        bb 3 0 11.4 4 0.8 13.4 md; bb 3.1 0.8 12 3.9 6.4 12.8 ml; bb 2.7 6 11.5 4.3 9 13.2 grip
        b 6 0 11 7.4 0.5 14 bk @x,22,6.7,0,14; b 8.6 0 11 10 0.5 14 bk @x,22,9.3,0,14''', dict(H=0.95), pivot=(8, 0, 8), kind='block')

    m = Model('control/controls', {'base': T + 'metal_dark', 'stick': T + 'metal_light', 'grip': T + 'grip',
                                   'red': T + 'red'}, kind='held',
              notes='Held control stick, replacing the plain stick item.')
    m.box((5.5, 0, 5.5), (10.5, 2, 10.5), 'base')
    m.box((7.5, 2, 7.5), (8.5, 11, 8.5), 'stick')
    m.box((6.75, 10, 6.75), (9.25, 16, 9.25), 'grip')
    m.box((7.4, 16, 6.9), (8.6, 16.6, 8.1), 'red')
    m.box((7.25, 13.5, 6.25), (8.75, 14.5, 6.75), 'red')  # trigger
    out.append(m)
    return out
