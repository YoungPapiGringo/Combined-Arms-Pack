"""Crew skins, shipping boxes and lockers: pictures that wrap round Minecraft's own entity shapes.

Crew skins are ordinary 64x64 player skins (wide arms). The plugin shows one on a mannequin with the
profile {texture: "combinedarms:entity/crew/<role>_<1-4>", model: "wide"}.
"""
import numpy as np

import textures as tx
from textures import noise, rng


def faces(u, v, w, h, d):
    """Where each side of a box sits in an entity texture, as (x, y, width, height)."""
    return {'top': (u + d, v, w, d), 'bottom': (u + d + w, v, w, d), 'right': (u, v + d, d, h), 'front': (u + d, v + d, w, h),
            'left': (u + d + w, v + d, d, h), 'back': (u + 2 * d + w, v + d, w, h)}


# Player skin layout: part -> (inner layer, outer layer), each (u, v, w, h, d).
BODY = {
    'head': ((0, 0, 8, 8, 8), (32, 0, 8, 8, 8)), 'body': ((16, 16, 8, 12, 4), (16, 32, 8, 12, 4)),
    'right_arm': ((40, 16, 4, 12, 4), (40, 32, 4, 12, 4)), 'left_arm': ((32, 48, 4, 12, 4), (48, 48, 4, 12, 4)),
    'right_leg': ((0, 16, 4, 12, 4), (0, 32, 4, 12, 4)), 'left_leg': ((16, 48, 4, 12, 4), (0, 48, 4, 12, 4)),
}
SIDES = ('right', 'front', 'left', 'back')

# (skin, hair, eyes, extra) for the four faces of every role.
PEOPLE = [
    ((232, 190, 158), (170, 122, 66), (70, 110, 150), 'short'),
    ((206, 158, 122), (74, 50, 34), (84, 66, 44), 'beard'),
    ((170, 120, 84), (34, 28, 26), (58, 40, 28), 'long'),
    ((112, 74, 52), (24, 20, 18), (44, 30, 22), 'short'),
]


class Skin:
    def __init__(self, name):
        self.a = np.zeros((64, 64, 4))
        self.r = rng(name)

    def fill(self, part, colour, layer=0, sides=None, rows=None, cols=None, grain=0.05):
        """Colours a part: all sides or some, all rows or a range counted from the top."""
        rects = faces(*BODY[part][layer])
        for side in sides or rects:
            x, y, w, h = rects[side]
            r0, r1 = rows if rows and side not in ('top', 'bottom') else (0, h)
            c0, c1 = cols if cols and side not in ('top', 'bottom') else (0, w)
            block = np.array(colour) * (1 + self.r.uniform(-grain, grain, (r1 - r0, c1 - c0)))[..., None]
            self.a[y + r0:y + r1, x + c0:x + c1, :3] = block
            self.a[y + r0:y + r1, x + c0:x + c1, 3] = 255

    def dots(self, part, side, points, colour, layer=0):
        x, y, _, _ = faces(*BODY[part][layer])[side]
        for px, py in points:
            self.a[y + py, x + px] = (*colour, 255)

    def limbs(self, kind, colour, layer=0, rows=None, sides=SIDES, grain=0.05):
        for lr in ('right', 'left'):
            self.fill(f'{lr}_{kind}', colour, layer, sides, rows, grain=grain)


def shade(c, k):
    return tuple(min(255, int(v * k)) for v in c)


