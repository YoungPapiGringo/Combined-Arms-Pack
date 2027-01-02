"""Foam for the wake of smoothly sailing ships: pictures in a font, which the plugin lays flat on the water."""
import math
import random

from PIL import Image, ImageFilter

SIZE = 64
LETTERS = {'churn': '\ue000', 'foam_a': '\ue001', 'foam_b': '\ue002'}


def _noise(rng, cells):
    """Smooth noise between 0 and 1: a few random values, blown up softly."""
    small = Image.new('L', (cells, cells))
    small.putdata([rng.randrange(256) for _ in range(cells * cells)])
    return small.resize((SIZE, SIZE), Image.BICUBIC)


def _patch(seed, thin, streaks):
    """Foam: dense in the middle, torn at its edges, in the game's big pixels."""
    rng = random.Random(seed)
    coarse, fine, finer = _noise(rng, 5).load(), _noise(rng, 11).load(), _noise(rng, 24).load()
    im = Image.new('RGBA', (SIZE, SIZE), (0, 0, 0, 0))
    px = im.load()
    for y in range(0, SIZE, 2):
        for x in range(0, SIZE, 2):
            dx, dy = (x + 1) / SIZE * 2 - 1, (y + 1) / SIZE * 2 - 1
            away = math.hypot(dx * (1 if not streaks else 1.35), dy)
            n = (coarse[x, y] * 0.5 + fine[x, y] * 0.35 + finer[x, y] * 0.15) / 255
            level = (1 - away ** 1.6) * 1.15 + (n - 0.5) * 1.5 - thin
            if away >= 0.97 or level <= 0.08:
                continue
            alpha = int(min(1, level * 1.25) * 205)
            shade = 255 if level > 0.45 else 236
            for i in range(2):
                for k in range(2):
                    px[x + i, y + k] = (shade, 255 if shade == 255 else 246, 255, alpha)
    return im


def pictures():
    return {'wake_churn': _patch(11, 0.1, False), 'wake_foam_a': _patch(23, 0.25, True), 'wake_foam_b': _patch(37, 0.3, True)}


def font():
    return {'providers': [{'type': 'bitmap', 'file': f'combinedarms:font/wake_{name}.png', 'height': 40, 'ascent': 27, 'chars': [letter]}
                          for name, letter in LETTERS.items()]}
