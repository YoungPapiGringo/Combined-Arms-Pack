"""Textures for camouflage, ports, airfields and bases, vehicle parts, cargo and battle effects.

Same rules as textures.py: 32x32, drawn by code, seamless where blocks sit side by side.
"""
import math

import numpy as np
from PIL import Image, ImageDraw

import textures as tx
from textures import (BRASS, GUNMETAL, HAZARD_YELLOW, S, WHITE, frame, hline, noise, over, rivet, rng, solid, supersampled,
                      vline)

GHOST_GRAY = (156, 166, 174)      # low-visibility gray, modern jets
CONCRETE = (142, 142, 136)


def smooth_field(name, size=5.0):
    """Smooth random field that tiles; size is the width of its blobs in pixels. Values run 0..1 evenly."""
    white = rng(name).normal(size=(S, S))
    f = np.fft.fftfreq(S) * S
    fy, fx = np.meshgrid(f, f, indexing='ij')
    keep = np.exp(-((fx ** 2 + fy ** 2) * (size / S) ** 2) * 2.0)
    field = np.real(np.fft.ifft2(np.fft.fft2(white) * keep))
    order = field.ravel().argsort().argsort().reshape(S, S)      # rank, so each colour covers a set share
    return order / (S * S - 1.0)


# ---------------------------------------------------------------- camouflage

def camo(colours, name, size=5.0):
    """Blobs of colour. colours: [(colour, share of the surface)], listed from the back to the front."""
    a = np.zeros((S, S, 4))
    a[:, :, 3] = 255
    a[:, :, :3] = colours[0][0]
    for i, (colour, share) in enumerate(colours[1:]):
        a[smooth_field(name + str(i), size) < share, :3] = colour
    a[:, :, :3] *= noise(name + 'grain', 0.02, 0.012)[..., None]
    return a


