"""Halls: one function that draws the shell of a hangar, garage or dock hall with any of a dozen roofs, and a set of doors for its front.

hall() closes every gap by itself, hangs ribs and lamps under the roof and returns the height of the roof over any spot.
gate() fills the opening in the front, which looks south.
"""
import math

from hangars import YELLOW_Z, leaves, shop_floor, spot
from plan import *  # noqa: F401,F403
from plan import Plan, girder
from rooms import furnish
from yard import WHITE_PAINT, block

ROOFS = {
    'flat': lambda t, u, v: 0, 'gable': lambda t, u, v: 1 - t, 'arch': lambda t, u, v: math.sqrt(max(0, 1 - t * t)), 'bow': lambda t, u, v: 1 - t * t,
    'east': lambda t, u, v: u, 'west': lambda t, u, v: 1 - u, 'butterfly': lambda t, u, v: t, 'south': lambda t, u, v: v, 'north': lambda t, u, v: 1 - v,
    'long': lambda t, u, v: 1 - abs(2 * v - 1), 'barrel': lambda t, u, v: math.sqrt(max(0, 1 - (2 * v - 1) ** 2)), 'hip': lambda t, u, v: min(1, (1 - t) * 1.6, (1 - abs(2 * v - 1)) * 3),
    'mansard': lambda t, u, v: min(1, (1 - t) * 4), 'keel': lambda t, u, v: (1 - t) ** 0.6,
}


def lot(base, wide, long):
    """An empty lot with odd sides."""
    return Plan(base, wide | 1, long | 1)


