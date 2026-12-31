"""Fifth batch: blocks for building ships, above all modern ones. extra_blocks.py says which vanilla block shows which."""

import numpy as np

from engine_blocks import RED, YELLOW, draw
from textures import HAZE_GRAY, S, frame, hline, metal, noise, rng, solid, vline

STEALTH, LAGGING, WHITE = (146, 156, 161), (214, 210, 196), (222, 226, 226)
GLYPHS = {c: rows.split() for c, rows in {
    '0': '111 101 101 101 111', '1': '010 110 010 010 111', '2': '111 001 111 100 111', '3': '111 001 111 001 111', '4': '101 101 111 001 001',
    '5': '111 100 111 001 111', '6': '111 100 111 101 111', '7': '111 001 001 010 010', '8': '111 101 111 101 111', '9': '111 101 111 001 111',
    '-': '000 000 111 000 000', 'L': '100 100 100 100 111', 'Q': '111 101 101 111 001', 'F': '111 100 110 100 100', 'R': '110 101 110 101 101'}.items()}


def text(a, words, x, y, colour):
    """Small 3 by 5 letters."""
    for ch in words:
        for r, row in enumerate(GLYPHS[ch]):
            for c, on in enumerate(row):
                if on == '1':
                    a[y + r, x + c, :3] = colour
        x += 4


# ---------------------------------------------------------------- paints and panels

def stealth_panel(name='stealth_gray'):
    """Flat, smooth superstructure of a stealth ship: one almost invisible seam and flush fasteners."""
    a = solid(STEALTH, name, 0.018, 0.008)
    hline(a, 0, 0.93)
    vline(a, 0, 0.93)
    hline(a, 1, 1.03)
    vline(a, 1, 1.03)
    for k in range(4, S, 8):
        a[2, k, :3] *= 0.90
        a[k, 2, :3] *= 0.90
    return a


def red_oxide(name='red_oxide'):
    a = solid((134, 62, 46), name, 0.06, 0.03)
    n = noise(name + 'brush', 0.0, 0.05).mean(0)
    a[:, :, :3] *= n[None, :, None]
    return a


def antifouling(name='antifouling'):
    a = solid((40, 88, 132), name, 0.04, 0.018)
    r = rng(name)
    for _ in range(7):
        x, y = r.integers(S, size=2)
        a[y % S, x % S, :3] *= 1.12
    return a


def rescue_orange(name='rescue_orange'):
    return solid((228, 98, 34), name, 0.03, 0.012)


def funnel_soot(name='funnel_soot'):
    a = solid((40, 41, 43), name, 0.16, 0.05)
    return a


def red_nonskid():
    import ship_textures as st
    a = st.nonskid('red_nonskid')
    level = a[:, :, :3].mean(2, keepdims=True)
    a[:, :, :3] = np.array((134, 52, 42)) * level / level.mean()
    return a


def rubber_mat(name='rubber_mat'):
    """Black deck matting with round studs."""
    a = solid((38, 40, 42), name, 0.03, 0.02)
    for y in range(4):
        for x in range(4):
            cx, cy = x * 8 + 3, y * 8 + 3
            a[cy - 1:cy + 3, cx - 1:cx + 3, :3] = (56, 59, 62)
            a[cy - 1, cx:cx + 2, :3] = (84, 88, 92)
            a[cy:cy + 2, cx - 1, :3] = (76, 80, 84)
            a[cy + 2, cx:cx + 2, :3] = (26, 27, 29)
            for yy, xx in ((-1, -1), (-1, 2), (2, -1), (2, 2)):
                a[cy + yy, cx + xx, :3] = (40, 42, 44)
    return a


# ---------------------------------------------------------------- weapons

