"""Procedural 32x32 textures for the Combined Arms pack.

Every texture is drawn by code, so the pack can be regenerated, recoloured or rescaled in one place.
Nothing here is copied from another pack.
"""
import math

import numpy as np
from PIL import Image, ImageDraw

S = 32  # texture size

# Naval paint colours (approximate real schemes).
HAZE_GRAY = (127, 138, 142)      # US Navy haze gray (5-H), modern ships
DECK_GRAY = (75, 83, 85)         # US Navy deck gray (20-B)
NAVY_BLUE = (47, 60, 79)         # WW2 navy blue (5-N, Measure 21)
LIGHT_GRAY = (168, 173, 175)     # light gray (5-L / Royal Navy light grey)
HULL_RED = (122, 42, 34)         # anti-fouling red, below the waterline
BOOT_BLACK = (30, 32, 34)        # black boot-top and dark hulls
OLIVE_DRAB = (75, 83, 32)        # army olive drab, tanks and vehicles
GUNMETAL = (58, 63, 68)
STEEL = (110, 116, 120)
BRASS = (176, 141, 60)
TEAK = (156, 116, 70)
CAULK = (42, 32, 24)
HAZARD_YELLOW = (226, 182, 22)
WHITE = (232, 234, 235)


def rng(name):
    """A random generator seeded from the texture's name, so every run draws the same textures."""
    seed = 0
    for ch in name:
        seed = (seed * 131 + ord(ch)) % (2 ** 32)
    return np.random.default_rng(seed)


def wrap_blur(a, passes=2):
    for _ in range(passes):
        a = (a + np.roll(a, 1, 0) + np.roll(a, -1, 0) + np.roll(a, 1, 1) + np.roll(a, -1, 1)) / 5.0
    return a


def noise(name, coarse=0.035, fine=0.015):
    """Tileable multiplicative noise around 1.0."""
    r = rng(name)
    low = wrap_blur(r.uniform(-1, 1, (S, S)), 4)
    low = low / (np.abs(low).max() + 1e-9)
    hi = r.uniform(-1, 1, (S, S))
    return 1.0 + coarse * low + fine * hi


def solid(colour, name, coarse=0.035, fine=0.015):
    n = noise(name, coarse, fine)
    a = np.zeros((S, S, 4), dtype=np.float64)
    for i in range(3):
        a[:, :, i] = colour[i] * n
    a[:, :, 3] = 255
    return a


def to_image(a):
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGBA')


def shade(a, mask, factor):
    a[mask, :3] *= factor
    return a


def rivet(a, x, y):
    x %= S
    y %= S
    a[y, x, :3] *= 1.25
    a[(y + 1) % S, (x + 1) % S, :3] *= 0.7


def hline(a, y, factor, x0=0, x1=S):
    a[y % S, x0:x1, :3] *= factor


def vline(a, x, factor, y0=0, y1=S):
    a[y0:y1, x % S, :3] *= factor


def frame(a, inset, factor_light=1.12, factor_dark=0.78, width=1):
    """A raised rim: light on top/left, dark on bottom/right."""
    for w in range(width):
        i = inset + w
        a[i, i:S - i, :3] *= factor_light
        a[i:S - i, i, :3] *= factor_light
        a[S - 1 - i, i:S - i, :3] *= factor_dark
        a[i:S - i, S - 1 - i, :3] *= factor_dark


def supersampled(draw_fn, background=(0, 0, 0, 0), k=4):
    """Draws at k times the size and scales down, for clean shapes (insignia, round parts)."""
    big = Image.new('RGBA', (S * k, S * k), background)
    draw_fn(ImageDraw.Draw(big), S * k)
    return big.resize((S, S), Image.LANCZOS)


def over(base, top):
    """Composites an RGBA image over a float array."""
    b = to_image(base)
    b.alpha_composite(top)
    return np.asarray(b).astype(np.float64)


# ---------------------------------------------------------------- materials (vanilla retextures)

def paint(colour, name):
    """Smooth ship paint with a faint, even texture."""
    return solid(colour, name, coarse=0.03, fine=0.012)


