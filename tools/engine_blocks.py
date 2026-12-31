"""The engine blocks: pictures for every side, and the parts that stand out from the cube.

Side pictures are drawn with the engine's front on the left; the other side is mirrored, and tops have the front at the
top edge. Everything stays outside the cube, because the vanilla blocks hide the faces next to them.
"""
import math

import numpy as np

import textures as tx
from models import Model
from textures import S, metal, over, solid, supersampled

STEEL, DARK, BLACK = (150, 155, 158), (52, 56, 60), (24, 26, 28)
COPPER, BRASS, RED, YELLOW = (188, 112, 66), (196, 156, 66), (184, 40, 34), (222, 180, 40)
HOT, GREEN, CREAM = (232, 126, 40), (84, 108, 92), (206, 204, 188)


class Pen:
    """PIL drawing in texture pixels."""
    def __init__(self, d, n):
        self.d, self.k = d, n / S

    def _p(self, *v):
        return [x * self.k for x in v]

    def box(self, x0, y0, x1, y1, c):
        self.d.rectangle(self._p(x0, y0, x1, y1), fill=tuple(c) + (255,))

    def disc(self, x, y, r, c):
        self.d.ellipse(self._p(x - r, y - r, x + r, y + r), fill=tuple(c) + (255,))

    def line(self, x0, y0, x1, y1, w, c):
        self.d.line(self._p(x0, y0, x1, y1), fill=tuple(c) + (255,), width=max(1, round(w * self.k)))

    def pipe(self, points, w, c):
        """A round pipe: dark edge, colour, highlight."""
        for (a, b), (e, f) in zip(points, points[1:]):
            self.line(a, b, e, f, w + 1, [v * 0.45 for v in c] and tuple(int(v * 0.45) for v in c))
        for x, y in points[1:-1]:
            self.disc(x, y, (w + 1) / 2, tuple(int(v * 0.45) for v in c))
        for (a, b), (e, f) in zip(points, points[1:]):
            self.line(a, b, e, f, w, c)
        for x, y in points[1:-1]:
            self.disc(x, y, w / 2, c)
        light = tuple(min(255, int(v * 1.35)) for v in c)
        for (a, b), (e, f) in zip(points, points[1:]):
            self.line(a - w * 0.2, b - w * 0.2, e - w * 0.2, f - w * 0.2, w * 0.3, light)

    def gauge(self, x, y, r=2.6, needle=0.8):
        self.disc(x, y, r, BRASS)
        self.disc(x, y, r - 0.7, (236, 236, 226))
        self.line(x, y, x + (r - 1) * math.cos(needle), y - (r - 1) * math.sin(needle), 0.6, (190, 30, 26))

    def bolts(self, x, y, r, count, c=(190, 194, 196), size=0.55, turn=0.0):
        for i in range(count):
            t = turn + 2 * math.pi * i / count
            self.disc(x + r * math.cos(t), y + r * math.sin(t), size, c)

    def valve(self, x, y, r=2.4, c=RED):
        self.disc(x, y, r, tuple(int(v * 0.6) for v in c))
        self.disc(x, y, r - 0.4, c)
        self.disc(x, y, r - 1.0, (40, 42, 44))
        self.line(x - r + 0.5, y, x + r - 0.5, y, 0.7, c)
        self.line(x, y - r + 0.5, x, y + r - 0.5, 0.7, c)


def draw(base, fn):
    return over(base, supersampled(lambda d, n: fn(Pen(d, n)), k=8))


# ---------------------------------------------------------------- steam boiler

def boiler_front():
    a = metal((92, 98, 102), 'boiler_front', seams=False)
    tx.frame(a, 0, 1.2, 0.65)

    def fn(p):
        p.pipe([(2, 3), (30, 3)], 2.2, STEEL)
        p.gauge(8, 7.6)
        p.gauge(16, 7.2, 3.2, 1.9)
        p.gauge(24, 7.6, needle=2.4)
        for x in (3, 17.5):                                       # two furnace doors
            p.box(x, 13, x + 11.5, 26, (30, 32, 34))
            p.box(x + 0.7, 13.7, x + 10.8, 25.3, (72, 77, 80))
            p.disc(x + 5.75, 18, 3.2, (28, 28, 28))
            p.disc(x + 5.75, 18, 2.4, HOT)
            p.disc(x + 5.75, 18, 1.3, (255, 216, 120))
            p.box(x + 2, 22.4, x + 9.5, 23.6, (40, 42, 44))
            for i in range(3):
                p.box(x + 2 + i * 2.8, 22.6, x + 3.6 + i * 2.8, 23.4, HOT)
            p.box(x - 0.7, 15, x + 0.6, 17, STEEL)
            p.box(x - 0.7, 22, x + 0.6, 24, STEEL)
            p.box(x + 9.4, 18.5, x + 10.6, 21, BRASS)
        p.pipe([(16, 12), (16, 31)], 1.6, COPPER)
        p.valve(16, 28.6)
        for x in (4, 9, 23, 28):
            p.disc(x, 29, 0.8, (30, 32, 34))
    return draw(a, fn)


