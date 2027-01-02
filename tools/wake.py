"""Foam for the wake of smoothly sailing ships: pictures in a font, which the plugin lays flat on the water.

Every dot is either solid or not there. The game draws the sea after these pictures, so a dot one can half see through would show
the dark sea floor instead of the water. Foam fades by falling apart: each picture comes in STAGES, and the plugin goes from one
to the next. What looks see-through is paint in the colours of foam under a little water.
"""
import random

from PIL import Image

SIZE = 64
STAGES = 6
KINDS = ('wash_a', 'wash_b', 'wash_c', 'crest_a', 'crest_b', 'crest_c')   # behind her, and the lines that run out from her bow
FIRST = 0xE000                                       # letters: FIRST + kind * STAGES + stage
PAINT = ((250, 253, 255), (208, 226, 246), (148, 180, 226), (96, 134, 204))


def _noise(rng, wide, high):
    """Smooth noise between 0 and 1: a few random values, blown up softly."""
    small = Image.new('L', (wide, high))
    small.putdata([rng.randrange(256) for _ in range(wide * high)])
    return small.resize((SIZE, SIZE), Image.BICUBIC).load()


def _stages(seed, kind):
    rng = random.Random(seed)
    wash = kind.startswith('wash')
    # Streaks along the way she went (up and down in the picture).
    layers = [(_noise(rng, 6, 3), 0.42), (_noise(rng, 13, 7), 0.33), (_noise(rng, 32, 16), 0.25)] if wash else \
        [(_noise(rng, 5, 4), 0.4), (_noise(rng, 14, 9), 0.35), (_noise(rng, 32, 24), 0.25)]
    out = []
    for stage in range(STAGES):
        gone = stage / (STAGES - 1)
        im = Image.new('RGBA', (SIZE, SIZE), (0, 0, 0, 0))
        px = im.load()
        for y in range(0, SIZE, 2):
            for x in range(0, SIZE, 2):
                dx, dy = (x + 1) / SIZE * 2 - 1, (y + 1) / SIZE * 2 - 1
                n = sum(layer[x, y] / 255 * share for layer, share in layers)
                if wash:
                    body = 1 - abs(dx) ** 1.9 - max(0, abs(dy) - 0.35) * 1.5
                else:
                    body = 1.12 - abs(dx + 0.1 * dy) / 0.6 - max(0, abs(dy) - 0.55) * 1.6
                level = body * 0.75 + (n - 0.5) * 2.1 - gone * 0.95 + (0.12 if wash else 0.2)
                if max(abs(dx), abs(dy)) > 0.98 or level <= 0:
                    continue
                white = level - gone * 0.3
                paint = PAINT[0 if white > 0.62 else 1 if white > 0.36 else 2 if white > 0.14 else 3]
                for i in range(2):
                    for k in range(2):
                        px[x + i, y + k] = (*paint, 255)
        out.append(im)
    return out


def pictures():
    return {f'wake_{kind}_{stage}': im for n, kind in enumerate(KINDS) for stage, im in enumerate(_stages(11 + 13 * n, kind))}


def font():
    return {'providers': [{'type': 'bitmap', 'file': f'combinedarms:font/wake_{kind}_{stage}.png', 'height': 40, 'ascent': 27, 'chars': [chr(FIRST + n * STAGES + stage)]}
                          for n, kind in enumerate(KINDS) for stage in range(STAGES)]}


if __name__ == '__main__':                            # a look at it: a ship's wake on a flat blue sea
    import math
    import sys
    S = 12                                           # dots per block
    sea = Image.new('RGBA', (90 * S, 44 * S), (47, 84, 165, 255))
    for i in range(0, 90 * S, 6):
        for j in range(0, 44 * S, 6):
            v = random.randrange(-7, 8)
            sea.paste((47 + v, 84 + v, 165 + v, 255), (i, j, i + 6, j + 6))
    pics = pictures()
    def lay(name, ahead, right, wide, high, turn):
        im = pics[name].resize((int(wide * S), int(high * S)), Image.NEAREST).rotate(90 + turn, expand=True)
        sea.alpha_composite(im, (max(0, int((70 - ahead) * 0 + ahead * S - im.width / 2)), max(0, int((22 + right) * S - im.height / 2))))
    beam = 3.5
    for n in range(12, -1, -1):
        t = n / 12
        lay(f'wake_wash_{"abc"[n % 3]}_{min(5, int(t * 6))}', 50 - 0.5 - n * 3.1, 0, beam * (2.0 + 1.3 * t), 6.8, 180 * (n * 7 % 4 // 2))
    for n in range(12, -1, -1):
        t = n / 12
        for s in (-1, 1):
            lay(f'wake_crest_{"abc"[(n + s) % 3]}_{min(5, int(t * 6))}', 79 - n * 1.9, s * (beam + 0.5 + n * 1.9 * 0.34), 2.4 + 2.2 * t, 3.8, s * 19 + 180 * (n * 5 % 4 // 2))
    sea.paste((126, 134, 138, 255), (int(50 * S), int((22 - beam) * S), int(81 * S), int((22 + beam) * S)))
    sea.convert('RGB').save(sys.argv[1])
