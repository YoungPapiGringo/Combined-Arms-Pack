"""Fourth batch of block textures: see-through windows, more hull, aircraft, tank and base surfaces.

Same rules as textures.py: 32x32, drawn by code, seamless where blocks sit side by side.
"""
import math

import numpy as np

import ship_textures as st
import textures as tx
from textures import BRASS, GUNMETAL, HAZE_GRAY, OLIVE_DRAB, S, WHITE, frame, hline, noise, over, rivet, rng, solid, supersampled, vline

SKY = (164, 186, 176)             # the pale duck-egg colour under WW2 aircraft


def clear(colour, alpha):
    a = np.zeros((S, S, 4))
    a[:, :, :3] = colour
    a[:, :, 3] = alpha
    return a


def _round_window(base, ring, name, glass=38):
    """A plate with a round pane you can look through, a bolted ring and a small glint."""
    a = base.copy()
    yy, xx = np.mgrid[0:S, 0:S] + 0.5
    r = np.hypot(xx - S / 2, yy - S / 2)
    inside = r < S * 0.31
    a[inside, :3] = (150, 184, 196)
    a[inside, 3] = glass

    def ringed(d, n):
        c, r1, r2 = n / 2, n * 0.385, n * 0.30
        d.ellipse([c - r1 - n * 0.02, c - r1 - n * 0.02, c + r1 + n * 0.02, c + r1 + n * 0.02], fill=(60, 66, 70, 255))
        d.ellipse([c - r1, c - r1, c + r1, c + r1], fill=ring + (255,))
        d.ellipse([c - r2, c - r2, c + r2, c + r2], fill=(0, 0, 0, 0))
        for k in range(8):
            t = k * math.pi / 4 + math.pi / 8
            bx, by, b = c + (r1 + r2) / 2 * math.cos(t), c + (r1 + r2) / 2 * math.sin(t), n * 0.024
            d.ellipse([bx - b, by - b, bx + b, by + b], fill=tuple(int(v * 0.5) for v in ring) + (255,))

    top = np.asarray(supersampled(ringed)).astype(float)
    solid_ring = top[:, :, 3:4] / 255.0
    a[:, :, :3] = a[:, :, :3] * (1 - solid_ring) + top[:, :, :3] * solid_ring
    a[:, :, 3] = np.maximum(a[:, :, 3], top[:, :, 3])
    for i in range(5):                                             # glint
        a[10 + i, 17 - i:19 - i, :3] = (226, 240, 244)
        a[10 + i, 17 - i:19 - i, 3] = 120
    del name
    return a


def porthole_open(colour=HAZE_GRAY, name='haze'):
    return _round_window(tx.paint(colour, name), BRASS, name)


def porthole_closed(name='deadlight'):
    """The same porthole with its steel cover swung shut for battle."""
    a = tx.hull_plate(name)

    def cover(d, n):
        c = n / 2
        for r, colour in ((0.40, BRASS), (0.345, (74, 82, 86)), (0.325, (122, 131, 136)), (0.17, (104, 112, 117)), (0.15, (128, 137, 142))):
            d.ellipse([c - n * r, c - n * r, c + n * r, c + n * r], fill=tuple(colour) + (255,))
        for t in (math.pi / 6, math.pi * 5 / 6, math.pi * 3 / 2):  # the dogs that hold it
            x, y = c + n * 0.36 * math.cos(t), c + n * 0.36 * math.sin(t)
            d.ellipse([x - n * 0.055, y - n * 0.055, x + n * 0.055, y + n * 0.055], fill=(58, 64, 68, 255))
            d.ellipse([x - n * 0.03, y - n * 0.03, x + n * 0.03, y + n * 0.03], fill=(150, 156, 158, 255))
        d.rectangle([c - n * 0.09, n * 0.055, c + n * 0.09, n * 0.13], fill=(70, 77, 81, 255))
    return over(a, supersampled(cover))


def canopy(name='canopy_block'):
    """Aircraft canopy: clear glass in a light metal frame. The frame lies on the block's edges, so blocks join up."""
    a = clear((176, 206, 214), 34)
    edge = (150, 158, 162, 255)
    for k in (0, S - 1):
        a[k, :] = edge
        a[:, k] = edge
    a[1, 1:-1] = (96, 104, 108, 255)
    a[1:-1, 1] = (96, 104, 108, 255)
    for i in range(9):
        a[5 + i, 22 - i:25 - i, :3] = (236, 246, 248)
        a[5 + i, 22 - i:25 - i, 3] = 96
    del name
    return a