def person(s, who):
    """Bare head, hands and face."""
    skin, hair, eyes, extra = who
    s.fill('head', skin, grain=0.03)
    s.fill('head', hair, sides=('top',))
    s.fill('head', hair, sides=SIDES, rows=(0, 2))
    s.fill('head', hair, sides=('back',), rows=(0, 6))
    for side in ('right', 'left'):
        s.fill('head', hair, sides=(side,), rows=(0, 3))
    if extra == 'long':
        s.fill('head', hair, sides=('back',), rows=(0, 8))
        for side in ('right', 'left'):
            s.fill('head', hair, sides=(side,), rows=(0, 7), cols=(0, 4) if side == 'right' else (4, 8))
    s.dots('head', 'front', [(1, 3), (2, 3), (5, 3), (6, 3)], shade(hair, 0.9))
    s.dots('head', 'front', [(1, 4), (6, 4)], (240, 240, 238))
    s.dots('head', 'front', [(2, 4), (5, 4)], eyes)
    s.dots('head', 'front', [(3, 5), (4, 5)], shade(skin, 0.86))
    s.dots('head', 'front', [(3, 6), (4, 6)], shade(skin, 0.72) if extra != 'long' else (176, 86, 80))
    if extra == 'beard':
        s.fill('head', shade(hair, 1.1), sides=('front',), rows=(7, 8))
        s.dots('head', 'front', [(1, 6), (6, 6), (2, 6), (5, 6), (0, 6), (7, 6), (0, 5), (7, 5)], shade(hair, 1.1))
    s.limbs('arm', skin, grain=0.03)
    for lr in ('right', 'left'):
        s.fill(f'{lr}_arm', skin, sides=('bottom', 'top'))


def clothes(s, top, trousers, boots=(32, 32, 34), sleeve=10, collar=None, belt=(38, 36, 34)):
    s.fill('body', top)
    s.limbs('arm', top, rows=(0, sleeve))
    for lr in ('right', 'left'):
        s.fill(f'{lr}_arm', top, sides=('top',))
        s.fill(f'{lr}_leg', trousers)
        s.fill(f'{lr}_leg', boots, sides=('bottom',))
    s.limbs('leg', boots, rows=(9, 12))
    if collar:
        s.dots('body', 'front', [(3, 0), (4, 0), (2, 0), (5, 0)], collar)
    if belt:
        s.fill('body', belt, sides=SIDES, rows=(10, 11))
        s.dots('body', 'front', [(3, 10), (4, 10)], (176, 150, 80))


def cap(s, colour, brim=None, rows=2):
    s.fill('head', colour, 1, ('top',))
    s.fill('head', colour, 1, SIDES, (0, rows))
    if brim:
        s.fill('head', brim, 1, ('front',), (rows, rows + 1))


def helmet(s, colour, rows=3, rim=True):
    s.fill('head', colour, 1, ('top',))
    s.fill('head', colour, 1, SIDES, (0, rows))
    s.fill('head', colour, 1, ('right', 'left', 'back'), (rows, rows + 1))
    if rim:
        s.fill('head', shade(colour, 0.75), 1, ('front',), (rows - 1, rows))


def headset(s, colour=(40, 42, 44)):
    for side, x in (('right', 3), ('left', 3)):
        s.fill('head', colour, 1, (side,), (3, 6), (x - 1, x + 2))


def goggles(s, lens=(60, 90, 104), strap=(40, 38, 36), row=1):
    s.fill('head', strap, 1, SIDES, (row, row + 1))
    s.dots('head', 'front', [(1, row), (2, row), (5, row), (6, row), (1, row + 1), (2, row + 1), (5, row + 1), (6, row + 1)], lens, 1)


def vest(s, colour, straps=None, rows=(1, 9)):
    s.fill('body', colour, 1, SIDES, rows)
    if straps:
        for y in range(rows[0] + 2, rows[1], 3):
            s.fill('body', straps, 1, ('front',), (y, y + 1))
        s.fill('body', straps, 1, ('front',), rows, (3, 5))