def hall(p, x0, z0, x1, z1, high, roof='flat', rise=0, wall=CORRUGATED, base=PRECAST, top=HAZE, floor=EPOXY, trim=None, band=None, band_y=(5, 8), piers=0, pier=None, ribs=10, waves=1, sky=0, parapet=False, foot=2, lamps=13, gap=4,
         shape=None):
    """A building from wall to wall. roof: a name in ROOFS, over `waves` spans side by side (or behind each other for long and barrel).
    shape(x, z) may give the roof's height over the eaves instead. band: glass in the walls between the heights band_y; gap: solid wall every so many blocks. sky: a row of roof lights every so many blocks."""
    wide, long = x1 - x0, z1 - z0
    assert wide % 2 == 0, ('a hall has a middle column', x0, x1)
    along = roof in ('long', 'barrel', 'south', 'north')
    form = ROOFS.get(roof)

    def over(x, z):
        """The roof's block over a spot."""
        if shape:
            return high + 1 + round(shape(x, z))
        u, v = (x - x0) / wide, (z - z0) / long
        if waves > 1:
            if along:
                v = v * waves % 1 if v < 1 else 1
            else:
                u = u * waves % 1 if u < 1 else 1
        return high + 1 + round(rise * form(abs(2 * u - 1), u, v))
    p.floor(x0, z0, x1, z1, floor)
    for x in range(x0, x1 + 1):
        for z in range(z0, z1 + 1):
            y = over(x, z)
            edge = x in (x0, x1) or z in (z0, z1)
            low = min(over(min(x1, max(x0, x + dx)), min(z1, max(z0, z + dz))) for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            light = sky and not edge and (z - z0) % sky in (1, 2, 3) and (x - x0) % 9 in (3, 4, 5)
            p.fill(x, min(y, low + 1), z, x, y, z, FROSTED if light else top)
            if edge:
                p.fill(x, 0, z, x, y - 1, z, wall)
                p.fill(x, 0, z, x, foot - 1, z, base)
                along_wall = z - z0 if x in (x0, x1) else x - x0
                if band and along_wall % (gap + 4) >= 4 - gap % 2 - (gap > 4) and x not in (x0, x1) or band and x in (x0, x1) and z not in (z0, z1) and along_wall % (gap + 4) >= 2:
                    p.fill(x, band_y[0], z, x, min(band_y[1], y - 2), z, band)
                if trim:
                    p.set(x, high, z, trim)
                if parapet:
                    p.set(x, y + 1, z, trim or wall)
    if piers:
        for z in range(z0 + piers // 2, z1, piers):
            for x, s in ((x0, -1), (x1, 1)):
                p.fill(x + s, 0, z, x + s, high, z, pier or girder('y'))
    if ribs:
        for z in range(z0 + ribs // 2 + 1, z1 - 1, ribs):
            for x in (x0 + 1, x1 - 1):
                p.fill(x, 0, z, x, over(x, z) - 1, z, girder('y'))
            for x in range(x0 + 1, x1):
                y = over(x, z)
                p.set(x, y - 1, z, girder('x'))
                p.set(x, y - 2, z, girder('y') if (x - x0) % 5 == 0 else LATTICE)
                p.set(x, y - 3, z, girder('x'))
            if lamps:
                c = (x0 + x1) // 2
                for k in range(-(wide // 2 // lamps), wide // 2 // lamps + 1):
                    x = c + k * lamps
                    if x0 + 2 < x < x1 - 2:
                        p.set(x, over(x, z) - 4, z, LAMP)
    return over


def gate(p, x0, x1, z, high, kind='slide', state=HAZE, opened=0.6, wide=8, window=HANGAR_GLASS, frame=PRECAST, rail=True):
    """Fills the opening x0 to x1 in a wall facing south. opened: how much of it stands open.

    slide: leaves on rails; fabric: a curtain drawn up between posts; fold: a panel tipped out as an awning; roll: shutters side by side, some up;
    glass: glazed leaves; open: nothing; stack: panels raised one behind the other under the lintel."""
    p.clear(x0, 0, z, x1, high - 1, z)
    p.fill(x0 - 1, high, z, x1 + 1, high + 1, z, frame)
    for x in (x0 - 1, x1 + 1):
        p.fill(x, 0, z, x, high + 1, z, frame)
    n = x1 - x0 + 1
    if kind in ('slide', 'glass'):
        leaves(p, x0, x1, z + 1, high, wide, state, window, opened)
        if kind == 'glass':
            for x in range(x0, x1 + 1):
                for zz in (z + 1, z + 2):
                    for y in range(1, high):
                        if p.get(x, y, zz) in (state, window) and (x - x0) % 4 and y % 5:
                            p.set(x, y, zz, CURTAIN_GLASS)
    elif kind == 'fabric':
        low = round(high * opened)
        for x in range(x0, x1 + 1):
            for y in range(low, high):
                p.set(x, y, z, state if (y - low) % 4 else HAZE)
            p.set(x, low, z, HAZARD)
        for x in range(x0 + wide, x1 - wide // 2, wide):                # the posts it runs between
            p.fill(x, low, z, x, high, z, girder('y'))
            p.fill(x, low + 1, z + 1, x, high + 1, z + 1, girder('y'))
    elif kind == 'fold':
        for k in range(max(3, high // 3)):                             # the lower half hangs out, the upper half stands up from it
            p.fill(x0, high - k, z + 1 + k, x1, high - k, z + 1 + k, state)
            p.fill(x0, high - 2 * max(3, high // 3) + 2 + k, z + 1 + k, x1, high - 2 * max(3, high // 3) + 2 + k, z + 1 + k, state) if k > 1 else None
        for x in (x0, x1):
            p.fill(x, 0, z, x, high, z, girder('y'))
        p.fill(x0, high - max(3, high // 3) + 1, z + max(3, high // 3), x1, high - max(3, high // 3) + 1, z + max(3, high // 3), HAZARD)
    elif kind == 'roll':
        a, i = x0, 0
        while a < x1:
            b = min(x1, a + wide - 1)
            low = 0 if (i * 5 + 2) % 7 > 6 * opened else high - 1
            p.fill(a, low, z, b, high - 1, z, state)
            p.fill(a, low, z, b, low, z, HAZARD)
            if low == 0 and window:
                p.fill(a + 1, 3, z, b - 1, 3, z, window)
            p.fill(b + 1, 0, z, b + 1, high, z, frame) if b < x1 else None
            a, i = b + 2, i + 1
    elif kind == 'stack':
        low = high - max(1, high // 4)
        for k in range(3):
            p.fill(x0, low, z - 1 - k, x1, high - 1, z - 1 - k, state)
            p.fill(x0, low, z - 1 - k, x1, low, z - 1 - k, HAZARD if k == 0 else state)
    if kind == 'fabric' and not opened:                                # a small door for people
        p.fill(x0 + 2, 0, z, x0 + 4, 2, z, frame)
        p.door(x0 + 3, 0, z, FIRE_DOOR, 'south')
    if rail and kind in ('slide', 'glass'):
        p.fill(x0 - 2, -1, z + 1, x1 + 2, -1, z + 2, girder('x'))
    return n


def places(p, name, xs, z0, front, y=-1, line=True):
    """Parking spaces side by side, each with a yellow line out to z = front."""
    for x in xs:
        spot(p, name, x, z0, y)
        if line:
            p.fill(x, y, z0 + 2, x, -1, front, YELLOW_Z)


def gear(p, x0, x1, z0, z1):
    """What stands along both walls."""
    shop_floor(p, x0 + 2, z0 + 5, z1 - 4, 1)
    shop_floor(p, x1 - 2, z0 + 5, z1 - 4, -1)


def shops(p, x0, z0, x1, z1, floors, wall=PANEL, trim=None, door='south', glass=CURTAIN_GLASS, **k):
    """An office block with a door on the side you name. Returns its roof."""
    top = block(p, x0, z0, x1, z1, floors, wall, glass, trim=trim, high=3, door=False, **k)
    cx, cz = (x0 + x1) // 2, (z0 + z1) // 2
    x, z = {'south': (cx, z1), 'north': (cx, z0), 'east': (x1, cz), 'west': (x0, cz)}[door]
    dx, dz = (1, 0) if door in ('north', 'south') else (0, 1)
    p.fill(x - dx, 0, z - dz, x + dx, 2, z + dz, wall)
    p.door(x, 0, z, OFFICE_DOOR, door)
    return top


def offices(p, x0, z0, x1, z1, floors, wall=PANEL, trim=None, door='south', links=(), **k):
    """shops() with rooms inside. links: (which wall, z, side the door opens) for doors to the hall next to it."""
    top = shops(p, x0, z0, x1, z1, floors, wall, trim, door, **k)
    for x, z, side in links:
        link(p, x, z, side)
    furnish(p, x0, z0, x1, z1, floors)
    return top


def link(p, x, z, side, high=2, state=FIRE_DOOR):
    """A door from a hall into the building beside it: x is the shared wall, side the way it opens."""
    for zz in (z - 1, z + 1):
        if p.get(x, 1, zz) == 'air' or 'glass' in p.get(x, 1, zz):
            p.fill(x, 0, zz, x, high, zz, PRECAST)
    p.fill(x, 0, z, x, high, z, PRECAST)
    p.door(x, 0, z, state, side)


def stripes(p, x0, z0, x1, z1, y, *paints):
    """Painted bands round a building, one above the other."""
    for i, paint in enumerate(paints):
        for x in range(x0, x1 + 1):
            for z in ((z0, z1) if x not in (x0, x1) else range(z0, z1 + 1)):
                if p.get(x, y + i, z) not in ('air', FROSTED) and 'glass' not in p.get(x, y + i, z):
                    p.set(x, y + i, z, paint)


def apron(p, state=CONCRETE, joint=PRECAST, every=9):
    """The whole lot in one paving, with joints."""
    p.floor(0, 0, p.wide - 1, p.long - 1, state)
    if joint:
        for z in range(every, p.long, every):
            p.fill(0, -1, z, p.wide - 1, -1, z, joint)


def lawn(p, x0, z0, x1, z1, trees=()):
    p.floor(x0, z0, x1, z1, GRASS)
    for x, z, *h in trees:
        p.tree(x, z, 0, h[0] if h else 5)


def solar(p, over, x0, z0, x1, z1):
    """Dark panels in rows on a roof."""
    for x in range(x0, x1 + 1):
        for z in range(z0, z1 + 1):
            if (z - z0) % 4 < 3 and (x - x0) % 7 < 6:
                p.set(x, over(x, z) + 1, z, ARMOR_GLASS if (x + z) % 9 else NAVY)


def tail_slot(p, c, z, low, high, half=3, frame=HAZARD):
    """A slot over a door, open to the sky at the front, for a tall tail."""
    p.clear(c - half, low, z, c + half, high, z)
    for x in (c - half - 1, c + half + 1):
        p.fill(x, low, z, x, high + 1, z, frame)
    p.fill(c - half - 1, high + 1, z, c + half + 1, high + 1, z, frame)


def snow(p, over, x0, z0, x1, z1):
    """Snow on a roof and round the building."""
    for x in range(x0, x1 + 1):
        for z in range(z0, z1 + 1):
            if p.blocks.get((x, over(x, z) + 1, z), 'air') == 'air' and (x * 7 + z * 3) % 11:
                p.set(x, over(x, z) + 1, z, 'snow[layers=2]')


__all__ = ['WHITE_PAINT', 'apron', 'furnish', 'gate', 'gear', 'hall', 'lawn', 'link', 'lot', 'offices', 'places', 'shops', 'snow', 'solar', 'stripes', 'tail_slot']