def boiler_side():
    a = solid((176, 172, 156), 'boiler_side', 0.05, 0.025)          # lagging, held by steel bands
    for y in (6, 16, 25):
        a[y:y + 2, :, :3] = (112, 116, 118)
        a[y + 2, :, :3] *= 0.7
    for x in range(3, S, 7):
        for y in (6, 16, 25):
            a[y, x, :3] = (190, 194, 196)

    def fn(p):
        p.pipe([(27, 0), (27, 12), (21, 12), (21, 32)], 2.2, COPPER)
        p.valve(27, 7, 2.8)
        p.box(4, 9, 9, 22, (66, 70, 74))                           # water gauge glass
        p.box(5.6, 10, 7.4, 21, (210, 226, 230))
        p.box(5.6, 15, 7.4, 21, (70, 140, 190))
        p.disc(6.5, 9.4, 1.2, BRASS)
        p.disc(6.5, 21.6, 1.2, BRASS)
        p.box(11, 27.5, 18, 31.5, (60, 64, 68))
        for k in range(3):
            p.box(12, 28.2 + k, 17, 28.6 + k, (22, 24, 26))
    out = draw(a, fn)
    tx.frame(out, 0, 1.1, 0.75)
    return out


def boiler_top():
    a = metal((96, 101, 105), 'boiler_top', seams=False)
    tx.frame(a, 0, 1.2, 0.65)

    def fn(p):
        p.disc(16, 16, 12, (66, 70, 74))
        p.disc(16, 16, 11, (120, 125, 128))
        p.bolts(16, 16, 9.7, 16)
        p.disc(16, 16, 7.6, (80, 85, 88))
        p.disc(16, 16, 6.8, (132, 137, 140))
        for x in (4, 28):
            for y in (4, 28):
                p.disc(x, y, 1.6, (54, 58, 62))
    return draw(a, fn)


# ---------------------------------------------------------------- marine diesel

def diesel_side():
    a = metal(GREEN, 'diesel_side', seams=False)

    def fn(p):
        p.box(0, 0, 32, 2.4, (54, 58, 62))
        p.pipe([(0, 4.4), (32, 4.4)], 1.6, COPPER)                 # fuel rail
        for i in range(4):                                         # crankcase doors, injectors and pumps
            x = 4 + i * 8
            p.box(x - 1.4, 2, x + 1.4, 9, (120, 126, 130))
            p.box(x - 0.6, 1, x + 0.6, 11, (190, 195, 198))
            p.line(x, 9, x + 2.6, 12, 0.7, (200, 205, 208))
            p.box(x - 3.4, 12, x + 3.4, 21, (46, 62, 52))
            p.box(x - 2.9, 12.5, x + 2.9, 20.5, (104, 130, 112))
            p.disc(x, 16.5, 1.7, (60, 78, 66))
            p.disc(x, 16.5, 1.0, (142, 166, 150))
            for bx, by in ((-2.3, 13.1), (2.3, 13.1), (-2.3, 19.9), (2.3, 19.9)):
                p.disc(x + bx, by, 0.55, (206, 210, 210))
        p.pipe([(0, 23.6), (32, 23.6)], 1.8, STEEL)
        p.box(0, 26, 32, 32, (56, 74, 63))
        for i in range(4):
            p.disc(4 + i * 8, 29, 1.0, (24, 28, 26))
        p.gauge(12, 28.8, 2.0, 1.2)
        p.gauge(20, 28.8, 2.0, 2.2)
    return draw(a, fn)