def vls_top(name='vls_cells'):
    """Four launch cells to a block: lids with hinges and seals."""
    a = solid((92, 100, 104), name, 0.02, 0.012)
    for y in (0, 16):
        for x in (0, 16):
            a[y, x:x + 16, :3] *= 0.55
            a[y:y + 16, x, :3] *= 0.55
            a[y + 2:y + 14, x + 2:x + 14, :3] = np.array(HAZE_GRAY) * noise(f'{name}{x}{y}', 0.02, 0.012)[y + 2:y + 14, x + 2:x + 14, None]
            a[y + 2, x + 2:x + 14, :3] *= 1.18
            a[y + 2:y + 14, x + 2, :3] *= 1.12
            a[y + 13, x + 2:x + 14, :3] *= 0.7
            a[y + 2:y + 14, x + 13, :3] *= 0.76
            a[y + 1, x + 4:x + 7, :3] = (48, 52, 55)
            a[y + 1, x + 9:x + 12, :3] = (48, 52, 55)
            a[y + 7:y + 9, x + 5:x + 11, :3] *= 0.86
            a[y + 11, x + 11, :3] = (206, 60, 46)
    return a


def vls_side(name='vls_side'):
    a = metal((110, 118, 122), name, seams=False)
    for x in (0, 16):
        a[:, x, :3] *= 0.6
        a[:, x + 1, :3] *= 1.12
        a[4:28, x + 4:x + 13, :3] *= 0.88
        a[4, x + 4:x + 13, :3] *= 0.75
        a[27, x + 4:x + 13, :3] *= 1.18
    for y in (1, 30):
        a[y, 3::6, :3] = (188, 194, 196)
    return a


def canister_side(name='canister_side'):
    """Missile canister, stiffened by ribs."""
    a = solid((118, 128, 132), name, 0.025, 0.012)
    for k in (0, 10, 21):
        a[:, k:k + 2, :3] *= 1.18
        a[:, k + 2, :3] *= 0.66
        a[::6, k, :3] = (188, 194, 196)
    a[13:19, 13:20, :3] = (222, 184, 48)
    for i in range(7):
        a[13 + (i % 6), 13 + i, :3] = (30, 30, 32)
    return a


def canister_end(name='canister_end'):
    a = solid((92, 100, 104), name, 0.02, 0.012)
    frame(a, 0, 1.2, 0.65)

    def fn(p):
        p.box(3, 3, 29, 29, (58, 63, 66))
        p.box(4, 4, 28, 28, (196, 200, 196))
        p.line(4, 4, 28, 28, 0.8, (150, 154, 150))
        p.line(28, 4, 4, 28, 0.8, (150, 154, 150))
        p.disc(16, 16, 4, (150, 154, 150))
        p.disc(16, 16, 3.2, (196, 200, 196))
        for x in (5.6, 26.4):
            for y in (5.6, 26.4):
                p.disc(x, y, 0.8, (90, 94, 92))
        p.box(12, 24, 20, 26, RED)
    return draw(a, fn)


# ---------------------------------------------------------------- machinery and air

def louvers(name='louvers'):
    """Slanted intake louvres: deep shadow under each blade."""
    a = solid((60, 65, 69), name, 0.02, 0.01)
    for y in range(0, S, 5):
        for dy, k in enumerate((1.9, 1.75, 1.55, 0.72, 0.34)):
            if y + dy < S:
                a[y + dy, :, :3] *= k
    a[30:, :, :3] = (112, 120, 124)
    for x in (0, 15, 16, 31):
        a[:, x, :3] = (118, 127, 131) if x in (0, 16) else (76, 82, 86)
    return a


def louvers_end(name='louvers_end'):
    a = metal((112, 120, 124), name, seams=False)
    frame(a, 0, 1.18, 0.7)
    a[3::6, 2, :3] = a[3::6, 29, :3] = (190, 195, 198)
    return a


def duct_side(name='duct_side'):
    """Galvanised duct: creased in a cross so it does not drum, with a bolted flange at each end."""
    a = solid((170, 176, 178), name, 0.05, 0.02)
    for i in range(S):
        for j, k in ((i, 0.90), (S - 1 - i, 1.08)):
            a[i, j, :3] *= k
    for y in (0, 1, 30, 31):
        a[y, :, :3] = (128, 134, 137) if y in (0, 30) else (96, 102, 105)
    for y in (0, 30):
        a[y, 2::7, :3] = (214, 218, 220)
    vline(a, 0, 0.8)
    vline(a, 31, 0.8)
    return a


