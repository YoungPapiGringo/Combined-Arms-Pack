"""Textures for the fifth batch of item models: cockpit and HUD, medical, hangar and yard gear."""
import math

import numpy as np

import field_textures as ft
import textures as tx
from textures import S, flat, frame, hline, metal, over, rng, solid, supersampled, vline

HUD_GREEN = (90, 255, 130)


def clear():
    return np.zeros((S, S, 4))


def hud(name='hud'):
    """Head-up display: green symbols floating on almost clear glass."""
    a = clear()
    a[:, :, :3] = (40, 120, 70)
    a[:, :, 3] = 26
    a[0, :], a[S - 1, :], a[:, 0], a[:, S - 1] = ((58, 64, 66, 255),) * 4
    g = HUD_GREEN + (255,)
    for x in range(6, 27, 4):                                    # heading tape
        a[3:5, x] = g
    a[6, 15:17] = g
    for y, half in ((11, 4), (16, 7), (21, 4)):                  # pitch ladder
        a[y, 16 - half - 2:14] = g
        a[y, 18:18 + half + 2] = g
        if y != 16:
            a[y + (1 if y < 16 else -1), 16 - half - 2] = g
            a[y + (1 if y < 16 else -1), 17 + half + 1] = g
    for y, x in ((14, 15), (14, 16), (15, 14), (15, 17), (16, 14), (16, 17), (17, 15), (17, 16), (16, 12), (16, 13), (16, 18), (16, 19), (13, 15), (13, 16)):
        a[y, x] = g                                              # flight-path marker
    for y in range(9, 24, 3):                                    # speed and height scales
        a[y, 3:5] = g
        a[y, 27:29] = g
    a[26, 4:9] = g
    a[28, 4:7] = g
    a[26, 23:28] = g
    a[28, 25:28] = g
    del name
    return a