def diesel_front():
    a = metal(GREEN, 'diesel_front', seams=False)
    tx.frame(a, 0, 1.15, 0.7)

    def fn(p):
        p.line(9, 8, 23, 8, 2, BLACK)                              # belts
        p.line(9, 8, 11, 22, 1.4, BLACK)
        p.line(23, 8, 21, 22, 1.4, BLACK)
        p.disc(16, 21, 8.6, (40, 44, 46))                          # flywheel
        p.disc(16, 21, 7.8, (138, 143, 146))
        p.disc(16, 21, 5.6, (84, 89, 92))
        for k in range(6):
            t = k * math.pi / 3
            p.disc(16 + 4 * math.cos(t), 21 + 4 * math.sin(t), 1.0, (32, 35, 37))
        p.disc(16, 21, 2.2, (176, 180, 182))
        p.disc(16, 21, 1.0, (50, 54, 57))
        for x in (9, 23):
            p.disc(x, 8, 3.4, (40, 44, 46))
            p.disc(x, 8, 2.7, (150, 155, 158))
            p.disc(x, 8, 1.0, (50, 54, 57))
        p.box(13, 4, 19, 10.4, (34, 38, 40))
        p.gauge(16, 7.2, 2.4)
        p.pipe([(3, 2), (3, 30)], 1.6, COPPER)
        p.pipe([(29, 2), (29, 30)], 1.6, STEEL)
        for x, y in ((6, 29.4), (26, 29.4), (6, 14), (26, 14)):
            p.disc(x, y, 0.7, (206, 210, 210))
    return draw(a, fn)


def diesel_top():
    a = metal((70, 90, 78), 'diesel_top', seams=False)

    def fn(p):
        for i in range(4):                                         # rocker covers across, exhaust ports to the right
            y = 1 + i * 8
            p.box(2, y, 17, y + 6, (34, 46, 40))
            p.box(2.6, y + 0.6, 16.4, y + 5.4, (112, 138, 120))
            p.disc(6, y + 3, 1.0, (206, 210, 210))
            p.disc(13, y + 3, 1.0, (206, 210, 210))
            p.pipe([(17, y + 3), (24, y + 3)], 2.2, (120, 92, 76))
        p.box(23, 0, 30, 32, (74, 62, 56))
        p.box(24, 0, 29, 32, (128, 104, 90))
        p.line(25.4, 0, 25.4, 32, 0.9, (172, 144, 126))
    return draw(a, fn)


# ---------------------------------------------------------------- gas turbine and jet

def intake(blades, name, vane=(168, 174, 178), casing=(120, 126, 130)):
    """Looking into an engine: rim, stator vanes, twisted blades and the spinner with its white spiral."""
    a = metal(casing, name, seams=False)

    def fn(p):
        p.disc(16, 16, 15.6, (70, 75, 79))
        p.disc(16, 16, 14.8, (196, 201, 204))
        p.disc(16, 16, 13.6, (22, 24, 27))
        for k in range(blades):
            t = 2 * math.pi * k / blades
            for step in range(9):
                r0, r1 = 3.4 + step * 1.12, 4.7 + step * 1.12
                bend = t + step * 0.055
                shade = 0.62 + 0.05 * step
                p.line(16 + r0 * math.cos(bend), 16 + r0 * math.sin(bend), 16 + r1 * math.cos(bend + 0.05), 16 + r1 * math.sin(bend + 0.05), 1.15, tuple(int(v * shade) for v in vane))
        p.disc(16, 16, 4.2, (40, 43, 46))
        p.disc(16, 16, 3.6, (112, 117, 121))
        for i in range(14):
            t = i * 0.5
            p.disc(16 + i * 0.2 * math.cos(t), 16 + i * 0.2 * math.sin(t), 0.42, (238, 240, 240))
    return draw(a, fn)


def nozzle(name, flaps=16, glow=False):
    """The hot end: petals, a ring of flame holders and the tail cone."""
    a = metal((86, 82, 80), name, seams=False)

    def fn(p):
        p.disc(16, 16, 15.6, (44, 42, 42))
        for k in range(flaps):
            t0 = 2 * math.pi * k / flaps
            c = (134, 124, 116) if k % 2 else (104, 96, 92)
            for step in range(6):
                t = t0 + (step - 2.5) * (2 * math.pi / flaps / 6)
                p.line(16 + 10.6 * math.cos(t), 16 + 10.6 * math.sin(t), 16 + 15 * math.cos(t), 16 + 15 * math.sin(t), 1.2, c)
            p.line(16 + 10.6 * math.cos(t0), 16 + 10.6 * math.sin(t0), 16 + 15 * math.cos(t0), 16 + 15 * math.sin(t0), 0.5, (52, 48, 46))
        p.disc(16, 16, 10.6, (30, 26, 25))
        p.disc(16, 16, 9.6, (62, 40, 32) if not glow else (150, 70, 30))
        p.disc(16, 16, 8.0, (24, 20, 20) if not glow else (226, 122, 44))
        p.disc(16, 16, 6.8, (74, 58, 50))
        p.disc(16, 16, 5.6, (20, 17, 17) if not glow else (240, 160, 70))
        for k in range(8):
            t = k * math.pi / 4
            p.line(16, 16, 16 + 9 * math.cos(t), 16 + 9 * math.sin(t), 0.7, (96, 82, 74))
        p.disc(16, 16, 3.2, (112, 102, 96))
        p.disc(15.4, 15.4, 1.6, (150, 140, 132))
    return draw(a, fn)


