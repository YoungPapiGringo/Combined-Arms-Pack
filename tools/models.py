"""The model builder: boxes, round parts and the checks they need.

Conventions (also written to pack/models.json for the plugin):
- 16 units = 1 block at display scale 1. Elements stay inside -16..32 on every axis (Minecraft's limit).
- Forward (bow, muzzle, nose) is -Z, "north". Up is +Y.
- Turrets turn about their pivot; barrels elevate about theirs. The plugin reads both from models.json.
- The helm, the engines and ship fittings are vanilla blocks with a new shape: see blocks.py.
"""
import math

import numpy as np

STEP = 0.05      # how far apart overlapping faces are kept, in model units
FACES = ('north', 'south', 'west', 'east', 'up', 'down')


def _span(a0, a1):
    """UV start and end for one axis: true size up to 16 units, stretched beyond that."""
    size = a1 - a0
    if size >= 16:
        return 0.0, 16.0
    start = a0 % 16
    start = min(max(start, 0.0), 16.0 - size)
    return round(start, 4), round(start + size, 4)


def auto_uv(face, f, t):
    x0, y0, z0 = f
    x1, y1, z1 = t
    if face in ('north', 'south'):
        u0, u1 = _span(x0, x1)
        v0, v1 = _span(16 - y1, 16 - y0) if (y1 - y0) < 16 else (0.0, 16.0)
        if face == 'north':
            u0, u1 = 16 - u1, 16 - u0
        return [u0, v0, u1, v1]
    if face in ('west', 'east'):
        u0, u1 = _span(z0, z1)
        v0, v1 = _span(16 - y1, 16 - y0) if (y1 - y0) < 16 else (0.0, 16.0)
        if face == 'east':
            u0, u1 = 16 - u1, 16 - u0
        return [u0, v0, u1, v1]
    u0, u1 = _span(x0, x1)
    v0, v1 = _span(z0, z1)
    return [u0, v0, u1, v1]


def fit(elements):
    """The display settings that show a model whole, in the middle of a menu slot, seen from the front right and above."""
    x, y = math.radians(30), math.radians(225)
    turn = np.array([[1, 0, 0], [0, math.cos(x), -math.sin(x)], [0, math.sin(x), math.cos(x)]]) @ np.array([[math.cos(y), 0, math.sin(y)], [0, 1, 0], [-math.sin(y), 0, math.cos(y)]])
    p = np.array([[e[a][0], e[b][1], e[c][2]] for e in elements for a in ('from', 'to') for b in ('from', 'to') for c in ('from', 'to')], float) - 8
    q = p @ turn.T
    lo, hi = q.min(0), q.max(0)
    k = min(14.6 / max(hi[0] - lo[0], hi[1] - lo[1]), 2.5)
    c = -(lo + hi) / 2 * k
    return {'rotation': [30, 225, 0], 'translation': [round(float(c[0]), 2) + 0.0, round(float(c[1]), 2) + 0.0, 0], 'scale': [round(float(k), 4)] * 3}