def duct_end(name='duct_end'):
    a = solid((150, 156, 159), name, 0.03, 0.015)
    frame(a, 0, 1.15, 0.7)
    a[4:28, 4:28, :3] = (22, 24, 26)
    for i in range(4):
        a[4 + i, 4 + i:28 - i, :3] = (70 - i * 14,) * 3
    for k in range(8, 28, 5):
        a[4:28, k, :3] = (104, 110, 113)
        a[k, 4:28, :3] = (104, 110, 113)
    a[2, 3::6, :3] = a[29, 3::6, :3] = (206, 210, 212)
    return a


def hull_frames(name='hull_frames'):
    """The inside of a hull: plating with deep frames up and down and stringers across."""
    a = solid((158, 164, 160), name, 0.03, 0.015)
    for y in (6, 17, 28):
        a[y, :, :3] *= 1.14
        a[y + 1, :, :3] *= 0.72
        a[y + 2, :, :3] *= 0.86
    for x in (3, 19):
        a[:, x:x + 5, :3] = np.array((184, 190, 186)) * noise(name + str(x), 0.03, 0.015)[:, x:x + 5, None]
        a[:, x, :3] *= 1.12
        a[:, x + 4, :3] *= 0.70
        a[:, x + 5, :3] *= 0.62
        a[:, x + 6, :3] *= 0.82
        for y in (10, 11, 22, 23):                                   # lightening holes
            a[y, x + 1:x + 4, :3] = (74, 80, 78)
    return a


def shutter(name='shutter'):
    """Roller shutter of a boat bay or hangar."""
    a = solid((150, 158, 162), name, 0.02, 0.01)
    for y in range(0, S, 4):
        for dy, k in enumerate((1.16, 1.03, 0.92, 0.62)):
            a[y + dy, :, :3] *= k
    return a


def shutter_end(name='shutter_end'):
    a = metal((112, 120, 124), name, seams=False)
    frame(a, 0, 1.18, 0.7)
    return a


def lagged_side(name='lagged_side'):
    """A big insulated pipe with steel bands, against a dark recess."""
    a = solid((52, 56, 60), name, 0.03, 0.02)
    x = np.arange(S)
    light = np.clip(1.16 - ((x - 11.5) / 13.5) ** 2 * 0.62, 0.3, 1.2)
    for i in range(3, 29):
        a[:, i, :3] = np.array(LAGGING) * light[i] * noise(name + 'l', 0.03, 0.02)[:, i, None]
    for y in (4, 20):
        a[y:y + 2, 3:29, :3] = np.array((150, 156, 160)) * light[3:29, None]
        a[y + 2, 3:29, :3] *= 0.66
    a[11:16, 12:20, :3] = (56, 132, 78)                            # contents label with a flow arrow
    for i in range(3):
        a[13, 13 + i * 2, :3] = (236, 240, 238)
    a[12:15, 17, :3] = a[13, 18, :3] = (236, 240, 238)
    return a


def lagged_end(name='lagged_end'):
    a = solid((52, 56, 60), name, 0.03, 0.02)

    def fn(p):
        p.disc(16, 16, 13, (170, 166, 152))
        p.disc(16, 16, 12.2, LAGGING)
        p.disc(16, 16, 8.4, (90, 96, 100))
        p.disc(16, 16, 7.6, (150, 156, 160))
        p.disc(16, 16, 6.4, (20, 22, 24))
        p.bolts(16, 16, 10.2, 8, (120, 124, 126), 0.8)
    return draw(a, fn)


# ---------------------------------------------------------------- inside

