"""A short way to write models down, for the many smaller ones. One command per line (or split by ;), 16 units = 1 block:

  b x0 y0 z0 x1 y1 z1 paint [face=paint ...] [@axis,angle,ox,oy,oz]    a box; @ turns it
  x cy cz r x0 x1 paint [front=paint] [back=paint]                    a round part along x (also y cx cz ..., z cx cy ...)
  nose cx cy r z0 z1 paint [steps]     a pointed front, from its base at z1 to its tip at z0
  boat cx cy r z0 z1 paint [steps]     the same toward the back
  dome cx cz r y0 h paint              a round top
  ring cx cy r z0 z1 thick paint      an open tube along z, made of eight plates (ringy cx cz ... stands upright)
  disc cx cy r z0 z1 paint [front=paint] [@x,..]   a round plate facing forward that can be tilted
  tripod cx cy cz angle width paint   three legs from a point down to the ground
  fins cx cy r0 r1 z0 z1 paint [x] [sweep=n]      four fins; x turns them 45 degrees
  frustum x0 y0 z0 x1 y1 z1 inset paint           a box whose sides lean in by `inset` toward the top
  p face        shows the whole picture on that face of the last box
  at name x y z       an attach point
  glow paint ...      these paints shine in the dark

A command written twice over (bb, zz, yy, xx) is mirrored to the other side of x = 8.
Paints are texture names from generate.MODEL_TEXTURES or their short forms below. `size` is the real size in metres
(sizes.py); `show` puts the model in a group of the showcase and gives it its command name.
"""
import math

from kit import T
from models import Model

SHORT = {'gp': 'gun_haze_plain', 'gh': 'gun_haze', 'md': 'metal_dark', 'ml': 'metal_light', 'bk': 'black', 'ol': 'olive_plain', 'oh': 'olive',
         'wh': 'white', 'ms': 'missile', 'mg': 'missile_gray', 'mn': 'missile_nose', 'yl': 'yellow', 'rd': 'red', 'br': 'barrel', 'bo': 'bore',
         'tp': 'tan_plain', 'th': 'tan', 'np': 'green_plain', 'nh': 'green', 'op': 'gun_ocean_plain', 'oc': 'gun_ocean', 'gl': 'periscope',
         'al': 'aluminum', 'dm': 'dome', 'or': 'orange', 'ex': 'exhaust', 'bg': 'bomb_gray', 'bm': 'bomb', 'mm': 'radar_mesh', 'af': 'array_face',
         'ad': 'array_face_dark', 'pi': 'pipe', 'cv': 'tube_cover_round', 'ns': 'boot_black', 'pp': 'panzer_plain', 'lt': 'lattice_part', 'st': 'steel',
         'mt': 'mattress', 'gc': 'green_cloth', 'ty': 'tire', 'wo': 'wheel_olive', 'wy': 'wheel_side', 'hz': 'hazard_part', 'wd': 'wood', 'cn': 'canvas'}
SIZES = {}                        # path: real size, for sizes.py
SHOW = {}                         # showcase group: [(name, mount, second part, attach point, elevation)]
PLURAL = {'xx', 'yy', 'zz', 'bb', 'nn'}


def _paint(m, name):
    name = SHORT.get(name, name)
    m.textures[name] = T + name
    return name


def _mirror_rot(rot):
    if not rot:
        return None
    axis, angle, (x, y, z) = rot
    return axis, angle if axis == 'x' else -angle, (16 - x, y, z)