class Model:
    def __init__(self, mid, textures, kind='part', scale=(1, 1, 1), pivot=(8, 0, 8), notes=''):
        self.id = mid                  # e.g. 'naval/gun_5in_mount'
        self.textures = dict(textures)  # variable -> texture id
        self.elements = []
        self.kind = kind               # 'block', 'part', 'held', 'munition'
        self.scale = scale             # default display scale for the plugin
        self.pivot = pivot             # turning point, in model units
        self.notes = notes
        self.attach = {}               # named points for the plugin (e.g. where a barrel sits)
        self.stores = []               # (first element, end) of every bomb, missile or charge it carries
        self.free = False              # True while a model is written larger than the limit; fit() then shrinks it

    def box(self, f, t, tex, faces=None, rot=None, skip=()):
        """Adds a box. tex: texture variable for all faces; faces: per-face overrides;
        rot: (axis, angle, origin); skip: faces to leave out."""
        assert self.free or all(-16 <= v <= 32 for v in list(f) + list(t)), (self.id, f, t)
        assert all(t[i] > f[i] for i in range(3)) or any(t[i] == f[i] for i in range(3)), (self.id, f, t)
        el = {'from': [round(v, 4) for v in f], 'to': [round(v, 4) for v in t], 'faces': {}}
        for face in FACES:
            if face in skip:
                continue
            var = (faces or {}).get(face, tex)
            if var is None:
                continue
            el['faces'][face] = {'uv': auto_uv(face, f, t), 'texture': '#' + var}
        if rot:
            axis, angle, origin = rot
            assert -90 <= angle <= 90, (self.id, angle)     # any angle since 1.21.11
            el['rotation'] = {'angle': angle, 'axis': axis, 'origin': list(origin)}
        self.elements.append(el)
        return el

    def prism(self, centre, radius, a0, a1, tex, axis='y', faces=None):
        """A round part (an octagon) running from a0 to a1 along an axis: two crossed boxes and the same
        pair turned 45 degrees. centre is the other two coordinates, in x, y, z order. faces gives the end
        faces their own picture. Each box is a hair shorter than the last, so the ends never flicker."""
        r, w = radius, radius * math.tan(math.pi / 8)
        c0, c1 = centre
        mid = (a0 + a1) / 2

        def at(u, v, a):
            return {'x': (a, u, v), 'y': (u, a, v), 'z': (u, v, a)}[axis]

        shy, step = 0.0, min(0.04, (a1 - a0) / 10)
        for turn in (None, (axis, 45, at(c0, c1, mid))):
            for du, dv in ((r, w), (w, r)):
                el = self.box(at(c0 - du, c1 - dv, a0 + shy), at(c0 + du, c1 + dv, a1 - shy), tex, faces, rot=turn)
                shy += step
                for face in faces or ():             # one picture across the whole round end
                    lo = [8 - 8 * du / r, 8 - 8 * dv / r]
                    hi = [8 + 8 * du / r, 8 + 8 * dv / r]
                    u, v = (0, 1) if axis != 'x' else (1, 0)
                    el['faces'][face]['uv'] = [round(k, 3) for k in (lo[u], lo[v], hi[u], hi[v])]

    def disc(self, centre, radius, z0, z1, tex, face=None, rot=None, steps=3):
        """A flat round plate facing north, made of rows, so the whole plate can be tilted (a prism cannot).
        face: one picture across the whole front."""
        cx, cy = centre
        w = radius * math.tan(math.pi / 8)
        rows = [(-w, w, radius)]
        for i in range(steps):
            a, b = w + (radius - w) * i / steps, w + (radius - w) * (i + 1) / steps
            half = radius - (radius - w) * (i + 0.5) / steps
            rows += [(a, b, half), (-b, -a, half)]
        for k, (a, b, half) in enumerate(rows):
            el = self.box((cx - half, cy + a, z0), (cx + half, cy + b, z1), tex, faces={'north': face} if face else None, rot=rot)
            if face:
                el['faces']['north']['uv'] = [round(8 - 8 * half / radius, 3), round(8 - 8 * b / radius, 3), round(8 + 8 * half / radius, 3), round(8 - 8 * a / radius, 3)]

    def lean(self, angle, origin, start=0):
        """Tips the boxes added since `start` back by an angle (their front looks up), as real radars sit."""
        for e in self.elements[start:]:
            assert 'rotation' not in e, self.id
            e['rotation'] = {'angle': angle, 'axis': 'x', 'origin': list(origin)}

    def fit(self):
        """Shrinks and moves a model written with `free` until it is inside Minecraft's limits."""
        lo, hi = self.bounds()
        self.free = False
        if min(lo) >= -16 and max(hi) <= 32:
            return
        k = min(1.0, 47.6 / max(hi[i] - lo[i] for i in range(3)))
        move = [min(max(0.0, -15.8 - lo[i] * k), 31.8 - hi[i] * k) if lo[i] * k < -15.8 else min(0.0, 31.8 - hi[i] * k) for i in range(3)]

        def at(p):
            return [round(p[i] * k + move[i], 4) for i in range(3)]
        for e in self.elements:
            e['from'], e['to'] = at(e['from']), at(e['to'])
            if 'rotation' in e:
                e['rotation']['origin'] = at(e['rotation']['origin'])
        self.pivot = tuple(at(self.pivot))
        self.attach = {name: at(p) for name, p in self.attach.items()}

    def glow(self, *textures, level=15):
        """Makes the parts that use these textures stay bright in the dark."""
        for e in self.elements:
            if any(f['texture'][1:] in textures for f in e['faces'].values()):
                e['light_emission'] = level

    def settle(self):
        """Where two parts with different pictures share a plane, the later part comes out on top, so
        they never flicker. The step (1/20 unit) is too small to notice, but holds at a distance."""
        axes = {'west': 0, 'east': 0, 'down': 1, 'up': 1, 'north': 2, 'south': 2}
        for _ in range(4):                       # moving one face can meet another: a few rounds settle it
            for j, b in enumerate(self.elements):
                for a in self.elements[:j]:
                    if a.get('rotation') != b.get('rotation'):
                        continue
                    for face, axis in axes.items():
                        if face not in a['faces'] or face not in b['faces'] or a['faces'][face]['texture'] == b['faces'][face]['texture']:
                            continue
                        end, sign = ('from', -1) if face in ('west', 'down', 'north') else ('to', 1)
                        if abs(a[end][axis] - b[end][axis]) > 0.02:
                            continue
                        if any(min(a['to'][k], b['to'][k]) - max(a['from'][k], b['from'][k]) <= 0.05 for k in range(3) if k != axis):
                            continue
                        moved = round(b[end][axis] + STEP * sign, 4)
                        if -16 <= moved <= 32:
                            b[end][axis] = moved
                        else:
                            a[end][axis] = round(a[end][axis] - STEP * sign, 4)

    def bounds(self):
        lo = [min(e['from'][i] for e in self.elements) for i in range(3)]
        hi = [max(e['to'][i] for e in self.elements) for i in range(3)]
        return lo, hi

    def to_json(self):
        self.settle()
        lo, hi = self.bounds()
        extent = max(hi[i] - lo[i] for i in range(3))
        k = 16.0 / max(extent, 16.0)
        cy = (lo[1] + hi[1]) / 2
        display = {
            'gui': fit(self.elements),
            'ground': {'rotation': [0, 0, 0], 'translation': [0, 3, 0], 'scale': [round(0.25 * k, 4)] * 3},
            'fixed': {'rotation': [0, 0, 0], 'translation': [0, 0, 0], 'scale': [1, 1, 1]},
            'thirdperson_righthand': {'rotation': [75, 45, 0], 'translation': [0, 2.5, 0],
                                      'scale': [round(0.375 * k, 4)] * 3},
            'firstperson_righthand': {'rotation': [0, 45, 0], 'translation': [0, 0, 0],
                                      'scale': [round(0.4 * k, 4)] * 3},
            'head': {'rotation': [0, 0, 0], 'translation': [0, 0, 0], 'scale': [round(0.6 * k, 4)] * 3},
        }
        if self.kind == 'held':
            display.update(HELD_DISPLAY)
        tex = {k2: v for k2, v in self.textures.items()}
        tex.setdefault('particle', next(iter(self.textures.values())))
        return {'textures': tex, 'elements': self.elements, 'display': display}


HELD_DISPLAY = {
    'firstperson_righthand': {'rotation': [0, -90, 25], 'translation': [1.1, 3.2, 1.1], 'scale': [0.68, 0.68, 0.68]},
    'firstperson_lefthand': {'rotation': [0, 90, -25], 'translation': [1.1, 3.2, 1.1], 'scale': [0.68, 0.68, 0.68]},
    'thirdperson_righthand': {'rotation': [0, -90, 55], 'translation': [0, 4.0, 0.5], 'scale': [0.85, 0.85, 0.85]},
    'thirdperson_lefthand': {'rotation': [0, 90, -55], 'translation': [0, 4.0, 0.5], 'scale': [0.85, 0.85, 0.85]},
    'gui': {'rotation': [30, 225, 0], 'translation': [0, 0, 0], 'scale': [0.75, 0.75, 0.75]},
}
