"""Rooms inside an office block: a corridor, partition walls with doors, and furniture that says what each room is for."""
import random

from plan import *  # noqa: F401,F403

MIX = ('office', 'office', 'ops', 'meeting', 'office', 'briefing', 'radio', 'break', 'store')
SIDE = {(1, 0): 'east', (-1, 0): 'west', (0, 1): 'south', (0, -1): 'north'}


def fit(p, kind, x0, y, z0, x1, z1, away, r):
    """Furniture for one room. away: the direction from the corridor to the far wall."""
    dx, dz = away
    cx, cz = (x0 + x1) // 2, (z0 + z1) // 2
    face = YAW[SIDE[(-dx, -dz)]]
    fx, fz = (x1 - 1 if dx > 0 else x0 + 1) if dx else cx, (z1 - 1 if dz > 0 else z0 + 1) if dz else cz
    wide = (z1 - z0 if dx else x1 - x0) + 1

    def at(k, off=0):
        """k blocks along the far wall from the middle, off blocks toward the corridor."""
        return (fx - dx * off, fz + k) if dx else (fx + k, fz - dz * off)

    def free(x, z):
        return x0 <= x <= x1 and z0 <= z <= z1 and p.get(x, y, z) == 'air'

    def model(mid, k, off=0, yaw=0):
        x, z = at(k, off)
        if free(x, z):
            p.put(mid, x, y, z, (face + yaw) % 360)
    if kind == 'office':
        model('office/desk', 0)
        if wide >= 7:
            model('office/filing_cabinets', -(wide // 2) + 1)
    elif kind == 'ops':
        for k in ((-2, 2) if wide >= 7 else (0,)):
            model('office/desk_ops', k)
    elif kind == 'meeting':
        model('office/map_table', 0, 1)
        model('office/bench', 0, 3)
    elif kind == 'briefing':
        for k in ((-2, 0, 2) if wide >= 7 else (0,)):
            for off in (1, 3):
                model('hangar/ready_room_chair', k, off, 180)
    elif kind == 'break':
        model('office/vending_machine', -1)
        model('office/bench', 2)
    elif kind == 'store':
        model('cargo/pallet_boxes', -1)
        model('cargo/parcels_cage', 2)
    elif kind == 'radio':
        for k, state in zip((-2, -1, 0, 1, 2), ('jukebox', 'target', 'loom', 'target', 'jukebox')):
            x, z = at(k, -1)
            if free(x, z):
                p.set(x, y, z, state if state != 'loom' else f'loom[facing={SIDE[(-dx, -dz)]}]')
        model('office/chair_office', 0, 1, 180)
    x, z = (cx, cz)
    if p.get(x, y + 2, z) == 'air':
        p.set(x, y + 2, z, 'copper_lantern[hanging=true]')


def furnish(p, x0, z0, x1, z1, floors, y0=0, step=4, stairs=True, mix=MIX, wall=WHITE, glass=CURTAIN_GLASS, first=0):
    """Rooms on every floor of a block() with outer walls x0, z0, x1, z1. Call it after the doors and links are in: partitions keep clear of them."""
    r = random.Random(x0 * 131 + z0 * 17 + floors)
    a, b = x0 + 1, x1 - 1
    n = 0
    for k in range(first, floors):
        y = y0 + k * step
        c, d = z0 + 1 + (3 if stairs and floors > 1 else 0), z1 - 1
        deep = d - c >= b - a                                           # the corridor runs front to back
        lo, hi, s, e = (a, b, c, d) if deep else (c, d, a, b)
        span = hi - lo + 1
        if span < 6 or e - s < 5:
            continue
        if deep and span >= 13:
            mid = (lo + hi) // 2
            rows = [(lo, mid - 3, mid - 2, -1), (mid + 3, hi, mid + 2, 1)]
            halls = [mid]
        elif not deep and span >= 17:
            mid = (lo + hi) // 2 + (1 if stairs and floors > 1 else 0)
            rows = [(lo + 1, mid - 3, mid - 2, -1), (mid + 3, hi, mid + 2, 1)] if not (stairs and floors > 1) else [(lo + 3, hi, lo + 2, 1)]
            halls = [mid] if not (stairs and floors > 1) else [lo]
        else:
            rows = [(lo + 3, hi, lo + 2, 1)]
            halls = [lo + 1 if not (stairs and floors > 1 and not deep) else lo]

        def cell(u, v):
            return (u, v) if deep else (v, u)

        def open_side(u, v):
            """Is there a door or an opening in the outer wall here?"""
            x, z = cell(u, v)
            s2 = p.get(x, y + 1, z)
            return s2 == 'air' or 'door' in s2
        for v in range(s + 3, e, 7):
            x, z = cell(halls[0], v)
            if p.get(x, y + 2, z) == 'air':
                p.set(x, y + 2, z, 'copper_lantern[hanging=true]')
        for u0, u1, w, way in rows:
            if u1 - u0 < 2:
                continue
            outer = u1 + 1 if way > 0 else u0 - 1
            m = max(1, round((e - s + 1) / 8.5))
            cuts = [s + (e - s + 1) * i // m for i in range(1, m)]
            cuts = [next((q for q in (v, v + 2, v - 2, v + 3, v - 3) if not any(open_side(outer, q + t) for t in (-1, 0, 1))), v) for v in cuts]
            edges = [s - 1, *cuts, e + 1]
            for v in cuts:
                for u in range(u0, u1 + 1):
                    x, z = cell(u, v)
                    for h in range(3):
                        if p.get(x, y + h, z) == 'air':
                            p.set(x, y + h, z, wall)
            for i, (v0, v1) in enumerate(zip(edges, edges[1:])):
                lobby = k == 0 and any(open_side(outer, v) for v in range(v0 + 1, v1))
                centre = (v0 + v1) // 2
                if not lobby:
                    for v in range(v0, v1 + 1):
                        x, z = cell(w, v)
                        if s <= v <= e:
                            for h in range(3):
                                if p.get(x, y + h, z) in ('air', 'copper_lantern[hanging=true]'):
                                    p.set(x, y + h, z, glass if h == 1 and v0 + 1 < v < v1 - 1 else wall)
                    x, z = cell(w, centre)
                    way2 = (-way, 0) if deep else (0, -way)
                    for t in (-1, 1):
                        xx, zz = cell(w, centre + t)
                        p.set(xx, y + 1, zz, wall)
                    p.door(x, y, z, OFFICE_DOOR, SIDE[way2])
                xa, za = cell(u0, v0 + 1)
                xb, zb = cell(u1, v1 - 1)
                kind = 'lobby' if lobby else mix[(n + r.randrange(2)) % len(mix)]
                n += 1
                if v1 - v0 > 3:
                    fit(p, 'break' if lobby and n % 2 else 'none' if lobby else kind, xa, y, za, xb, zb, (way, 0) if deep else (0, way), r)