def passage(name='passage'):
    """Passageway: white above, blue below, a stripe and a grab rail between."""
    a = solid(WHITE, name, 0.02, 0.01)
    a[18:, :, :3] = np.array((74, 112, 146)) * noise(name + 'd', 0.025, 0.012)[18:, :, None]
    a[16:18, :, :3] = (34, 60, 88)
    a[11, :, :3] = (206, 210, 212)
    a[12, :, :3] = (152, 158, 162)
    a[13, :, :3] *= 0.80
    for x in (5, 21):
        a[11:15, x:x + 2, :3] = (132, 138, 142)
    a[30:, :, :3] = (44, 48, 52)
    vline(a, 0, 0.90)
    vline(a, 1, 1.03)
    return a


def passage_end(name='passage_end'):
    return solid((196, 201, 201), name, 0.02, 0.01)


def compartment_sign(name='compartment_sign'):
    """The yellow number every compartment has: deck, frame, side, use."""
    a = solid(WHITE, name, 0.02, 0.01)
    a[7:24, 4:28, :3] = (34, 36, 38)
    a[8:23, 5:27, :3] = (232, 190, 44)
    text(a, '3-64', 8, 10, (28, 28, 30))
    text(a, '0-L', 10, 16, (28, 28, 30))
    vline(a, 0, 0.90)
    vline(a, 1, 1.03)
    return a


def galley(name='galley'):
    """Stainless galley cupboards."""
    a = solid((184, 190, 192), name, 0.015, 0.006)
    a[:, :, :3] *= (1 + 0.03 * rng(name).normal(size=(S, 1)))[..., None]
    for x0, x1 in ((1, 15), (17, 31)):
        a[4, x0:x1, :3] *= 1.12
        a[27, x0:x1, :3] *= 0.72
        a[4:28, x0, :3] *= 1.10
        a[4:28, x1 - 1, :3] *= 0.72
        a[7, x0 + 3:x1 - 3, :3] = (110, 116, 119)
        a[8, x0 + 3:x1 - 3, :3] = (226, 230, 232)
    a[0:2, :, :3] *= 1.10
    a[2, :, :3] *= 0.70
    a[29:, :, :3] = (58, 63, 66)
    return a


def galley_top(name='galley_top'):
    a = solid((198, 203, 205), name, 0.015, 0.006)
    a[:, :, :3] *= (1 + 0.025 * rng(name).normal(size=(S, 1)))[..., None]
    frame(a, 0, 1.08, 0.80)
    return a


# ---------------------------------------------------------------- sensors

def array_tiles(name='array_tiles'):
    """Flat radar face: rows of small elements. Build it as large as you like."""
    a = solid((116, 124, 126), name, 0.02, 0.012)
    for y in range(0, S, 4):
        for x in range(0, S, 4):
            a[y + 1:y + 4, x + 1:x + 4, :3] *= 0.80
            a[y + 1, x + 1:x + 4, :3] *= 1.14
            a[y, x, :3] *= 0.86
    return a


def antenna_panel(name='antenna_panel'):
    """Flat aerials for jammers, radio and data links, set flush into a mast."""
    a = solid(STEALTH, name, 0.018, 0.008)
    for x0, y0, x1, y1, c in ((3, 3, 19, 14, (208, 212, 208)), (22, 3, 29, 14, (92, 100, 104)), (3, 18, 10, 29, (92, 100, 104)), (13, 18, 29, 29, (208, 212, 208))):
        a[y0 - 1:y1 + 1, x0 - 1:x1 + 1, :3] = (74, 81, 85)
        a[y0:y1, x0:x1, :3] = c
        a[y0, x0:x1, :3] = np.array(c) * 1.08
        a[y1 - 1, x0:x1, :3] = np.array(c) * 0.86
        for xx in (x0, x1 - 1):
            for yy in (y0, y1 - 1):
                a[yy, xx, :3] = np.array(c) * 0.6
    return a


# ---------------------------------------------------------------- the ship's side