def turbine_side():
    a = metal((166, 171, 174), 'turbine_side', seams=False)
    for x in range(2, 13, 2):                                      # compressor casing with its split rings
        a[:, x, :3] *= 0.72
        a[:, x + 1, :3] *= 1.08
    a[:, 21:28, :3] = (138, 112, 92)                               # the hot section is stained by heat
    a[:, 28:, :3] = (110, 96, 92)
    a[:, 24, :3] = (112, 100, 124)

    def fn(p):
        for x in (0.6, 13.6, 20.6, 27.6):                          # bolted flanges
            p.box(x - 0.9, 0, x + 0.9, 32, (88, 93, 97))
            for y in range(1, 32, 4):
                p.disc(x, y + 0.5, 0.6, (212, 216, 218))
        for y in (5, 13, 21, 29):                                  # burner cans and fuel lines
            p.disc(17.2, y, 2.5, (92, 97, 101))
            p.disc(17.2, y, 1.7, (190, 195, 198))
            p.disc(17.2, y, 0.8, (70, 74, 78))
            p.pipe([(17.2, y), (22, y - 3), (22, y - 8)], 0.8, BRASS)
        p.pipe([(2, 9), (12, 9), (12, 24), (4, 24)], 1.3, COPPER)
        p.box(3, 14.5, 10.4, 20.5, (48, 52, 56))                    # control box
        p.box(3.8, 15.3, 9.6, 19.7, (90, 96, 100))
        p.box(4.6, 16, 6.6, 17.2, (70, 220, 120))
        p.box(7.2, 16, 8.8, 17.2, (230, 180, 60))
        p.line(4.6, 18.6, 8.8, 18.6, 0.6, (36, 40, 43))
    return draw(a, fn)


def turbine_top():
    a = turbine_side()
    return np.rot90(a, 3).copy()                                    # front at the top edge


def jet_side():
    a = metal((150, 155, 158), 'jet_side', seams=False)
    a[:, 0:4, :3] = (178, 183, 186)
    a[:, 23:, :3] = (122, 104, 94)
    a[:, 26, :3] = (104, 92, 118)
    a[:, 29, :3] = (138, 112, 84)

    def fn(p):
        for x in (4, 10.4, 16.6, 23):
            p.box(x - 0.8, 0, x + 0.8, 32, (84, 89, 93))
            for y in range(1, 32, 4):
                p.disc(x, y + 0.5, 0.55, (212, 216, 218))
        for x in range(11, 17, 2):                                 # cooling-air slots
            for y in range(2, 32, 6):
                p.box(x + 0.6, y, x + 1.4, y + 3, (52, 56, 60))
        p.box(5.4, 19, 15.6, 28.6, (40, 44, 47))                    # accessory gearbox
        p.box(6, 19.6, 15, 28, (112, 118, 122))
        p.disc(8.6, 23.8, 2.0, (58, 62, 66))
        p.disc(8.6, 23.8, 1.2, (170, 175, 178))
        p.disc(12.8, 22.2, 1.4, BRASS)
        p.disc(12.8, 25.8, 1.4, (58, 62, 66))
        p.pipe([(5, 5), (14, 5), (14, 12), (26, 12)], 1.3, COPPER)
        p.pipe([(12.8, 21), (20, 17), (31, 17)], 1.0, STEEL)
        p.pipe([(7, 9), (7, 18)], 0.9, YELLOW)
        for y in (5, 13, 21, 29):
            p.box(24.4, y - 0.8, 31, y + 0.8, (92, 80, 74))
    return draw(a, fn)


def jet_top():
    return np.rot90(jet_side(), 3).copy()


# ---------------------------------------------------------------- reactor

