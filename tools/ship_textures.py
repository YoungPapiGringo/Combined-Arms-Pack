"""More 32x32 textures: extra materials, block faces, deck markings, hull numbers and fittings.

Built from the same helpers as textures.py. Markings, hull numbers and insignia are drawn over the same
paint texture as the block they sit next to (same colour, same seed), so they blend in without a seam.
"""
import math

import numpy as np

import textures as tx
from textures import (BRASS, GUNMETAL, HAZARD_YELLOW, S, WHITE, frame, hline, noise, over, paint, rivet,
                      rng, solid, star, supersampled, vline, wrap_blur)

OCEAN_GRAY = (91, 105, 114)       # US Navy ocean gray (5-O), WW2
DESERT_TAN = (188, 164, 122)      # desert tan, modern vehicles
FOREST_GREEN = (70, 80, 58)       # NATO / army forest green
CAMO_BROWN = (99, 75, 56)         # camouflage brown
FLIGHT_DECK = (62, 66, 69)        # dark non-skid
SEAFOAM = (140, 172, 152)         # interior bulkhead green
LINOLEUM = (122, 66, 48)          # red-brown deck linoleum
ALUMINUM = (184, 189, 193)
CHROMATE = (122, 134, 62)         # zinc chromate primer, aircraft interiors
RUST = (124, 70, 40)

# Paint names must match generate.py's MATERIALS, so overlays share their grain.
PAINTS = {
    'haze': tx.HAZE_GRAY, 'navyblue': tx.NAVY_BLUE, 'lightgray': tx.LIGHT_GRAY, 'oceangray': OCEAN_GRAY,
    'forestgreen': FOREST_GREEN, 'bootblack': tx.BOOT_BLACK,
}


def base_paint(name):
    return paint(PAINTS[name], name)


# ---------------------------------------------------------------- material families

def nonskid(name='flightdeck'):
    """Flight-deck non-skid: dark and gritty."""
    a = solid(FLIGHT_DECK, name, 0.05, 0.0)
    r = rng(name + 'grit')
    grit = r.uniform(0, 1, (S, S))
    a[grit > 0.90, :3] *= 1.22
    a[grit < 0.10, :3] *= 0.78
    return a


def linoleum(name='linoleum'):
    """Red-brown deck linoleum held down by a thin brass strip along one edge."""
    a = solid(LINOLEUM, name, 0.045, 0.015)
    strip = np.array(BRASS) * noise(name + 'strip')[0:2, :, None]
    a[0:2, :, :3] = strip
    a[2, :, :3] *= 0.7
    a[1, 4::8, :3] = (92, 72, 30)   # screws
    return a


def corrugated(name='corrugated'):
    """Corrugated steel: rounded vertical ribs, seamless across blocks."""
    a = solid((138, 146, 150), name, 0.03, 0.012)
    for x in range(S):
        a[:, x, :3] *= 0.86 + 0.22 * math.sin(2 * math.pi * x / 8.0)
    return a


def aluminum(name='aluminum'):
    """Bare aluminium aircraft skin: brushed, with a panel line and small rivets."""
    r = rng(name)
    streak = r.uniform(-1, 1, (S, S))
    for _ in range(6):
        streak = (streak + np.roll(streak, 1, 1) + np.roll(streak, -1, 1)) / 3.0
    streak = streak / np.abs(streak).max()
    a = np.zeros((S, S, 4))
    a[:, :, :3] = np.array(ALUMINUM) * (1 + 0.055 * streak)[..., None]
    a[:, :, 3] = 255
    hline(a, 0, 0.80)
    vline(a, 0, 0.80)
    for i in range(3, S, 5):
        a[2, i, :3] *= 0.86
        a[i, 2, :3] *= 0.86
    return a


def bulkhead(colour, name):
    """Interior bulkhead: painted panel with a raised seam and a few screws."""
    a = solid(colour, name, 0.025, 0.01)
    vline(a, 0, 0.80)
    vline(a, 1, 1.08)
    vline(a, 16, 0.86)
    vline(a, 17, 1.05)
    for y in (4, 27):
        for x in (4, 13, 20, 29):
            a[y, x, :3] *= 0.72
    return a