def fender_side(name='fender_side'):
    """Black rubber fender held by chains."""
    a = solid((34, 35, 37), name, 0.05, 0.03)
    x = np.arange(S)
    a[:, :, :3] *= (0.72 + 0.62 * np.exp(-((x - 11) / 9.0) ** 2))[None, :, None]
    for y in range(0, S, 8):
        a[y, :, :3] *= 0.55
        a[y + 1, :, :3] *= 1.22
    for x0 in (4, 26):
        for y in range(0, S, 4):
            a[y:y + 3, x0:x0 + 2, :3] = (150, 140, 124)
            a[y + 1, x0:x0 + 2, :3] = (86, 78, 68)
    return a


def fender_end(name='fender_end'):
    a = solid((30, 31, 33), name, 0.05, 0.03)

    def fn(p):
        p.disc(16, 16, 15, (48, 50, 52))
        p.disc(16, 16, 13.4, (36, 37, 39))
        p.disc(16, 16, 7, (54, 56, 58))
        p.disc(16, 16, 5.6, (14, 15, 16))
        p.line(1, 16, 10.4, 16, 1.6, (140, 130, 114))
        p.line(21.6, 16, 31, 16, 1.6, (140, 130, 114))
    return draw(a, fn)


# ---------------------------------------------------------------- windows, doors, hatches

def gold_glass(name='gold_glass'):
    """Bridge window with the gold film that keeps radio waves out."""
    a = np.zeros((S, S, 4))
    a[:, :, :3] = (170, 128, 46)
    a[:, :, 3] = 128
    for i in range(8):
        a[4 + i, 20 - i:24 - i] = (246, 214, 132, 156)
        a[14 + i, 26 - i:28 - i] = (240, 206, 122, 146)
    a[0, :] = a[:, 0] = (70, 76, 80, 255)
    a[31, :] = a[:, 31] = (52, 57, 60, 255)
    return a


def frameless_glass(name='frameless_glass'):
    """Dark window band: no frame, so the glass runs on from block to block."""
    a = np.zeros((S, S, 4))
    a[:, :, :3] = (30, 52, 62)
    a[:, :, 3] = 150
    r = rng(name)
    a[:, :, 3] += r.uniform(-4, 4, (S, S))
    for i in range(S):
        for w in range(5):
            a[i, (40 - i + w) % S, :3] = (62, 96, 108)
            a[i, (56 - i + w) % S, :3] = (44, 72, 84)
    return a


def modern_door(part, name='modern_door'):
    """Watertight door worked by one long lever, with a round window."""
    a = solid(STEALTH, name + part, 0.025, 0.012)
    top = part == 'top'
    vline(a, 0, 0.62)
    vline(a, 1, 1.12)
    vline(a, S - 1, 0.62)
    vline(a, S - 2, 0.86)
    hline(a, 0 if top else S - 1, 0.62)

    def fn(p):
        if top:
            p.disc(15, 11, 5.4, (70, 76, 80))
            p.disc(15, 11, 4.4, (46, 84, 104))
            p.line(12.4, 12.8, 16.6, 8.6, 1.0, (120, 164, 182))
            p.bolts(15, 11, 4.9, 8, (190, 195, 198), 0.5)
            p.box(8, 21, 22, 26, (232, 190, 44))
            p.box(9, 22.2, 21, 23.2, (28, 28, 30))
            p.box(9, 24, 17, 25, (28, 28, 30))
            p.box(3, 28.4, 24.4, 30.4, (58, 63, 67))
        else:
            p.box(3, 1.2, 24.4, 3.2, (58, 63, 67))
            p.disc(24, 7, 3.0, (58, 63, 67))                          # the lever
            p.disc(24, 7, 1.8, (178, 184, 187))
            p.pipe([(24, 7), (24, 19)], 1.8, RED)
            p.box(4, 24, 26, 28, (104, 112, 116))
            for x in range(6, 26, 4):
                p.box(x, 25, x + 2, 27, (70, 76, 80))
        for y in (6, 24):                                            # hinges
            p.box(0.6, y - 2, 3.4, y + 2, (52, 57, 60))
    return draw(a, fn)