def camo_digital(colours, name, cell=2):
    """Pixel camouflage in square steps."""
    a = np.zeros((S, S, 4))
    a[:, :, 3] = 255
    a[:, :, :3] = colours[0][0]
    for i, (colour, share) in enumerate(colours[1:]):
        f = smooth_field(name + str(i), 6.0) * 0.75 + rng(name + 'j' + str(i)).uniform(0, 1, (S, S)) * 0.25
        f = f.reshape(S // cell, cell, S // cell, cell).mean((1, 3)).repeat(cell, 0).repeat(cell, 1)
        a[f < np.quantile(f, share), :3] = colour
    a[:, :, :3] *= noise(name + 'grain', 0.015, 0.01)[..., None]
    return a


def camo_splinter(colours, name):
    """Sharp angular shards that wrap round the block's edges."""
    r = rng(name)
    k = 4
    n = S * k
    im = Image.new('RGB', (n, n), colours[0])
    d = ImageDraw.Draw(im)
    for i in range(13):
        colour = colours[1 + i % (len(colours) - 1)]
        cx, cy, t = r.uniform(0, n), r.uniform(0, n), r.uniform(0, math.pi)
        long, wide = r.uniform(0.22, 0.42) * n, r.uniform(0.05, 0.13) * n
        pts = [(long, 0), (r.uniform(-0.2, 0.4) * long, wide), (-long, r.uniform(-0.5, 0.5) * wide), (r.uniform(-0.4, 0.2) * long, -wide)]
        pts = [(cx + x * math.cos(t) - y * math.sin(t), cy + x * math.sin(t) + y * math.cos(t)) for x, y in pts]
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                d.polygon([(x + ox, y + oy) for x, y in pts], fill=colour)
    a = np.zeros((S, S, 4))
    a[:, :, :3] = np.asarray(im.resize((S, S), Image.BOX)).astype(float) * noise(name + 'grain', 0.02, 0.01)[..., None]
    a[:, :, 3] = 255
    return a


def camo_dazzle(name='dazzle'):
    """WW1 and WW2 dazzle: bold slanted bands. They run on from block to block."""
    a = np.zeros((S, S, 4))
    a[:, :, 3] = 255
    white, black, blue = (206, 210, 210), (38, 42, 46), (70, 98, 122)
    for y in range(S):
        for x in range(S):
            band = ((x + y) // 4) % 8 if y < 16 else ((x - y) // 4) % 8
            a[y, x, :3] = (white, white, black, blue, blue, white, black, black)[band]
    a[:, :, :3] *= noise(name + 'grain', 0.02, 0.012)[..., None]
    return a


# ---------------------------------------------------------------- submarine, port, airfield and base surfaces

def anechoic(name='anechoic'):
    """Rubber sound-absorbing tiles on a submarine's hull."""
    a = solid((38, 41, 44), name, 0.06, 0.02)
    for k in (0, 16):
        hline(a, k, 0.62)
        vline(a, k, 0.62)
        hline(a, k + 1, 1.18)
    a[16:32, 0:16, :3] *= 1.07
    a[0:16, 16:32, :3] *= 1.05
    return a


def bunker_concrete(name='bunker_concrete'):
    """Poured concrete with the marks of its wooden forms."""
    a = solid(CONCRETE, name, 0.05, 0.03)
    for y in (0, 11, 21):
        hline(a, y, 0.86)
        hline(a, y + 1, 1.05)
    for x, y in ((7, 5), (24, 5), (7, 26), (24, 26)):
        a[y:y + 2, x:x + 2, :3] *= 0.62
    speck = rng(name + 's').uniform(0, 1, (S, S))
    a[speck > 0.975, :3] *= 0.72
    return a


def sandbags(name='sandbag_wall'):
    """A wall of stacked sandbags."""
    a = solid((168, 148, 108), name, 0.07, 0.045)
    for row in range(4):
        y0 = row * 8
        off = 0 if row % 2 == 0 else 8
        for y in range(8):
            a[y0 + y, :, :3] *= 0.74 + 0.36 * math.sin(math.pi * (y + 0.6) / 8)
        for x in range(off, S + off, 16):
            for y in range(8):
                a[y0 + y, x % S, :3] *= 0.58
                a[y0 + y, (x + 1) % S, :3] *= 0.86
                a[y0 + y, (x - 1) % S, :3] *= 0.86
    return a


def dock_planks(name='dock_planks'):
    """Weathered dock planks with rusty bolts."""
    r = rng(name)
    a = solid((124, 114, 100), name, 0.05, 0.03)
    for i, y0 in enumerate((0, 8, 16, 24)):
        a[y0:y0 + 8, :, :3] *= 1 + r.uniform(-0.10, 0.10)
        for y in range(y0 + 1, y0 + 8):
            a[y, :, :3] *= 1 + 0.05 * math.sin(y * 2.9 + i)
        a[y0, :, :3] = (46, 40, 34)
        joint = (i * 11 + 5) % S
        a[y0 + 1:y0 + 8, joint, :3] = (58, 50, 42)
        for x in ((joint + 3) % S, (joint - 3) % S):
            a[y0 + 4, x, :3] = (110, 66, 40)
    return a


def piling(part, name='piling'):
    """A tarred wooden pile. part = 'side' or 'end'."""
    if part == 'side':
        a = solid((78, 62, 46), name, 0.07, 0.04)
        for x in range(S):
            a[:, x, :3] *= 0.80 + 0.28 * math.sin(math.pi * (x + 0.5) / S) + 0.05 * math.sin(x * 1.9)
        for x in (5, 13, 22, 27):
            a[:, x, :3] *= 0.70
        return a
    a = solid((112, 90, 64), name + part, 0.05, 0.03)

    def rings(d, n):
        c = n / 2
        for k in (0.46, 0.36, 0.26, 0.16, 0.07):
            d.ellipse([c - k * n, c - k * n, c + k * n, c + k * n], outline=(70, 52, 36, 255), width=n // 48)
    a = over(a, supersampled(rings))
    a[:2, :, :3] *= 0.6
    a[-2:, :, :3] *= 0.6
    a[:, :2, :3] *= 0.6
    a[:, -2:, :3] *= 0.6
    return a


def girder(part, name='girder'):
    """Riveted steel beam (stripped bamboo block). part = 'side' or 'end'."""
    a = solid((112, 118, 122), name + part, 0.04, 0.02)
    if part == 'end':                                       # the beam cut through: two flanges and the web
        steel = a.copy()
        a[:, :, :3] *= 0.42
        for band in ((slice(0, S), slice(0, 6)), (slice(0, S), slice(S - 6, S)), (slice(13, 19), slice(0, S))):
            a[band] = steel[band]
        return a
    a[:, 6:26, :3] *= 0.66                                  # the web, set back between two flanges
    a[:, 5, :3] *= 1.2
    a[:, 26, :3] *= 1.2

    def holes(d, n):
        for y in (0.25, 0.75):
            d.ellipse([n * 0.34, (y - 0.15) * n, n * 0.66, (y + 0.15) * n], fill=(34, 37, 40, 255), outline=(136, 142, 146, 255), width=n // 64)
    a = over(a, supersampled(holes))
    for y in range(2, S, 7):
        rivet(a, 2, y)
        rivet(a, 28, y)
    return a


def lattice(name='lattice'):
    """Open steel lattice for masts and cranes: see-through X bracing."""
    a = solid((128, 136, 140), name, 0.03, 0.02)
    yy, xx = np.mgrid[0:S, 0:S]
    keep = (np.abs(xx - yy) <= 1) | (np.abs(xx + yy - (S - 1)) <= 1)
    keep |= (xx < 3) | (xx >= S - 3) | (yy < 3) | (yy >= S - 3)
    a[~keep, 3] = 0
    a[(np.abs(xx - yy) == 1), :3] *= 0.82
    for x, y in ((1, 1), (30, 1), (1, 30), (30, 30), (15, 15), (16, 16)):
        a[y, x, :3] = (70, 76, 80)
    return a


def camo_netting(name='camo_netting'):
    """Camouflage netting: ragged leaves of cloth on a net."""
    r = rng(name)
    a = np.zeros((S, S, 4))
    for y in range(S):
        for x in range(S):
            if (x + y) % 8 == 0 or (x - y) % 8 == 0:
                a[y, x] = (64, 60, 44, 255)
    cloth = smooth_field(name, 3.0)
    colour = smooth_field(name + 'c', 4.0)
    cols = np.where((colour < 0.4)[..., None], np.array((74, 84, 50)), np.where((colour < 0.75)[..., None], np.array((104, 100, 58)), np.array((86, 68, 46))))
    a[cloth < 0.58, :3] = cols[cloth < 0.58]
    a[cloth < 0.58, 3] = 255
    a[:, :, :3] *= 1 + r.uniform(-0.14, 0.14, (S, S))[..., None]
    return a


def safety_grating(name='safety_grating'):
    """Yellow safety grating for catwalks."""
    a = tx.grating(name)
    solid_part = a[:, :, 3] > 0
    a[solid_part, :3] = np.array(HAZARD_YELLOW) * noise(name + 'y')[solid_part][:, None]
    return a


def asphalt(name='asphalt'):
    """Runway and road asphalt."""
    a = solid((70, 71, 72), name, 0.03, 0.0)
    grit = rng(name + 'g').uniform(0, 1, (S, S))
    a[grit > 0.88, :3] *= 1.30
    a[grit < 0.14, :3] *= 0.74
    return a


def barbed_wire(name='barbed_wire'):
    """Coils of barbed wire."""
    def coils(d, n):
        for i in range(5):
            cx = (0.06 + i * 0.22) * n
            d.ellipse([cx - 0.24 * n, 0.24 * n, cx + 0.24 * n, 0.96 * n], outline=(122, 124, 122, 255), width=n // 40)
        for i in range(24):
            t = i * 1.7
            x, y = (0.5 + 0.46 * math.sin(t * 1.3)) * n, (0.60 + 0.34 * math.cos(t)) * n
            d.line([x - 0.035 * n, y - 0.035 * n, x + 0.035 * n, y + 0.035 * n], fill=(160, 160, 156, 255), width=n // 56)
            d.line([x - 0.035 * n, y + 0.035 * n, x + 0.035 * n, y - 0.035 * n], fill=(96, 98, 96, 255), width=n // 56)
    a = np.asarray(supersampled(coils)).astype(np.float64).copy()
    a[:, :, 3] = np.where(a[:, :, 3] > 90, 255, 0)
    return a


def fence(razor=False, name='chain_link'):
    """Chain-link fence on the vanilla bars model; the middle two units are the post. razor adds a coil on top."""
    a = np.zeros((S, S, 4))
    base = solid((146, 152, 154), name, 0.03, 0.02)
    top = 12 if razor else 0                             # the mesh starts below the coil
    yy, xx = np.mgrid[0:S, 0:S]
    on = ((xx + yy) % 6 == 0) | ((xx - yy) % 6 == 0)
    on &= yy >= top
    on |= (yy >= S - 2) | ((yy >= top) & (yy < top + 2)) | ((xx >= 14) & (xx < 18))
    a[on] = base[on]
    a[:, 17, :3] *= 0.75
    if razor:
        def coil(d, n):
            for i in range(-1, 6):
                cx = (i * 0.2 + 0.1) * n
                d.ellipse([cx - 0.15 * n, 0.01 * n, cx + 0.15 * n, 0.34 * n], outline=(176, 180, 182, 255), width=n // 34)
                for t in (-60, 0, 60, 120, 180, 240):
                    x, y = cx + 0.15 * n * math.cos(math.radians(t)), 0.175 * n + 0.165 * n * math.sin(math.radians(t))
                    d.line([x - 0.025 * n, y, x + 0.025 * n, y], fill=(214, 218, 220, 255), width=n // 50)
        wire = np.asarray(supersampled(coil)).astype(np.float64)
        show = wire[:, :, 3] > 100
        a[show, :3] = wire[show, :3]
        a[show, 3] = 255
    return a


def canvas_rail(name='canvas_rail'):
    """Guard rail laced with white canvas."""
    a = solid((222, 222, 212), name, 0.03, 0.015)
    a[:3, :, :3] = np.array((150, 157, 160))
    a[2, :, :3] *= 0.7
    a[:, 14:18, :3] = np.array((150, 157, 160))
    a[3:5, :, 3] = 0
    a[-3:, :, 3] = 0
    a[:, 14:18, 3] = 255
    for x in range(2, S, 5):
        if not 13 <= x <= 18:
            a[3:5, x] = (120, 110, 90, 255)
    a[17, :, :3] *= 0.92
    return a


def container_wall(colour, name):
    """Shipping-container wall: corrugated, seamless from block to block."""
    a = solid(colour, name, 0.03, 0.015)
    for x in range(S):
        phase = x % 8
        a[:, x, :3] *= (1.14, 1.04, 0.98, 0.98, 0.80, 0.70, 0.74, 0.92)[phase]
    return a


def container_door(name='container_door'):
    """Shipping-container door: two leaves with locking bars."""
    a = solid((150, 58, 44), name, 0.03, 0.015)
    frame(a, 0, 1.18, 0.62, 2)
    a[:, 15:17, :3] *= 0.5
    for x in (6, 11, 20, 25):
        a[2:-2, x:x + 2, :3] = np.array((176, 180, 182)) * noise(name + str(x))[2:-2, x:x + 2, None]
        a[2:-2, x + 1, :3] *= 0.75
        a[17:19, x - 1:x + 3, :3] = (90, 94, 96)
    a[6:12, 27:30, :3] = WHITE
    return a


def camo_tarp(name='tarp'):
    """Olive canvas."""
    a = solid((92, 96, 62), name, 0.07, 0.03)
    for k in (8, 24):
        vline(a, k, 0.85)
    return a


# ---------------------------------------------------------------- doors and hatches (waxed copper)

def armored_door(part, name='armored_door'):
    """Thick armoured door with a small vision slit."""
    a = solid((84, 90, 95), name + part, 0.05, 0.02)
    vline(a, 0, 0.55)
    vline(a, S - 1, 0.55)
    a[:, 2:4, :3] *= 1.18
    a[:, 28:30, :3] *= 0.76
    if part == 'top':
        hline(a, 0, 0.55)
        a[9:14, 8:24, :3] = (52, 56, 60)
        a[11:13, 10:22, :3] = (14, 16, 18)
    else:
        hline(a, S - 1, 0.55)
    for y in (5, 26) if part == 'top' else (5, 26):
        for x in (6, 25):
            rivet(a, x, y)
        a[y - 1:y + 2, S - 5:S - 2, :3] = GUNMETAL
    if part == 'bottom':
        a[1:4, 5:9, :3] = BRASS
    return a


def plain_door(part, colour, name, stripe=None, window=True, louvre=True):
    """A painted steel door opened by hand."""
    a = solid(colour, name + part, 0.02, 0.01)
    vline(a, 0, 0.68)
    vline(a, S - 1, 0.68)
    if part == 'top':
        hline(a, 0, 0.68)
        if window:
            a[6:17, 10:22, :3] = (52, 58, 62)
            a[7:16, 11:21, :3] = (146, 180, 192)
            for i in range(4):
                a[8 + i, 17 - i:19 - i, :3] = (206, 226, 230)
        a[28:31, 25:28, :3] = BRASS
    else:
        hline(a, S - 1, 0.68)
        if louvre:
            for y in range(14, 26, 3):
                a[y, 8:24, :3] *= 0.55
    if stripe is not None:
        for y in range(20, 27) if part == 'top' else range(4, 11):
            for x in range(1, S - 1):
                a[y, x, :3] = np.array(HAZARD_YELLOW if ((x + y) // 4) % 2 else (28, 28, 28)) if stripe == 'hazard' else stripe
    return a


def scuttle(name='scuttle'):
    """Round quick-acting scuttle set in a deck plate."""
    a = solid(tx.HAZE_GRAY, name, 0.035, 0.015)
    frame(a, 0, 1.15, 0.7)

    def lid(d, n):
        c = n / 2
        for r, col in ((0.42, (74, 80, 84)), (0.36, (138, 148, 152)), (0.12, (178, 40, 34)), (0.05, (70, 74, 78))):
            d.ellipse([c - r * n, c - r * n, c + r * n, c + r * n], fill=tuple(col) + (255,))
        for t in range(0, 360, 60):
            x, y = c + 0.39 * n * math.cos(math.radians(t)), c + 0.39 * n * math.sin(math.radians(t))
            d.ellipse([x - 0.03 * n, y - 0.03 * n, x + 0.03 * n, y + 0.03 * n], fill=(168, 176, 180, 255))
    return over(a, supersampled(lid))


def skylight(name='skylight'):
    """Glazed hatch: a see-through skylight."""
    a = np.zeros((S, S, 4))
    a[:, :] = (150, 190, 204, 0)
    steel = solid(tx.HAZE_GRAY, name, 0.03, 0.015)
    for band in (slice(0, 4), slice(-4, None), slice(14, 18)):
        a[band, :] = steel[band, :]
        a[:, band] = steel[:, band]
    a[4:14, 9:11] = (206, 226, 232, 255)
    frame(a, 0, 1.15, 0.7)
    return a


def hoist_hatch(name='hoist_hatch'):
    """Ammunition-hoist hatch: hazard border and lifting rings."""
    a = tx.hazard(name)
    a[5:27, 5:27, :3] = solid(GUNMETAL, name + 'p', 0.04, 0.02)[5:27, 5:27, :3]
    a[15:17, 5:27, :3] *= 0.55

    def rings(d, n):
        for y in (0.33, 0.67):
            d.ellipse([0.43 * n, (y - 0.07) * n, 0.57 * n, (y + 0.07) * n], outline=(196, 200, 202, 255), width=n // 36)
    return over(a, supersampled(rings))


def shutter(name='shutter'):
    """Steel window shutter with slats."""
    a = solid((118, 128, 132), name, 0.03, 0.015)
    frame(a, 0, 1.18, 0.65, 2)
    for y in range(4, 28, 3):
        a[y, 4:28, :3] *= 0.55
        a[y + 1, 4:28, :3] *= 1.12
    return a


# ---------------------------------------------------------------- vehicle parts

def track(name='track'):
    """Tank track links, running up and down the texture."""
    a = solid((62, 60, 58), name, 0.05, 0.03)
    for y in range(0, S, 8):
        a[y, :, :3] *= 0.45
        a[y + 1, :, :3] *= 1.25
        a[y + 2:y + 6, 4:12, :3] *= 1.22
        a[y + 2:y + 6, 20:28, :3] *= 1.22
        a[y + 6, 4:12, :3] *= 0.7
        a[y + 6, 20:28, :3] *= 0.7
        a[y:y + 2, 14:18, :3] = (104, 100, 94)
    return a


def running_gear(kind, name='running_gear'):
    """Side of a tank's tracks: a road wheel or drive sprocket between the track above and below."""
    a = solid((40, 40, 38), name + kind, 0.04, 0.02)
    link = track(name)
    a[:5, :, :3] = np.rot90(link)[:5, :, :3] * 0.95
    a[-5:, :, :3] = np.rot90(link)[-5:, :, :3] * 0.85
    for x in range(0, S, 4):
        a[:5, x, :3] *= 0.6
        a[-5:, x, :3] *= 0.6

    def wheel(d, n):
        c = n / 2
        if kind == 'sprocket':
            pts = []
            for k in range(24):
                r = (0.43 if k % 2 == 0 else 0.35) * n
                t = k * math.pi / 12
                pts.append((c + r * math.cos(t), c + r * math.sin(t)))
            d.polygon(pts, fill=(86, 90, 60, 255))
            for k in range(6):
                t = k * math.pi / 3
                x, y = c + 0.20 * n * math.cos(t), c + 0.20 * n * math.sin(t)
                d.ellipse([x - 0.06 * n, y - 0.06 * n, x + 0.06 * n, y + 0.06 * n], fill=(34, 34, 32, 255))
        else:
            d.ellipse([c - 0.42 * n, c - 0.42 * n, c + 0.42 * n, c + 0.42 * n], fill=(26, 26, 26, 255))
            d.ellipse([c - 0.33 * n, c - 0.33 * n, c + 0.33 * n, c + 0.33 * n], fill=(80, 86, 44, 255), outline=(52, 56, 30, 255), width=n // 48)
            for k in range(5):
                t = k * 2 * math.pi / 5
                x, y = c + 0.21 * n * math.cos(t), c + 0.21 * n * math.sin(t)
                d.ellipse([x - 0.05 * n, y - 0.05 * n, x + 0.05 * n, y + 0.05 * n], fill=(44, 48, 28, 255))
        d.ellipse([c - 0.10 * n, c - 0.10 * n, c + 0.10 * n, c + 0.10 * n], fill=(116, 118, 96, 255), outline=(50, 52, 40, 255), width=n // 64)
    return over(a, supersampled(wheel))


def floodlight(name='floodlight'):
    """Front of a floodlight: four bright lamps in a housing."""
    a = solid((72, 78, 82), name, 0.03, 0.015)
    frame(a, 0, 1.2, 0.65, 2)

    def lamps(d, n):
        for x in (0.29, 0.71):
            for y in (0.29, 0.71):
                r = 0.17 * n
                d.ellipse([x * n - r, y * n - r, x * n + r, y * n + r], fill=(255, 250, 226, 255), outline=(150, 154, 150, 255), width=n // 40)
                r = 0.08 * n
                d.ellipse([x * n - r, y * n - r, x * n + r, y * n + r], fill=(255, 255, 250, 255))
    return over(a, supersampled(lamps))


def bronze(name='bronze'):
    """Polished propeller bronze."""
    a = solid((178, 132, 66), name, 0.05, 0.02)
    for y in range(S):
        a[y, :, :3] *= 0.92 + 0.14 * math.sin(math.pi * (y + 0.5) / S)
    return a


def link_chain(name='anchor_chain'):
    """Big anchor chain on the vanilla chain model: two 6-pixel strips, links face-on and edge-on in turn."""
    a = np.zeros((S, S, 4))
    face = ['.xxxx.', 'xxxxxx', 'xx..xx', 'xx..xx', 'xx..xx', 'xx..xx', 'xx..xx', 'xx..xx', 'xxxxxx', '.xxxx.']
    for strip, first in ((0, 0), (6, 8)):
        for link in (0, 16):
            for i, row in enumerate(face):                    # face-on
                for dx, c in enumerate(row):
                    if c == 'x':
                        k = 1.18 if dx < 2 or i < 1 else 0.86 if dx > 3 or i > 8 else 1.0
                        a[(first + link + i) % S, strip + dx] = (*(np.array((104, 108, 112)) * k), 255)
            for i in range(-1, 7):                            # edge-on, between two of them
                y = (first + link + 9 + i) % S
                if a[y, strip + 2, 3] == 0:
                    a[y, strip + 2] = (112, 116, 120, 255)
                    a[y, strip + 3] = (76, 80, 84, 255)
    return a


def rope(colour=(176, 150, 102), name='rope', width=4, dark=0.66):
    """Rope or hose on the vanilla chain model."""
    a = np.zeros((S, S, 4))
    off = (6 - width) // 2
    for x0 in (0, 6):
        for y in range(S):
            for dx in range(width):
                lay = 1.0 if (y + dx * 2) % 6 < 4 else dark
                edge = 0.8 if dx in (0, width - 1) else 1.05
                a[y, x0 + off + dx] = (*(np.array(colour) * lay * edge), 255)
    return a


def coil_icon(colour, name):
    """Inventory icon: a coil of rope, chain or hose."""
    def coil(d, n):
        c = n / 2
        for r, k in ((0.42, 1.0), (0.31, 0.78), (0.20, 1.0)):
            d.ellipse([c - r * n, c - r * n, c + r * n, c + r * n], outline=tuple(int(min(255, v * k)) for v in colour) + (255,), width=n // 11)
    return np.asarray(supersampled(coil)).astype(np.float64)


def flag(kind):
    """National flags for the flagpoles, 32 wide and 32 high (drawn on a 3:2 cloth in the model)."""
    k = 8
    n = S * k
    im = Image.new('RGB', (n, n), (240, 240, 240))
    d = ImageDraw.Draw(im)
    if kind == 'us':
        for i in range(13):
            d.rectangle([0, i * n / 13, n, (i + 1) * n / 13], fill=(178, 34, 52) if i % 2 == 0 else (240, 240, 240))
        w, h = 0.42 * n, 7 * n / 13
        d.rectangle([0, 0, w, h], fill=(44, 52, 100))
        for r in range(5):
            for c in range(6):
                x, y = (c + 0.6) * w / 6.2, (r + 0.6) * h / 5.2
                d.ellipse([x - n * 0.014, y - n * 0.018, x + n * 0.014, y + n * 0.018], fill=(240, 240, 240))
    elif kind == 'uk':                                   # the White Ensign flown by Royal Navy ships
        red, blue, white = (200, 20, 44), (20, 36, 100), (244, 244, 244)
        d.rectangle([0, 0, n, n], fill=white)
        d.rectangle([0, 0.44 * n, n, 0.56 * n], fill=red)
        d.rectangle([0.45 * n, 0, 0.55 * n, n], fill=red)
        w, h = 0.45 * n, 0.44 * n
        d.rectangle([0, 0, w, h], fill=blue)
        d.line([0, 0, w, h], fill=white, width=int(n * 0.07))
        d.line([w, 0, 0, h], fill=white, width=int(n * 0.07))
        d.line([0, 0, w, h], fill=red, width=int(n * 0.025))
        d.line([w, 0, 0, h], fill=red, width=int(n * 0.025))
        d.rectangle([w * 0.40, 0, w * 0.60, h], fill=white)
        d.rectangle([0, h * 0.36, w, h * 0.64], fill=white)
        d.rectangle([w * 0.45, 0, w * 0.55, h], fill=red)
        d.rectangle([0, h * 0.42, w, h * 0.58], fill=red)
    elif kind == 'jp':
        d.ellipse([0.30 * n, 0.20 * n, 0.70 * n, 0.80 * n], fill=(188, 0, 45))
    a = np.zeros((S, S, 4))
    a[:, :, :3] = np.asarray(im.resize((S, S), Image.LANCZOS)).astype(float)
    a[:, :, 3] = 255
    for x in range(S):                                   # soft folds
        a[:, x, :3] *= 0.94 + 0.08 * math.sin(x / S * 4 * math.pi)
    return a


# ---------------------------------------------------------------- cargo and small stores

def can(colour, mark, name):
    """Side of an ammunition can or jerry can."""
    a = solid(colour, name, 0.05, 0.02)
    frame(a, 0, 1.2, 0.68)
    if mark == 'x':
        for i in range(6, 26):
            a[i, i:i + 2, :3] *= 0.72
            a[i, S - 2 - i:S - i, :3] *= 0.72
    else:
        a[10:12, 6:26, :3] = (220, 190, 70)
        a[15:17, 9:23, :3] = (220, 190, 70)
    return a


def cone(name='cone'):
    """Traffic cone bands."""
    a = solid((226, 96, 28), name, 0.03, 0.015)
    a[9:16, :, :3] = (236, 236, 232)
    return a


def blanket(colour, name):
    """Wool blanket, tucked in, with a stripe."""
    a = solid(colour, name, 0.06, 0.03)
    a[24:27, :, :3] *= 1.25
    for x in range(0, S, 9):
        a[:, x, :3] *= 0.92
    return a


# ---------------------------------------------------------------- battle effects (see-through, shown at full brightness)

def _glow(radius, edge, name, colours, jag=0.0, seed=0):
    """Radial burst: colours run from the middle outward as (distance, rgb)."""
    a = np.zeros((S, S, 4))
    r = rng(name + str(seed))
    phases = r.uniform(0, 2 * math.pi, 5)
    for y in range(S):
        for x in range(S):
            dx, dy = x + 0.5 - S / 2, y + 0.5 - S / 2
            t = math.atan2(dy, dx)
            wob = sum(math.sin(t * (k + 3) + phases[k]) for k in range(5)) / 5
            dist = math.hypot(dx, dy) / (radius * (1 + jag * wob))
            if dist < 1:
                col = next((c for lim, c in colours if dist <= lim), colours[-1][1])
                a[y, x] = (*col, 255 if dist < 1 - edge or r.uniform() < 0.6 else 0)
    return a


FIRE = [(0.35, (255, 252, 226)), (0.6, (255, 214, 104)), (0.82, (250, 142, 40)), (1.0, (190, 66, 24))]


def muzzle_flash():
    return [_glow(15, 0.2, 'flash', FIRE, 0.55, 1), _glow(11, 0.3, 'flash', FIRE, 0.6, 2), _glow(6, 0.4, 'flash', FIRE, 0.6, 3)]


def explosion():
    grow = [(7, FIRE), (11, FIRE), (14, FIRE), (15.5, [(0.3, (255, 200, 90)), (0.6, (214, 96, 34)), (1.0, (82, 66, 58))]),
            (15.5, [(0.35, (150, 72, 36)), (1.0, (74, 68, 64))]), (15.5, [(1.0, (92, 88, 84))])]
    return [_glow(r, 0.2 + 0.08 * i, 'boom', c, 0.35, i) for i, (r, c) in enumerate(grow)]


def smoke():
    return [_glow(8 + 1.8 * i, 0.25 + 0.12 * i, 'smoke', [(0.5, (176, 174, 170)), (1.0, (140, 138, 134))], 0.4, i) for i in range(4)]


def splash(name='splash'):
    """Water column thrown up by a shell."""
    out = []
    for f, h in enumerate((14, 24, 30, 26)):
        r = rng(name + str(f))
        a = np.zeros((S, S, 4))
        for y in range(S):
            up = S - 1 - y
            if up > h:
                continue
            half = 4 + 7 * (up / 30) ** 1.5 + (3 if up < 4 else 0)
            for x in range(S):
                d = abs(x + 0.5 - S / 2)
                if d < half and r.uniform() < 1.05 - 0.55 * (d / half) - 0.35 * (up / max(h, 1)) + (0.0 if f < 3 else -0.15):
                    k = r.uniform(0.82, 1.0)
                    a[y, x] = (222 * k, 236 * k, 244 * k, 255)
        out.append(a)
    return out


def rocket_flame(name='rocket_flame'):
    """Flame from a missile or jet nozzle, pointing down the texture."""
    out = []
    for f in range(3):
        r = rng(name + str(f))
        a = np.zeros((S, S, 4))
        length = 27 + 2 * f
        for y in range(S):
            t = y / length
            if t >= 1:
                continue
            half = 7.5 * (1 - t) ** 0.7 * (1 + 0.12 * math.sin(y * 0.9 + f * 2))
            for x in range(S):
                d = abs(x + 0.5 - S / 2)
                if d < half:
                    k = d / half + t * 0.7
                    col = (255, 250, 230) if k < 0.45 else (255, 206, 96) if k < 0.85 else (246, 128, 36)
                    a[y, x] = (*col, 255 if r.uniform() < 1.1 - 0.4 * t else 0)
        out.append(a)
    return out


def rotor_blur(name='rotor_blur'):
    """A turning rotor or propeller: a faint see-through disc with darker streaks and a yellow rim."""
    a = np.zeros((S, S, 4))
    yy, xx = np.mgrid[0:S, 0:S]
    dx, dy = xx + 0.5 - S / 2, yy + 0.5 - S / 2
    dist, turn = np.hypot(dx, dy) / 15.8, np.arctan2(dy, dx)
    disc = dist < 1
    a[disc, :3] = (58, 60, 62)
    a[disc, 3] = (56 + 84 * np.clip(np.cos(turn * 4 + dist * 1.5), 0, 1) ** 4)[disc]
    rim = disc & (dist > 0.92)
    a[rim, :3] = HAZARD_YELLOW
    a[rim, 3] = 110
    return a


def wake(name='wake'):
    """Foam on the water behind a ship."""
    a = np.zeros((S, S, 4))
    f = smooth_field(name, 2.6)
    yy, xx = np.mgrid[0:S, 0:S]
    centre = 1 - np.abs(xx + 0.5 - S / 2) / (S / 2)
    on = f < 0.18 + 0.5 * centre
    a[on, :3] = (228, 240, 244)
    a[on, 3] = 255
    a[on & (f > 0.35), :3] = (190, 214, 224)
    return a


# ---------------------------------------------------------------- model surfaces

def laser_glass(name='laser_glass'):
    a = solid((18, 30, 34), name, 0.02, 0.01)

    def eye(d, n):
        c = n / 2
        for r, col in ((0.46, (54, 60, 64)), (0.38, (16, 60, 70)), (0.24, (60, 190, 200)), (0.10, (206, 250, 250))):
            d.ellipse([c - r * n, c - r * n, c + r * n, c + r * n], fill=col + (255,))
    return over(a, supersampled(eye))


def nozzle(name='nozzle'):
    """Inside of a jet nozzle, seen from behind."""
    a = solid((58, 56, 56), name, 0.04, 0.02)

    def petals(d, n):
        c = n / 2
        d.ellipse([c - 0.48 * n, c - 0.48 * n, c + 0.48 * n, c + 0.48 * n], fill=(92, 88, 84, 255))
        for k in range(16):
            t = k * math.pi / 8
            d.line([c + 0.32 * n * math.cos(t), c + 0.32 * n * math.sin(t), c + 0.48 * n * math.cos(t), c + 0.48 * n * math.sin(t)], fill=(48, 46, 46, 255), width=n // 48)
        d.ellipse([c - 0.32 * n, c - 0.32 * n, c + 0.32 * n, c + 0.32 * n], fill=(24, 22, 22, 255))
        d.ellipse([c - 0.14 * n, c - 0.14 * n, c + 0.14 * n, c + 0.14 * n], fill=(70, 50, 40, 255))
    return over(a, supersampled(petals))