def deck_tile(name='deck_tile'):
    """Interior deck tiles: a quiet blue-gray check."""
    a = solid((112, 128, 138), name, 0.03, 0.012)
    yy, xx = np.mgrid[0:S, 0:S]
    dark = ((xx // 16) + (yy // 16)) % 2 == 0
    a[dark, :3] *= 0.80
    for i in (0, 16):
        hline(a, i, 0.82)
        vline(a, i, 0.82)
    return a


def rust(name='rust'):
    """Badly rusted steel plate, for wrecks and old hulls."""
    r = rng(name)
    low = wrap_blur(r.uniform(-1, 1, (S, S)), 5)
    low /= np.abs(low).max()
    a = solid(RUST, name, 0.0, 0.05)
    a[:, :, :3] *= (1 - 0.20 * np.clip(low, -0.6, 1))[..., None]
    bare = np.clip((-low - 0.25) * 1.6, 0, 0.55)[..., None]
    a[:, :, :3] = a[:, :, :3] * (1 - bare) + np.array((108, 102, 98)) * bare
    speck = r.uniform(0, 1, (S, S))
    a[speck > 0.95, :3] *= 1.28
    return a


def rust_streaks(colour, name):
    """Painted plate with rust running down from its rivets. Tiles from block to block."""
    a = paint(colour, name)
    r = rng(name + 'streak')
    for i in range(2, S, 5):
        rivet(a, i, 2)
    for x0 in (4, 12, 13, 22, 27):
        length = int(r.integers(12, 27))
        x = x0
        for y in range(3, 3 + length):
            if r.uniform() < 0.12:
                x = (x + int(r.integers(-1, 2))) % S
            k = 0.75 * (1 - (y - 3) / length)
            for dx, w in ((0, 1.0), (1, 0.45)):
                px = (x + dx) % S
                a[y % S, px, :3] = a[y % S, px, :3] * (1 - k * w) + np.array(RUST) * k * w
    return a


def armor_plate(name='armor_plate'):
    """Heavy armour plate: dark, thick, with countersunk bolts in the corners."""
    a = solid((82, 87, 92), name, 0.05, 0.02)
    frame(a, 0, 1.22, 0.62, 2)

    def bolts(d, n):
        for x in (0.2, 0.8):
            for y in (0.2, 0.8):
                r = n * 0.075
                d.ellipse([x * n - r, y * n - r, x * n + r, y * n + r], fill=(56, 60, 64, 255), outline=(128, 134, 138, 255),
                          width=n // 64)
    return over(a, supersampled(bolts))


# ---------------------------------------------------------------- full-block faces

def light_panel(colour, name):
    """A bright light panel: a glowing diffuser in a dark frame."""
    a = solid(colour, name, 0.02, 0.01)
    a[:3, :, :3] = GUNMETAL
    a[-3:, :, :3] = GUNMETAL
    a[:, :3, :3] = GUNMETAL
    a[:, -3:, :3] = GUNMETAL
    a[3:5, 3:-3, :3] *= 0.82
    for x in (10, 16, 22):
        a[4:-4, x, :3] *= 0.88
    return a


def deck_light(lit, powered, name='deck_light', colour=None):
    """Round deck light that switches on and off (copper bulb)."""
    a = tx.hull_plate(name)
    glass = (colour or (255, 240, 190)) if lit else tuple(int(v * 0.36) for v in colour) if colour else (92, 98, 96)
    glow = tuple(min(255, v + 90) for v in glass) if colour else (255, 252, 232) if lit else (120, 126, 124)

    def lamp(d, n):
        c, r = n / 2, n * 0.34
        d.ellipse([c - r, c - r, c + r, c + r], fill=(48, 52, 56, 255))
        r = n * 0.27
        d.ellipse([c - r, c - r, c + r, c + r], fill=glass + (255,))
        r = n * 0.14
        d.ellipse([c - r, c - r * 1.2, c + r, c + r * 0.8], fill=glow + (255,))
        for off in (-0.1, 0.1):
            d.line([c + off * n, c - n * 0.32, c + off * n, c + n * 0.32], fill=(48, 52, 56, 255), width=n // 36)
    a = over(a, supersampled(lamp))
    if powered:
        a[28:30, 28:30, :3] = (220, 40, 30)
    return a


def chart_table(part, name='chart_table'):
    """Chart table (cartography table): a sea chart on top, drawers round the sides."""
    if part == 'top':
        a = solid((206, 222, 226), name + part, 0.015, 0.008)

        def chart(d, n):
            d.polygon([(0.62 * n, 0.06 * n), (0.94 * n, 0.06 * n), (0.94 * n, 0.55 * n), (0.80 * n, 0.62 * n),
                       (0.72 * n, 0.40 * n), (0.58 * n, 0.26 * n)], fill=(222, 204, 150, 255), outline=(150, 130, 80, 255))
            d.ellipse([0.14 * n, 0.62 * n, 0.32 * n, 0.76 * n], fill=(222, 204, 150, 255), outline=(150, 130, 80, 255))
            d.line([0.10 * n, 0.90 * n, 0.45 * n, 0.55 * n, 0.52 * n, 0.12 * n], fill=(190, 40, 40, 255), width=n // 48)
            for k in range(1, 5):
                d.line([0, k * n / 5, n, k * n / 5], fill=(150, 176, 190, 120), width=n // 128)
                d.line([k * n / 5, 0, k * n / 5, n], fill=(150, 176, 190, 120), width=n // 128)
        a = over(a, supersampled(chart))
        a[:2, :, :3] = tx.TEAK
        a[-2:, :, :3] = tx.TEAK
        a[:, :2, :3] = tx.TEAK
        a[:, -2:, :3] = tx.TEAK
        return a
    a = solid((132, 96, 58), name + part, 0.05, 0.03)
    frame(a, 0, 1.15, 0.7)
    for y in (4, 13, 22):
        a[y, 3:29, :3] *= 0.55
        a[y + 7, 3:29, :3] *= 0.75
        a[y + 3:y + 5, 13:19, :3] = BRASS
    return a


def workbench(part, name='workbench'):
    """Machinist's workbench (smithing table)."""
    if part == 'top':
        a = tx.metal((104, 110, 114), name + part, seams=False)
        frame(a, 0, 1.2, 0.7)

        def tools(d, n):
            d.line([0.18 * n, 0.80 * n, 0.52 * n, 0.46 * n], fill=(206, 210, 212, 255), width=n // 14)     # spanner
            d.ellipse([0.44 * n, 0.32 * n, 0.64 * n, 0.52 * n], outline=(206, 210, 212, 255), width=n // 16)
            d.rectangle([0.70 * n, 0.60 * n, 0.78 * n, 0.90 * n], fill=(200, 60, 40, 255))                 # screwdriver
            d.rectangle([0.725 * n, 0.34 * n, 0.755 * n, 0.60 * n], fill=(206, 210, 212, 255))
            d.rectangle([0.10 * n, 0.10 * n, 0.36 * n, 0.26 * n], fill=(60, 84, 110, 255))                 # vice
            d.rectangle([0.20 * n, 0.06 * n, 0.26 * n, 0.30 * n], fill=(40, 58, 78, 255))
        return over(a, supersampled(tools))
    a = tx.metal((62, 88, 112), name + part, seams=False)
    frame(a, 0, 1.2, 0.7)
    if part == 'front':
        for y in (3, 10, 17, 24):
            a[y, 3:29, :3] *= 0.55
            a[y + 2:y + 4, 10:22, :3] = (170, 176, 180)
    return a


def ammo_crate(part, name='ammo_crate'):
    """Ammunition crate (fletching table): olive wood, rope handles, stencilled lid."""
    a = solid(tx.OLIVE_DRAB, name + part, 0.05, 0.035)
    for y in (0, 11, 21):
        hline(a, y, 0.6)
    a[:, 3:6, :3] *= 0.84
    a[:, -6:-3, :3] *= 0.84
    for y in (3, 15, 27):
        for x in (4, 27):
            a[y, x, :3] = (170, 174, 160)
    ink = np.array((214, 206, 150))
    if part == 'front':
        for x in range(9, 23, 4):                     # rounds, as a stencil
            a[14:19, x:x + 2, :3] = ink
            a[13, x, :3] = ink
    elif part == 'top':
        a[14:16, 8:24, :3] = ink
        a[8:10, 12:20, :3] = ink
    else:
        a[14:16, 11:21, :3] = (190, 170, 120)         # rope handle
        a[16, 12:20, :3] *= 0.6
    return a


def radar_console(part, name='radar_console'):
    """Radar console (loom): a round scope on the front and a strip for its name. This is how it looks while it is off; the plugin
    draws the picture over it. The plugin's RadarScreens knows where the scope and the strip are."""
    a = solid((58, 64, 70), name + part, 0.025, 0.012)
    frame(a, 0, 1.2, 0.7)
    if part == 'front':
        def scope(d, n):
            c, cy, r = n / 2, n * 0.40, n * 0.31
            d.ellipse([c - r * 1.12, cy - r * 1.12, c + r * 1.12, cy + r * 1.12], fill=(26, 28, 30, 255))
            d.ellipse([c - r, cy - r, c + r, cy + r], fill=(13, 24, 20, 255))
            for k in (0.66, 0.33):
                d.ellipse([c - r * k, cy - r * k, c + r * k, cy + r * k], outline=(26, 52, 40, 255), width=n // 96)
            d.pieslice([c - r * 0.9, cy - r * 0.9, c + r * 0.9, cy + r * 0.9], 200, 250, fill=(30, 44, 40, 255))      # light on the glass
            d.ellipse([c - r * 0.72, cy - r * 0.72, c + r * 0.72, cy + r * 0.72], fill=(13, 24, 20, 255))
            for k in (0.66, 0.33):
                d.ellipse([c - r * k, cy - r * k, c + r * k, cy + r * k], outline=(26, 52, 40, 255), width=n // 96)
        a = over(a, supersampled(scope))
        a[25:28, 4:28, :3] = (12, 20, 17)
        for i, x in enumerate(range(4, 28, 3)):
            a[29, x:x + 2, :3] = [(200, 60, 50), (210, 210, 200), (230, 180, 40)][i % 3]
    elif part == 'top':
        for y in range(5, 28, 4):
            a[y, 6:26, :3] *= 0.5
    else:
        for y in range(18, 28, 3):
            a[y, 6:26, :3] *= 0.5
    return a


def radio(part, name='radio'):
    """Radio set (jukebox): speaker, tuning dials and switches."""
    a = solid((66, 72, 66), name + part, 0.03, 0.012)
    frame(a, 0, 1.2, 0.7)
    if part == 'side':
        def face(d, n):
            d.rounded_rectangle([0.08 * n, 0.12 * n, 0.44 * n, 0.52 * n], radius=n // 20, fill=(30, 32, 30, 255))
            for k in range(5):
                y = (0.17 + k * 0.075) * n
                d.line([0.11 * n, y, 0.41 * n, y], fill=(96, 102, 96, 255), width=n // 64)
            for x in (0.60, 0.82):
                r = n * 0.085
                d.ellipse([x * n - r, 0.24 * n - r, x * n + r, 0.24 * n + r], fill=(26, 28, 26, 255), outline=(180, 184, 176, 255), width=n // 64)
                d.line([x * n, 0.24 * n, x * n + r * 0.6, 0.24 * n - r * 0.6], fill=(240, 240, 230, 255), width=n // 64)
            d.rectangle([0.52 * n, 0.40 * n, 0.91 * n, 0.50 * n], fill=(236, 190, 90, 255))
            d.line([0.66 * n, 0.40 * n, 0.66 * n, 0.50 * n], fill=(190, 40, 30, 255), width=n // 64)
        a = over(a, supersampled(face))
        for x in range(4, 28, 4):
            a[21:24, x:x + 1, :3] = (200, 204, 196)
            a[24, x:x + 1, :3] = (24, 24, 24)
        a[27, 4:28, :3] *= 0.55
    else:
        for y in range(5, 28, 3):
            a[y, 5:27, :3] *= 0.5
    return a


def pipes(part, name='pipes'):
    """A bundle of pipes along the block (purpur pillar). part = 'side' or 'end'."""
    runs = [(0, 10, (150, 156, 158)), (11, 18, (150, 96, 60)), (19, 25, (176, 54, 44)), (26, 32, (74, 104, 132))]
    a = solid((52, 56, 60), name + part, 0.03, 0.015)
    if part == 'side':
        for x0, x1, col in runs:
            w = x1 - x0
            for x in range(x0, x1):
                k = 0.62 + 0.55 * math.sin(math.pi * (x - x0 + 0.5) / w)
                a[:, x, :3] = np.array(col) * k * noise(name + str(x0))[:, x, None]
        for y in (7, 23):                                    # clamps
            a[y:y + 2, :, :3] = np.array((70, 74, 78)) * noise(name + 'clamp')[y:y + 2, :, None]
            a[y + 2, :, :3] *= 0.7
        return a

    def ends(d, n):
        for (x, y, r, col) in ((0.27, 0.27, 0.20, (150, 156, 158)), (0.73, 0.27, 0.15, (150, 96, 60)),
                               (0.27, 0.73, 0.15, (176, 54, 44)), (0.73, 0.73, 0.18, (74, 104, 132))):
            d.ellipse([(x - r) * n, (y - r) * n, (x + r) * n, (y + r) * n], fill=col + (255,))
            r *= 0.68
            d.ellipse([(x - r) * n, (y - r) * n, (x + r) * n, (y + r) * n], fill=(22, 24, 26, 255))
    return over(a, supersampled(ends))


def cables(part, name='cables'):
    """Cable run in a tray (bone block). part = 'side' or 'end'."""
    a = solid((92, 98, 102), name + part, 0.03, 0.015)
    if part == 'side':
        cols = [(30, 30, 32), (44, 44, 46), (150, 40, 34), (30, 30, 32), (196, 160, 40), (36, 60, 110), (30, 30, 32), (44, 44, 46)]
        for i, col in enumerate(cols):
            x0 = 4 + i * 3
            for dx, k in ((0, 1.15), (1, 1.0), (2, 0.6)):
                a[:, x0 + dx, :3] = np.array(col) * k
        for y in (4, 20):
            a[y:y + 2, 3:29, :3] = (150, 154, 156)
            a[y + 2, 3:29, :3] *= 0.7
        return a
    frame(a, 0, 1.15, 0.7)
    a[6:26, 6:26, :3] = (40, 42, 44)
    for y in range(8, 25, 4):
        for x in range(8, 25, 4):
            a[y:y + 2, x:x + 2, :3] = (16, 16, 18)
            a[y, x, :3] = (90, 60, 50)
    return a


def fire_station(name='fire_station'):
    """Fire station: red cabinet with a hose reel."""
    a = solid((168, 32, 28), name, 0.03, 0.012)
    frame(a, 0, 1.2, 0.7)
    a[4:28, 4:28, :3] *= 0.72

    def reel(d, n):
        c = n / 2
        for k, col in ((0.33, (212, 200, 170)), (0.25, (180, 168, 140)), (0.17, (212, 200, 170)), (0.10, (60, 24, 22))):
            d.ellipse([c - k * n, c - k * n, c + k * n, c + k * n], fill=col + (255,))
        d.rectangle([0.72 * n, 0.70 * n, 0.80 * n, 0.88 * n], fill=BRASS + (255,))
    return over(a, supersampled(reel))


def switchboard(name='switchboard'):
    """Breaker panel: rows of switches and a couple of lamps."""
    a = solid((112, 118, 116), name, 0.025, 0.01)
    frame(a, 0, 1.18, 0.7)
    for y in (4, 12, 20):
        a[y:y + 6, 4:28, :3] = np.array((52, 56, 58)) * noise(name + str(y))[y:y + 6, 4:28, None]
        for i, x in enumerate(range(5, 27, 4)):
            up = (i * 7 + y) % 3 != 0
            a[y + 1:y + 5, x:x + 2, :3] = (28, 28, 30)
            a[y + (1 if up else 3):y + (3 if up else 5), x:x + 2, :3] = (222, 222, 214)
    for x, col in ((6, (220, 50, 40)), (12, (60, 190, 80)), (18, (60, 190, 80)), (24, (236, 180, 50))):
        a[28:30, x:x + 2, :3] = col
    return a


def danger_sign(name='danger_sign'):
    """Yellow warning triangle with a lightning bolt, on gray plate."""
    a = base_paint('haze')

    def sign(d, n):
        d.polygon([(0.5 * n, 0.08 * n), (0.95 * n, 0.88 * n), (0.05 * n, 0.88 * n)], fill=(24, 24, 24, 255))
        d.polygon([(0.5 * n, 0.19 * n), (0.86 * n, 0.82 * n), (0.14 * n, 0.82 * n)], fill=HAZARD_YELLOW + (255,))
        d.polygon([(0.55 * n, 0.32 * n), (0.38 * n, 0.60 * n), (0.49 * n, 0.60 * n), (0.43 * n, 0.79 * n),
                   (0.63 * n, 0.52 * n), (0.52 * n, 0.52 * n)], fill=(24, 24, 24, 255))
    return over(a, supersampled(sign))


def panel_white(name='panel_white'):
    """Clean white interior panel (quartz bricks): galley, sick bay, cabins."""
    a = solid((222, 226, 226), name, 0.015, 0.008)
    hline(a, 0, 0.82)
    vline(a, 0, 0.82)
    hline(a, 1, 1.03)
    vline(a, 1, 1.03)
    for y in (4, 28):
        for x in (4, 28):
            a[y, x, :3] *= 0.7
    return a


# ---------------------------------------------------------------- doors and hatches opened by hand

def wheel_door(part, name='wheel_door'):
    """Watertight door with a central handwheel, opened by hand. part = 'top' or 'bottom'."""
    a = solid(tx.HAZE_GRAY, name + part, 0.035, 0.015)
    vline(a, 0, 0.7)
    vline(a, S - 1, 0.7)
    a[:, 3, :3] *= 0.75
    a[:, 28, :3] *= 1.15
    if part == 'top':
        hline(a, 0, 0.7)
        hline(a, 3, 0.75, 3, 29)
    else:
        hline(a, S - 1, 0.7)
        hline(a, S - 4, 1.15, 3, 29)
        for y in (16, 17):
            a[y, 8:24, :3] *= 0.85

    def half_wheel(d, n):                       # the wheel straddles the two halves
        c, cy, r = n / 2, (n if part == 'top' else 0), n * 0.27
        d.ellipse([c - r, cy - r, c + r, cy + r], outline=(178, 40, 34, 255), width=n // 15)
        for t in range(0, 180, 45):
            dx, dy = r * math.cos(math.radians(t)), r * math.sin(math.radians(t))
            d.line([c - dx, cy - dy, c + dx, cy + dy], fill=(178, 40, 34, 255), width=n // 24)
        k = n * 0.06
        d.ellipse([c - k, cy - k, c + k, cy + k], fill=(80, 84, 88, 255))
    return over(a, supersampled(half_wheel))


def wheel_hatch(name='wheel_hatch'):
    """Deck hatch with a red handwheel, opened by hand."""
    a = solid(tx.DECK_GRAY, name, 0.035, 0.015)
    frame(a, 0, 1.2, 0.68, 2)
    frame(a, 4, 0.78, 1.18)

    def wheel(d, n):
        c, r = n / 2, n * 0.22
        d.ellipse([c - r, c - r, c + r, c + r], outline=(178, 40, 34, 255), width=n // 18)
        for t in range(0, 180, 60):
            dx, dy = r * math.cos(math.radians(t)), r * math.sin(math.radians(t))
            d.line([c - dx, c - dy, c + dx, c + dy], fill=(178, 40, 34, 255), width=n // 28)
    return over(a, supersampled(wheel))


def cabin_door(part, name='cabin_door'):
    """Interior door: seafoam panel, a louvre below and a small window above."""
    a = solid(SEAFOAM, name + part, 0.02, 0.01)
    vline(a, 0, 0.72)
    vline(a, S - 1, 0.72)
    if part == 'top':
        hline(a, 0, 0.72)
        a[7:18, 8:24, :3] = (54, 62, 60)
        a[8:17, 9:23, :3] = (150, 186, 196)
        for i in range(5):
            a[9 + i, 18 - i:20 - i, :3] = (206, 226, 230)
        a[28:31, 25:28, :3] = BRASS
    else:
        hline(a, S - 1, 0.72)
        for y in range(12, 26, 3):
            a[y, 7:25, :3] *= 0.55
            a[y + 1, 7:25, :3] *= 1.10
    return a


def grate_hatch(name='grate_hatch'):
    """Open deck grate that lifts by hand: see-through bars in a frame."""
    a = solid((96, 102, 106), name, 0.03, 0.015)
    for y in range(3, S - 3):
        for x in range(3, S - 3):
            if y % 4 != 1 and x % 13 != 3:
                a[y, x, 3] = 0
    frame(a, 0, 1.2, 0.7, 2)
    return a


# ---------------------------------------------------------------- deck markings (over the flight-deck texture)

def marking(kind):
    """Painted flight-deck and helipad markings. Lines run up and down the texture."""
    white, yellow, red = (226, 228, 226), (226, 178, 30), (184, 42, 36)
    a = nonskid()
    full = np.zeros((S, S), dtype=bool)
    colour = white
    yy, xx = np.mgrid[0:S, 0:S]
    if kind == 'white_line':
        full[:, 12:20] = True
    elif kind == 'yellow_line':
        full[:, 12:20] = True
        colour = yellow
    elif kind in ('white_corner', 'yellow_corner'):
        full[12:, 12:20] = True
        full[12:20, 12:] = True
        colour = white if kind.startswith('white') else yellow
    elif kind == 'foul_line':
        full[:, 12:20] = True
    elif kind == 'arc':                       # a quarter circle: four blocks make a ring
        d = np.sqrt((xx + 0.5 - S) ** 2 + (yy + 0.5 - S) ** 2)
        full = (d > 14) & (d < 22)
    elif kind == 'helipad':
        full[4:28, 6:12] = True
        full[4:28, 20:26] = True
        full[13:19, 6:26] = True
    elif kind == 'tie_down':
        def cup(d, n):
            c = n / 2
            d.ellipse([c - n * 0.24, c - n * 0.24, c + n * 0.24, c + n * 0.24], fill=(34, 36, 38, 255), outline=(120, 124, 126, 255), width=n // 32)
            d.line([c - n * 0.22, c, c + n * 0.22, c], fill=(136, 140, 142, 255), width=n // 16)
            d.line([c, c - n * 0.22, c, c + n * 0.22], fill=(136, 140, 142, 255), width=n // 16)
        return over(a, supersampled(cup))
    else:
        raise ValueError(kind)
    wear = rng('wear' + kind).uniform(0, 1, (S, S))
    k = np.where(wear > 0.93, 0.55, 0.92)[..., None]
    col = np.broadcast_to(np.array(colour, dtype=float), (S, S, 3)).copy()
    if kind == 'foul_line':
        col[(yy // 8) % 2 == 1] = red
    a[:, :, :3] = np.where(full[..., None], a[:, :, :3] * (1 - k) + col * k, a[:, :, :3])
    return a


# ---------------------------------------------------------------- hull numbers and pennant letters

# Strokes on a grid 4 wide and 6 high, with clipped corners like stencilled hull numbers.
_GLYPHS = {
    '0': [[(1, 0), (3, 0), (4, 1), (4, 5), (3, 6), (1, 6), (0, 5), (0, 1), (1, 0)]],
    '1': [[(0.9, 1.1), (2.2, 0), (2.2, 6)], [(0.9, 6), (3.5, 6)]],
    '2': [[(0, 1.2), (1, 0), (3, 0), (4, 1), (4, 2.3), (0, 6), (4, 6)]],
    '3': [[(0, 0.8), (1, 0), (3, 0), (4, 1), (4, 2.2), (3.2, 3), (1.6, 3)], [(3.2, 3), (4, 3.8), (4, 5), (3, 6), (1, 6), (0, 5.2)]],
    '4': [[(3, 6), (3, 0), (0, 4.2), (4, 4.2)]],
    '5': [[(4, 0), (0.3, 0), (0.3, 2.6), (3, 2.6), (4, 3.6), (4, 5), (3, 6), (1, 6), (0, 5.2)]],
    '6': [[(3.8, 0.8), (3, 0), (1, 0), (0, 1), (0, 5), (1, 6), (3, 6), (4, 5), (4, 3.8), (3, 2.8), (0, 2.8)]],
    '7': [[(0, 0), (4, 0), (1.6, 6)]],
    '8': [[(1, 0), (3, 0), (4, 1), (4, 2), (3, 3), (1, 3), (0, 2), (0, 1), (1, 0)],
          [(1, 3), (0, 4), (0, 5), (1, 6), (3, 6), (4, 5), (4, 4), (3, 3)]],
    '9': [[(0.2, 5.2), (1, 6), (3, 6), (4, 5), (4, 1), (3, 0), (1, 0), (0, 1), (0, 2.2), (1, 3.2), (4, 3.2)]],
    'R': [[(0.3, 6), (0.3, 0), (3, 0), (4, 1), (4, 2.2), (3, 3.2), (0.3, 3.2)], [(2, 3.2), (4, 6)]],
    'D': [[(0.3, 0), (2.8, 0), (4, 1.2), (4, 4.8), (2.8, 6), (0.3, 6), (0.3, 0)]],
    'F': [[(4, 0), (0.3, 0), (0.3, 6)], [(0.3, 3), (3.2, 3)]],
    'L': [[(0.3, 0), (0.3, 6), (4, 6)]],
    'P': [[(0.3, 6), (0.3, 0), (3, 0), (4, 1), (4, 2.4), (3, 3.4), (0.3, 3.4)]],
}


def hull_character(ch, paint_name, ink=WHITE, shadow=(26, 28, 30)):
    """One hull number or letter, white with a black shadow, on the given paint."""
    a = base_paint(paint_name)

    def glyph(d, n):
        gx, gy, w = n * 0.125, n * 0.135, n * 0.145
        ox, oy = n * 0.5 - 2 * gx - n * 0.02, n * 0.5 - 3 * gy * 0.92 - n * 0.02
        for (dx, dy, col) in ((n * 0.05, n * 0.05, shadow), (0, 0, ink)):
            for stroke in _GLYPHS[ch]:
                pts = [(ox + x * gx + dx, oy + y * gy * 0.92 + dy) for x, y in stroke]
                d.line(pts, fill=tuple(col) + (255,), width=int(w), joint='curve')
                for x, y in (pts[0], pts[-1]):
                    d.rectangle([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=tuple(col) + (255,)) \
                        if ch not in '0869' else d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=tuple(col) + (255,))
    return over(a, supersampled(glyph, k=8))


# ---------------------------------------------------------------- insignia on matching paint

def insignia(kind):
    """National insignia over the paint they were (or are) worn on."""
    def disc(d, c, r, col, n):
        d.ellipse([c - n * r, c - n * r, c + n * r, c + n * r], fill=tuple(col) + (255,))

    if kind == 'us_star':
        base = base_paint('navyblue')

        def f(d, n):
            c, blue = n / 2, (26, 44, 100)
            d.rectangle([n * 0.02, n * 0.36, n * 0.98, n * 0.64], fill=blue + (255,))
            d.rectangle([n * 0.05, n * 0.40, n * 0.95, n * 0.60], fill=WHITE + (255,))
            d.rectangle([n * 0.05, n * 0.47, n * 0.95, n * 0.53], fill=(190, 30, 40, 255))
            disc(d, c, 0.32, blue, n)
            d.polygon(star(c, c, n * 0.30, n * 0.115), fill=WHITE + (255,))
    elif kind == 'us_star_lowvis':
        base = base_paint('haze')

        def f(d, n):
            c, dark = n / 2, (88, 98, 104)
            d.rectangle([n * 0.02, n * 0.38, n * 0.98, n * 0.62], outline=dark + (255,), width=n // 24)
            disc(d, c, 0.32, dark, n)
            d.polygon(star(c, c, n * 0.30, n * 0.115), fill=tx.HAZE_GRAY + (255,))
    elif kind == 'red_star':
        base = base_paint('forestgreen')

        def f(d, n):
            c = n / 2
            d.polygon(star(c, c * 1.04, n * 0.48, n * 0.20), fill=(240, 240, 236, 255))
            d.polygon(star(c, c * 1.04, n * 0.41, n * 0.165), fill=(200, 20, 25, 255))
    elif kind == 'roundel':
        base = base_paint('oceangray')

        def f(d, n):
            for r, col in ((0.46, (230, 190, 30)), (0.40, (30, 45, 120)), (0.27, WHITE), (0.14, (200, 30, 35))):
                disc(d, n / 2, r, col, n)
    elif kind == 'french_roundel':
        base = base_paint('lightgray')

        def f(d, n):
            for r, col in ((0.44, (200, 34, 44)), (0.30, WHITE), (0.15, (30, 60, 150))):
                disc(d, n / 2, r, col, n)
    elif kind == 'cross':
        base = base_paint('oceangray')

        def f(d, n):
            c, w, t = n / 2, n * 0.44, n * 0.13
            for (k, inset, col) in ((1.85, 0, WHITE), (1.0, n * 0.06, (20, 20, 20))):
                d.rectangle([c - w + inset, c - t * k, c + w - inset, c + t * k], fill=tuple(col) + (255,))
                d.rectangle([c - t * k, c - w + inset, c + t * k, c + w - inset], fill=tuple(col) + (255,))
    elif kind == 'hinomaru':
        base = base_paint('forestgreen')

        def f(d, n):
            disc(d, n / 2, 0.43, WHITE, n)
            disc(d, n / 2, 0.37, (190, 20, 30), n)
    elif kind == 'star_and_bars':
        base = base_paint('lightgray')

        def f(d, n):
            c, red, gold = n / 2, (200, 26, 30), (240, 200, 60)
            d.rectangle([n * 0.02, n * 0.38, n * 0.98, n * 0.62], fill=gold + (255,))
            d.rectangle([n * 0.02, n * 0.42, n * 0.98, n * 0.58], fill=red + (255,))
            d.polygon(star(c, c * 1.03, n * 0.46, n * 0.185), fill=gold + (255,))
            d.polygon(star(c, c * 1.03, n * 0.405, n * 0.162), fill=red + (255,))
    else:
        raise ValueError(kind)
    return over(base, supersampled(f))


# ---------------------------------------------------------------- fittings

def guard_rail(name='guard_rail'):
    """Ship's guard rail on the vanilla bars model: a stanchion, a handrail and two wires."""
    a = solid((150, 157, 160), name, 0.03, 0.015)
    keep = np.zeros((S, S), dtype=bool)
    keep[:, 14:18] = True          # stanchion (the model's middle two units)
    keep[0:3, :] = True            # handrail
    keep[11:13, :] = True          # wires
    keep[20:22, :] = True
    a[~keep, 3] = 0
    a[2, :, :3] *= 0.7
    a[12, :, :3] *= 0.75
    a[21, :, :3] *= 0.75
    a[:, 17, :3] *= 0.75
    return a


def rigging(name='rigging'):
    """Steel wire rope on the vanilla chain model (two 3-unit strips)."""
    a = np.zeros((S, S, 4))
    for x0 in (2, 8):
        for y in range(S):
            for dx in range(2):
                lay = 1.0 if (y + dx) % 4 < 2 else 0.68
                a[y, x0 + dx, :3] = np.array((112, 118, 122)) * lay
                a[y, x0 + dx, 3] = 255
    return a


def life_ring(name='life_ring'):
    """Life ring hung on a wall (glow lichen)."""
    def ring(d, n):
        c, r, w = n / 2, n * 0.36, int(n * 0.15)
        d.ellipse([c - r, c - r, c + r, c + r], outline=(238, 236, 228, 255), width=w)
        for t in range(0, 360, 90):
            d.arc([c - r, c - r, c + r, c + r], t + 27, t + 63, fill=(214, 62, 28, 255), width=w)
    a = np.asarray(supersampled(ring)).astype(np.float64).copy()
    a[:, :, 3] = np.where(a[:, :, 3] > 110, 255, 0)
    return a


def rust_stain(name='rust_stain'):
    """Rust running down a surface, as an overlay for any paint (resin clump)."""
    r = rng(name)
    a = np.zeros((S, S, 4))
    for x0 in (3, 8, 9, 15, 20, 21, 28):
        length = int(r.integers(14, 31))
        x = x0
        for y in range(0, length):
            if r.uniform() < 0.10:
                x = min(S - 2, max(0, x + int(r.integers(-1, 2))))
            fade = 1 - y / length
            for dx in range(2 if fade > 0.45 else 1):
                if r.uniform() < 0.35 + 0.65 * fade:
                    a[y, x + dx, :3] = np.array(RUST) * (0.80 + 0.35 * r.uniform())
                    a[y, x + dx, 3] = 255
    return a


def cargo_net(name='cargo_net'):
    """Rope net draped on a wall (sculk vein)."""
    a = np.zeros((S, S, 4))
    for y in range(S):
        for x in range(S):
            if (x + y) % 8 < 2 or (x - y) % 8 < 2:
                k = 1.0 if (x + 2 * y) % 3 else 0.75
                a[y, x, :3] = np.array((150, 124, 80)) * k
                a[y, x, 3] = 255
    return a


def lens(name='lens'):
    """Searchlight glass."""
    a = solid((250, 244, 214), name, 0.02, 0.01)

    def glass(d, n):
        c = n / 2
        for r, col in ((0.50, (206, 212, 210)), (0.42, (250, 244, 214)), (0.20, (255, 255, 246))):
            d.ellipse([c - r * n, c - r * n, c + r * n, c + r * n], fill=col + (255,))
        for off in (-0.25, 0, 0.25):
            d.line([c + off * n, n * 0.08, c + off * n, n * 0.92], fill=(150, 156, 156, 255), width=n // 48)
    return over(a, supersampled(glass))


def compass(name='compass'):
    """Compass card for the binnacle."""
    a = solid(BRASS, name, 0.03, 0.02)

    def card(d, n):
        c = n / 2
        d.ellipse([c - 0.42 * n, c - 0.42 * n, c + 0.42 * n, c + 0.42 * n], fill=(240, 240, 232, 255), outline=(40, 40, 40, 255), width=n // 48)
        d.polygon(star(c, c, n * 0.36, n * 0.07, 4), fill=(30, 40, 60, 255))
        d.polygon([(c, c - 0.36 * n), (c - 0.05 * n, c), (c + 0.05 * n, c)], fill=(200, 30, 30, 255))
    return over(a, supersampled(card))


def scope_small(name='scope_small'):
    """Square radar repeater screen while it is off: a scope and a strip for its name, as on the console. The top of a picture on
    this block is nearest the reader, so it is drawn upside down."""
    a = solid((16, 30, 26), name, 0.02, 0.01)
    frame(a, 0, 2.6, 2.0, 2)

    def rings(d, n):
        c, cy, wide, high = n / 2, n * 0.433, n * 0.303, n * 0.353
        d.ellipse([c - wide, cy - high, c + wide, cy + high], fill=(13, 24, 20, 255))
        for k in (1, 0.66, 0.33):
            d.ellipse([c - wide * k, cy - high * k, c + wide * k, cy + high * k], outline=(26, 52, 40, 255), width=n // 64)
    a = over(a, supersampled(rings))
    a[26:29, 4:28, :3] = (10, 17, 15)
    return a[::-1, ::-1].copy()


def lamp_glass(name='lamp_glass', colour=(255, 236, 176), core=(255, 250, 226)):
    """Bright caged lamp."""
    a = solid(colour, name, 0.02, 0.01)
    a[8:24, 8:24, :3] = core
    for x in (4, 15, 27):
        a[:, x, :3] *= 0.45
    for y in (5, 26):
        a[y, :, :3] *= 0.45
    return a


def tube_glow(name='tube_glow'):
    """Fluorescent tube."""
    a = solid((236, 246, 250), name, 0.01, 0.005)
    for x in range(S):
        a[:, x, :3] *= 0.90 + 0.12 * math.sin(math.pi * (x + 0.5) / S)
    return a


def soot(name='soot'):
    """Funnel top: black paint browned by smoke."""
    r = rng(name)
    a = solid((40, 38, 37), name, 0.10, 0.05)
    mask = r.uniform(0, 1, (S, S)) > 0.93
    a[mask, :3] *= 1.5
    return a


# ---------------------------------------------------------------- weapon and sensor surfaces

def array_face(name='array_face'):
    """Phased-array radar face: a fine grid of elements."""
    a = solid((150, 158, 162), name, 0.02, 0.01)
    for y in range(0, S, 3):
        for x in range(0, S, 3):
            a[y:y + 2, x:x + 2, :3] *= 0.86
    frame(a, 0, 1.12, 0.75)
    return a


def mesh(name='mesh', colour=(150, 156, 160)):
    """Open radar mesh: see-through grid."""
    a = solid(colour, name, 0.03, 0.015)
    for y in range(S):
        for x in range(S):
            if x % 5 != 0 and y % 5 != 0:
                a[y, x, 3] = 0
    a[0:2, :, 3] = 255
    a[-2:, :, 3] = 255
    a[:, 0:2, 3] = 255
    a[:, -2:, 3] = 255
    return a


def cell_hatch(name='cell_hatch'):
    """One vertical-launch cell lid."""
    a = solid((116, 126, 130), name, 0.03, 0.015)
    frame(a, 0, 1.25, 0.60, 2)
    frame(a, 5, 0.80, 1.15)
    a[14:18, 3:5, :3] = GUNMETAL
    a[14:18, 27:29, :3] = GUNMETAL
    return a


def tube_mouth(cover, name='tube_mouth'):
    """End of a launch tube, with a coloured frangible cover, or open when cover is None."""
    a = solid((96, 104, 108), name, 0.02, 0.01)

    def mouth(d, n):
        c = n / 2
        d.ellipse([c - 0.46 * n, c - 0.46 * n, c + 0.46 * n, c + 0.46 * n], fill=(64, 70, 74, 255))
        col = cover or (16, 17, 18)
        d.ellipse([c - 0.38 * n, c - 0.38 * n, c + 0.38 * n, c + 0.38 * n], fill=tuple(col) + (255,))
        if cover:
            d.line([c, c - 0.36 * n, c, c + 0.36 * n], fill=(70, 72, 74, 255), width=n // 64)
            d.line([c - 0.36 * n, c, c + 0.36 * n, c], fill=(70, 72, 74, 255), width=n // 64)
    return over(a, supersampled(mouth))


def sandbags(name='sandbags'):
    """Stacked sandbags for emplacements."""
    a = solid((158, 138, 100), name, 0.06, 0.04)
    for y in range(0, S, 8):
        hline(a, y, 0.58)
        hline(a, y + 1, 1.12)
        off = 0 if (y // 8) % 2 == 0 else 8
        for x in range(off, S, 16):
            a[y:y + 8, x, :3] *= 0.6
    return a


def cut_round(a):
    """Makes a picture's corners see-through, for the end of a round tube."""
    yy, xx = np.mgrid[0:S, 0:S]
    a = a.copy()
    a[np.hypot(xx + 0.5 - S / 2, yy + 0.5 - S / 2) > S / 2, 3] = 0
    return a


def rocket_face(name='rocket_face'):
    """Front of a rocket pod: 19 tubes."""
    a = solid((120, 128, 130), name, 0.02, 0.01)

    def tubes(d, n):
        c = n / 2
        spots = [(0, 0)] + [(0.19 * math.cos(k * math.pi / 3), 0.19 * math.sin(k * math.pi / 3)) for k in range(6)]
        spots += [(0.37 * math.cos(k * math.pi / 6), 0.37 * math.sin(k * math.pi / 6)) for k in range(12)]
        for x, y in spots:
            r = n * 0.072
            d.ellipse([c + x * n - r, c + y * n - r, c + x * n + r, c + y * n + r], fill=(22, 23, 24, 255), outline=(70, 74, 76, 255), width=n // 64)
    return over(a, supersampled(tubes))


def canopy_glass(name='canopy_glass'):
    """Framed turret glazing."""
    a = solid((86, 124, 142), name, 0.03, 0.01)
    for i in range(8):
        a[5 + i, 20 - i:23 - i, :3] = (170, 200, 212)
    for k in (0, 1, 15, 16, 30, 31):
        a[k, :, :3] = np.array(ALUMINUM) * 0.86
        a[:, k, :3] = np.array(ALUMINUM) * 0.86
    return a


def grating_dark(name='grating_dark'):
    """Sooty grate at the bottom of the funnel cap."""
    a = solid((20, 19, 19), name, 0.05, 0.03)
    for k in range(0, S, 5):
        a[k:k + 2, :, :3] = (64, 60, 58)
        a[:, k:k + 2, :3] = (64, 60, 58)
    return a


def rigging_icon(name='rigging_icon'):
    """Inventory icon for rigging wire: a coil."""
    def coil(d, n):
        c = n / 2
        for r, k in ((0.40, 1.0), (0.31, 0.8), (0.22, 1.0)):
            d.ellipse([c - r * n, c - r * n, c + r * n, c + r * n], outline=tuple(int(v * k) for v in (130, 136, 140)) + (255,), width=n // 14)
    return np.asarray(supersampled(coil)).astype(np.float64)


def valve_wheel(name='valve_wheel'):
    """Red handwheel, seen from above."""
    def wheel(d, n):
        c, red, dark = n / 2, (186, 36, 30, 255), (120, 22, 20, 255)
        for t in range(0, 180, 45):
            dx, dy = 0.42 * n * math.cos(math.radians(t)), 0.42 * n * math.sin(math.radians(t))
            d.line([c - dx, c - dy, c + dx, c + dy], fill=dark, width=n // 14)
        d.ellipse([c - 0.47 * n, c - 0.47 * n, c + 0.47 * n, c + 0.47 * n], outline=red, width=n // 9)
        d.ellipse([c - 0.12 * n, c - 0.12 * n, c + 0.12 * n, c + 0.12 * n], fill=(90, 94, 96, 255))
    return np.asarray(supersampled(wheel)).astype(np.float64)


def dial(name='dial', clock=False):
    """Pressure gauge or clock face."""
    a = solid((238, 238, 230), name, 0.01, 0.005)

    def face(d, n):
        c = n / 2
        d.ellipse([0.02 * n, 0.02 * n, 0.98 * n, 0.98 * n], outline=(60, 60, 60, 255), width=n // 40)
        for k in range(12):
            t = math.radians(k * 30)
            d.line([c + 0.36 * n * math.cos(t), c + 0.36 * n * math.sin(t), c + 0.44 * n * math.cos(t), c + 0.44 * n * math.sin(t)],
                   fill=(30, 30, 30, 255), width=n // (28 if k % 3 == 0 else 56))
        if clock:
            d.line([c, c, c + 0.20 * n, c - 0.14 * n], fill=(20, 20, 20, 255), width=n // 20)
            d.line([c, c, c - 0.06 * n, c - 0.36 * n], fill=(20, 20, 20, 255), width=n // 28)
        else:
            d.arc([0.10 * n, 0.10 * n, 0.90 * n, 0.90 * n], -50, 40, fill=(200, 40, 30, 255), width=n // 22)
            d.line([c, c, c + 0.10 * n, c - 0.32 * n], fill=(190, 30, 24, 255), width=n // 24)
        d.ellipse([c - 0.05 * n, c - 0.05 * n, c + 0.05 * n, c + 0.05 * n], fill=(40, 40, 40, 255))
    a = over(a, supersampled(face))
    yy, xx = np.mgrid[0:S, 0:S]
    a[np.hypot(xx + 0.5 - S / 2, yy + 0.5 - S / 2) > S / 2, 3] = 0
    return a
