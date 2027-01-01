"""What the plugin's live radar is made of: the scope and its sweep (item models), and a font for land and contacts.

The font draws on a square of 64 by 64 units. The top of the square is 2 units above the text's base line, because a
font picture may not start higher than its own height. The code points here are also in the plugin, in
engine/.../radar/RadarPicture.java: change both together.
"""
import math

import numpy as np
from PIL import Image, ImageDraw

from models import Model

SIZE, CELL, ROWS = 64, 2, 32
ADVANCE, BACK, LAND, MARK, ECHO = 0xE100, 0xE110, 0xE200, 0xE400, 0xE500
RUNS = (1, 2, 4, 8, 16, 32)                       # land is drawn in runs of this many cells
MARK_STEP, MARK_ROWS, MARK_SIZE = 2, 30, 5
MARKS = (                                         # contact shapes, 5 by 5
    ('..#..', '.###.', '#####', '.###.', '..#..'),        # ship or tank
    ('..#..', '..#..', '#####', '..#..', '.###.'),        # aircraft
    ('#####', '#...#', '#...#', '#...#', '#####'),        # parked
    ('..#..', '..#..', '##.##', '..#..', '..#..'),        # this console
)
ECHOES = (                                        # more of them, for how strong an echo is
    ('.....', '..#..', '.###.', '..#..', '.....'),        # small craft
    ('.###.', '#####', '#####', '#####', '.###.'),        # big ship
    ('..#..', '..#..', '..#..', '.###.', '.#.#.'),        # missile, drone or bomb
)
TEXTURE = 'combinedarms:item/'


def scope():
    """The dark green disc with range rings and bearing marks."""
    k = 4
    big = Image.new('RGBA', (SIZE * k, SIZE * k))
    d = ImageDraw.Draw(big)
    c = SIZE * k / 2

    def ring(r, **how):
        d.ellipse([c - r * k, c - r * k, c + r * k, c + r * k], **how)
    ring(31.8, fill=(24, 27, 29, 255))
    ring(30.2, fill=(5, 34, 20, 255))
    for r in (10, 20, 30):
        ring(r, outline=(26, 96, 58, 255), width=k // 2 + 1)
    for i in range(4):
        t = i * math.pi / 2
        d.line([c, c, c + 30 * k * math.cos(t), c + 30 * k * math.sin(t)], fill=(16, 66, 40, 255), width=2)
    for i in range(36):
        t = i * math.pi / 18
        r0 = 27 if i % 3 == 0 else 28.6
        d.line([c + r0 * k * math.cos(t), c + r0 * k * math.sin(t), c + 30 * k * math.cos(t), c + 30 * k * math.sin(t)], fill=(44, 140, 86, 255), width=3)
    return np.asarray(big.resize((SIZE, SIZE), Image.LANCZOS)).astype(float)


def sweep():
    """A bright line straight up, with its glow trailing behind (it turns clockwise)."""
    a = np.zeros((SIZE, SIZE, 4))
    yy, xx = np.mgrid[0:SIZE, 0:SIZE] - (SIZE - 1) / 2
    r = np.hypot(xx, yy)
    behind = (np.degrees(np.arctan2(-xx, -yy)) % 360)      # degrees back from straight up, against the clock
    glow = np.clip(1 - behind / 80, 0, 1) ** 1.6
    a[..., :3] = (70, 230, 120)
    a[..., 3] = np.where((r < 29.6) & (behind < 80), 150 * glow, 0)
    line = (np.abs(xx) < 0.8) & (yy < 0) & (r < 29.6)
    a[line] = (190, 255, 205, 235)
    return a


TEXTURES = {'radar_scope': scope, 'radar_sweep': sweep}


def build():
    """Flat pictures facing the way the display faces. The plugin sizes them to the screen."""
    out = []
    for name, notes in (('scope', 'Live radar: the scope behind everything. The plugin shows it on radar consoles and repeaters.'),
                        ('sweep', 'Live radar: the turning beam. Turn it about its middle.')):
        m = Model(f'screen/radar_{name}', {'picture': TEXTURE + 'radar_' + name}, kind='screen', pivot=(8, 8, 8), notes=notes)
        m.box((0, 0, 8), (16, 16, 8), 'picture', skip=('south', 'west', 'east', 'up', 'down'))
        m.elements[-1]['faces']['north']['uv'] = [0, 0, 16, 16]
        m.elements[-1]['light_emission'] = 15
        m.elements[-1]['shade'] = False
        out.append(m)
    return out


def _shapes(shapes):
    out = np.zeros((MARK_SIZE, MARK_SIZE * len(shapes), 4))
    for i, rows in enumerate(shapes):
        for y, row in enumerate(rows):
            for x, on in enumerate(row):
                if on == '#':
                    out[y, i * MARK_SIZE + x] = 255
    return out


def font_pictures():
    """{texture under combinedarms/textures/font: picture}"""
    land = np.zeros((CELL, SIZE * len(RUNS), 4))
    for i, run in enumerate(RUNS):
        land[:, i * SIZE:i * SIZE + run * CELL] = 255
    return {'radar_land': land, 'radar_marks': _shapes(MARKS), 'radar_echoes': _shapes(ECHOES)}


def font():
    """assets/combinedarms/font/radar.json"""
    steps = [1, 2, 4, 8, 16, 32, 64]
    space = {chr(ADVANCE + i): n for i, n in enumerate(steps)} | {chr(BACK + i): -n for i, n in enumerate(steps)}
    providers = [{'type': 'space', 'advances': space}]
    for row in range(ROWS):
        providers.append({'type': 'bitmap', 'file': 'combinedarms:font/radar_land.png', 'height': CELL, 'ascent': 2 - row * CELL,
                          'chars': [''.join(chr(LAND + row * 8 + i) for i in range(len(RUNS)))]})
    for row in range(MARK_ROWS):
        providers.append({'type': 'bitmap', 'file': 'combinedarms:font/radar_marks.png', 'height': MARK_SIZE, 'ascent': 2 - row * MARK_STEP,
                          'chars': [''.join(chr(MARK + row * 4 + i) for i in range(len(MARKS)))]})
        providers.append({'type': 'bitmap', 'file': 'combinedarms:font/radar_echoes.png', 'height': MARK_SIZE, 'ascent': 2 - row * MARK_STEP,
                          'chars': [''.join(chr(ECHO + row * 4 + i) for i in range(len(ECHOES)))]})
    return {'providers': providers}