def cockpit_panel(name='cockpit_panel'):
    """Glass cockpit: three green screens, a keypad and small dials."""
    a = metal((44, 49, 54), name, seams=False)
    frame(a, 0, 1.15, 0.75)
    r = rng(name)
    for x0, y0, w, h in ((2, 3, 9, 10), (21, 3, 9, 10), (11, 16, 10, 11)):
        a[y0 - 1:y0 + h + 1, x0 - 1:x0 + w + 1, :3] = (26, 29, 32)
        a[y0:y0 + h, x0:x0 + w, :3] = (12, 42, 26)
        for k in range(h // 2):
            a[y0 + 1 + k * 2, x0 + 1:x0 + 1 + int(r.integers(3, w - 1)), :3] = (70, 214, 110)
    a[17:26, 12:20, :3] = (10, 36, 24)                            # the lower one is a moving map
    for y in range(17, 26):
        a[y, 12 + int(3 + 2 * math.sin(y * 0.8)), :3] = (80, 220, 120)
    a[21:23, 15:17, :3] = (230, 240, 120)
    for y in range(4, 13, 3):                                    # keypad
        for x in range(12, 20, 3):
            a[y:y + 2, x:x + 2, :3] = (150, 156, 158)
    for x0 in (3, 23):
        for y0 in (17, 23):
            a[y0:y0 + 4, x0:x0 + 5, :3] = (18, 20, 22)
            a[y0 + 1, x0 + 2, :3] = (232, 232, 224)
            a[y0 + 2, x0 + 3, :3] = (232, 120, 60)
    a[28:30, 3:29:3, :3] = (212, 168, 60)
    return a


def tank_panel(name='tank_panel'):
    """Tank driver's panel: a sight screen, dials and switches on olive paint."""
    a = metal(tx.OLIVE_DRAB, name)
    a[4:15, 3:20, :3] = (30, 33, 30)
    a[5:14, 4:19, :3] = (16, 48, 30)
    a[9, 5:18, :3] = (70, 200, 110)
    a[6:13, 11, :3] = (70, 200, 110)
    a[11:14, 5:9, :3] = (44, 120, 70)
    for x0, y0 in ((22, 4), (22, 11), (4, 19), (12, 19), (20, 19)):
        a[y0:y0 + 6, x0:x0 + 6, :3] = (20, 22, 22)
        a[y0 + 1:y0 + 5, x0 + 1:x0 + 5, :3] = (206, 206, 196)
        a[y0 + 2, x0 + 2:x0 + 4, :3] = (190, 50, 40)
    for x in range(4, 28, 3):
        a[28, x, :3] = (222, 190, 70)
        a[27, x, :3] = (40, 44, 34)
    return a


def steel(name='steel'):
    """Brushed stainless steel."""
    a = solid((186, 192, 194), name, 0.015, 0.008)
    a[:, :, :3] *= (1 + 0.035 * rng(name + 'b').normal(size=(S, 1)))[..., None]
    return a


def mattress(name='mattress'):
    a = solid((226, 230, 230), name, 0.02, 0.012)
    for k in (0, 16):
        hline(a, k, 0.88)
        vline(a, k, 0.90)
    a[7::16, 7::16, :3] *= 0.80
    return a


def cloth(colour, name):
    a = solid(colour, name, 0.03, 0.02)
    x = np.arange(S)
    a[:, :, :3] *= (1 + 0.07 * np.sin((x + 0.5) / 8 * 2 * math.pi))[None, :, None]
    return a


def tire(name='tire'):
    a = solid((30, 31, 33), name, 0.04, 0.03)
    for k in range(0, S, 4):
        a[:, k, :3] *= 0.62
        a[k, :, :3] *= 0.80
    return a


def wheel(hub=(196, 170, 60)):
    """A tyre seen from the side."""
    dark = tuple(int(v * 0.85) for v in hub)

    def draw(d, n):
        c = n / 2
        for r, colour in ((0.49, (28, 29, 31)), (0.40, (40, 42, 44)), (0.31, hub), (0.26, dark), (0.12, (70, 72, 74)), (0.06, (150, 152, 152))):
            d.ellipse([c - n * r, c - n * r, c + n * r, c + n * r], fill=colour + (255,))
        for k in range(5):
            t = 2 * math.pi * k / 5
            x, y = c + n * 0.19 * math.cos(t), c + n * 0.19 * math.sin(t)
            d.ellipse([x - n * 0.025, y - n * 0.025, x + n * 0.025, y + n * 0.025], fill=(60, 56, 40, 255))
    return over(tire('wheel_edge'), supersampled(draw))              # rubber out to the corners, or the edges would be holes


def vitals(name='vitals'):
    """Patient monitor: heart trace, breathing and numbers."""
    a = solid((34, 38, 42), name, 0.02, 0.01)
    a[3:28, 2:30, :3] = (8, 14, 20)
    beat = [0, 0, 0, 0, -1, 0, 0, 3, -5, 2, 0, 0, -1, 0, 0]
    for i, x in enumerate(range(3, 22)):
        a[10 + beat[i % 15], x, :3] = (90, 240, 120)
        a[18 + int(round(1.6 * math.sin(i * 0.9))), x, :3] = (90, 200, 250)
        a[24 + int(round(1.0 * math.sin(i * 0.5))), x, :3] = (244, 214, 90)
    for y, c in ((7, (90, 240, 120)), (15, (90, 200, 250)), (22, (244, 214, 90))):
        a[y:y + 4, 24:26, :3] = c
        a[y:y + 4, 27:29, :3] = c
        a[y + 1:y + 3, 24, :3] = (8, 14, 20)
    return a


def medicine(name='medicine'):
    """Glass-fronted medicine cupboard."""
    a = solid((214, 220, 222), name, 0.015, 0.008)
    r = rng(name)
    for y0 in (3, 12, 21):
        a[y0:y0 + 8, 3:29, :3] = (150, 172, 180)
        a[y0 + 7, 3:29, :3] = (190, 196, 198)
        x = 4
        while x < 27:
            w, h = int(r.integers(2, 4)), int(r.integers(3, 7))
            c = [(236, 236, 232), (190, 110, 50), (70, 130, 190), (200, 60, 54), (90, 160, 100)][r.integers(5)]
            a[y0 + 7 - h:y0 + 7, x:x + w, :3] = c
            a[y0 + 7 - h, x:x + w, :3] = (240, 240, 240)
            x += w + 1
    vline(a, 15, 0.75)
    vline(a, 16, 1.12)
    frame(a, 0, 1.06, 0.82)
    return a


def drawers(colour, name, rows=5):
    """Tool chest or trolley drawers."""
    a = solid(colour, name, 0.02, 0.012)
    step = S // rows
    for i in range(rows):
        y = i * step
        hline(a, y, 0.62)
        hline(a, y + 1, 1.18)
        a[y + step // 2:y + step // 2 + 2, 7:25, :3] = (196, 200, 202)
        a[y + step // 2 + 1, 7:25, :3] = (120, 124, 126)
    vline(a, 0, 0.75)
    vline(a, S - 1, 0.75)
    return a


def landing_lens(name='landing_lens'):
    """The lights a carrier pilot flies down: an amber ball in line with green ones."""
    a = solid((26, 28, 30), name, 0.02, 0.01)

    def draw(d, n):
        u = n / S
        for x in (2, 6, 24, 28):
            d.ellipse([(x - 1.4) * u, 14.4 * u, (x + 1.4) * u, 17.2 * u], fill=(70, 230, 120, 255))
        for i, y in enumerate((3, 8.5, 14, 19.5, 25)):
            d.rectangle([11.5 * u, y * u, 20.5 * u, (y + 4.6) * u], fill=((255, 190, 60) if i == 2 else (60, 44, 24) if i < 4 else (90, 22, 20)) + (255,))
        for y in (5, 9, 22, 26):
            d.ellipse([(8 - 1) * u, (y - 1) * u, (8 + 1) * u, (y + 1) * u], fill=(170, 40, 34, 255))
            d.ellipse([(24 - 1) * u, (y - 1) * u, (24 + 1) * u, (y + 1) * u], fill=(170, 40, 34, 255))
    return over(a, supersampled(draw))


def scorched(name='scorched'):
    """Jet blast deflector: cooled steel panels, burnt in the middle."""
    a = solid((140, 146, 148), name, 0.04, 0.03)
    for k in range(0, S, 8):
        hline(a, k, 0.66)
        hline(a, k + 1, 1.10)
    vline(a, 0, 0.66)
    vline(a, 16, 0.72)
    yy, xx = np.mgrid[0:S, 0:S] - 15.5
    burn = np.clip(1.15 - np.hypot(xx / 14, yy / 13), 0, 1)
    a[:, :, :3] *= (1 - 0.62 * burn)[..., None]
    a[:, :, 0] += 14 * burn
    return a


def pallet_goods(name='pallet_goods'):
    """Boxes under a cargo net."""
    a = solid((168, 136, 92), name, 0.04, 0.025)
    for k in (0, 11, 21):
        hline(a, k, 0.66)
    for x, y0, y1 in ((10, 0, 11), (20, 11, 21), (8, 21, 32), (22, 21, 32)):
        a[y0:y1, x, :3] *= 0.66
    for i in range(S):
        for k in (0, 8, 16, 24):
            a[i, (i + k) % S, :3] = (70, 74, 60)
            a[i, (k - i) % S, :3] = (70, 74, 60)
    return a


def signal_flags(name='signal_flags'):
    a = clear()
    r = [((206, 40, 38), (240, 240, 236)), ((36, 74, 160), (240, 210, 60)), ((240, 210, 60), (30, 32, 34)), ((240, 240, 236), (36, 74, 160))]
    a[:, 0:2] = (190, 180, 150, 255)
    for i, (c1, c2) in enumerate(r):
        y = 1 + i * 8
        a[y:y + 6, 3:14] = c1 + (255,)
        if i == 0:
            a[y:y + 6, 9:14] = c2 + (255,)
        elif i == 1:
            a[y + 2:y + 4, 3:14] = c2 + (255,)
        elif i == 2:
            a[y + 1:y + 5, 7:10] = c2 + (255,)
        else:
            a[y, 3:14] = a[y + 5, 3:14] = c2 + (255,)
    return a


def fresnel(name='xray'):
    """An X-ray picture on its light box."""
    a = solid((226, 236, 240), name, 0.01, 0.005)
    a[3:29, 4:28, :3] = (26, 40, 56)
    for y in range(6, 24, 3):
        half = int(9 - abs(y - 13) * 0.35)
        a[y, 16 - half:16 + half, :3] = (176, 200, 214)
    a[5:27, 15:17, :3] = (206, 222, 230)
    return a


def dots(name='dots_part'):
    """Rows of round sonar elements."""
    a = solid((70, 76, 80), name, 0.03, 0.02)
    for y in range(4):
        for x in range(4):
            cx, cy = x * 8 + 4, y * 8 + 4
            a[cy - 3:cy + 3, cx - 3:cx + 3, :3] *= 1.28
            a[cy + 2, cx - 3:cx + 3, :3] *= 0.7
            for yy, xx in ((-3, -3), (-3, 2), (2, -3), (2, 2)):
                a[cy + yy, cx + xx, :3] = (52, 56, 60)
    return a


def rope(name='rope_part'):
    a = solid((178, 158, 116), name, 0.04, 0.03)
    yy, xx = np.mgrid[0:S, 0:S]
    a[:, :, :3] *= (1 + 0.16 * np.sin((yy * 2 + xx) / 8 * 2 * math.pi))[..., None]
    for k in range(0, S, 8):
        a[k, :, :3] *= 0.72
    return a


def dipoles():
    """Rows of short aerials."""
    a = solid((34, 44, 60), 'dipoles', 0.03, 0.02)
    for y in range(2, S, 5):
        a[y, 2:30, :3] = (176, 182, 184)
    return a


def planks(colour, name, step=8, nails=True):
    a = solid(colour, name, 0.06, 0.035)
    for y in range(0, S, step):
        hline(a, y, 0.62)
        hline(a, y + 1, 1.10)
        if nails:
            a[(y + step // 2) % S, (2, 29), :3] = (90, 84, 74)
    return a


def crate(colour, name, stencil=None):
    """A crate side: planks in a frame, braced corner to corner, with an optional stencil."""
    a = planks(colour, name, 5, False)
    for i in range(S):
        for w in range(3):
            a[i, min(S - 1, max(0, i + w - 1)), :3] = np.array(colour) * (1.12 if w == 0 else 1.0 if w == 1 else 0.78)
    for k in range(4):
        for sl in ((slice(k, k + 1), slice(None)), (slice(S - 1 - k, S - k), slice(None)), (slice(None), slice(k, k + 1)), (slice(None), slice(S - 1 - k, S - k))):
            a[sl][..., :3] = np.array(colour) * (1.16 if k == 0 else 0.70 if k == 3 else 1.04)
    if stencil:
        a[13:20, 8:24, :3] = np.array(colour) * 1.05
        for i in range(3):
            a[14 + i * 2, 9:23 - i * 3, :3] = stencil
    return a


def ribs(colour, name, step=4):
    """Corrugated container steel."""
    a = solid(colour, name, 0.03, 0.015)
    for x in range(0, S, step):
        for dx, k in enumerate((1.14, 1.0, 0.78, 0.90)[:step]):
            a[:, x + dx, :3] *= k
    a[0:2, :, :3] = np.array(colour) * 1.12
    a[30:, :, :3] = np.array(colour) * 0.70
    return a


def rings(colour, name):
    """Sawn ends of timber, or ends of bars."""
    a = solid(tuple(int(v * 0.35) for v in colour), name, 0.05, 0.03)
    yy, xx = np.mgrid[0:S, 0:S]
    d = np.hypot(xx % 8 - 3.5, yy % 8 - 3.5)
    for r, k in ((3.6, 0.8), (2.9, 1.0), (1.9, 0.84), (1.1, 1.0)):
        a[d < r, :3] = np.array(colour) * k
    return a


def sacks(name='sacks'):
    a = solid((196, 180, 142), name, 0.05, 0.03)
    for y in range(0, S, 8):
        off = 8 if (y // 8) % 2 else 0
        hline(a, y, 0.55)
        hline(a, y + 1, 1.10)
        hline(a, y + 7, 0.80)
        for x in (0, 16):
            a[y:y + 8, (x + off) % S, :3] *= 0.60
            a[y + 3:y + 5, (x + off + 5) % S:(x + off + 5) % S + 6, :3] = (92, 120, 84)
    return a


def cardboard(name='cardboard'):
    a = solid((186, 148, 100), name, 0.03, 0.02)
    for y in (0, 11, 22):
        hline(a, y, 0.60)
        hline(a, y + 1, 1.08)
    for y0, xs in ((0, (0, 16)), (11, (8, 24)), (22, (0, 16))):
        for x in xs:
            a[y0:y0 + 11, x, :3] *= 0.64
            a[y0 + 5:y0 + 7, x + 1:min(S, x + 15), :3] = (206, 182, 138)
    return a


def fruit(name='fruit'):
    a = planks((178, 140, 92), name, 11, False)
    r = rng(name)
    for y0 in (2, 13, 24):
        for x in range(1, 31, 3):
            c = [(226, 120, 40), (206, 50, 40), (120, 168, 60), (232, 196, 60)][int(r.integers(4))]
            a[y0:y0 + 3, x:x + 3, :3] = c
            a[y0, x + 1, :3] = np.array(c) * 1.18
            a[y0 + 2, x:x + 3, :3] = np.array(c) * 0.74
    return a


def signboard(back, fore, words, name):
    """A sign with small letters."""
    import ship_blocks
    a = solid(back, name, 0.015, 0.01)
    frame(a, 0, 0.6, 0.6)
    a[1, 1:31, :3] = a[30, 1:31, :3] = fore
    a[1:31, 1, :3] = a[1:31, 30, :3] = fore
    for i, line in enumerate(words):
        wide = len(line) * 8 - 2
        big = np.zeros((5, len(line) * 4, 1))
        for k, ch in enumerate(line):
            for y, row in enumerate(ship_blocks.GLYPHS[ch]):
                for x, on in enumerate(row):
                    big[y, k * 4 + x] = on == '1'
        big = big.repeat(2, 0).repeat(2, 1)[:, :wide]
        y0 = 16 - len(words) * 6 + i * 12 + 1
        x0 = (S - wide) // 2
        mask = big[..., 0] > 0
        a[y0:y0 + 10, x0:x0 + wide, :3][mask] = fore
    return a


def windsock(name='windsock'):
    a = solid((232, 110, 40), name, 0.03, 0.02)
    for x in (8, 24):
        a[:, x:x + 8, :3] = (236, 236, 230)
    return a


def sea_chart(name='sea_chart'):
    a = solid((214, 208, 184), name, 0.02, 0.01)
    yy, xx = np.mgrid[0:S, 0:S]
    sea = yy + 6 * np.sin(xx / 5.0) > 14
    a[sea, :3] = (120, 164, 186)
    for k in range(0, S, 6):
        a[k, :, :3] *= 0.92
        a[:, k, :3] *= 0.92
    for x, y in ((6, 24), (12, 21), (18, 24), (24, 20)):
        a[y:y + 2, x:x + 2, :3] = (190, 40, 36)
    return a


def ops_screen(name='ops_screen'):
    a = solid((10, 20, 30), name, 0.02, 0.01)
    frame(a, 0, 2.6, 2.0)
    r = rng(name)
    for y in range(3, 29, 5):
        a[y, 3:29, :3] = (24, 60, 74)
    for x in range(4, 28, 6):
        a[3:29, x, :3] = (24, 60, 74)
    for _ in range(9):
        x, y = int(r.integers(4, 27)), int(r.integers(4, 27))
        a[y:y + 2, x:x + 2, :3] = [(90, 230, 140), (240, 90, 70), (110, 190, 250)][int(r.integers(3))]
    a[22:28, 18:28, :3] = (20, 46, 62)
    for i in range(3):
        a[23 + i * 2, 19:27 - i, :3] = (180, 220, 230)
    return a


def rope_dark():
    a = rope('cable_black')
    a[:, :, :3] *= 0.28
    return a


def webbing(colour, name):
    """Woven seat straps: broad bands up and down, crossed by others, with dark gaps between them."""
    a = solid(tuple(int(v * 0.42) for v in colour), name, 0.04, 0.03)
    y, x = np.mgrid[0:S, 0:S]
    up, across = x % 8 < 6, y % 8 < 5
    over_up = (x // 8 + y // 8) % 2 == 0
    base = np.array(colour, float)
    for mask, shade in ((up & ~(across & ~over_up), 1.0), (across & ~(up & over_up), 0.9)):
        a[mask, :3] = base * shade
    a[:, :, :3] *= np.where(up & (x % 8 == 0) | up & (x % 8 == 5), 0.82, 1.0)[..., None]
    a[:, :, :3] *= (1 + 0.05 * rng(name + 'w').normal(size=(S, S)))[..., None]
    return a


def ramp_deck(name='ramp_deck'):
    """The floor of a cargo ramp: grey metal, black grip strips, and rings to tie cargo to."""
    a = metal((142, 148, 150), name, seams=False)
    for x0 in (3, 11, 19, 27):
        a[:, x0:x0 + 3, :3] = (44, 46, 48)
        a[::3, x0:x0 + 3, :3] = (62, 64, 66)
    for y0 in (6, 22):
        for x0 in (7, 23):
            a[y0:y0 + 4, x0:x0 + 4, :3] = (84, 88, 90)
            a[y0 + 1:y0 + 3, x0 + 1:x0 + 3, :3] = (28, 30, 32)
            a[y0, x0 + 1:x0 + 3, :3] = (214, 178, 60)
    return a


def frames(colour, name):
    """The inside of an aircraft skin: frames and stringers with round holes to save weight."""
    a = metal(tuple(int(v * 0.8) for v in colour), name, seams=False)
    for k in (0, 16):
        a[:, k:k + 4, :3] = colour
        a[:, k + 4, :3] *= 0.7
        a[k:k + 3, :, :3] = tuple(int(v * 0.94) for v in colour)
        a[k + 3, :, :3] *= 0.7
        for y in (7, 23):
            a[y:y + 3, k + 1:k + 3, :3] = tuple(int(v * 0.45) for v in colour)
    return a


TEXTURES = {
    'web_red': lambda: webbing((190, 46, 40), 'web_red'),
    'web_olive': lambda: webbing((104, 108, 66), 'web_olive'),
    'web_tan': lambda: webbing((176, 152, 112), 'web_tan'),
    'ramp_deck': ramp_deck,
    'frames_white': lambda: frames((206, 210, 204), 'frames_white'),
    'frames_green': lambda: frames((132, 146, 84), 'frames_green'),
    'cushion_blue': lambda: cloth((58, 78, 108), 'cushion_blue'),
    'cushion_gray': lambda: cloth((112, 120, 126), 'cushion_gray'),
    'cushion_black': lambda: cloth((44, 46, 50), 'cushion_black'),
    'crate_wood': lambda: crate((168, 132, 86), 'crate_wood', (70, 54, 36)),
    'crate_green': lambda: crate((92, 98, 58), 'crate_green', (214, 206, 150)),
    'crate_red': lambda: crate((92, 98, 58), 'crate_red', (206, 70, 50)),
    'pallet_wood': lambda: planks((176, 142, 96), 'pallet_wood', 8),
    'barrel_wood': lambda: planks((134, 92, 56), 'barrel_wood', 4, False),
    'cardboard': cardboard,
    'sacks': sacks,
    'fruit': fruit,
    'timber': lambda: planks((196, 158, 108), 'timber', 4, False),
    'timber_end': lambda: rings((206, 170, 120), 'timber_end'),
    'pipe_end': lambda: rings((150, 156, 160), 'pipe_end'),
    'ribs_white': lambda: ribs((220, 224, 224), 'ribs_white'),
    'ribs_blue': lambda: ribs((44, 88, 138), 'ribs_blue'),
    'ribs_red': lambda: ribs((158, 50, 40), 'ribs_red'),
    'ribs_green': lambda: ribs((58, 104, 76), 'ribs_green'),
    'ribs_olive': lambda: ribs((86, 92, 56), 'ribs_olive'),
    'blue_metal': lambda: metal((48, 96, 150), 'm_blue_metal', seams=False),
    'white_metal': lambda: metal((226, 230, 230), 'm_white_metal', seams=False),
    'orange_metal': lambda: metal((224, 112, 36), 'm_orange_metal', seams=False),
    'green_metal': lambda: metal((56, 116, 78), 'm_green_metal', seams=False),
    'tarp_blue': lambda: cloth((52, 96, 146), 'tarp_blue'),
    'cable_black': lambda: rope_dark(),
    'sign_runway': lambda: signboard((190, 40, 34), (240, 240, 236), ('09-', '27'), 'sign_runway'),
    'sign_taxi': lambda: signboard((236, 190, 40), (26, 26, 28), ('R4',), 'sign_taxi'),
    'sign_stop': lambda: signboard((240, 240, 236), (190, 34, 30), ('50',), 'sign_stop'),
    'windsock': windsock,
    'sea_chart': sea_chart,
    'ops_screen': ops_screen,
    'lamp_white': lambda: flat((250, 252, 255), 'm_lamp_white', 0.01, 0.005),
    'lamp_blue': lambda: flat((70, 130, 250), 'm_lamp_blue', 0.02, 0.01),
    'lamp_amber': lambda: flat((255, 176, 50), 'm_lamp_amber', 0.02, 0.01),
    'chrome': lambda: flat((206, 210, 212), 'm_chrome', 0.03, 0.02),
    'green_lamp': lambda: flat((90, 240, 140), 'm_green_lamp', 0.02, 0.01),
    'red_lamp': lambda: flat((240, 60, 50), 'm_red_lamp', 0.02, 0.01),
    'concrete_part': lambda: solid((150, 150, 144), 'm_concrete', 0.05, 0.035),
    'dipoles': dipoles,
    'dots_part': dots,
    'rope': rope,
    'hud': hud,
    'cockpit_panel': cockpit_panel,
    'tank_panel': tank_panel,
    'steel': steel,
    'mattress': mattress,
    'green_cloth': lambda: cloth((86, 142, 126), 'green_cloth'),
    'blue_cloth': lambda: cloth((92, 128, 168), 'blue_cloth'),
    'canvas': lambda: cloth((122, 116, 78), 'canvas_part'),
    'leather': lambda: cloth((62, 58, 54), 'leather'),
    'tire': tire,
    'wheel_side': wheel,
    'wheel_olive': lambda: wheel((84, 88, 56)),
    'wheel_gray': lambda: wheel((120, 128, 132)),
    'hazard_part': lambda: tx.hazard('hazard_part'),
    'wood': lambda: ft.dock_planks('m_wood'),
    'lattice_part': lambda: ft.lattice('m_lattice'),
    'vitals': vitals,
    'medicine': medicine,
    'drawers_red': lambda: drawers((176, 40, 34), 'drawers_red'),
    'drawers_white': lambda: drawers((216, 222, 224), 'drawers_white', 4),
    'landing_lens': landing_lens,
    'scorched': scorched,
    'pallet_goods': pallet_goods,
    'signal_flags': signal_flags,
    'xray': fresnel,
    'first_aid_part': lambda: __import__('plating').first_aid(),
    'screen': lambda: tx.console('side', 'm_screen'),
    'glass_blue': lambda: flat((96, 140, 164), 'm_glass_blue', 0.02, 0.01),
    'fan_part': lambda: tx.fan('m_fan'),
    'yellow_metal': lambda: metal((214, 172, 44), 'm_yellow_metal'),
    'red_metal': lambda: metal((170, 38, 32), 'm_red_metal'),
    'lamp_warm': lambda: flat((255, 240, 200), 'm_lamp_warm'),
}
