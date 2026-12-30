"""Control parts and the controls item the pilot holds. See models.py for the conventions."""
from kit import T
from models import Model


def build():
    out = []

    m = Model('control/cockpit', {'panel': T + 'instruments', 'body': T + 'metal_dark', 'grip': T + 'grip',
                                  'red': T + 'red'}, kind='block',
              notes='Aircraft cockpit: instrument panel on the front, control stick on top.')
    m.box((0, 0, 0), (16, 16, 16), 'body', faces={'north': 'panel'})
    m.box((7.5, 16, 9.5), (8.5, 22, 10.5), 'body')
    m.box((7, 21, 9), (9, 25, 11), 'grip')
    m.box((7.5, 25, 9.5), (8.5, 25.5, 10.5), 'red')
    m.box((12, 16, 6), (13, 20, 7), 'body')      # throttle lever
    m.box((11.5, 19, 5.5), (13.5, 21, 7.5), 'red')
    out.append(m)

    m = Model('control/tank_controls', {'body': T + 'olive', 'glass': T + 'periscope', 'grip': T + 'grip',
                                        'panel': T + 'instruments'}, kind='block',
              notes='Tank driver: periscope and steering levers on top.')
    m.box((0, 0, 0), (16, 16, 16), 'body', faces={'north': 'panel'})
    m.box((5, 16, 3), (11, 21, 7), 'body', faces={'north': 'glass'})
    for x in (3.5, 11.5):
        m.box((x, 16, 10), (x + 1, 22, 11), 'body')
        m.box((x - 0.5, 21, 9.5), (x + 1.5, 24, 11.5), 'grip')
    out.append(m)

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