def reactor_side():
    a = metal((178, 184, 184), 'reactor_side', seams=False)
    a[28:, :, :3] = np.where((((np.arange(S)[None, :] + np.arange(4)[:, None]) // 4) % 2 == 0)[..., None], YELLOW, (30, 30, 32))

    def fn(p):
        p.box(0, 0, 32, 3, (104, 110, 113))
        for x in range(2, 32, 4):
            p.disc(x, 1.5, 0.7, (214, 218, 220))
        p.box(8.6, 4.4, 23.4, 26.4, (40, 46, 50))                    # thick window into the core
        p.box(9.6, 5.4, 22.4, 25.4, (24, 84, 128))
        p.box(10.6, 6.4, 21.4, 24.4, (46, 160, 214))
        for x in (11.6, 14.2, 16.8, 19.4):                          # fuel rods in blue glow
            p.box(x, 7, x + 1.3, 24, (190, 244, 255))
            p.box(x + 0.35, 7, x + 0.95, 24, (246, 255, 255))
        p.box(10.6, 11, 21.4, 11.8, (30, 96, 140))
        p.box(10.6, 18.6, 21.4, 19.4, (30, 96, 140))
        for x, y in ((9.1, 4.9), (22.9, 4.9), (9.1, 25.9), (22.9, 25.9), (9.1, 15.4), (22.9, 15.4)):
            p.disc(x, y, 0.7, (214, 218, 220))
        p.pipe([(4, 3), (4, 28)], 2.4, (70, 130, 176))               # cold leg and hot leg
        p.pipe([(28, 3), (28, 28)], 2.4, (184, 78, 60))
        p.valve(4, 10, 2.4, (60, 110, 160))
        p.valve(28, 10, 2.4)
        p.gauge(4, 20, 2.4, 1.0)
        p.gauge(28, 20, 2.4, 2.0)
    return draw(a, fn)


def reactor_top():
    a = metal((150, 156, 158), 'reactor_top', seams=False)

    def fn(p):
        p.disc(16, 16, 15, (92, 98, 101))
        p.disc(16, 16, 14, (166, 172, 174))
        p.bolts(16, 16, 12.6, 20, (70, 75, 78), 0.8)
        p.disc(16, 16, 10.8, (112, 118, 121))
        p.disc(16, 16, 10, (138, 144, 147))
        for k in range(3):                                          # the trefoil
            t = math.pi / 2 + k * 2 * math.pi / 3
            pts = [16, 16]
            for s in range(9):
                pts += [16 + 5.6 * math.cos(t - 0.52 + s * 0.13), 16 + 5.6 * math.sin(t - 0.52 + s * 0.13)]
            p.d.polygon([v * p.k for v in pts], fill=YELLOW + (255,))
        p.disc(16, 16, 1.8, (138, 144, 147))
        p.disc(16, 16, 1.1, YELLOW)
    return draw(a, fn)


# ---------------------------------------------------------------- radial piston engine

def piston_front():
    a = metal((56, 60, 64), 'piston_front', seams=False)

    def fn(p):
        p.disc(16, 16, 15.8, (30, 32, 35))
        for k in range(9):
            t = 2 * math.pi * k / 9 - math.pi / 2
            c, s = math.cos(t), math.sin(t)
            for i in range(9):                                     # finned cylinders
                r = 5.8 + i * 1.05
                w = 2.5 if i < 7 else 2.0
                shade = (156, 161, 165) if i % 2 else (84, 89, 93)
                p.line(16 + r * c - w * s, 16 + r * s + w * c, 16 + r * c + w * s, 16 + r * s - w * c, 1.0, shade)
            t2 = t + 0.24                                          # push rods and spark leads
            p.line(16 + 5 * math.cos(t2), 16 + 5 * math.sin(t2), 16 + 13 * math.cos(t + 0.14), 16 + 13 * math.sin(t + 0.14), 0.7, BRASS)
            p.disc(16 + 14.6 * c, 16 + 14.6 * s, 0.8, (196, 90, 50))
        p.disc(16, 16, 6.2, (40, 44, 47))
        p.disc(16, 16, 5.5, (122, 134, 128))
        p.bolts(16, 16, 4.6, 9)
        p.disc(16, 16, 3.0, (84, 94, 90))
        p.disc(16, 16, 1.7, (196, 201, 204))
    return draw(a, fn)


def piston_side():
    a = metal((74, 84, 78), 'piston_side', seams=False)

    def fn(p):
        for y in range(1, 32, 2):                                   # cylinder fins seen from the side
            p.box(1, y, 11, y + 1, (142, 147, 151))
        for y in (0, 10.6, 21.4, 31.4):
            p.box(0, y, 11.6, y + 0.9, (40, 44, 47))
        p.box(11.6, 0, 14, 32, (46, 50, 54))
        for y in range(2, 32, 4):
            p.disc(12.8, y, 0.6, (212, 216, 218))
        for y in (5, 16, 27):                                       # exhaust stubs into the collector
            p.pipe([(8, y), (18, y)], 2.2, (142, 108, 84))
        p.pipe([(18.6, 0), (18.6, 32)], 3.2, (132, 98, 78))
        p.box(22, 3, 30.6, 14, (40, 44, 47))                        # supercharger and magneto
        p.disc(26.3, 8.5, 4.2, (134, 140, 143))
        p.disc(26.3, 8.5, 2.6, (82, 87, 91))
        p.disc(26.3, 8.5, 1.1, (204, 208, 210))
        p.box(22.6, 18, 30, 25, (150, 156, 158))
        p.box(23.6, 19, 29, 20.4, (54, 58, 62))
        p.box(23.6, 21.6, 29, 23, (54, 58, 62))
        p.pipe([(24, 25), (24, 30), (31.6, 30)], 1.2, COPPER)
    return draw(a, fn)


def piston_back():
    a = metal((74, 84, 78), 'piston_back', seams=False)
    tx.frame(a, 0, 1.15, 0.7)

    def fn(p):
        p.disc(16, 16, 12, (42, 46, 49))
        p.disc(16, 16, 11, (120, 126, 129))
        p.bolts(16, 16, 9.9, 14)
        p.disc(16, 16, 7, (72, 77, 81))
        p.disc(16, 16, 5.8, (146, 152, 155))
        p.box(11, 13.6, 21, 18.4, (50, 54, 58))
        p.disc(13.4, 16, 1.4, BRASS)
        p.disc(18.6, 16, 1.4, BRASS)
        for x in (4, 28):
            for y in (4, 28):
                p.disc(x, y, 1.8, (40, 44, 47))
                p.disc(x, y, 1.1, (204, 208, 210))
    return draw(a, fn)


def lagged(name='lagged_pipe'):
    a = solid((206, 202, 188), name, 0.04, 0.02)
    for k in range(0, S, 8):
        a[k:k + 1, :, :3] = (120, 124, 126)
        a[:, k:k + 1, :3] *= 0.9
    return a


TEXTURES = {
    'boiler_front': boiler_front, 'boiler_side': boiler_side, 'boiler_top': boiler_top,
    'diesel_front': diesel_front, 'diesel_side': diesel_side, 'diesel_top': diesel_top,
    'turbine_intake': lambda: intake(18, 'turbine_intake'), 'turbine_side': turbine_side, 'turbine_top': turbine_top, 'turbine_nozzle': lambda: nozzle('turbine_nozzle', 12),
    'jet_intake': lambda: intake(24, 'jet_intake', (184, 190, 194), (150, 155, 158)), 'jet_side': jet_side, 'jet_top': jet_top, 'jet_nozzle_hot': lambda: nozzle('jet_nozzle_hot', 18, True),
    'reactor_side': reactor_side, 'reactor_lid': reactor_top,
    'piston_front': piston_front, 'piston_side': piston_side, 'piston_back': piston_back,
    'lagged_pipe': lagged,
    'copper_pipe': lambda: solid(COPPER, 'copper_pipe', 0.03, 0.02),
    'heat_steel': lambda: solid((142, 116, 98), 'heat_steel', 0.06, 0.03),
    'engine_mint': lambda: metal((104, 130, 112), 'engine_mint', seams=False),
    'valve_red': lambda: solid(RED, 'valve_red', 0.03, 0.02),
}


# ---------------------------------------------------------------- the blocks

def build(note, prefix):
    """The six engine block models."""
    out = []

    def new(mid, tex):
        tex = {**tex, 'dark': 'metal_dark', 'light': 'metal_light', 'copper': 'copper_pipe', 'brass': 'brass', 'red': 'valve_red', 'hot': 'heat_steel'}
        m = Model('engine/' + mid, {}, kind='block', notes=note)
        m.known = {k: prefix + v for k, v in tex.items()}
        out.append(m)
        return m

    def cube(m, front, back, side, top, bottom='dark'):
        m.box((0, 0, 0), (16, 16, 16), side, faces={'north': front, 'south': back, 'up': top, 'down': bottom})
        for face, tex in (('north', front), ('south', back), ('up', top), ('west', side), ('east', side)):
            m.elements[-1]['faces'][face]['uv'] = [16, 0, 0, 16] if face == 'east' else [0, 0, 16, 16]

    def ring(m, tex, z0, z1, r, thick, cx=8, cy=8):
        """A round collar on the front or back, from eight plates."""
        w = r * math.tan(math.pi / 8)
        for turn in (None, ('z', 45, (cx, cy, (z0 + z1) / 2))):
            for lo, hi in ((-r, -r + thick), (r - thick, r)):
                m.box((cx - w, cy + lo, z0), (cx + w, cy + hi, z1), tex, rot=turn)
                m.box((cx + lo, cy - w, z0), (cx + hi, cy + w, z1), tex, rot=turn)

    def lit(m, tex, f, t):
        """A sliver of the picture that shines in the dark, just off the cube."""
        m.box(f, t, tex)['light_emission'] = 15

    m = new('boiler', {'front': 'boiler_front', 'side': 'boiler_side', 'top': 'boiler_top', 'lag': 'lagged_pipe'})
    cube(m, 'front', 'side', 'side', 'top')
    m.prism((8, 8), 4.4, 16, 18, 'light')                           # steam dome with two safety valves
    m.prism((8, 8), 3, 18, 19.4, 'dark')
    for x in (2, 12):
        m.box((x, 16, 1), (x + 2, 18.4, 15), 'lag')                 # lagged steam pipes
        m.box((x - 0.2, 16, 3.4), (x + 2.2, 18.7, 4.4), 'dark')
        m.box((x - 0.2, 16, 11.6), (x + 2.2, 18.7, 12.6), 'dark')
    for z in (6, 9):
        m.box((7.4, 19.4, z), (8.6, 21.6, z + 1.2), 'brass')
    for x in (1.5, 8.75):                                           # furnace doors stand proud, with their handles
        m.box((x, 3, -0.4), (x + 5.75, 9.5, 0), 'front')
        m.box((x + 0.45, 5.5, -1), (x + 1.05, 6.75, -0.4), 'brass')
        lit(m, 'front', (x + 1.7, 5.8, -0.5), (x + 4.1, 8.2, -0.4))
    m.box((7.2, 1, -1), (8.8, 2.6, 0), 'red')
    for x in (-0.6, 16):
        m.box((x, 1.2, 9.4 if x < 0 else 9.4), (x + 0.6, 14.8, 10.6), 'copper')

    m = new('diesel', {'front': 'diesel_front', 'side': 'diesel_side', 'top': 'diesel_top', 'head': 'engine_mint'})
    cube(m, 'front', 'front', 'side', 'top')
    for k in range(4):                                              # one rocker cover and injector for every cylinder
        z = 0.5 + k * 4
        m.box((1.2, 16, z), (8.4, 18.2, z + 3), 'head')
        m.box((2, 18.2, z + 0.6), (7.6, 18.8, z + 2.4), 'head')
        m.box((4.3, 18.8, z + 1), (5.3, 20, z + 2), 'light')
        m.box((8.4, 16.4, z + 0.8), (11.6, 17.8, z + 2.2), 'hot')
        for x in (-0.6, 16):
            m.box((x, 10.8, z + 1), (x + 0.6, 15, z + 2), 'light')
    m.box((4.4, 20, 0), (5.2, 20.6, 16), 'copper')                  # fuel rail
    m.box((11.6, 16, 0), (15, 19, 16), 'hot')                       # exhaust manifold
    ring(m, 'light', -1.2, 0, 4.4, 0.6, 8, 5.5)                     # rim and hub of the flywheel, pulleys above it
    m.prism((8, 5.5), 1, -1.8, 0, 'dark', axis='z')
    for x in (4.5, 11.5):
        ring(m, 'light', -0.7, 0, 1.8, 0.45, x, 12)
        m.prism((x, 12), 0.5, -1, 0, 'dark', axis='z')

    m = new('turbine', {'front': 'turbine_intake', 'back': 'turbine_nozzle', 'side': 'turbine_side', 'top': 'turbine_top'})
    cube(m, 'front', 'back', 'side', 'top', 'side')
    ring(m, 'light', -1.6, 0, 8, 1.2)
    m.prism((8, 8), 1.9, -0.9, 0, 'light', axis='z')
    m.prism((8, 8), 1.0, -1.6, -0.9, 'dark', axis='z')
    ring(m, 'hot', 16, 17.6, 7.8, 1.0)
    m.prism((8, 8), 1.5, 16, 17.2, 'hot', axis='z')
    for z in (6.5, 10):                                             # bolted flanges round the casing
        m.box((-0.5, -0.5, z), (16.5, 16.5, z + 0.8), 'dark', skip=('north', 'south'))
    for x in (2, 6, 10, 14):                                        # burners along the top, fed by a brass manifold
        m.box((x - 0.8, 16, 7.8), (x + 0.8, 17.4, 9.4), 'light')
        m.box((x - 0.3, 17.4, 8.3), (x + 0.3, 18.4, 8.9), 'brass')
    m.box((0.6, 18.4, 8.3), (15.4, 19, 8.9), 'brass')
    m.box((3, 16, 1.6), (9, 17.6, 5.2), 'dark')
    m.box((10.6, 16, 1.4), (12, 17.4, 6.5), 'copper')

    m = new('reactor', {'side': 'reactor_side', 'lid': 'reactor_lid'})
    cube(m, 'side', 'side', 'side', 'lid')
    for f, t in (((4.6, 3.1, -0.3), (11.4, 13.3, 0)), ((4.6, 3.1, 16), (11.4, 13.3, 16.3)), ((-0.3, 3.1, 4.6), (0, 13.3, 11.4)), ((16, 3.1, 4.6), (16.3, 13.3, 11.4))):
        lit(m, 'side', f, t)                                        # the core glows through its windows
    m.prism((8, 8), 6.4, 16, 17, 'dark', faces={'up': 'lid'})
    for x, z in ((4.6, 4.6), (11.4, 4.6), (4.6, 11.4), (11.4, 11.4), (8, 3.4), (8, 12.6), (3.4, 8), (12.6, 8)):      # control-rod drives
        m.box((x - 0.7, 17, z - 0.7), (x + 0.7, 20.4, z + 0.7), 'light')
        m.box((x - 0.9, 20.4, z - 0.9), (x + 0.9, 21, z + 0.9), 'red')
    m.prism((8, 8), 1.7, 17, 22, 'light')
    m.prism((8, 8), 2.1, 22, 22.8, 'dark')
    for i, (x, z) in enumerate(((0.6, 0.6), (13.6, 0.6), (0.6, 13.6), (13.6, 13.6))):
        m.box((x, 16, z), (x + 1.8, 18.6, z + 1.8), 'copper' if i in (0, 3) else 'light')
    m.box((0.6, 18.6, 1), (15.4, 19.4, 1.9), 'copper')
    m.box((0.6, 18.6, 14.1), (15.4, 19.4, 15), 'copper')

    m = new('piston', {'front': 'piston_front', 'back': 'piston_back', 'side': 'piston_side'})
    cube(m, 'front', 'back', 'side', 'side', 'side')
    m.elements[-1]['faces']['up'].update(uv=[0, 0, 16, 16], rotation=90)
    m.elements[-1]['faces']['down'].update(uv=[0, 0, 16, 16], rotation=270)
    for k in range(9):                                              # cylinder heads stand out in a ring
        a = 2 * math.pi * k / 9 + math.pi / 2
        cx, cy = 8 + 6.9 * math.cos(a), 8 + 6.9 * math.sin(a)
        m.box((cx - 1, cy - 1, -1.4), (cx + 1, cy + 1, 0), 'light')
        m.box((cx - 0.6, cy - 0.6, -2), (cx + 0.6, cy + 0.6, -1.4), 'dark')
        m.box((8 + 3.6 * math.cos(a + 0.2) - 0.3, 8 + 3.6 * math.sin(a + 0.2) - 0.3, -1), (8 + 3.6 * math.cos(a + 0.2) + 0.3, 8 + 3.6 * math.sin(a + 0.2) + 0.3, 0), 'brass')
    m.prism((8, 8), 2.9, -2.4, 0, 'light', axis='z')                # gear case and propeller shaft
    m.prism((8, 8), 1.9, -3.6, -2.4, 'dark', axis='z')
    m.prism((8, 8), 0.9, -5.4, -3.6, 'light', axis='z')
    for x in (-0.6, 16):
        m.box((x, 0.6, 8.5), (x + 0.6, 15.4, 10.1), 'hot')

    m = new('jet', {'front': 'jet_intake', 'back': 'jet_nozzle_hot', 'side': 'jet_side', 'top': 'jet_top'})
    cube(m, 'front', 'back', 'side', 'top', 'side')
    ring(m, 'light', -2.6, 0, 8, 1.1)
    m.prism((8, 8), 1.9, -1.0, 0, 'light', axis='z')
    m.prism((8, 8), 1.1, -1.9, -1.0, 'light', axis='z')
    m.prism((8, 8), 0.5, -2.6, -1.9, 'dark', axis='z')
    ring(m, 'hot', 16, 18, 7.8, 1.0)
    ring(m, 'dark', 18, 20, 7.0, 0.9)
    m.prism((8, 8), 1.6, 16, 17.6, 'hot', axis='z')
    for z in (1.6, 7.9, 11.1):
        m.box((-0.5, -0.5, z), (16.5, 16.5, z + 0.8), 'dark', skip=('north', 'south'))
    m.box((3, 16, 2.6), (8, 17.8, 7.6), 'light')                    # accessory gearbox with a pump on it
    m.box((4, 17.8, 3.6), (6, 19, 5.6), 'brass')
    m.box((10, 16, 1.4), (11.2, 17.2, 15), 'copper')
    m.box((12.4, 16, 1.4), (13.2, 16.9, 13), 'light')

    for m in out:                                                   # only name the pictures a model uses
        used = {f['texture'][1:] for e in m.elements for f in e['faces'].values()}
        m.textures = {k: v for k, v in m.known.items() if k in used}
    return out
