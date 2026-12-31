"""Camouflage. Each pattern has four pieces that all share the same edges, so any piece fits beside any other and the
shapes run on from block to block. One piece alone would repeat every metre and look like wallpaper.
"""

import numpy as np

from textures import S, noise, rng

PIECES = 4


def _field(name, size, stretch=1.0):
    """Smooth random field that tiles, mean 0 and spread 1. size: width of its blobs in pixels."""
    white = rng(name).normal(size=(S, S))
    f = np.fft.fftfreq(S) * S
    fy, fx = np.meshgrid(f, f, indexing='ij')
    keep = np.exp(-(((fx * stretch) ** 2 + fy ** 2) * (size / S) ** 2) * 2.0)
    field = np.real(np.fft.ifft2(np.fft.fft2(white) * keep))
    return (field - field.mean()) / field.std()


def _inner(margin, name):
    """0 at the block's edges, 1 in the middle, with a ragged border between, so no square shows."""
    d = np.minimum(np.arange(S) + 0.5, S - np.arange(S) - 0.5)
    d = np.minimum.outer(d, d)
    ragged = np.exp(0.75 * _field(name + 'ragged', 8.0))
    t = np.clip((d - 0.5) * ragged / margin, 0, 1)
    return t * t * (3 - 2 * t)


def _without_specks(mask, smallest=46):
    """Takes out patches too small to be camouflage, unless they run on into the next block."""
    mask = mask.copy()
    seen = np.zeros_like(mask)
    for start in zip(*np.nonzero(mask)):
        if seen[start]:
            continue
        patch, todo, edge = [], [start], False
        seen[start] = True
        while todo:
            y, x = todo.pop()
            patch.append((y, x))
            edge |= x in (0, S - 1) or y in (0, S - 1)
            for q in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if 0 <= q[0] < S and 0 <= q[1] < S and mask[q] and not seen[q]:
                    seen[q] = True
                    todo.append(q)
        if not edge and len(patch) < smallest:
            for q in patch:
                mask[q] = False
    return mask


def _pieces(name, size, stretch, margin, lean=(0, 0, 0, 0)):
    """The four pieces of one field: the same along the edges, different inside.

    lean makes a piece carry more (below 0) or less (above 0) of the colour, so patches larger than a block form.
    """
    edge = _field(name + 'edge', min(size, 7.0), stretch)
    out = []
    for k in range(PIECES):
        w = _inner(margin, f'{name}{k}')
        own = _field(f'{name}piece{k}', size, stretch) + lean[k]
        out.append(((1 - w) * edge + w * own) / np.sqrt(w ** 2 + (1 - w) ** 2))
    return np.array(out)


# which piece carries more of which colour: base, first, second and third colour each lead one piece
LEANS = ((0.2, -1.0, 0.7, 0.1), (0.25, 0.7, -1.05, 0.1), (0.3, 0.4, 0.4, -0.9))
SOFT = ((0.1, -0.6, 0.45, 0.05), (0.15, 0.45, -0.65, 0.05), (0.2, 0.3, 0.3, -0.6))


def _paint(colours, layers, grain, name):
    """colours from the back to the front; layers[i] says where colour i + 1 goes, in each piece."""
    out = []
    for k in range(PIECES):
        a = np.zeros((S, S, 4))
        a[:, :, 3] = 255
        a[:, :, :3] = colours[0]
        for colour, where in zip(colours[1:], layers):
            a[where[k], :3] = colour
        a[:, :, :3] *= noise(f'{name}grain{k}', grain, grain * 0.6)[..., None]
        out.append(a)
    return out


def blotches(name, colours, shares, size=12.0, stretch=1.0, margin=4.5, leans=LEANS):
    """Big rounded patches. shares: how much of the surface each colour after the first takes."""
    layers = []
    for i, share in enumerate(shares):
        f = _pieces(name + str(i), size, stretch, margin, leans[i])
        layers.append([_without_specks(m) for m in f < np.quantile(f, share)])
    return _paint(colours, layers, 0.018, name)