def camo(s, colours, parts=('body', 'right_arm', 'left_arm', 'right_leg', 'left_leg'), layer=0):
    """Scatters camouflage blotches over cloth already coloured."""
    for part in parts:
        for side, (x, y, w, h) in faces(*BODY[part][layer]).items():
            for _ in range(w * h // 5):
                px, py = int(s.r.integers(0, w)), int(s.r.integers(0, h))
                c = colours[int(s.r.integers(0, len(colours)))]
                for dx, dy in ((0, 0), (1, 0)):
                    qx, qy = x + min(px + dx, w - 1), y + py
                    if self_is_cloth(s.a[qy, qx]):
                        s.a[qy, qx, :3] = c


def self_is_cloth(pixel):
    """True for pixels that hold cloth: not empty, not boots (very dark)."""
    return pixel[3] > 0 and pixel[:3].sum() > 135


NAVY, KHAKI, OLIVE, TAN = (44, 54, 76), (190, 170, 128), (92, 96, 62), (176, 154, 116)
HAZE, LEATHER, STEEL = tx.HAZE_GRAY, (96, 62, 38), (92, 104, 112)


def sailor(s, w):
    person(s, w)
    clothes(s, NAVY, NAVY, collar=(230, 230, 228))
    cap(s, (30, 38, 58), (24, 30, 46))
    s.dots('head', 'front', [(3, 0), (4, 0)], (206, 176, 84), 1)
    s.dots('body', 'front', [(1, 3), (2, 3), (5, 3), (6, 3)], (206, 206, 200))


def officer(s, w):
    person(s, w)
    clothes(s, KHAKI, KHAKI, boots=(70, 48, 32), collar=(206, 176, 84), sleeve=6)
    cap(s, (232, 232, 226), (24, 24, 26))
    s.dots('head', 'front', [(3, 0), (4, 0), (3, 1), (4, 1)], (212, 176, 70), 1)
    s.dots('body', 'front', [(5, 3), (6, 3), (5, 4)], (170, 60, 50))


def gunner(s, w):
    person(s, w)
    clothes(s, (74, 88, 104), (74, 88, 104))
    camo(s, [(52, 64, 82), (104, 116, 126), (60, 74, 84)])
    vest(s, (62, 70, 78), (44, 50, 56))
    helmet(s, (84, 96, 106))
    headset(s)


def deck(jersey):
    def draw(s, w):
        person(s, w)
        clothes(s, jersey, NAVY, collar=shade(jersey, 0.8))
        vest(s, shade(jersey, 0.82), (220, 222, 216), rows=(1, 8))
        helmet(s, jersey, rows=2, rim=False)
        headset(s, (54, 56, 58))
        goggles(s, (150, 176, 182), row=0)
    return draw


def submariner(s, w):
    person(s, w)
    clothes(s, (46, 50, 56), (36, 42, 58))
    for y in range(1, 10, 2):
        s.fill('body', (40, 44, 50), sides=SIDES, rows=(y, y + 1))
    cap(s, (28, 30, 34), rows=3)


def engineer(s, w):
    person(s, w)
    clothes(s, (214, 212, 204), (58, 70, 96), sleeve=4)
    s.dots('body', 'front', [(2, 4), (3, 4), (3, 5), (5, 7), (6, 7), (1, 8)], (90, 84, 74))
    headset(s, (206, 70, 36))
    s.fill('head', (60, 60, 62), 1, ('top',), None)
    s.a[0:8, 40:43, 3] = 0
    s.a[0:8, 45:48, 3] = 0


def pilot(s, w):
    person(s, w)
    clothes(s, (88, 96, 72), (88, 96, 72), belt=None)
    vest(s, (62, 68, 54), (40, 42, 40))
    helmet(s, (196, 200, 200), rows=3, rim=False)
    headset(s, (168, 172, 172))
    s.fill('head', (30, 36, 44), 1, ('front',), (3, 5))
    s.fill('head', (54, 58, 58), 1, ('front',), (5, 8), (2, 6))
    s.dots('body', 'front', [(3, 1), (4, 1), (4, 2)], (70, 72, 72), 1)


def tanker(s, w):
    person(s, w)
    clothes(s, TAN, TAN, boots=(130, 104, 74))
    vest(s, (150, 130, 96), (110, 94, 66))
    helmet(s, (104, 106, 84), rows=3)
    headset(s)
    s.dots('head', 'front', [(1, 6), (2, 6), (0, 6)], (34, 34, 36), 1)


def soldier(s, w):
    person(s, w)
    clothes(s, (150, 138, 104), (150, 138, 104), boots=(136, 110, 80))
    camo(s, [(104, 102, 70), (120, 92, 62), (176, 164, 128), (82, 84, 58)])
    vest(s, (124, 114, 84), (96, 88, 62))
    helmet(s, (134, 126, 94))
    goggles(s, (50, 54, 56), (70, 66, 50), row=0)


def sailor_ww2(s, w):
    person(s, w)
    clothes(s, (126, 146, 170), (50, 62, 92), sleeve=6, collar=(228, 228, 224))
    cap(s, (240, 240, 236), rows=2)
    s.fill('head', (222, 222, 216), 1, SIDES, (1, 2))


def gunner_ww2(s, w):
    person(s, w)
    clothes(s, (126, 146, 170), (50, 62, 92))
    vest(s, (128, 132, 116), (92, 96, 84), rows=(0, 10))
    helmet(s, STEEL)
    headset(s)


def pilot_ww2(s, w):
    person(s, w)
    clothes(s, LEATHER, KHAKI, boots=(66, 44, 30), collar=(196, 172, 132))
    vest(s, (222, 182, 52), (150, 120, 36), rows=(0, 8))
    cap(s, (88, 58, 36), rows=3)
    headset(s, (70, 46, 30))
    goggles(s, (120, 160, 172), row=0)


def tanker_ww2(s, w):
    person(s, w)
    clothes(s, OLIVE, OLIVE, boots=(70, 48, 34))
    cap(s, (100, 70, 44), rows=3)
    headset(s, (62, 44, 30))
    goggles(s, (120, 150, 156), row=0)


def soldier_ww2(s, w):
    person(s, w)
    clothes(s, (112, 104, 72), (104, 98, 66), boots=(84, 58, 38), belt=(150, 138, 92))
    helmet(s, (78, 82, 50))
    s.fill('body', (150, 138, 92), 1, ('front', 'back'), (0, 9), (1, 2))
    s.fill('body', (150, 138, 92), 1, ('front', 'back'), (0, 9), (6, 7))


ROLES = {
    'sailor': ('Sailor (modern)', sailor), 'officer': ('Officer', officer), 'gunner': ('Gunner (modern)', gunner),
    'deck_yellow': ('Flight deck, yellow (directors)', deck((222, 188, 40))), 'deck_red': ('Flight deck, red (weapons)', deck((190, 44, 36))),
    'deck_green': ('Flight deck, green (maintenance)', deck((52, 132, 66))), 'deck_purple': ('Flight deck, purple (fuel)', deck((112, 62, 140))),
    'submariner': ('Submariner', submariner), 'engineer': ('Engineer', engineer), 'pilot': ('Pilot (modern)', pilot),
    'tanker': ('Tank crew (modern)', tanker), 'soldier': ('Soldier (modern)', soldier),
    'sailor_ww2': ('Sailor (WW2)', sailor_ww2), 'gunner_ww2': ('Gunner (WW2)', gunner_ww2), 'pilot_ww2': ('Pilot (WW2)', pilot_ww2),
    'tanker_ww2': ('Tank crew (WW2)', tanker_ww2), 'soldier_ww2': ('Soldier (WW2)', soldier_ww2),
}


def crew():
    """{file name: 64x64 picture} for every role and face."""
    out = {}
    for role, (_, draw) in ROLES.items():
        for i, who in enumerate(PEOPLE, 1):
            s = Skin(f'{role}{i}')
            draw(s, who)
            out[f'{role}_{i}'] = s.a
    return out


# ---------------------------------------------------------------- shipping boxes (shulker boxes) and lockers (copper chests)

def _paste(a, rect, tile, k):
    x, y, w, h = (v * k for v in rect)
    a[y:y + h, x:x + w] = tile[:h, :w]


def cargo_box(colour, name):
    """Shulker-box texture as a small shipping box, 128x128: corrugated sides, a framed lid and lock bars."""
    k = 2
    a = np.zeros((128, 128, 4))
    n = noise(name, 0.03, 0.015)

    def panel(w, h, ribs=True):
        t = np.zeros((h * k, w * k, 4))
        t[:, :, 3] = 255
        t[:, :, :3] = np.array(colour)
        t[:, :, :3] *= n[:h * k, :w * k, None]
        if ribs:
            for x in range(w * k):
                t[:, x, :3] *= (1.12, 1.0, 0.82, 0.74, 0.86, 1.0)[x % 6]
        return t

    lid, base = faces(0, 0, 16, 12, 16), faces(0, 28, 16, 8, 16)
    for name_, rect in lid.items():
        t = panel(rect[2], rect[3], ribs=name_ not in ('top', 'bottom'))
        t[:3, :, :3] = shade(colour, 0.62)
        t[-3:, :, :3] = shade(colour, 0.62)
        t[:, :3, :3] = shade(colour, 0.70)
        t[:, -3:, :3] = shade(colour, 0.70)
        if name_ == 'top':
            t[6:26, 6:26, :3] *= 0.90
            for q in (3, 28):
                t[q:q + 2, 3:29, :3] = shade(colour, 1.18)
        if name_ == 'front':
            for x in (9, 21):
                t[3:-3, x:x + 2, :3] = (176, 180, 182)
        if name_ == 'bottom':
            t[4:28, 4:28, 3] = 0
        _paste(a, rect, t, k)
    for name_, rect in base.items():
        if name_ == 'top':
            continue
        t = panel(rect[2], rect[3], ribs=name_ != 'bottom')
        t[-3:, :, :3] = shade(colour, 0.50)
        t[:, :3, :3] = shade(colour, 0.70)
        t[:, -3:, :3] = shade(colour, 0.70)
        _paste(a, rect, t, k)
    return a


CARGO_COLOURS = {
    'white': (214, 216, 214), 'light_gray': (152, 158, 160), 'gray': (92, 98, 102), 'black': (44, 46, 50), 'brown': (110, 80, 54),
    'red': (150, 52, 42), 'orange': (204, 108, 40), 'yellow': (214, 176, 52), 'lime': (122, 150, 58), 'green': (72, 90, 54),
    'cyan': (54, 118, 124), 'light_blue': (98, 146, 184), 'blue': (48, 76, 124), 'purple': (102, 70, 128), 'magenta': (150, 74, 122), 'pink': (196, 134, 146),
}


def locker(half=None, name='steel_locker'):
    """Copper-chest texture as a gray steel footlocker. half = None, 'left' or 'right' (double chests)."""
    a = np.zeros((128, 128, 4))
    k, wide = 2, 14 if half is None else 15
    colour = np.array((112, 122, 126))
    n = noise(name, 0.03, 0.015)
    for u, v, h in ((0, 0, 5), (0, 19, 10)):
        for side, rect in faces(u, v, wide, h, 14).items():
            w, hh = rect[2] * k, rect[3] * k
            t = np.zeros((hh, w, 4))
            t[:, :, 3] = 255
            t[:, :, :3] = colour * n[:hh, :w, None]
            t[:2, :, :3] *= 0.72
            t[-2:, :, :3] *= 0.72
            if half is None or side in ('right', 'left'):
                t[:, :2, :3] *= 0.80
                t[:, -2:, :3] *= 0.80
            if side in ('top', 'bottom'):
                t[8:-8, 6:-6, :3] *= 0.92
            elif h == 10:
                t[8:10, 5:-5, :3] *= 0.80
            _paste(a, rect, t, k)
    lock = faces(0, 0, 2 if half is None else 1, 4, 1)
    for rect in lock.values():
        x, y, w, h = (q * k for q in rect)
        a[y:y + h, x:x + w] = (196, 170, 84, 255)
    return a