def blast_door(part, name='blast_door'):
    """Armoured door for magazines and bunkers."""
    a = metal((96, 103, 107), name + part, seams=False)
    top = part == 'top'
    for i in range(S):
        for x in (0, 1, 2, 29, 30, 31):
            a[i, x, :3] = YELLOW if ((i + x) // 4) % 2 == 0 else (30, 30, 32)

    def fn(p):
        p.box(4, 0 if not top else 2, 28, 32 if top else 30, (66, 72, 76))
        p.box(5, 0 if not top else 3, 27, 32 if top else 29, (124, 132, 136))
        for y in ((8, 24) if top else (8, 22)):                       # locking bars
            p.box(4, y - 2.6, 28, y + 2.6, (52, 57, 60))
            p.box(4, y - 1.8, 28, y + 1.8, (156, 163, 167))
            p.box(4, y - 1.8, 28, y - 0.9, (196, 202, 205))
            for x in (7, 25):
                p.disc(x, y, 1.1, (70, 76, 80))
        if top:
            p.box(13, 13, 19, 19, (34, 37, 40))
            p.box(14, 14, 18, 18, (70, 220, 120))
            p.box(14, 15.4, 18, 16.2, (34, 37, 40))
        else:
            p.valve(16, 15, 4.2, (170, 176, 180))
    return draw(a, fn)


def flush_hatch(name='flush_hatch'):
    """Deck hatch that lies flat, with sunken handles."""
    a = solid((82, 90, 94), name, 0.03, 0.015)
    frame(a, 0, 1.2, 0.6)
    frame(a, 2, 0.72, 1.14)

    def fn(p):
        for x, y in ((7, 7), (25, 7), (7, 25), (25, 25)):
            p.disc(x, y, 2.6, (46, 51, 54))
            p.box(x - 1.8, y - 0.6, x + 1.8, y + 0.6, (170, 176, 180))
        p.box(10, 13.6, 22, 18.4, (46, 51, 54))
        p.box(11.4, 15.2, 20.6, 16.8, (170, 176, 180))
        p.box(0, 10, 1.6, 14, (170, 176, 180))
        p.box(0, 18, 1.6, 22, (170, 176, 180))
    return draw(a, fn)


def cell_lid(name='cell_lid'):
    """One launch cell's armoured lid. Open it to show the tube."""
    a = solid((92, 100, 104), name, 0.02, 0.012)
    frame(a, 0, 1.2, 0.6)
    a[3:29, 3:29, :3] = np.array(HAZE_GRAY) * noise(name + 'l', 0.02, 0.012)[3:29, 3:29, None]
    a[3, 3:29, :3] *= 1.18
    a[3:29, 3, :3] *= 1.12
    a[28, 3:29, :3] *= 0.68
    a[3:29, 28, :3] *= 0.74
    a[1:3, 7:12, :3] = a[1:3, 20:25, :3] = (48, 52, 55)
    a[14:18, 9:23, :3] *= 0.86
    text(a, '07', 13, 21, (228, 232, 232))
    a[24:27, 24:27, :3] = (206, 60, 46)
    return a



TEXTURES = {
    'red_oxide': red_oxide, 'antifouling': antifouling, 'rescue_orange': rescue_orange, 'funnel_soot': funnel_soot, 'red_nonskid': red_nonskid, 'rubber_mat': rubber_mat,
    'vls_cells': vls_top, 'vls_side': vls_side, 'canister_side': canister_side, 'canister_end': canister_end,
    'louvers': louvers, 'louvers_end': louvers_end, 'duct_side': duct_side, 'duct_end': duct_end, 'hull_frames': hull_frames, 'hull_frames_end': lambda: solid((158, 164, 160), 'hull_frames_end', 0.03, 0.015),
    'roller_shutter': shutter, 'shutter_end': shutter_end, 'lagged_side': lagged_side, 'lagged_end': lagged_end, 'passage': passage, 'passage_end': passage_end,
    'compartment_sign': compartment_sign, 'galley': galley, 'galley_top': galley_top, 'array_tiles': array_tiles, 'antenna_panel': antenna_panel,
    'fender_side': fender_side, 'fender_end': fender_end,
}