def digital(name, colours, shares, size=9.0, cell=2, margin=4.0):
    """The same in square steps."""
    layers = []
    for i, share in enumerate(shares):
        f = _pieces(name + str(i), size, 0.8, margin, LEANS[i])
        jitter = np.array([rng(f'{name}j{i}{k}').normal(size=(S // cell, S // cell)) for k in range(PIECES)])
        ring = rng(f'{name}jedge{i}').normal(size=(S // cell, S // cell))
        jitter[:, 0, :], jitter[:, -1, :], jitter[:, :, 0], jitter[:, :, -1] = ring[0], ring[-1], ring[:, 0], ring[:, -1]
        g = f.reshape(PIECES, S // cell, cell, S // cell, cell).mean((2, 4)) + 0.42 * jitter
        g = g.repeat(cell, 1).repeat(cell, 2)
        layers.append(g < np.quantile(g, share))
    return _paint(colours, layers, 0.012, name)


def stripes(name, colours, shares, size=9.0, margin=4.0):
    """Tiger stripes: long ragged streaks."""
    layers = []
    for i, share in enumerate(shares):
        f = _pieces(name + str(i), size, 0.34, margin) + 0.25 * _pieces(name + 'rag' + str(i), 4.0, 0.7, margin)
        layers.append(f < np.quantile(f, share))
    return _paint(colours, layers, 0.018, name)


def _cells(name, count, k):
    """Points of a polygon pattern that tiles; those near the edge are the same in every piece."""
    shared, own = rng(name + 'pts'), rng(f'{name}pts{k}')
    pts = []
    for i in range(count):                                        # evenly spread, then shaken
        x = (i % 3 + shared.uniform(0.1, 0.9)) * S / 3
        y = (i // 3 + shared.uniform(0.1, 0.9)) * S / (count / 3)
        c = int(shared.integers(0, 1 << 30))
        if 7 < x < S - 7 and 7 < y < S - 7 or (i * 7 + k) % 5 == 0:
            c = int(own.integers(0, 1 << 30))
            if 7 < x < S - 7 and 7 < y < S - 7:
                x, y = own.uniform(7, S - 7), own.uniform(7, S - 7)
        pts.append((x, y, c))
    return pts


def splinter(name, colours, weights, count=12, stretch=1.7, slant=0.5):
    """Sharp-edged polygons with straight sides, longer than they're high."""
    out = []
    order = np.repeat(np.arange(len(colours)), weights)
    big = S * 4
    yy, xx = (np.mgrid[0:big, 0:big] + 0.5) / 4
    for k in range(PIECES):
        best, pick = np.full((big, big), 1e9), np.zeros((big, big), int)
        for x, y, c in _cells(name, count, k):
            for ox in (-S, 0, S):
                for oy in (-S, 0, S):
                    dx, dy = xx - x - ox, yy - y - oy
                    d = ((dx + slant * dy) / stretch) ** 2 + dy ** 2
                    near = d < best
                    best[near], pick[near] = d[near], order[c % len(order)]
        a = np.zeros((S, S, 4))
        a[:, :, 3] = 255
        a[:, :, :3] = np.array(colours, dtype=float)[pick].reshape(S, 4, S, 4, 3).mean((1, 3))
        a[:, :, :3] *= noise(f'{name}grain{k}', 0.018, 0.01)[..., None]
        out.append(a)
    return out


def dazzle(name='dazzle3'):
    """Slanted bands of white, black and blue. They run on from block to block and break into zigzags where pieces change."""
    white, black, blue = (208, 212, 212), (34, 38, 42), (72, 102, 130)

    def band(u):
        u = np.abs((u + S / 2) % S - S / 2)                       # mirrored, so both slants meet at every edge
        return np.where((u < 5)[..., None], white, np.where((u < 10.5)[..., None], black, blue)).astype(float)

    big = S * 4
    y, x = (np.mgrid[0:big, 0:big] + 0.5) / 4
    rise, fall = x + y, x - y
    looks = (rise, fall, np.where(y < S / 2, rise, fall), np.where(x < S / 2, fall, rise))
    out = []
    for k, u in enumerate(looks):
        a = np.zeros((S, S, 4))
        a[:, :, 3] = 255
        a[:, :, :3] = band(u).reshape(S, 4, S, 4, 3).mean((1, 3))
        a[:, :, :3] *= noise(f'{name}grain{k}', 0.018, 0.01)[..., None]
        out.append(a)
    return out


def whitewash(name, under, white, share=0.62):
    """Winter whitewash brushed over the paint below, worn through in patches."""
    f = _pieces(name, 11.0, 0.7, 4.5, (-0.8, -0.2, 0.5, 0.9)) + 0.35 * _pieces(name + 'brush', 3.0, 0.25, 4.0)
    cut = np.quantile(f, share)
    out = []
    for k in range(PIECES):
        a = np.zeros((S, S, 4))
        a[:, :, 3] = 255
        a[:, :, :3] = under
        thin = f[k] < cut + 0.35
        a[thin, :3] = np.array(under) * 0.45 + np.array(white) * 0.55
        a[f[k] < cut, :3] = white
        a[:, :, :3] *= noise(f'{name}grain{k}', 0.02, 0.014)[..., None]
        out.append(a)
    return out


# name: how its four pieces are drawn
PATTERNS = {
    'woodland': lambda: blotches('woodland2', [(88, 100, 60), (52, 68, 42), (104, 78, 52), (30, 33, 28)], [0.40, 0.27, 0.13]),
    'desert': lambda: blotches('desert2', [(202, 180, 138), (160, 126, 88), (222, 206, 170), (112, 84, 60)], [0.36, 0.17, 0.10]),
    'splinter': lambda: splinter('splinter2', [(132, 138, 112), (62, 80, 56), (112, 80, 58), (44, 50, 44)], [4, 4, 3, 1]),
    'three_tone': lambda: blotches('threetone', [(190, 158, 96), (86, 98, 58), (112, 66, 44)], [0.36, 0.27], size=10.0, leans=SOFT),
    'sea_blue': lambda: blotches('seablue', [(140, 160, 178), (84, 112, 142), (52, 72, 104)], [0.40, 0.20], size=11.0, leans=SOFT),
    'winter': lambda: whitewash('winter', (96, 104, 92), (228, 232, 234)),
    'urban': lambda: splinter('urban', [(150, 152, 150), (104, 108, 110), (190, 192, 188), (52, 55, 58)], [4, 4, 2, 2]),
    'navy_digital': lambda: digital('navy2', [(92, 108, 124), (56, 70, 92), (136, 148, 156), (30, 38, 54)], [0.40, 0.22, 0.13]),
    'woodland_digital': lambda: digital('woodlanddig', [(116, 118, 86), (70, 84, 56), (112, 88, 62), (36, 38, 34)], [0.38, 0.22, 0.13]),
    'desert_digital': lambda: digital('desertdig', [(206, 186, 148), (170, 142, 104), (226, 212, 182), (122, 98, 74)], [0.38, 0.20, 0.11]),
    'tiger': lambda: stripes('tiger', [(132, 130, 84), (74, 92, 54), (96, 72, 46), (28, 30, 26)], [0.42, 0.22, 0.24]),
    'dazzle': dazzle,
}


def draw(pattern):
    return PATTERNS[pattern]()