def _command(m, line):
    words = line.split()
    op, args = words[0], words[1:]
    numbers, names, extra, rot, flags = [], [], {}, None, set()
    for a in args:
        if a[0] == '@':
            axis, *n = a[1:].split(',')
            n = [float(v) for v in n]
            rot = (axis, n[0], tuple(n[1:4]) if len(n) == 4 else None)
        elif '=' in a:
            k, v = a.split('=')
            extra[k] = v
        else:
            try:
                numbers.append(float(a))
            except ValueError:
                names.append(a)
    twice = len(op) == 2 and op[0] == op[1]
    if twice:
        op = op[0]

    if op == 'b':
        x0, y0, z0, x1, y1, z1 = numbers
        tex = _paint(m, names[0])
        faces = {k: _paint(m, v) for k, v in extra.items()}
        if rot and rot[2] is None:
            rot = (rot[0], rot[1], ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))
        m.box((x0, y0, z0), (x1, y1, z1), tex, faces=faces, rot=rot)
        if twice:
            swap = {'west': 'east', 'east': 'west'}
            m.box((16 - x1, y0, z0), (16 - x0, y1, z1), tex, faces={swap.get(k, k): v for k, v in faces.items()}, rot=_mirror_rot(rot))
    elif op in 'xyz':
        c0, c1, r, a0, a1 = numbers
        tex = _paint(m, names[0])
        ends = {'x': ('west', 'east'), 'y': ('down', 'up'), 'z': ('north', 'south')}[op]
        faces = {ends[('front', 'back').index(k)]: _paint(m, v) for k, v in extra.items()}
        m.prism((c0, c1), r, a0, a1, tex, axis=op, faces=faces or None)
        if twice:
            if op == 'x':
                m.prism((c0, c1), r, 16 - a1, 16 - a0, tex, axis=op, faces={ends[1 - ends.index(k)]: v for k, v in faces.items()} or None)
            else:
                m.prism((16 - c0, c1), r, a0, a1, tex, axis=op, faces=faces or None)
    elif op in ('nose', 'boat'):
        cx, cy, r, z0, z1, *n = numbers
        steps = int(n[0]) if n else 4
        tex = _paint(m, names[0])
        for i in range(steps):
            k = (i + 0.5) / steps
            rr = max(r * math.sqrt(max(0.0, 1 - k ** 1.7)), r * 0.16)
            a, b = z1 + (z0 - z1) * i / steps, z1 + (z0 - z1) * (i + 1) / steps
            if op == 'boat':
                a, b = z0 + (z1 - z0) * i / steps, z0 + (z1 - z0) * (i + 1) / steps
            m.prism((cx, cy), rr, min(a, b), max(a, b), tex, axis='z')
    elif op == 'dome':
        cx, cz, r, y0, h = numbers
        tex = _paint(m, names[0])
        for i in range(4):
            rr = r * math.sqrt(1 - ((i + 0.35) / 4) ** 2)
            m.prism((cx, cz), rr, y0 + h * i / 4, y0 + h * (i + 1) / 4, tex)
    elif op == 'disc':
        cx, cy, r, z0, z1 = numbers
        m.disc((cx, cy), r, z0, z1, _paint(m, names[0]), _paint(m, extra['front']) if 'front' in extra else None, rot)
    elif op == 'tripod':
        cx, cy, cz, angle, w = numbers
        tex, long = _paint(m, names[0]), cy / math.cos(math.radians(angle))
        for axis, a in (('x', -angle), ('z', angle), ('z', -angle)):
            m.box((cx - w / 2, cy - long, cz - w / 2), (cx + w / 2, cy, cz + w / 2), tex, rot=(axis, a, (cx, cy, cz)))
    elif op in ('ring', 'ringy'):
        c0, c1, r, a0, a1, th = numbers
        tex = _paint(m, names[0])
        w, mid = r * math.tan(math.pi / 8), (a0 + a1) / 2
        axis = 'z' if op == 'ring' else 'y'

        def at(u, v, a):
            return (u, v, a) if axis == 'z' else (u, a, v)
        for turn in (None, (axis, 45, at(c0, c1, mid))):
            for s in (-1, 1):
                lo, hi = sorted((s * r, s * (r - th)))
                m.box(at(c0 - w, c1 + lo, a0), at(c0 + w, c1 + hi, a1), tex, rot=turn)
                m.box(at(c0 + lo, c1 - w, a0), at(c0 + hi, c1 + w, a1), tex, rot=turn)
    elif op == 'fins':
        cx, cy, r0, r1, z0, z1 = numbers
        tex = _paint(m, names[0])
        turned = ('z', 45, (cx, cy, (z0 + z1) / 2)) if 'x' in names[1:] else None
        th = max(0.16, r1 * 0.032)
        ahead = float(extra.get('sweep', 0))
        for rr, a, b in ((r1, z0, z1),) + (((r0 + (r1 - r0) * 0.55, z0 - ahead, z0),) if ahead else ()):
            m.box((cx - th, cy - rr, a), (cx + th, cy + rr, b), tex, rot=turned)
            m.box((cx - rr, cy - th, a), (cx + rr, cy + th, b), tex, rot=turned)
    elif op == 'frustum':
        x0, y0, z0, x1, y1, z1, inset = numbers
        tex = _paint(m, names[0])
        top = _paint(m, extra.get('top', names[0]))
        h, th = y1 - y0, 0.5
        for k in range(4):                                       # the inside, in steps, hidden by the sloped plates
            i = inset * (k + 1) / 4
            m.box((x0 + i, y0 + h * k / 4, z0 + i), (x1 - i, y0 + h * (k + 1) / 4, z1 - i), tex, faces={'up': top})
        tilt, long = math.degrees(math.atan2(inset, h)), math.hypot(inset, h)
        half = inset * 0.5
        m.box((x0, y0, z0 + half), (x0 + th, y0 + long, z1 - half), tex, rot=('z', -tilt, (x0, y0, (z0 + z1) / 2)))
        m.box((x1 - th, y0, z0 + half), (x1, y0 + long, z1 - half), tex, rot=('z', tilt, (x1, y0, (z0 + z1) / 2)))
        m.box((x0 + half, y0, z0), (x1 - half, y0 + long, z0 + th), tex, rot=('x', tilt, ((x0 + x1) / 2, y0, z0)))
        m.box((x0 + half, y0, z1 - th), (x1 - half, y0 + long, z1), tex, rot=('x', -tilt, ((x0 + x1) / 2, y0, z1)))
    elif op == 'p':
        m.elements[-1]['faces'][names[0]]['uv'] = [0, 0, 16, 16]
    elif op == 'pm':                                             # the whole picture, mirrored
        m.elements[-1]['faces'][names[0]]['uv'] = [16, 0, 0, 16]
    elif op == 'at':
        m.attach[names[0]] = numbers
    elif op == 'glow':
        m.glow(*(SHORT.get(n, n) for n in names))
    else:
        raise ValueError(f'{m.id}: {line}')


def model(out, mid, notes, spec, size, show=None, pivot=(8, 0, 8), kind='part', stores=()):
    """Builds one model, adds it to out, and notes its real size and its place in the showcase.

    size: None when it is drawn at its real size. show: (group, name) or (group, name, second part, attach point, elevation).
    stores: what hangs on a rack, one spec each, so the plugin can show the rack with some of it gone (see weapons.py)."""
    m = Model(mid, {}, kind=kind, pivot=pivot, notes=notes)
    m.free = True
    for n, text in enumerate((spec, *stores)):
        start = len(m.elements)
        for line in text.replace(';', '\n').split('\n'):
            line = line.split('#')[0].strip()
            if line:
                _command(m, line)
        if n:
            m.stores.append((start, len(m.elements)))
    if size is None:                                             # drawn at its real size, 16 units to the metre
        lo, hi = m.bounds()
        size = dict(W=round((hi[0] - lo[0]) / 16, 4))
    m.fit()
    out.append(m)
    SIZES[mid] = size
    if show:
        group, name, *rest = show
        SHOW.setdefault(group, []).append((name, mid, *(rest or (None, None, 0))))
    return m
