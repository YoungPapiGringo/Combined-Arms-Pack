"""Battle effects: flat see-through pictures the plugin shows for a moment with display entities.

Effects that play once are a set of models, one per frame (explosion_1, explosion_2, ...): the plugin
steps through them, so every explosion starts at its first frame. Effects that loop (flame, blurred
propellers) are animated by the texture itself.
Sprites (explosion, smoke, muzzle star) are one upright plane: use billboard "center" so they face the player.
"""
from kit import T
from models import Model

FRAMES = {'explosion': 6, 'smoke': 4, 'muzzle_flash': 3, 'splash': 4}


def build():
    out = []

    def plane(mid, tex, f, t, faces, scale, notes, glow=True, pivot=(8, 8, 8), turns=((None, 0),)):
        m = Model(mid, {'fx': T + tex}, kind='effect', scale=scale, pivot=pivot, notes=notes)
        for axis, angle in turns:
            m.box(f, t, 'fx', skip=[s for s in ('north', 'south', 'west', 'east', 'up', 'down') if s not in faces],
                  rot=(axis, angle, (8, 8, 8)) if axis else None)
            for s in faces:
                m.elements[-1]['faces'][s]['uv'] = [0, 0, 16, 16]
            if glow:
                m.elements[-1]['light_emission'] = 15
        out.append(m)
        return m

    sides = ('north', 'south')
    for i in range(1, 7):
        plane(f'effect/explosion_{i}', f'fx_explosion_{i}', (0, 0, 7.95), (16, 16, 8.05), sides, (4, 4, 4), 'Explosion, frame by frame. Billboard; scale it to the weapon.', glow=i < 5)
    for i in range(1, 5):
        plane(f'effect/smoke_{i}', f'fx_smoke_{i}', (0, 0, 7.95), (16, 16, 8.05), sides, (2, 2, 2), 'Smoke puff, frame by frame. Billboard.', glow=False)
    for i in range(1, 4):
        m = plane(f'effect/muzzle_flash_{i}', f'fx_muzzle_flash_{i}', (0, 0, 5.95), (16, 16, 6.05), sides, (1, 1, 1), 'Muzzle flash, frame by frame: put its pivot at the muzzle and turn it with the barrel.', pivot=(8, 8, 10))
        for f, t, s in (((7.95, 2, -8), (8.05, 14, 10), ('west', 'east')), ((2, 7.95, -8), (14, 8.05, 10), ('up', 'down'))):
            m.box(f, t, 'fx', skip=[k for k in ('north', 'south', 'west', 'east', 'up', 'down') if k not in s])
            for k in s:
                m.elements[-1]['faces'][k]['uv'] = [0, 0, 16, 16]
            m.elements[-1]['light_emission'] = 15
        m = plane(f'effect/splash_{i}', f'fx_splash_{i}', (0, 0, 7.95), (16, 16, 8.05), sides, (3, 5, 3), 'Water column from a near miss, frame by frame; stands on the water.', glow=False, pivot=(8, 0, 8),
                  turns=(('y', 45), ('y', -45)))
    plane('effect/splash_4', 'fx_splash_4', (0, 0, 7.95), (16, 16, 8.05), sides, (3, 5, 3), 'Water column from a near miss, last frame.', glow=False, pivot=(8, 0, 8), turns=(('y', 45), ('y', -45)))

    m = Model('effect/rocket_flame', {'fx': T + 'fx_rocket_flame'}, kind='effect', scale=(1, 1, 1.6), pivot=(8, 8, 0), notes='Flame behind a missile or jet (animated); it trails toward +Z from its pivot.')
    m.box((3, 7.95, 0), (13, 8.05, 16), 'fx', skip=('north', 'south', 'west', 'east'))
    m.box((7.95, 3, 0), (8.05, 13, 16), 'fx', skip=('north', 'south', 'up', 'down'))
    for e in m.elements:
        for s, spec in e['faces'].items():
            spec['uv'] = [0, 0, 16, 16]
            if s in ('west', 'east'):
                spec['rotation'] = 270 if s == 'west' else 90
            if s == 'down':
                spec['uv'] = [0, 16, 16, 0]
        e['light_emission'] = 15
    out.append(m)
    plane('effect/rotor_disc', 'fx_rotor_blur', (-8, 7.95, -8), (24, 8.05, 24), ('up', 'down'), (7, 1, 7), 'Blurred disc of a turning main rotor; lay it flat and spin it slowly.', glow=False)
    plane('effect/propeller_disc', 'fx_rotor_blur', (-4, -4, 7.95), (20, 20, 8.05), sides, (1.9, 1.9, 1.9), 'Blurred disc of a turning propeller, facing -Z.', glow=False)
    plane('effect/wake', 'fx_wake', (0, 0, 0), (16, 0.1, 16), ('up',), (3, 1, 3), 'Foam on the water behind a ship; lay pieces in a row.', glow=False, pivot=(8, 0, 8))
    return out