def factory_window(name='factory_window'):
    """Steel-framed hangar window with nine small panes, some dusty."""
    a = clear((186, 204, 200), 60)
    r = rng(name)
    for gy in range(3):
        for gx in range(3):
            y0, x0 = 1 + gy * 10, 1 + gx * 10
            a[y0:y0 + 10, x0:x0 + 10, 3] = r.choice((44, 58, 96))
    for k in (0, 10, 11, 21, 22, S - 1):
        for line in (a[k, :], a[:, k]):
            line[:] = (72, 80, 82, 255)
    for k in (10, 21):
        a[k, 1:-1, :3] = (106, 114, 116)
    return a


def welded_hull(name='welded'):
    """Welded plating: beads between the plates, and the slight hollows a hull gets between its frames."""
    a = tx.paint(HAZE_GRAY, 'haze')
    x = np.arange(S)
    a[:, :, :3] *= (1 + 0.045 * np.cos((x + 0.5) / 16 * 2 * math.pi))[None, :, None]
    bead = rng(name).uniform(0.9, 1.16, S)
    for y in (0, 16):
        a[y, :, :3] *= (1.12 * bead)[:, None]
        hline(a, (y + 1) % S, 0.80)
    half = rng(name + 'v').uniform(0.9, 1.16, S)
    a[1:16, 8, :3] *= (1.12 * half[1:16])[:, None]
    a[1:16, 9, :3] *= 0.82
    a[17:32, 24, :3] *= (1.12 * half[17:32])[:, None]
    a[17:32, 25, :3] *= 0.82
    return a


def waterline():
    """Haze gray above a white line, boot-top black below: the edge of a ship's waterline."""
    a = tx.paint(HAZE_GRAY, 'haze')
    b = tx.paint(tx.BOOT_BLACK, 'bootblack')
    a[17:] = b[17:]
    a[14:17, :, :3] = np.array((222, 226, 226)) * noise('waterline', 0.02, 0.02)[14:17, :, None]
    return a