def deck_plate(name='deck_plate'):
    """Anti-slip steel deck plate: raised diagonal lozenges in pairs."""
    a = solid(STEEL, name, 0.04, 0.02)
    for by in range(0, S, 8):
        for bx in range(0, S, 8):
            # two short raised bars, one each way, the classic tread pattern
            flip = ((bx // 8) + (by // 8)) % 2
            for t in range(3):
                if flip:
                    x, y = bx + 2 + t, by + 2 + t
                else:
                    x, y = bx + 4 - t, by + 2 + t
                a[y % S, x % S, :3] *= 1.22
                a[(y + 1) % S, (x + 1) % S, :3] *= 0.72
    return a


def hull_plate(name='hull_plate'):
    """Riveted steel plate: a seam round the edge with rivets along it."""
    a = solid(HAZE_GRAY, name, 0.04, 0.018)
    hline(a, 0, 0.72)
    vline(a, 0, 0.72)
    for i in range(2, S, 5):
        rivet(a, i, 2)
        rivet(a, 2, i)
    # a slight hollow in the middle of the plate, as welded plating has
    yy, xx = np.mgrid[0:S, 0:S]
    d = ((xx - S / 2) ** 2 + (yy - S / 2) ** 2) / (S * S / 4)
    a[:, :, :3] *= (0.97 + 0.03 * np.clip(d, 0, 1))[..., None]
    return a


def vent(name='vent'):
    """Ventilation grille: dark slots in a frame."""
    a = solid(DECK_GRAY, name, 0.03, 0.015)
    frame(a, 1, 1.15, 0.75)
    for y in range(5, S - 4, 3):
        a[y, 4:S - 4, :3] *= 0.35
        a[y + 1, 4:S - 4, :3] *= 1.15
    return a


def hatch(name='hatch'):
    """Watertight deck hatch (iron trapdoor): rim, dogs and a handle wheel."""
    a = solid(HAZE_GRAY, name, 0.035, 0.015)
    frame(a, 0, 1.15, 0.7, 2)
    frame(a, 4, 0.8, 1.15)
    for (x, y) in [(2, 15), (29, 15), (15, 2), (15, 29)]:  # dogs
        a[y:y + 2, x - 1:x + 2, :3] = np.array(GUNMETAL) * 1.0
    def wheel(d, n):
        c = n / 2
        rr = n * 0.18
        d.ellipse([c - rr, c - rr, c + rr, c + rr], outline=(40, 44, 48, 255), width=n // 24)
        d.line([c - rr, c, c + rr, c], fill=(40, 44, 48, 255), width=n // 32)
        d.line([c, c - rr, c, c + rr], fill=(40, 44, 48, 255), width=n // 32)
    return over(a, supersampled(wheel))


def watertight_door(part, name='watertight_door'):
    """Iron door as a watertight door: rounded panel, frame and lever dogs. part = 'top' or 'bottom'."""
    a = solid(HAZE_GRAY, name + part, 0.035, 0.015)
    vline(a, 0, 0.7)
    vline(a, S - 1, 0.7)
    if part == 'top':
        hline(a, 0, 0.7)
        hline(a, 1, 1.12, 1, S - 1)
        levers = [8, 24]
    else:
        hline(a, S - 1, 0.7)
        levers = [8, 24]
    for y in levers:
        a[y, S - 7:S - 3, :3] = GUNMETAL
        a[y + 1, S - 7:S - 3, :3] = np.array(GUNMETAL) * 0.7
        a[y - 1:y + 2, S - 4, :3] = np.array(GUNMETAL) * 0.8
    if part == 'top':
        # a small round view port
        def port(d, n):
            c, rr = n * 0.45, n * 0.11
            d.ellipse([c - rr, n * 0.32 - rr, c + rr, n * 0.32 + rr], fill=(70, 90, 100, 255),
                      outline=(40, 44, 48, 255), width=n // 32)
        return over(a, supersampled(port))
    return a


def grating(name='grating'):
    """Deck grating (copper grate): see-through square mesh."""
    a = solid(STEEL, name, 0.03, 0.015)
    for y in range(S):
        for x in range(S):
            if (x % 4 != 0) and (y % 4 != 0):
                a[y, x, 3] = 0
            elif x % 4 == 0 and y % 4 == 0:
                a[y, x, :3] *= 1.2
    return a


def console(part, name='console'):
    """Control console (target block). part = 'side' or 'top'."""
    a = solid((52, 58, 64), name + part, 0.025, 0.012)
    frame(a, 0, 1.2, 0.7)
    if part == 'side':
        # two screens and a row of buttons
        for (x0, x1) in [(3, 14), (18, 29)]:
            a[4:14, x0:x1, :3] = (20, 60, 52)
            a[5:13, x0 + 1:x1 - 1, :3] = (30, 110, 90)
            a[8, x0 + 2:x1 - 2, :3] = (90, 200, 160)
            a[11, x0 + 2:x0 + 6, :3] = (90, 200, 160)
        colours = [(200, 40, 40), (230, 180, 40), (60, 170, 70), (60, 120, 210)]
        for i, x in enumerate(range(4, 28, 4)):
            a[19:21, x:x + 2, :3] = colours[i % 4]
        a[24:28, 4:28, :3] *= 0.6
    else:
        for y in range(4, 28, 4):
            for x in range(4, 28, 4):
                a[y:y + 2, x:x + 2, :3] = (34, 38, 42)
                a[y, x, :3] = (120, 126, 130)
    return a


def cabinet(part, name='cabinet'):
    """Electrical cabinet (dried kelp block). part = 'side', 'top' or 'bottom'."""
    a = solid((96, 104, 100), name + part, 0.03, 0.012)
    frame(a, 0, 1.15, 0.72)
    if part == 'side':
        vline(a, 16, 0.65, 2, S - 2)
        for x in (13, 19):
            a[14:18, x, :3] = (40, 42, 44)
        # warning label
        a[5:10, 4:12, :3] = HAZARD_YELLOW
        a[6:9, 7:9, :3] = (30, 30, 30)
        for y in range(22, 28, 2):
            a[y, 4:12, :3] *= 0.6
            a[y, 20:28, :3] *= 0.6
    return a


def light(name='light'):
    """Light fitting (sea lantern): a caged lamp."""
    a = solid((70, 76, 80), name, 0.02, 0.01)
    def lamp(d, n):
        d.rounded_rectangle([n * 0.12, n * 0.22, n * 0.88, n * 0.78], radius=n // 8,
                            fill=(255, 244, 205, 255), outline=(200, 190, 150, 255), width=n // 32)
    a = over(a, supersampled(lamp))
    for x in (8, 16, 24):
        a[7:25, x, :3] *= 0.55  # cage bars
    return a


def hazard(name='hazard'):
    """Yellow and black diagonal hazard stripes (honeycomb block). Tiles seamlessly."""
    a = np.zeros((S, S, 4))
    n = noise(name, 0.02, 0.01)
    for y in range(S):
        for x in range(S):
            c = HAZARD_YELLOW if ((x + y) // 8) % 2 == 0 else (28, 28, 28)
            a[y, x, :3] = np.array(c) * n[y, x]
    a[:, :, 3] = 255
    return a


def porthole(name='porthole'):
    """Porthole (chiseled polished blackstone): a round window with a brass ring and bolts."""
    a = hull_plate(name)
    def port(d, n):
        c, r1, r2 = n / 2, n * 0.36, n * 0.28
        d.ellipse([c - r1, c - r1, c + r1, c + r1], fill=BRASS + (255,))
        d.ellipse([c - r2, c - r2, c + r2, c + r2], fill=(46, 70, 84, 255))
        d.ellipse([c - r2 * 0.6, c - r2 * 0.9, c - r2 * 0.1, c - r2 * 0.4], fill=(120, 150, 165, 255))
        for k in range(8):
            t = k * math.pi / 4
            bx, by = c + (r1 + r2) / 2 * math.cos(t), c + (r1 + r2) / 2 * math.sin(t)
            d.ellipse([bx - n * 0.025, by - n * 0.025, bx + n * 0.025, by + n * 0.025], fill=(90, 70, 30, 255))
    return over(a, supersampled(port))


def bridge_glass(name='bridge_glass'):
    """Bridge window glass (tinted glass): dark, slightly see-through, with a thin frame."""
    a = np.zeros((S, S, 4))
    a[:, :, :3] = (40, 62, 72)
    a[:, :, 3] = 150
    a[0, :, :] = (60, 66, 70, 255)
    a[:, 0, :] = (60, 66, 70, 255)
    for i in range(6):  # a reflection streak
        a[4 + i, 20 - i:23 - i, :3] = (110, 140, 150)
        a[4 + i, 20 - i:23 - i, 3] = 170
    return a


def teak(name='teak'):
    """Teak deck planks (mangrove planks): six planks per block, dark caulking, staggered joints."""
    r = rng(name)
    a = solid(TEAK, name, 0.03, 0.025)
    edges = [0, 5, 11, 16, 21, 27]              # plank boundaries (caulk lines) across the block
    for i, x0 in enumerate(edges):
        x1 = edges[i + 1] if i + 1 < len(edges) else S
        tone = 1 + r.uniform(-0.07, 0.07)        # each plank a slightly different shade
        a[:, x0:x1, :3] *= tone
        for x in range(x0 + 1, x1):              # fine grain running along the plank
            a[:, x, :3] *= 1 + 0.035 * math.sin(x * 2.3 + i)
        a[:, x0, :3] = CAULK
        joint = (i * 13 + 7) % S                 # butt joint, staggered plank to plank
        a[joint, x0 + 1:x1, :3] = np.array(CAULK) * 1.2
    return a


def insignia(kind):
    """WW2 national insignia on glazed terracotta. Original drawings of the standard shapes."""
    if kind == 'us_star':
        def f(d, n):
            c = n / 2
            d.rectangle([0, n * 0.38, n, n * 0.62], fill=(30, 50, 110, 255))
            d.rectangle([0, n * 0.43, n, n * 0.57], fill=WHITE + (255,))
            d.rectangle([0, n * 0.47, n, n * 0.53], fill=(190, 30, 40, 255))
            d.ellipse([c - n * 0.33, c - n * 0.33, c + n * 0.33, c + n * 0.33], fill=(30, 50, 110, 255))
            d.polygon(star(c, c, n * 0.30, n * 0.12), fill=WHITE + (255,))
        bg = (150, 155, 150)
    elif kind == 'red_star':
        def f(d, n):
            c = n / 2
            d.polygon(star(c, c * 1.04, n * 0.46, n * 0.19), fill=(250, 250, 250, 255))
            d.polygon(star(c, c * 1.04, n * 0.40, n * 0.16), fill=(200, 20, 25, 255))
        bg = (120, 125, 110)
    elif kind == 'roundel':
        def f(d, n):
            c = n / 2
            for r, col in [(0.46, (230, 190, 30)), (0.40, (30, 45, 120)), (0.27, WHITE), (0.14, (200, 30, 35))]:
                d.ellipse([c - n * r, c - n * r, c + n * r, c + n * r], fill=tuple(col) + (255,))
        bg = (110, 120, 95)
    elif kind == 'cross':
        def f(d, n):
            c = n / 2
            w, t = n * 0.44, n * 0.14
            d.rectangle([c - w, c - t * 1.9, c + w, c + t * 1.9], fill=WHITE + (255,))
            d.rectangle([c - t * 1.9, c - w, c + t * 1.9, c + w], fill=WHITE + (255,))
            d.rectangle([c - w + n * 0.06, c - t, c + w - n * 0.06, c + t], fill=(20, 20, 20, 255))
            d.rectangle([c - t, c - w + n * 0.06, c + t, c + w - n * 0.06], fill=(20, 20, 20, 255))
        bg = (110, 115, 120)
    elif kind == 'hinomaru':
        def f(d, n):
            c = n / 2
            d.ellipse([c - n * 0.42, c - n * 0.42, c + n * 0.42, c + n * 0.42], fill=WHITE + (255,))
            d.ellipse([c - n * 0.36, c - n * 0.36, c + n * 0.36, c + n * 0.36], fill=(190, 20, 30, 255))
        bg = (95, 110, 85)
    else:
        raise ValueError(kind)
    a = solid(bg, 'insignia' + kind, 0.025, 0.01)
    return over(a, supersampled(f))


def star(cx, cy, r_out, r_in, points=5):
    pts = []
    for k in range(points * 2):
        r = r_out if k % 2 == 0 else r_in
        t = -math.pi / 2 + k * math.pi / points
        pts.append((cx + r * math.cos(t), cy + r * math.sin(t)))
    return pts


# ---------------------------------------------------------------- textures for models

def metal(colour, name, seams=True):
    a = solid(colour, name, 0.04, 0.02)
    if seams:
        hline(a, 0, 0.8)
        vline(a, 0, 0.8)
        for i in range(3, S, 7):
            rivet(a, i, 2)
    return a


def barrel(name='barrel'):
    """Gun barrel: dark metal with lengthwise shading, so it reads as round."""
    a = solid(GUNMETAL, name, 0.03, 0.015)
    for x in range(S):
        a[:, x, :3] *= 0.8 + 0.35 * math.sin(math.pi * (x + 0.5) / S)
    return a


def bore(name='bore'):
    """Muzzle end: a dark hole in a ring."""
    a = barrel(name)
    def hole(d, n):
        c = n / 2
        d.ellipse([c - n * 0.3, c - n * 0.3, c + n * 0.3, c + n * 0.3], fill=(10, 10, 12, 255))
    return over(a, supersampled(hole))


def wheel_texture():
    """Ship's wheel: wooden rim and spokes on transparency."""
    def f(d, n):
        c = n / 2
        wood, dark = (120, 78, 40, 255), (80, 50, 25, 255)
        for k in range(8):
            t = k * math.pi / 4
            d.line([c, c, c + n * 0.48 * math.cos(t), c + n * 0.48 * math.sin(t)], fill=wood, width=n // 14)
        d.ellipse([c - n * 0.36, c - n * 0.36, c + n * 0.36, c + n * 0.36], outline=wood, width=n // 10)
        d.ellipse([c - n * 0.09, c - n * 0.09, c + n * 0.09, c + n * 0.09], fill=BRASS + (255,), outline=dark)
    return np.asarray(supersampled(f)).astype(np.float64)


def instruments(name='instruments'):
    """Instrument panel with round dials (cockpit)."""
    a = solid((40, 42, 44), name, 0.02, 0.01)
    def dials(d, n):
        for (x, y) in [(0.25, 0.3), (0.5, 0.3), (0.75, 0.3), (0.35, 0.68), (0.65, 0.68)]:
            r = n * 0.1
            d.ellipse([x * n - r, y * n - r, x * n + r, y * n + r], fill=(15, 15, 15, 255), outline=(150, 150, 150, 255), width=n // 48)
            d.line([x * n, y * n, x * n + r * 0.7, y * n - r * 0.4], fill=(240, 240, 240, 255), width=n // 48)
    return over(a, supersampled(dials))


def fan(name='fan'):
    """Jet intake: fan blades in a ring."""
    a = solid((60, 64, 68), name, 0.02, 0.01)
    def blades(d, n):
        c = n / 2
        d.ellipse([c - n * 0.46, c - n * 0.46, c + n * 0.46, c + n * 0.46], fill=(25, 27, 30, 255))
        for k in range(12):
            t = k * math.pi / 6
            d.line([c, c, c + n * 0.42 * math.cos(t), c + n * 0.42 * math.sin(t)], fill=(150, 155, 160, 255), width=n // 20)
        d.ellipse([c - n * 0.1, c - n * 0.1, c + n * 0.1, c + n * 0.1], fill=(200, 200, 205, 255))
    return over(a, supersampled(blades))


def reactor_window(name='reactor_window'):
    a = metal((150, 155, 150), name)
    def core(d, n):
        d.rounded_rectangle([n * 0.25, n * 0.2, n * 0.75, n * 0.8], radius=n // 10, fill=(60, 200, 230, 255), outline=(30, 40, 45, 255), width=n // 24)
        d.rectangle([n * 0.35, n * 0.3, n * 0.65, n * 0.7], fill=(170, 245, 255, 255))
    a = over(a, supersampled(core))
    a[S - 5:, :, :3] = np.where(((np.arange(S) // 4) % 2 == 0)[None, :, None], HAZARD_YELLOW, (28, 28, 28))
    return a


def band(colour, band_colour, name, at=(12, 18)):
    a = metal(colour, name, seams=False)
    a[:, at[0]:at[1], :3] = np.array(band_colour) * noise(name + 'b')[:, at[0]:at[1], None]
    return a


def grip(name='grip'):
    """Rubber grip: near-black with ridges."""
    a = solid((34, 34, 36), name, 0.02, 0.02)
    for y in range(0, S, 3):
        hline(a, y, 0.6)
    return a


def flat(colour, name, coarse=0.02, fine=0.01):
    return solid(colour, name, coarse, fine)


def periscope(name='periscope'):
    a = solid((30, 44, 54), name, 0.02, 0.01)
    frame(a, 0, 1.3, 0.8, 2)
    for i in range(5):
        a[6 + i, 10 + i:13 + i, :3] = (110, 150, 170)
    return a


def firebox(name='firebox'):
    """Boiler front: riveted plate with a firebox door and a glowing slit."""
    a = hull_plate(name)
    a[9:27, 7:25, :3] = np.array(GUNMETAL) * noise(name + 'd')[9:27, 7:25, None]
    frame_sub = a[9:27, 7:25]
    frame_sub[0, :, :3] *= 1.2
    frame_sub[:, 0, :3] *= 1.2
    frame_sub[-1, :, :3] *= 0.7
    frame_sub[:, -1, :3] *= 0.7
    a[13:15, 10:22, :3] = (255, 150, 40)   # glow through the draught slot
    a[14, 11:21, :3] = (255, 220, 120)
    a[19:21, 20:24, :3] = BRASS            # handle
    # pressure gauge
    def gauge(d, n):
        c = (n * 0.5, n * 0.14)
        r = n * 0.08
        d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=(235, 235, 225, 255), outline=BRASS + (255,), width=n // 48)
        d.line([c[0], c[1], c[0] + r * 0.6, c[1] - r * 0.3], fill=(180, 20, 20, 255), width=n // 64)
    return over(a, supersampled(gauge))


def pipe(name='pipe'):
    a = solid((150, 96, 60), name, 0.04, 0.02)   # copper-coloured steam pipe
    for y in range(S):
        a[y, :, :3] *= 0.75 + 0.35 * math.sin(math.pi * (y + 0.5) / S)
    for x in range(0, S, 16):
        vline(a, x, 0.6)
        vline(a, x + 1, 1.25)
    return a


def grille(colour, name='grille'):
    a = solid(colour, name, 0.03, 0.015)
    frame(a, 1, 1.15, 0.75)
    for x in range(5, S - 4, 3):
        a[4:S - 4, x, :3] *= 0.35
    return a


def cylinder(name='cylinder'):
    """Air-cooled cylinder: dark metal with cooling fins."""
    a = solid((70, 72, 74), name, 0.03, 0.015)
    for y in range(0, S, 2):
        hline(a, y, 0.55)
    return a


def exhaust(name='exhaust'):
    a = solid((50, 50, 52), name, 0.03, 0.02)
    def ring(d, n):
        c = n / 2
        d.ellipse([c - n * 0.44, c - n * 0.44, c + n * 0.44, c + n * 0.44], fill=(70, 66, 62, 255))
        d.ellipse([c - n * 0.32, c - n * 0.32, c + n * 0.32, c + n * 0.32], fill=(14, 12, 12, 255))
        d.ellipse([c - n * 0.12, c - n * 0.12, c + n * 0.12, c + n * 0.12], fill=(60, 55, 50, 255))
    return over(a, supersampled(ring))


def blast_bag(name='blast_bag'):
    """Canvas blast bag at the root of a WW2 barrel."""
    a = solid((206, 200, 178), name, 0.06, 0.03)
    for y in range(0, S, 5):
        hline(a, y, 0.82)
        hline(a, y + 1, 1.06)
    return a


def jacket(name='jacket'):
    """Perforated cooling jacket of an aircraft machine gun."""
    a = barrel(name)
    for y in range(2, S, 6):
        for x in range(4, S, 8):
            a[y:y + 3, x:x + 2, :3] = (12, 12, 14)
    return a