def worn_deck(name='worn_deck'):
    """Deck gray scuffed down to the primer along the walkways."""
    a = tx.paint(tx.DECK_GRAY, 'deckgray')
    wear = tx.wrap_blur(rng(name).normal(size=(S, S)), 2)
    wear = (wear - wear.mean()) / wear.std()
    a[wear > 0.95, :3] = a[wear > 0.95, :3] * 0.45 + np.array((132, 138, 140)) * 0.55
    a[wear > 2.1, :3] = np.array((112, 84, 66))
    scratch = rng(name + 's')
    for _ in range(9):
        x, y, n = scratch.integers(0, S), scratch.integers(0, S), scratch.integers(4, 10)
        for i in range(n):
            a[(y + i // 3) % S, (x + i) % S, :3] *= 1.22
    return a


def worn_flight_deck(name='worn_flight_deck'):
    """Non-skid with rubber streaks and oil from years of landings."""
    a = st.nonskid()
    x = np.arange(S)
    streak = 0.86 + 0.14 * np.tanh(3 * np.sin((x + 3) / S * 6 * math.pi) + 1.5 * np.sin((x + 9) / S * 2 * math.pi))
    a[:, :, :3] *= streak[None, :, None]
    oil = tx.wrap_blur(rng(name).normal(size=(S, S)), 4)
    a[oil > np.quantile(oil, 0.90), :3] *= 0.72
    pale = tx.wrap_blur(rng(name + 'p').normal(size=(S, S)), 1)
    a[pale > np.quantile(pale, 0.95), :3] *= 1.35
    return a


def insulation(name='insulation'):
    """Quilted lagging on the inside of a hull, held by pins."""
    a = solid((188, 192, 190), name, 0.03, 0.025)
    yy, xx = np.mgrid[0:S, 0:S]
    puff = np.sin((xx % 16 + 0.5) / 16 * math.pi) * np.sin((yy % 16 + 0.5) / 16 * math.pi)
    a[:, :, :3] *= (0.76 + 0.30 * puff ** 0.6)[..., None]
    for y in (0, 16):
        for x in (0, 16):
            for dy, dx in ((0, 0), (0, -1), (-1, 0), (-1, -1)):
                a[(y + dy) % S, (x + dx) % S, :3] = (96, 100, 102)
    return a


def reactive_armor(name='reactive_armor'):
    """Explosive reactive armour: rows of bolted bricks."""
    a = solid((38, 42, 26), name, 0.03, 0.02)
    tone = rng(name)
    for row in range(3):
        y0, h = (0, 10) if row == 0 else (11, 10) if row == 1 else (22, 9)
        for x0 in (0, 16):
            c = np.array(OLIVE_DRAB) * tone.uniform(0.94, 1.08)
            a[y0:y0 + h, x0:x0 + 15, :3] = c * noise(f'{name}{row}{x0}', 0.03, 0.02)[y0:y0 + h, x0:x0 + 15, None]
            a[y0, x0:x0 + 15, :3] *= 1.24
            a[y0:y0 + h, x0, :3] *= 1.14
            a[y0 + h - 1, x0:x0 + 15, :3] *= 0.72
            a[y0:y0 + h, x0 + 14, :3] *= 0.76
            for bx in (x0 + 2, x0 + 11):
                rivet(a, bx, y0 + 4)
    return a


def aircraft_panels(name='air_panels'):
    """Gray aircraft skin: panel lines, flush screws, an access door and a little staining."""
    a = tx.paint((156, 166, 174), 'ghostgray')
    for y in (0, 19):
        hline(a, y, 0.80)
    vline(a, 0, 0.80)
    vline(a, 21, 0.82, 19, S)
    for x in range(2, S, 4):
        for y in (2, 17, 21):
            a[y, x, :3] *= 0.84
    a[6:14, 8:18, :3] *= 1.035
    for y in (6, 13):
        a[y, 8:18, :3] *= 0.80
    for x in (8, 17):
        a[6:14, x, :3] *= 0.80
    a[9, 11:15, :3] *= 0.72
    a[10, 11:14, :3] *= 0.78
    fade = np.linspace(0.90, 1.0, 9)
    a[22:31, 27, :3] *= fade[:, None]
    a[22:31, 28, :3] *= (fade * 0.5 + 0.5)[:, None]
    return a


def stealth(name='stealth'):
    """Radar-absorbing coating: dark, with saw-toothed panel joints."""
    a = solid((72, 77, 82), name, 0.03, 0.012)
    for x in range(S):
        y = 8 - abs(x % 16 - 8)
        for k, f in ((0, 0.70), (1, 0.84), (2, 1.10)):
            a[(y + k) % S, x, :3] *= f
    for y in range(9, S):
        a[y, 0, :3] *= 0.78
        a[y, 1, :3] *= 1.07
    return a


def computer_bank(part, name='computer_bank'):
    """A rack of electronics with its lights on."""
    if part == 'top':
        a = solid((86, 92, 96), name + 'top', 0.03, 0.02)
        frame(a, 0, 1.1, 0.8)
        for y in range(7, 26, 3):
            a[y, 6:26, :3] *= 0.5
        return a
    a = solid((58, 63, 68), name, 0.03, 0.015)
    r = rng(name)
    for row in range(5):
        y0 = 1 + row * 6
        a[y0:y0 + 5, 2:30, :3] = (84, 90, 95)
        a[y0, 2:30, :3] = (112, 118, 122)
        a[y0 + 4, 2:30, :3] = (52, 56, 60)
        if row in (1, 3):
            for x in range(4, 20, 2):
                a[y0 + 1:y0 + 4, x, :3] = (40, 44, 48)
            lamps = (22, 24, 26, 28)
        else:
            a[y0 + 1:y0 + 4, 4:13, :3] = (30, 48, 44)
            a[y0 + 2, 5:12, :3] = (92, 220, 150)
            lamps = (16, 18, 20, 22, 24, 26, 28)
        for x in lamps:
            a[y0 + 2, x, :3] = [(84, 226, 120), (240, 176, 52), (226, 60, 48), (60, 66, 70)][r.choice(4, p=(0.5, 0.2, 0.08, 0.22))]
    vline(a, 0, 0.7)
    vline(a, S - 1, 0.7)
    return a


def zimmerit(name='zimmerit'):
    """Ridged anti-magnetic paste on late-war German armour."""
    a = solid((176, 150, 96), name, 0.05, 0.03)
    yy, xx = np.mgrid[0:S, 0:S]
    comb = ((yy // 1 + (xx // 8) * 2) % 4)                        # short combed strokes, set off from strip to strip
    a[:, :, :3] *= np.choose(comb, (1.10, 0.98, 0.82, 0.92))[..., None]
    for x in range(0, S, 8):
        vline(a, x, 0.74)
        vline(a, x + 1, 1.08)
    hline(a, 0, 0.70)
    hline(a, 16, 0.70)
    bare = tx.wrap_blur(rng(name + 'chip').normal(size=(S, S)), 2)
    chipped = bare > np.quantile(bare, 0.965)
    a[chipped, :3] = np.array((112, 108, 98))
    return a


def tactical_display(part, name='tactical'):
    """A lit plotting screen: a coast, range rings and contacts."""
    if part != 'side':
        a = solid((60, 66, 72), name + 'case', 0.03, 0.015)
        frame(a, 0, 1.12, 0.78)
        return a
    a = solid((14, 34, 52), name, 0.02, 0.01)
    for k in range(4, S, 6):
        a[k, 2:-2, :3] = (22, 54, 76)
        a[2:-2, k, :3] = (22, 54, 76)
    yy, xx = np.mgrid[0:S, 0:S] + 0.5
    coast = xx + 3.0 * np.sin(yy / 4.2) + 1.6 * np.sin(yy / 1.9) > 25
    a[coast, :3] = (46, 84, 58)
    d = np.hypot(xx - 14, yy - 17)
    for r in (5, 10):
        a[np.abs(d - r) < 0.5, :3] = (64, 150, 170)
    a[16:18, 13:15, :3] = (120, 220, 255)
    for x, y, c in ((8, 9, (90, 230, 130)), (19, 12, (240, 90, 70)), (21, 23, (240, 90, 70)), (9, 25, (90, 230, 130)), (18, 7, (240, 200, 90))):
        a[y:y + 2, x:x + 2, :3] = c
        a[y - 1, x + 2, :3] = np.array(c) * 0.7
        a[y - 2, x + 3, :3] = np.array(c) * 0.7
    for k in (0, 1, S - 2, S - 1):
        a[k, :, :3] = (58, 64, 70) if k in (0, S - 1) else (40, 44, 50)
        a[:, k, :3] = (58, 64, 70) if k in (0, S - 1) else (40, 44, 50)
    return a


def marston_mat(name='marston_mat'):
    """Pierced steel planking: the metal runway laid on WW2 airfields."""
    a = solid((118, 108, 92), name, 0.06, 0.035)
    for row in range(2):
        y0 = row * 16
        hline(a, y0, 0.52)
        hline(a, y0 + 1, 1.18)
        hline(a, y0 + 15, 0.78)
        shift = 0 if row == 0 else 4

        def holes(d, n, y0=y0, shift=shift):
            u = n / S
            for ry in (4.6, 11.4):
                for cx in range(4 + shift, 4 + shift + 32, 8):
                    for x in (cx % 32, cx % 32 - 32, cx % 32 + 32):
                        d.ellipse([(x - 2.4) * u, (y0 + ry - 2.0) * u, (x + 2.4) * u, (y0 + ry + 2.8) * u], fill=(150, 140, 120, 255))
                        d.ellipse([(x - 2.1) * u, (y0 + ry - 2.1) * u, (x + 2.1) * u, (y0 + ry + 2.1) * u], fill=(58, 50, 36, 255))
        a = over(a, supersampled(holes))
    a[:, :, :3] *= noise(name + 'dirt', 0.05, 0.02)[..., None]
    return a


def boat_planking(part, name='boat_planking'):
    """Painted wooden planking, as on a patrol torpedo boat."""
    if part == 'end':
        a = solid((150, 116, 78), name + 'end', 0.04, 0.03)
        yy, xx = np.mgrid[0:S, 0:S] - 15.5
        a[:, :, :3] *= (0.92 + 0.10 * np.sin(np.maximum(abs(xx), abs(yy)) * 1.6))[..., None]
        return a
    a = solid((112, 122, 116), name, 0.03, 0.02)
    grain = rng(name)
    for x0 in (0, 8, 16, 24):
        a[:, x0:x0 + 8, :3] *= grain.uniform(0.95, 1.05)
        a[:, x0, :3] *= 0.62
        a[:, x0 + 1, :3] *= 1.10
        joint = int(grain.integers(4, 28))
        a[joint, x0 + 1:x0 + 8, :3] *= 0.70
        for y in ((joint - 3) % S, (joint + 3) % S):
            for x in (x0 + 3, x0 + 6):
                a[y, x, :3] *= 0.74
    a[:, :, :3] *= (1 + 0.03 * grain.normal(size=(1, S)))[..., None]
    chips = tx.wrap_blur(grain.normal(size=(S, S)), 1)
    a[chips > np.quantile(chips, 0.975), :3] = (146, 114, 78)
    return a


def oil_drum(part, name='oil_drum'):
    """A steel fuel drum."""
    red = np.array((146, 52, 40))
    if part == 'end':
        a = solid((44, 46, 48), name + 'floor', 0.03, 0.02)

        def lid(d, n):
            c = n / 2
            for r, k in ((0.49, 0.62), (0.455, 1.2), (0.42, 0.78), (0.40, 1.0)):
                d.ellipse([c - n * r, c - n * r, c + n * r, c + n * r], fill=tuple(int(min(255, v * k)) for v in red) + (255,))
            for x, y, r in ((0.32, 0.36, 0.055), (0.68, 0.62, 0.035)):
                d.ellipse([n * (x - r), n * (y - r), n * (x + r), n * (y + r)], fill=(176, 178, 176, 255))
        return over(a, supersampled(lid))
    a = solid(tuple(red), name, 0.04, 0.025)
    x = (np.arange(S) + 0.5 - S / 2) / (S / 2)
    a[:, :, :3] *= (0.52 + 0.62 * np.sqrt(np.clip(1 - (x + 0.18) ** 2, 0, 1)))[None, :, None]
    for y in (0, 10, 21, S - 1):
        a[y, :, :3] *= 1.28
        a[(y + 1) % S, :, :3] *= 0.72
    a[13:18, 9:22, :3] = a[13:18, 9:22, :3] * 0.25 + np.array((224, 206, 160)) * 0.75
    for x0 in range(11, 20, 3):
        a[14:17, x0:x0 + 2, :3] = (60, 40, 34)
    return a


def stained_concrete(name='stained_concrete'):
    """Hangar floor: smooth concrete with joints, tyre dirt and oil."""
    a = solid((148, 149, 145), name, 0.035, 0.018)
    for k in (0,):
        hline(a, k, 0.74)
        vline(a, k, 0.74)
        hline(a, k + 1, 1.06)
    grime = tx.wrap_blur(rng(name).normal(size=(S, S)), 5)
    a[:, :, :3] *= (1 - 0.10 * np.clip((grime - grime.mean()) / grime.std(), 0, 2))[..., None]
    for cx, cy, r in ((10, 21, 2.6), (22, 9, 1.8)):
        yy, xx = np.mgrid[0:S, 0:S]
        d = np.hypot(xx - cx, (yy - cy) * 1.15) + rng(name + str(cx)).normal(size=(S, S)) * 0.45
        a[d < r, :3] *= 0.84
        a[d < r * 0.5, :3] *= 0.88
    return a


def quay_stone(name='quay_stone'):
    """Big weathered granite blocks, as in an old harbour wall or dry dock."""
    a = solid((132, 134, 130), name, 0.06, 0.045)
    tone = rng(name)
    for row, off in ((0, 0), (16, 11)):
        for x0 in (off, off + 16):
            shade = tone.uniform(0.90, 1.08)
            for x in range(x0, x0 + 16):
                a[row:row + 16, x % S, :3] *= shade
            a[row:row + 16, x0 % S, :3] *= 0.62
            a[row:row + 16, (x0 + 1) % S, :3] *= 1.10
        hline(a, row, 0.60)
        hline(a, row + 1, 1.12)
    damp = tx.wrap_blur(tone.normal(size=(S, S)), 3)
    wet = damp > np.quantile(damp, 0.80)
    a[wet, :3] = a[wet, :3] * 0.72 + np.array((62, 82, 56)) * 0.28
    return a


def first_aid(name='first_aid'):
    """White panel with a first-aid cabinet: a white cross on green."""
    a = st.panel_white()

    def sign(d, n):
        d.rounded_rectangle([n * 0.17, n * 0.17, n * 0.83, n * 0.83], n * 0.05, fill=(20, 98, 60, 255))
        d.rounded_rectangle([n * 0.20, n * 0.20, n * 0.80, n * 0.80], n * 0.04, fill=(36, 138, 88, 255))
        d.rectangle([n * 0.42, n * 0.28, n * 0.58, n * 0.72], fill=WHITE + (255,))
        d.rectangle([n * 0.28, n * 0.42, n * 0.72, n * 0.58], fill=WHITE + (255,))
    del name
    return over(a, supersampled(sign))


def lockers(name='locker_bank'):
    """Steel lockers side by side."""
    a = solid((122, 134, 140), name, 0.025, 0.012)
    for x0 in (0, 16):
        a[:, x0, :3] *= 0.58
        a[:, x0 + 1, :3] *= 1.14
        a[:, x0 + 15, :3] *= 0.80
        for y in (5, 8, 11):
            a[y, x0 + 5:x0 + 12, :3] *= 0.48
            a[y + 1, x0 + 5:x0 + 12, :3] *= 1.12
        a[17:21, x0 + 12, :3] = (62, 68, 72)
        a[17:20, x0 + 11, :3] = (178, 184, 186)
        a[23:26, x0 + 5:x0 + 11, :3] = (214, 210, 190)
        a[24, x0 + 6:x0 + 10, :3] = (90, 90, 84)
    hline(a, 0, 0.62)
    hline(a, 1, 1.12)
    hline(a, S - 1, 0.70)
    return a


def glass_edge():
    return tx.solid(GUNMETAL, 'pane_edge', 0.03, 0.015)
