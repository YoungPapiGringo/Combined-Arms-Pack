"""Behind the front: headquarters, academies, memorials and the companies that build the weapons. Nothing here belongs in a battle.

Copies of real places give their scale. The memorials of the last seventy years are our own designs.
"""
import math

from halls import WHITE_PAINT, furnish, gate, hall, lawn, lot, shops, solar
from hangars_more import star
from plan import *  # noqa: F401,F403
from plan import girder, stair
from yard import BLUE_PAINT, ORANGE_PAINT, RED_PAINT, YELLOW_PAINT, block, tower

MARBLE, COLUMN, STONE, OCHRE, SLATE = 'calcite', 'quartz_pillar[axis=y]', 'smooth_stone', 'yellow_terracotta', DECK_GRAY
GOLD, BRONZE, COPPER = 'gold_block', BROWN, GREEN_ROOF
LANTERN, CEILING_LAMP = 'copper_lantern[hanging=false]', 'copper_lantern[hanging=true]'


def way(p, x0, z0, x1, z1, state=TILE):
    p.floor(min(x0, x1), min(z0, z1), max(x0, x1), max(z0, z1), state)


def wing(p, x0, z0, x1, z1, floors, wall, trim, base=None, high=4, every=3, roof=SLATE, glass=CURTAIN_GLASS, order=0, hip=0, door=False, mix=None, rooms=True, y0=0, doors=()):
    """A range of a big old house: floors of tall windows, a base, a cornice, pilasters every `order` blocks on the long sides, a hipped roof `hip` high. Returns its top."""
    top = block(p, x0, z0, x1, z1, floors, wall, glass, roof, TILE, y0, trim, every, high, door)
    if base:
        for x in range(x0, x1 + 1):
            for z in (z0, z1) if x not in (x0, x1) else range(z0, z1 + 1):
                if p.get(x, y0, z) == wall:
                    p.set(x, y0, z, base)
    for k in range(1, floors + 1):                                     # a line at every floor
        y = y0 + k * (high + 1) - 1
        if k in (1, floors):
            p.frame(x0, z0, x1, z1, y, trim)
    if order:
        for x in range(x0, x1 + 1, order):
            for z in (z0, z1):
                p.fill(x, y0, z, x, top, z, trim)
    if hip:
        for x in range(x0, x1 + 1):
            for z in range(z0, z1 + 1):
                h = min(hip, x - x0, x1 - x, z - z0, z1 - z)
                near = min(hip, max(0, min(x - x0, x1 - x, z - z0, z1 - z) - 1))
                p.fill(x, top + 1 + min(h, near + 1) if h else top + 1, z, x, top + 1 + h, z, roof)
        p.frame(x0, z0, x1, z1, top + 1, trim)
    for x, z, side in doors:
        along = side in ('south', 'north')
        p.fill(x - along, y0, z - (not along), x + along, y0 + 2, z + (not along), trim)
        p.door(x, y0, z, OFFICE_DOOR, side)
    if rooms:
        furnish(p, x0, z0, x1, z1, floors, y0, high + 1, **({'mix': mix} if mix else {}))
    return top


def columns(p, xs, z, y0, y1, r=0, state=COLUMN, cap=MARBLE):
    for x in xs:
        for dx in range(-r, r + 1):
            for dz in range(-r, r + 1):
                if abs(dx) + abs(dz) < 2 * r or not r:
                    p.fill(x + dx, y0, z + dz, x + dx, y1, z + dz, state)
        p.fill(x - r, y0, z - r, x + r, y0, z + r, cap)
        p.fill(x - r, y1, z - r, x + r, y1, z + r, cap)


def pediment(p, x0, x1, y, z, deep, state=MARBLE, roof=SLATE, field=None):
    """A low gable over a row of columns that looks south, `deep` blocks deep to the north."""
    c, n = (x0 + x1) // 2, (x1 - x0) // 2
    for x in range(x0, x1 + 1):
        h = max(0, (n - abs(x - c)) // 2)
        p.fill(x, y, z, x, y + h, z, state)
        if field and h > 1:
            p.fill(x, y + 1, z, x, y + h - 1, z, field)
        p.fill(x, y + h, z - deep, x, y + h, z, roof if h else state)
        p.set(x, y + h, z, state)


def steps(p, x0, x1, y, z, n, state=MARBLE):
    """Broad stairs that climb north from the ground to height y: their foot at z, n = y steps."""
    for k in range(n):
        zz = z - k
        p.fill(x0, 0, zz, x1, k, zz, state) if k else None
        p.fill(x0, k, zz, x1, k, zz, stair('quartz', 'north'))
    del y


def flag(p, x, z, high, *colours, y=0):
    """A flagpole; the colours run down the cloth."""
    p.fill(x, y, z, x, y + high, z, HANDRAIL)
    p.set(x, y + high + 1, z, GOLD)
    for i, paint in enumerate(colours):
        p.fill(x + 1, y + high - i, z, x + 5, y + high - i, z, paint)


def flame(p, x, z, y=0, state=BRONZE):
    """An eternal flame in a bronze dish."""
    p.fill(x - 1, y, z - 1, x + 1, y, z + 1, state)
    p.set(x, y + 1, z, 'campfire[lit=true,signal_fire=false]')


def hedge(p, x0, z0, x1, z1, high=1):
    p.fill(x0, 0, z0, x1, high - 1, z1, LEAVES)


def lamps(p, spots, y=0):
    for x, z in spots:
        p.fill(x, y, z, x, y + 2, z, HANDRAIL)
        p.set(x, y + 3, z, LANTERN)


# ---------------------------------------------------------------- headquarters and academies

def admiralty(base):
    """A long ochre palace with white columns, an arch you can drive through and a gold spire with a ship on top. After the Admiralty in St Petersburg (1823), at half its height and a third of its length."""
    p = lot(base, 141, 59)
    p.floor(0, 0, 140, 58, 'cobblestone')
    c = 70
    for a, b in ((4, 56), (84, 136)):                                  # the wings
        m = (a + b) // 2
        wing(p, a, 8, b, 28, 2, OCHRE, WHITE, STONE, order=6, hip=4, roof=GREEN_ROOF, doors=((m, 28, 'south'), (56 if a == 4 else 84, 13, 'east' if a == 4 else 'west')))
        columns(p, range(m - 10, m + 11, 4), 32, 0, 9)
        p.floor(m - 11, 29, m + 11, 33, MARBLE)
        pediment(p, m - 12, m + 12, 10, 32, 4, WHITE, GREEN_ROOF, OCHRE)
    x0, x1, z0, z1 = c - 14, c + 14, 6, 32                             # the gate tower
    p.room(x0, 0, z0, x1, 16, z1, OCHRE, 'cobblestone', WHITE)
    p.fill(x0, 0, z0, x1, 1, z1, STONE)
    p.clear(x0 + 1, 0, z0 + 1, x1 - 1, 1, z1 - 1)
    for y in (17,):
        p.frame(x0 - 1, z0 - 1, x1 + 1, z1 + 1, y, WHITE)
    for z in range(z0, z1 + 1):                                        # the way through, vaulted
        for x in range(c - 6, c + 7):
            h = 7 + round(4 * math.sqrt(max(0, 1 - ((x - c) / 6.6) ** 2)))
            p.fill(x, 0, z, x, h, z, 'air')
            p.set(x, h + 1, z, WHITE)
        for x in (c - 7, c + 7):
            p.fill(x, 0, z, x, 8, z, WHITE)
    for x in (c - 11, c + 11):                                         # rooms beside it
        p.fill(x - 1, 3, z1, x + 1, 7, z1, CURTAIN_GLASS)
        p.fill(x - 1, 11, z1, x + 1, 14, z1, CURTAIN_GLASS)
        p.fill(x - 1, 3, z0, x + 1, 7, z0, CURTAIN_GLASS)
        p.set(x, 9, 19, CEILING_LAMP)
        p.door(c - 7 if x < c else c + 7, 0, 19, OFFICE_DOOR, 'east' if x < c else 'west')
        p.put('office/desk', x, 0, 12, 0)
    p.fill(c - 5, 14, z1, c + 5, 15, z1, WHITE)
    s0, s1, t0, t1 = c - 9, c + 9, 10, 28                              # the colonnade above
    p.room(s0 + 3, 18, t0 + 3, s1 - 3, 27, t1 - 3, OCHRE, WHITE, WHITE)
    for x in range(s0, s1 + 1, 3):
        for z in (t0, t1):
            p.fill(x, 18, z, x, 26, z, COLUMN)
    for z in range(t0, t1 + 1, 3):
        for x in (s0, s1):
            p.fill(x, 18, z, x, 26, z, COLUMN)
    p.floor(s0 - 1, t0 - 1, s1 + 1, t1 + 1, WHITE, 27)
    for x in (c - 1, c, c + 1):
        for z in (t0 + 3, t1 - 3):
            p.fill(x, 20, z, x, 24, z, CURTAIN_GLASS)
    p.fill(s0 + 4, 18, 19, s0 + 4, 28, 19, 'ladder[facing=east]')
    p.door(c, 18, t0 + 3, OFFICE_DOOR, 'north')
    p.set(c, 26, 19, CEILING_LAMP)
    p.room(c - 4, 28, 15, c + 4, 34, 23, OCHRE, None, GOLD)            # lantern and spire
    p.disc(c, 19, 3, 33, WHITE_PAINT, 0)
    for z in (13, 25):
        for dx in range(-2, 3):
            for dy in range(-2, 3):
                if dx * dx + dy * dy < 6:
                    p.set(c + dx, 31 + dy, 15 if z == 13 else 23, WHITE_PAINT if (dx, dy) not in ((0, 0), (0, 1), (1, 0)) else BLACK)
    for y in range(35, 40):
        p.disc(c, 19, 5 - (y - 35) // 2, y, GOLD)
    for y in range(40, 58):
        r = 2 if y < 45 else 1 if y < 52 else 0
        p.disc(c, 19, r, y, GOLD) if r else p.set(c, y, 19, GOLD)
    p.fill(c - 2, 58, 19, c + 2, 58, 19, GOLD)                         # the ship
    p.fill(c, 59, 19, c, 60, 19, GOLD)
    p.set(c - 1, 59, 19, GOLD)
    lx = c - 9
    p.fill(lx, 0, z0 + 1, lx, 18, z0 + 1, 'ladder[facing=south]')
    p.floor(c - 6, 45, c + 6, 58, TILE)
    for x in (c - 20, c - 32, c + 20, c + 32):
        lawn(p, x - 4, 44, x + 4, 54, ((x, 49),))
    lamps(p, ((c - 9, 40), (c + 9, 40), (c - 9, 52), (c + 9, 52)))
    return p


def twin_tower_ministry(base):
    """Two glass towers of fourteen floors joined by a bridge in the sky, on a stone hall with a parade of flags. Our own design for a modern ministry of defense."""
    p = lot(base, 103, 79)
    p.floor(0, 0, 102, 78, TILE)
    top = 0
    for k, x0 in enumerate((14, 64)):
        x1 = x0 + 24
        top = wing(p, x0, 10, x1, 34, 14, HAZE, WHITE, None, high=3, every=6, rooms=False)
        for x in range(x0, x1 + 1, 6):                                 # fins of light from bottom to top
            for z in (10, 34):
                p.fill(x, 0, z, x, top + 3, z, WHITE)
        for z in range(10, 35, 6):
            for x in (x0, x1):
                p.fill(x, 0, z, x, top + 3, z, WHITE)
        p.frame(x0, 10, x1, 34, top + 3, WHITE)
        for f in range(14):
            for x in range(x0 + 5, x1 - 2, 7):
                for z in (17, 28):
                    p.set(x, f * 4 + 2, z, CEILING_LAMP)
        furnish(p, x0, 10, x1, 34, 14, first=12)
        p.fill((x0 + x1) // 2, top + 1, 22, (x0 + x1) // 2, top + 14, 22, girder('y'))
        p.set((x0 + x1) // 2, top + 15, 22, RED_LAMP)
    y = 40                                                             # the bridge
    p.room(38, y, 16, 64, y + 6, 28, CURTAIN_GLASS, LINO, WHITE)
    for x in range(38, 65, 4):
        for z in (16, 28):
            p.fill(x, y, z, x, y + 6, z, WHITE)
    p.fill(39, y - 2, 18, 63, y - 2, 26, HAZE)
    for x in (38, 64):
        p.fill(x, y, 20, x, y + 2, 24, 'air')
        p.fill(x, y + 3, 19, x, y + 3, 25, WHITE)
    for x in (45, 51, 57):
        p.set(x, y + 6, 22, 'sea_lantern')
        p.put('office/bench', x, y, 18, 0)
    p.room(38, 0, 12, 64, 11, 44, MARBLE, TILE, WHITE)                 # the hall between them
    for x in range(41, 63, 4):
        p.fill(x, 1, 44, x + 2, 10, 44, CURTAIN_GLASS)
    p.clear(49, 0, 44, 53, 3, 44)
    for x in (38, 64):
        p.fill(x, 0, 18, x, 2, 20, 'air')
    columns(p, (43, 59), 20, 0, 11, 1)
    columns(p, (43, 59), 34, 0, 11, 1)
    p.disc(51, 27, 6, -1, GOLD, 5)
    star(p, 51, 5, 13, 3, GOLD)
    p.put('office/desk', 51, 0, 18, 0)
    for z in (20, 34):
        p.set(51, 11, z, 'sea_lantern')
    p.floor(36, 45, 66, 49, WHITE, 12)                                 # a canopy
    for x in (38, 64):
        p.fill(x, 0, 49, x, 11, 49, WHITE)
    for i in range(6):
        flag(p, 16 + i * 14, 60, 12, *((RED_PAINT, WHITE_PAINT, BLUE_PAINT) if i % 2 else (BLUE_PAINT, YELLOW_PAINT)))
    lawn(p, 6, 64, 42, 74, ((12, 69), (24, 69), (36, 69)))
    lawn(p, 60, 64, 96, 74, ((66, 69), (78, 69), (90, 69)))
    return p


def alliance_headquarters(base):
    """Eight wings like the fingers of two hands that meet along a glass street, each under a long curved roof. After the NATO headquarters in Brussels (2017), at a quarter of its size."""
    p = lot(base, 117, 121)
    p.floor(0, 0, 116, 120, GRASS)
    c = 58
    for i in range(4):
        z0 = 8 + i * 25
        for s in (-1, 1):
            a, b = (6, c - 8) if s < 0 else (c + 8, 110)
            zz = z0 + (6 if s > 0 else 0)
            z1 = zz + 14
            hall_top = 0
            for f in range(3):
                y = f * 5
                p.floor(a, zz, b, z1, TILE if not f else PRECAST, y - 1)
                p.walls(a, y, zz, b, y + 4, z1, CURTAIN_GLASS)
                for x in range(a, b + 1, 5):
                    for z in (zz, z1):
                        p.fill(x, y, z, x, y + 4, z, WHITE)
                p.frame(a, zz, b, z1, y - 1 if f else 0, WHITE)
                for x in range(a + 5, b - 2, 9):
                    p.set(x, y + 3, zz + 7, CEILING_LAMP)
                hall_top = y + 4
            for x in range(a, b + 1):                                  # the roof falls away toward the end of the finger
                t = (b - x) / (b - a) if s < 0 else (x - a) / (b - a)
                t = 1 - t if s < 0 else t
                out = t if s > 0 else 1 - t
                y = hall_top + 1 + round(3 * math.cos(out * math.pi / 2 * 1.1))
                for z in range(zz - 1, z1 + 2):
                    p.set(x, y, z, HAZE if (z - zz) % 5 else LIGHT_GRAY)
                for z in (zz, z1):
                    p.fill(x, hall_top + 1, z, x, y - 1, z, CURTAIN_GLASS) if y > hall_top + 1 else None
                if x in (a, b):
                    p.fill(x, hall_top, zz, x, y - 1, z1, CURTAIN_GLASS) if y > hall_top + 1 else None
            for f in (0, 1):                                           # stairs from floor to floor beside the street
                for k in range(5):
                    x = (b - 9 + k) if s < 0 else (a + 9 - k)
                    zf = zz + 2 + f * 2
                    p.set(x, f * 5 + k, zf, stair(PLATE, 'east' if s < 0 else 'west'))
                    p.clear(x, max(f * 5 + 4, f * 5 + k + 1), zf, x, f * 5 + k + 3, zf)
            furnish(p, a if s < 0 else a + 11, zz, b - 11 if s < 0 else b, z1, 2, 0, 5, stairs=False)
            side = b if s < 0 else a
            p.fill(side, 0, zz + 6, side, 2, zz + 8, 'air')
            lawn(p, a, z1 + 2, b, min(118, z1 + 8), ((a + 8, z1 + 5), (a + 22, z1 + 5), (a + 36, z1 + 5)))
    x0, x1, z0, z1 = c - 8, c + 8, 5, 112                              # the street
    p.floor(x0, z0, x1, z1, WHITE)
    for z in range(z0, z1 + 1):
        for x in range(x0, x1 + 1):
            y = 16 + round(8 * math.sqrt(max(0, 1 - ((x - c) / 8.6) ** 2)))
            y2 = 16 + round(8 * math.sqrt(max(0, 1 - ((abs(x - c) + 1) / 8.6) ** 2)))
            p.fill(x, min(y, y2 + 1), z, x, y, z, WHITE if z % 5 == 0 or x == c else CURTAIN_GLASS)
            if z in (z0, z1):
                p.fill(x, 0, z, x, y - 1, z, WHITE if (x - c) % 4 == 0 else CURTAIN_GLASS)
        for x in (x0, x1):
            for y in range(0, 16):
                if p.get(x, y, z) == 'air' and not any(8 + i * 25 + d + 6 <= z <= 8 + i * 25 + d + 8 and y < 3 for i in range(4) for d in ((0,) if x == x0 else (6,))):
                    p.set(x, y, z, CURTAIN_GLASS if z % 5 else WHITE)
    p.fill(c - 2, 0, z1, c + 2, 4, z1, WHITE)
    p.clear(c - 1, 0, z1, c + 1, 2, z1)
    for z in range(16, 108, 18):
        p.tree(c - 4, z, 0, 6)
        p.put('office/bench', c + 4, 0, z, 90)
        p.set(c + 5, 0, z + 8, LANTERN)
    p.floor(c - 14, 113, c + 14, 120, TILE)
    for t in range(0, 360, 45):                                        # a compass rose in the ground
        for k in range(1, 4):
            p.set(c + round(k * math.cos(math.radians(t))), -1, 117 + round(k * math.sin(math.radians(t))), BLUE_PAINT)
    return p


def strategic_command(base):
    """A glass and stone wedge five floors high, and under it a command floor nine blocks down with a wall of screens. After the headquarters at Offutt, Nebraska, in our own form."""
    p = lot(base, 91, 87)
    p.floor(0, 0, 90, 86, GRASS)
    x0, x1, z0, z1 = 10, 80, 10, 48
    top = wing(p, x0, z0, x1, z1, 5, LIGHT_GRAY, WHITE, HAZE, high=4, every=4, rooms=False)
    for x in range(36, 55):                                            # an atrium cut through the middle, under a slanted glass wedge
        p.fill(x, 0, z0 + 5, x, top, z1, 'air')
        for z in range(z1 - 14, z1 + 13):
            y = round((z1 + 12 - z) * 27 / 26)
            p.set(x, y, z, WHITE if (x - 36) % 6 == 0 or y % 6 == 0 else CURTAIN_GLASS)
            if x in (36, 54):
                p.fill(x, 0, z, x, y, z, WHITE if z % 6 == 0 else CURTAIN_GLASS)
        for z in range(z0 + 5, z1 - 14):
            p.set(x, top + 1, z, WHITE if (x - 36) % 6 == 0 or z % 6 == 0 else CURTAIN_GLASS)
        p.fill(x, 0, z0 + 5, x, top, z0 + 5, LIGHT_GRAY)
    for f in range(5):                                                 # balconies to the atrium
        y = f * 5 - 1
        for x in (35, 55):
            for z in range(z0 + 6, z1):
                p.fill(x, y + 1, z, x, y + 4, z, 'air' if f else 'air')
                p.set(x, y + 1, z, HANDRAIL) if f else None
        furnish(p, x0, z0 + 4, 34, z1, 1, f * 5, 5, stairs=False, mix=('ops', 'office', 'ops', 'meeting', 'radio'))
        furnish(p, 56, z0 + 4, x1, z1, 1, f * 5, 5, stairs=False, mix=('ops', 'office', 'briefing', 'office', 'break'))
        for z in (z0 + 14, z0 + 28):
            for x in (22, 68):
                if p.get(x, y + 4, z) == 'air':
                    p.set(x, y + 4, z, CEILING_LAMP)
    p.floor(37, z0 + 6, 53, z1 + 11, TILE)
    p.fill(43, 0, z1 + 9, 47, 4, z1 + 12, WHITE)
    p.clear(44, 0, z1 + 8, 46, 2, z1 + 12)
    p.disc(45, z1 - 6, 5, -1, NAVY, 4)
    p.put('office/desk', 45, 0, z0 + 9, 0)
    # the command floor
    b0, b1, d0, d1 = 22, 68, 14, 46
    p.fill(b0, -12, d0, b1, -2, d1, CONCRETE)
    p.clear(b0 + 1, -11, d0 + 1, b1 - 1, -4, d1 - 1)
    p.fill(b0 + 1, -12, d0 + 1, b1 - 1, -12, d1 - 1, LINO)
    p.fill(b0 + 3, -9, d0 + 1, b1 - 3, -5, d0 + 1, 'black_stained_glass')
    for x in range(b0 + 3, b1 - 2, 8):
        p.fill(x, -9, d0 + 1, x, -5, d0 + 1, HAZE)
    for k, x in enumerate(range(b0 + 4, b1 - 4, 8)):
        for y in (-6, -7, -8):
            p.fill(x + k % 3, y, d0 + 1, x + 2 + k % 4, y, d0 + 1, ('cyan_stained_glass', 'light_blue_stained_glass', 'orange_stained_glass')[(k + y) % 3])
    for i, z in enumerate((d0 + 8, d0 + 14, d0 + 20)):                 # three rows, each one step higher
        p.fill(b0 + 1, -11, z - 1, b1 - 1, -12 + i, z + 4 if i < 2 else d1 - 1, PRECAST) if i else None
        for x in range(b0 + 6, b1 - 5, 5):
            p.put('office/desk_ops', x, -11 + i, z, 180)
    p.fill(b0 + 1, -11, d0 + 19, b1 - 1, -10, d1 - 1, PRECAST)
    for x in range(b0 + 6, b1 - 4, 9):
        for z in (d0 + 6, d0 + 17, d0 + 28):
            p.set(x, -4, z, CEILING_LAMP)
    for i in range(9):                                                 # the stair down from the hall
        p.fill(49, -1 - i, z0 + 12 + i, 51, -1 - i, z0 + 12 + i, stair(PLATE, 'north'))
        p.clear(49, -i, z0 + 12 + i, 51, min(-1, 3 - i), z0 + 12 + i)
    p.clear(49, -9, z0 + 21, 51, -7, z0 + 22)
    for x in (48, 52):
        p.fill(x, 0, z0 + 11, x, 0, z0 + 20, HANDRAIL)
    p.fill(48, 0, z0 + 20, 52, 0, z0 + 20, HANDRAIL)
    # outside: dishes, flags, a pool
    for x, z in ((20, 66), (70, 66)):
        p.tube(x, z, 5, 0, 2, PRECAST, None)
        p.dome(x, z, 6, 3, WHITE)
    way(p, 42, 61, 48, 86)
    for i in range(3):
        flag(p, 32 - i * 6, 80, 12, RED_PAINT, WHITE_PAINT, BLUE_PAINT)
        flag(p, 54 + i * 6, 80, 12, BLUE_PAINT, WHITE_PAINT)
    for x in (6, 30, 60, 84):
        p.tree(x, 74, 0, 6)
    return p


def horse_guards(base):
    """A pale stone palace with a clock turret over a low arch, two pavilions, and a gravel parade ground in front. After Horse Guards in London (1759), at half its size."""
    p = lot(base, 103, 83)
    p.floor(0, 0, 102, 82, 'gravel')
    c = 51
    p.floor(4, 6, 98, 40, 'cobblestone')
    for a, b, f, z1 in ((28, 74, 3, 30), (8, 24, 3, 32), (78, 94, 3, 32), (25, 27, 2, 26), (75, 77, 2, 26)):
        if b - a > 5:
            wing(p, a, 10, b, z1, f, MARBLE, WHITE, STONE, high=4, every=4, hip=4, roof=SLATE, rooms=False)
    for a, b in ((24, 28), (74, 78)):                                  # low links between them
        p.fill(a, 0, 12, b, 9, 26, MARBLE)
        p.fill(a + 1, 0, 13, b - 1, 8, 25, 'air')
        p.floor(a, 12, b, 26, SLATE, 10)
        p.fill(a, 0, 18, a, 2, 20, 'air')
        p.fill(b, 0, 18, b, 2, 20, 'air')
        p.set((a + b) // 2, 8, 19, CEILING_LAMP)
        p.floor(a, 12, b, 26, TILE)
    for z in range(10, 31):                                            # three arches through the middle
        for m, r, h in ((c, 4, 4), (c - 10, 2, 3), (c + 10, 2, 3)):
            for x in range(m - r - 1, m + r + 2):
                y = h + round(r * 0.7 * math.sqrt(max(0, 1 - ((x - m) / (r + 0.6)) ** 2)))
                inside = abs(x - m) <= r
                p.fill(x, 0, z, x, y + 1, z, WHITE)
                if inside:
                    p.fill(x, 0, z, x, y, z, 'air')
                    p.set(x, -1, z, 'cobblestone')
    for x in (c - 3, c + 3):
        p.set(x, 3, 20, 'copper_lantern[hanging=false]') if p.get(x, 2, 20) != 'air' else None
    for x, side in ((c - 5, 'east'), (c + 5, 'west'), (c - 7, 'west'), (c + 7, 'east'), (c - 13, 'east'), (c + 13, 'west')):
        p.door(x, 0, 14, OFFICE_DOOR, side)
    for x in (16, 86):
        p.fill(x - 1, 0, 32, x + 1, 2, 32, WHITE)
        p.door(x, 0, 32, OFFICE_DOOR, 'south')
    furnish(p, 28, 10, c - 13, 30, 1, 0, 5, stairs=False)
    furnish(p, c + 13, 10, 74, 30, 1, 0, 5, stairs=False)
    for y in (10,):
        furnish(p, 28, 10, 74, 30, 1, y, 5, stairs=False)
    furnish(p, 8, 10, 24, 32, 3, 0, 5)
    furnish(p, 78, 10, 94, 32, 3, 0, 5)
    p.fill(31, 5, 11, 31, 10, 11, 'ladder[facing=south]')               # the way down to the west half of the middle floor
    p.clear(31, 7, 12, 31, 7, 12)
    pediment(p, c - 13, c + 13, 15, 31, 2, WHITE, SLATE, MARBLE)
    p.fill(c - 13, 15, 29, c + 13, 15, 30, WHITE)
    for x in range(c - 12, c + 13, 6):
        p.fill(x, 0, 31, x, 14, 31, COLUMN)
    y0 = 16                                                            # the turret
    p.room(c - 5, y0, 15, c + 5, y0 + 9, 25, MARBLE, None, WHITE)
    for z, face in ((14, 15), (26, 25)):
        for dx in range(-3, 4):
            for dy in range(-3, 4):
                if dx * dx + dy * dy < 11:
                    p.set(c + dx, y0 + 6 + dy, face, WHITE_PAINT if dx * dx + dy * dy < 7 else BLACK)
        p.fill(c, y0 + 6, face, c, y0 + 8, face, BLACK)
        p.fill(c, y0 + 6, face, c + 1, y0 + 6, face, BLACK)
        del z
    p.tube(c, 20, 4, y0 + 10, y0 + 15, COLUMN, None)
    for t in range(0, 8):
        x, z = c + round(4 * math.cos(math.radians(t * 45 + 22))), 20 + round(4 * math.sin(math.radians(t * 45 + 22)))
        p.fill(x, y0 + 11, z, x, y0 + 14, z, 'air')
    p.dome(c, 20, 4, y0 + 16, SLATE)
    p.fill(c, y0 + 20, 20, c, y0 + 23, 20, GOLD)
    for x in (c - 7, c + 7):                                           # two stone boxes for the guards on horseback
        p.fill(x - 1, 0, 35, x + 1, 5, 38, MARBLE)
        p.clear(x, 0, 36, x, 3, 38)
        p.fill(x - 1, 6, 35, x + 1, 6, 38, SLATE)
    for x in range(8, 100, 14):
        p.set(x, 0, 78, 'stone_brick_wall')
        p.set(x, 1, 78, LANTERN)
        p.fill(x + 1, 0, 78, min(98, x + 13), 0, 78, 'copper_chain[axis=x]') if x + 13 < 100 else None
    p.clear(c - 6, 0, 78, c + 6, 1, 78)
    p.frame(12, 46, 90, 74, -1, WHITE)
    return p


def academy_chapel(base):
    """A white chapel under a green copper dome 57 high with gold on top, for midshipmen, with a crypt below. After the chapel of the US Naval Academy in Annapolis (1908), a little smaller."""
    p = lot(base, 73, 85)
    p.floor(0, 0, 72, 84, GRASS)
    c, cz = 36, 36
    y0 = 4
    r = 15
    p.floor(c - 22, 12, c + 22, 60, STONE)
    for a, b, d0, d1 in ((c - 20, c + 20, cz - 9, cz + 9), (c - 9, c + 9, cz - 20, cz + 20), (c - 14, c + 14, cz - 14, cz + 14)):
        p.fill(a, 0, d0, b, y0 - 1, d1, STONE)                         # the platform, with the crypt inside
    arms = lambda x, z: abs(x - c) <= 20 and abs(z - cz) <= 9 or abs(x - c) <= 9 and abs(z - cz) <= 20 or abs(x - c) <= 14 and abs(z - cz) <= 14
    for x in range(c - 21, c + 22):
        for z in range(cz - 21, cz + 22):
            if not arms(x, z):
                continue
            edge = not all(arms(x + dx, z + dz) for dx in (-1, 0, 1) for dz in (-1, 0, 1))
            p.set(x, y0 - 1, z, TILE)
            if edge:
                p.fill(x, y0, z, x, y0 + 13, z, WHITE)
                along = x if abs(z - cz) in (20, 9, 14) and abs(x - c) not in (20, 9, 14) else z
                if (along - (c if along == x else cz)) % 5 not in (0, 1) and abs(x - c) != 14:
                    p.fill(x, y0 + 3, z, x, y0 + 9, z, CURTAIN_GLASS)
            p.set(x, y0 + 14, z, WHITE if edge else SLATE)
            if edge:
                p.set(x, y0 + 15, z, WHITE)
    for x in range(c - r - 1, c + r + 2):                              # the drum and the dome
        for z in range(cz - r - 1, cz + r + 2):
            d = math.hypot(x - c, z - cz)
            if d < r - 1.5:
                p.set(x, y0 + 14, z, 'air')
    for y in range(y0 + 14, y0 + 25):
        p.disc(c, cz, r - 1, y, WHITE, r - 2)
        if y0 + 17 <= y <= y0 + 22:
            for t in range(0, 360, 15):
                x, z = c + round((r - 1) * math.cos(math.radians(t))), cz + round((r - 1) * math.sin(math.radians(t)))
                p.set(x, y, z, CURTAIN_GLASS)
    p.disc(c, cz, r, y0 + 25, WHITE, r - 3)
    for t in range(0, 360, 15):
        x, z = c + round(r * math.cos(math.radians(t + 7))), cz + round(r * math.sin(math.radians(t + 7)))
        p.fill(x, y0 + 15, z, x, y0 + 24, z, COLUMN)
    for x in range(c - r, c + r + 1):
        for z in range(cz - r, cz + r + 1):
            d = math.hypot(x - c, z - cz)
            y = lambda q: round(18 * math.sqrt(max(0, 1 - (q / (r - 0.4)) ** 2)))
            if d < r - 0.5:
                rib = min(math.degrees(math.atan2(z - cz, x - c)) % 30, 30 - math.degrees(math.atan2(z - cz, x - c)) % 30) * math.pi / 180 * d < 0.7
                p.fill(x, y0 + 26 + min(y(d), y(d + 1) + 1), z, x, y0 + 26 + y(d), z, WHITE if rib and d > 3 else COPPER)
    p.tube(c, cz, 3, y0 + 44, y0 + 48, COLUMN, None)                   # the lantern
    for dx, dz in ((3, 0), (-3, 0), (0, 3), (0, -3)):
        p.fill(c + dx, y0 + 45, cz + dz, c + dx, y0 + 47, cz + dz, 'air')
    p.set(c, y0 + 45, cz, LAMP)
    p.dome(c, cz, 3, y0 + 49, GOLD)
    p.fill(c, y0 + 52, cz, c, y0 + 53, cz, GOLD)
    steps(p, c - 8, c + 8, y0, cz + 27, y0)                            # the way up
    p.fill(c - 9, 0, cz + 21, c + 9, y0 - 1, cz + 23, STONE)
    p.floor(c - 9, cz + 21, c + 9, cz + 23, MARBLE, y0 - 1)
    p.fill(c - 9, 0, cz + 24, c - 9, y0, cz + 27, MARBLE)
    p.fill(c + 9, 0, cz + 24, c + 9, y0, cz + 27, MARBLE)
    columns(p, (c - 8, c - 4, c + 4, c + 8), cz + 23, y0, y0 + 12)
    pediment(p, c - 10, c + 10, y0 + 13, cz + 23, 3, WHITE, COPPER)
    p.fill(c - 2, y0, cz + 20, c + 2, y0 + 5, cz + 20, BRONZE)
    p.clear(c - 1, y0, cz + 20, c + 1, y0 + 3, cz + 20)
    for z in range(cz - 6, cz + 18, 3):                                # pews
        for s in (-1, 1):
            a, b = sorted((c + s * 3, c + s * 8))
            p.fill(a, y0, z, b, y0, z, stair('mangrove', 'south'))
    p.fill(c - 5, y0, cz - 17, c + 5, y0, cz - 13, MARBLE)             # the altar
    p.fill(c - 2, y0 + 1, cz - 16, c + 2, y0 + 1, cz - 16, GOLD)
    p.put('office/lectern_flag', c - 4, y0 + 1, cz - 14, 0)
    for x, z in ((c - 12, cz), (c + 12, cz), (c, cz + 12), (c, cz - 11)):
        p.set(x, y0 + 13 if abs(x - c) > 9 or abs(z - cz) > 13 else y0 + 13, z, CEILING_LAMP) if p.get(x, y0 + 14, z) != 'air' else None
    p.clear(c - 9, -4, cz - 8, c + 9, y0 - 2, cz + 8)                  # the crypt: a black tomb on dolphins, in a ring of dark columns
    p.floor(c - 9, cz - 8, c + 9, cz + 8, WHITE, -5)
    p.fill(c - 10, -5, cz - 9, c + 10, y0 - 1, cz - 9, STONE)
    p.fill(c - 10, -5, cz + 9, c + 10, y0 - 2, cz + 9, STONE)
    p.fill(c - 10, -5, cz - 8, c - 10, y0 - 1, cz + 8, STONE)
    p.fill(c + 10, -5, cz - 8, c + 10, y0 - 1, cz + 8, STONE)
    for t in range(0, 360, 45):
        x, z = c + round(6 * math.cos(math.radians(t))), cz + round(6 * math.sin(math.radians(t)))
        p.fill(x, -4, z, x, y0 - 2, z, BLACK)
    p.fill(c - 2, -4, cz - 1, c + 2, -3, cz + 1, BLACK)
    p.fill(c - 1, -2, cz, c + 1, -2, cz, BLACK)
    for x, z in ((c - 8, cz - 7), (c + 8, cz - 7), (c - 8, cz + 7), (c + 8, cz + 7)):
        p.set(x, -4, z, LANTERN)
    for i in range(8):                                                 # the stair down, inside the west arm
        p.fill(c - 19 + i, y0 - 1 - i, cz - 1, c - 19 + i, y0 - 1 - i, cz + 1, stair(PLATE, 'west'))
        p.clear(c - 19 + i, y0 - i, cz - 1, c - 19 + i, max(y0 - i + 2, y0 - 1 if i < 9 else 0), cz + 1)
        p.fill(c - 19 + i, y0 - 2 - i, cz - 1, c - 19 + i, y0 - 2 - i, cz + 1, STONE)
    p.clear(c - 11, -4, cz - 1, c - 10, -1, cz + 1)
    for z in (cz - 2, cz + 2):
        p.fill(c - 17, y0, z, c - 11, y0, z, HANDRAIL)
    p.fill(c - 11, y0, cz - 1, c - 11, y0, cz + 1, HANDRAIL)
    way(p, c - 3, cz + 28, c + 3, 84)
    for z in (68, 78):
        for x in (12, 24, 48, 60):
            p.tree(x, z, 0, 6)
    p.put('base/statue_anchor', c - 8, 0, 70, 0)
    p.put('base/statue_anchor', c + 8, 0, 70, 0)
    return p


def cadet_castle(base):
    """Gray granite with battlements, pointed windows and a gate tower, round a square where the corps falls in. After the United States Military Academy, West Point."""
    p = lot(base, 101, 91)
    p.floor(0, 0, 100, 90, GRASS)
    wall, dark = 'stone_bricks', 'andesite'

    def battlements(a, z0, b, z1, y):
        for x in range(a, b + 1):
            for z in (z0, z1):
                if (x - a) % 3 != 2:
                    p.set(x, y, z, wall)
        for z in range(z0, z1 + 1):
            for x in (a, b):
                if (z - z0) % 3 != 2:
                    p.set(x, y, z, wall)
    for a, z0, b, z1, f in ((8, 8, 92, 24, 3), (8, 24, 24, 62, 3), (76, 24, 92, 62, 3)):
        top = wing(p, a, z0, b, z1, f, wall, dark, dark, high=4, every=4, roof='cobblestone', rooms=False)
        battlements(a, z0, b, z1, top + 2)
        for x in range(a, b + 1, 8):                                   # buttresses
            for z in ((z0 - 1, z1 + 1) if z0 == 8 else ()):
                if z != z1 + 1 or 24 < x < 76:
                    p.fill(x, 0, z, x, top - 2, z, dark)
        for z in range(z0 + 4, z1, 8):
            for x in ((a - 1,) if a == 8 else (b + 1,)):
                p.fill(x, 0, z, x, top - 2, z, dark)
    p.fill(9, 0, 24, 23, 3, 24, wall)
    p.fill(77, 0, 24, 91, 3, 24, wall)
    for f in range(3):                                                 # ways from range to range
        for x in (16, 84):
            p.clear(x - 1, f * 5, 24, x + 1, f * 5 + 2, 24)
    for x, z in ((8, 8), (92, 8), (8, 62), (92, 62)):                  # corner towers
        p.tube(x, z, 5, 0, 21, wall, None)
        rect = (9, 91, 9, 23) if z == 8 else (9, 23, 25, 61) if x == 8 else (77, 91, 25, 61)
        for dx in range(-5, 6):                                        # every corner room gets a round nook
            for dz in range(-5, 6):
                xx, zz = x + dx, z + dz
                inside = rect[0] <= xx <= rect[1] and rect[2] <= zz <= rect[3]
                for f in range(3):
                    if inside or math.hypot(dx, dz) < 4.4:
                        p.clear(xx, f * 5, zz, xx, f * 5 + 3, zz)
                        p.set(xx, f * 5 - 1, zz, TILE)
        p.disc(x, z, 5, 22, dark)
        for t in range(0, 360, 30):
            p.set(x + round(5 * math.cos(math.radians(t))), 23, z + round(5 * math.sin(math.radians(t))), wall)
    c = 50                                                             # the great tower over the back range
    p.room(c - 9, 0, 5, c + 9, 33, 27, wall, TILE, dark)
    for z in range(5, 28):
        for x in range(c - 3, c + 4):
            p.fill(x, 0, z, x, 5 + (3 - abs(x - c)), z, 'air')
    for x in (c - 4, c + 4):
        p.fill(x, 0, 6, x, 8, 26, wall)
    p.floor(c - 8, 6, c + 8, 26, TEAK, 9)
    p.clear(c - 7, 9, 7, c - 6, 9, 9)
    for y in (12, 20, 27):
        for z in (5, 27):
            for x in (c - 5, c, c + 5):
                p.fill(x - 1, y, z, x + 1, y + 3, z, CURTAIN_GLASS)
                p.set(x, y + 4, z, CURTAIN_GLASS)
    for x in (c - 9, c + 9):
        for z in (5, 27):
            p.fill(x - 1, 0, z - 1, x + 1, 37, z + 1, wall)
            p.fill(x, 38, z, x, 40, z, dark)
    battlements(c - 9, 5, c + 9, 27, 35)
    p.door(c - 4, 0, 16, OFFICE_DOOR, 'east')
    p.door(c + 4, 0, 16, OFFICE_DOOR, 'west')
    p.fill(c - 8, 0, 8, c - 8, 9, 8, 'ladder[facing=east]')
    p.fill(c - 8, 9, 8, c - 8, 9, 8, 'ladder[facing=east]')
    for x, side in ((c - 9, 'west'), (c + 9, 'east')):
        p.door(x, 0, 12, OFFICE_DOOR, side)
        p.fill(x, 5, 12, x, 6, 12, 'air')
        p.fill(x, 10, 12, x, 11, 12, 'air')
    for a, z0, b, z1 in ((8, 8, c - 9, 24), (c + 9, 8, 92, 24), (8, 24, 24, 62), (76, 24, 92, 62)):
        furnish(p, a, z0, b, z1, 3, 0, 5, mix=('office', 'briefing', 'office', 'meeting', 'briefing'))
    p.set(c, 32, 16, CEILING_LAMP)
    p.set(c - 6, 8, 20, CEILING_LAMP)
    p.set(c + 6, 8, 20, CEILING_LAMP)
    flag(p, c, 16, 12, RED_PAINT, WHITE_PAINT, BLUE_PAINT, y=35)
    p.floor(25, 25, 75, 72, 'cobblestone')                             # the square and the front wall
    p.floor(29, 29, 71, 66, GRASS)
    way(p, c - 2, 25, c + 2, 90, 'cobblestone')
    way(p, 25, 46, 75, 48, 'cobblestone')
    p.disc(c, 47, 5, -1, 'cobblestone')
    p.fill(c - 1, 0, 46, c + 1, 1, 48, dark)                           # a stone with an empty saddle block on it
    p.fill(c, 2, 47, c, 3, 47, wall)
    p.set(c, 4, 47, GOLD)
    for a, b in ((13, c - 6), (c + 6, 87)):
        p.fill(a, 0, 62, b, 5, 62, wall)
        for x in range(a, b + 1):
            if x % 3 != 2:
                p.set(x, 6, 62, wall)
    for x in (c - 5, c + 5):
        p.fill(x - 1, 0, 61, x + 1, 9, 63, wall)
        p.fill(x, 10, 62, x, 11, 62, dark)
    p.clear(25, 0, 62, 28, 3, 62)
    p.clear(72, 0, 62, 75, 3, 62)
    for x in (18, 34, 66, 82):
        p.tree(x, 78, 0, 7)
    return p


def intelligence_headquarters(base):
    """Two cubes of black glass that show nothing but the sky, inside a double fence, with a white ball on the roof and one small way in. After the National Security Agency at Fort Meade, Maryland, at a third of its size."""
    p = lot(base, 99, 91)
    p.floor(0, 0, 98, 90, ASPHALT)
    for x0, z0, w, d, f in ((12, 10, 40, 30, 9), (52, 20, 32, 34, 7)):
        x1, z1 = x0 + w, z0 + d
        top = f * 4 - 1
        for k in range(f):
            y = k * 4
            p.floor(x0, z0, x1, z1, TILE, y - 1)
        p.walls(x0, 0, z0, x1, top + 2, z1, ONE_WAY)
        for y in range(3, top + 3, 4):
            p.frame(x0, z0, x1, z1, y, BLACK)
        for x in range(x0, x1 + 1, 8):
            for z in (z0, z1):
                p.fill(x, 0, z, x, top + 2, z, BLACK)
        for z in range(z0, z1 + 1, 8):
            for x in (x0, x1):
                p.fill(x, 0, z, x, top + 2, z, BLACK)
        p.fill(x1, 0, z1, x1, top + 2, z1, BLACK)
        p.floor(x0, z0, x1, z1, DECK_GRAY, top)
        for k in range(f - 1):                                         # stairs along the back
            y, z = k * 4, z0 + 1 + k % 2
            for i in range(4):
                a = x1 - 3 - i if k % 2 else x1 - 6 + i
                p.set(a, y + i, z, stair(PLATE, 'west' if k % 2 else 'east'))
                p.clear(a, max(y + 3, y + i + 1), z, a, y + i + 3, z)
        for k in range(f):
            for x in range(x0 + 6, x1 - 3, 9):
                for z in (z0 + 9, z0 + 21):
                    p.set(x, k * 4 + 2, z, CEILING_LAMP)
        furnish(p, x0, z0, x1, z1, 2, mix=('ops', 'radio', 'ops', 'office', 'radio', 'store'))
    p.clear(52, 0, 29, 52, 2, 31)                                      # from one into the other
    p.tube(32, 25, 5, 36, 38, PRECAST, None)                           # the ball
    p.dome(32, 25, 6, 39, WHITE)
    for i in range(4):
        x = 58 + i * 7
        p.fill(x, 28, 26, x, 34 + i % 2 * 4, 26, girder('y'))
        p.set(x, 35 + i % 2 * 4, 26, RED_LAMP)
    # the visitors' house: the only way in
    p.room(60, 0, 58, 74, 5, 72, WHITE, TILE, DECK_GRAY)
    for z in range(60, 71, 3):
        p.fill(60, 1, z, 60, 3, z + 1, CURTAIN_GLASS)
        p.fill(74, 1, z, 74, 3, z + 1, CURTAIN_GLASS)
    p.fill(65, 0, 72, 69, 3, 72, WHITE)
    p.clear(66, 0, 72, 68, 2, 72)
    for x in (63, 66, 69):                                             # turnstiles
        p.fill(x, 0, 64, x + 1, 0, 65, HAZE)
    p.set(67, 5, 65, 'sea_lantern')
    p.set(67, 5, 69, 'sea_lantern')
    p.room(65, 0, 54, 69, 4, 58, CURTAIN_GLASS, TILE, WHITE)
    p.clear(66, 0, 54, 68, 2, 54)
    p.clear(66, 0, 58, 68, 2, 58)
    for d in (3, 6):                                                   # two fences
        for z in range(d, 76 - d + 3):
            for x in (d, 98 - d):
                p.fill(x, 0, z, x, 2, z, CHAINLINK)
                p.set(x, 3, z, RAZOR)
        for x in range(d, 99 - d):
            for z in (d, 78 - d):
                if z == d or not 59 < x < 75:
                    p.fill(x, 0, z, x, 2, z, CHAINLINK)
                    p.set(x, 3, z, RAZOR)
    for x in (59, 75):
        p.fill(x, 0, 72, x, 3, 76, PRECAST)
    for x, z in ((4, 40), (94, 40), (30, 4), (70, 4)):
        p.put('base/camera_pole', x + (1 if x < 50 else -1), 0, z + 1, 0)
    for x in range(8, 58, 6):                                          # a car park with nobody in it
        p.fill(x, -1, 80, x, -1, 88, WHITE)
    p.put('base/guard_booth', 80, 0, 82, 0)
    p.put('base/barrier_arm', 84, 0, 82, 0)
    return p


def space_operations(base):
    """A ring of glass two floors high round a planetarium of a control room, with three white balls behind. Our own design for a space force."""
    p = lot(base, 95, 103)
    p.floor(0, 0, 94, 102, GRASS)
    c, cz, r0, r1 = 47, 54, 27, 38
    p.disc(c, cz, r1, -1, TILE)
    p.disc(c, cz, r0 - 1, -1, GRASS)
    for x in range(c - r1, c + r1 + 1):
        for z in range(cz - r1, cz + r1 + 1):
            d = math.hypot(x - c, z - cz)
            if not r0 - 0.5 <= d < r1 + 0.5:
                continue
            a = math.degrees(math.atan2(z - cz, x - c)) % 15
            post = min(a, 15 - a) * math.pi / 180 * d < 0.6
            if d >= r1 - 0.5 or d < r0 + 0.5:
                p.fill(x, 0, z, x, 9, z, WHITE if post else CURTAIN_GLASS)
                for y in (4, 9):
                    p.set(x, y, z, WHITE)
            p.set(x, 4, z, WHITE)
            p.set(x, 10, z, DECK_GRAY if r0 + 1 <= d < r1 - 0.5 else WHITE)
            if r0 + 2 < d < r1 - 2 and round(d) % 3 == 0 and a < 11:
                p.set(x, 11, z, NAVY)
    for t in range(0, 360, 20):                                        # what stands in the ring
        x, z = c + round((r0 + r1) / 2 * math.cos(math.radians(t))), cz + round((r0 + r1) / 2 * math.sin(math.radians(t)))
        yaw = (t + 90) % 360
        p.set(x, 3, z, CEILING_LAMP)
        p.set(x, 9, z, CEILING_LAMP)
        x2, z2 = c + round((r1 - 3) * math.cos(math.radians(t))), cz + round((r1 - 3) * math.sin(math.radians(t)))
        if abs(t - 90) > 15:
            p.put('office/desk_ops' if t % 40 else 'office/desk', x2, 0, z2, yaw)
            p.put('office/desk' if t % 40 else 'office/map_table', x2, 5, z2, yaw)
    for s in (-1, 1):                                                  # stairs up, on both sides
        for i in range(5):
            z = cz + 4 - i
            x = c + s * (r0 + 3)
            p.fill(min(x, x + s), i, z, max(x, x + s), i, z, stair(PLATE, 'north'))
            p.clear(min(x, x + s), max(i + 1, 4), z, max(x, x + s), i + 3, z)
    rd = 15                                                            # the control room
    p.disc(c, cz, rd, -1, LINO)
    p.tube(c, cz, rd, 0, 3, NAVY, None)
    for x in range(c - rd, c + rd + 1):
        for z in range(cz - rd, cz + rd + 1):
            d = math.hypot(x - c, z - cz)
            if d < rd + 0.4:
                y = lambda q: 4 + round(12 * math.sqrt(max(0, 1 - (q / (rd + 0.5)) ** 2)))
                p.fill(x, min(y(d), y(d + 1) + 1), z, x, y(d), z, NAVY if (x * 7 + z * 13) % 29 else LAMP)
    for t in range(200, 341, 4):                                       # a curved screen
        x, z = c + round((rd - 1.4) * math.cos(math.radians(t))), cz + round((rd - 1.4) * math.sin(math.radians(t)))
        p.fill(x, 2, z, x, 6, z, 'black_stained_glass' if t % 24 else 'cyan_stained_glass')
    for k, rr in enumerate((4, 8)):
        for t in range(20, 161, 35 if k == 0 else 20):
            x, z = c + round(rr * math.cos(math.radians(t))), cz + round(rr * math.sin(math.radians(t)))
            if abs(x - c) > 1:
                p.put('office/desk_ops', x, 0, z, 180)
    for z0, z1 in ((cz + rd - 1, cz + r0 + 1),):                       # a glass passage to it, and the way in
        p.room(c - 3, 0, z0, c + 3, 3, z1, CURTAIN_GLASS, TILE, WHITE)
        p.clear(c - 2, 0, z0 - 1, c + 2, 3, z1)
        p.fill(c - 3, 4, z0, c + 3, 4, z1, WHITE)
    p.fill(c - 3, 0, cz + r1 - 1, c + 3, 3, cz + r1 + 1, WHITE)
    p.clear(c - 2, 0, cz + r1 - 2, c + 2, 2, cz + r1 + 1)
    p.floor(c - 3, cz + r1 - 1, c + 3, 102, TILE)
    for x, r in ((c - 28, 7), (c, 9), (c + 28, 7)):                    # the balls
        z = 10 if r == 9 else 9
        p.tube(x, z, r - 2, 0, 1, PRECAST, None)
        for y in range(-r, r + 1):
            q = round(math.sqrt(max(0, r * r - y * y)))
            if y + r + 1 >= 0 and q:
                p.disc(x, z, q, y + r + 1, WHITE, q - 2 if abs(y) < r - 1 else None)
    for x, z in ((8, 92), (20, 97), (74, 97), (86, 92)):
        p.tree(x, z, 0, 6)
    return p


def officers_club(base):
    """A white house with two floors of verandas on tall columns, a ballroom, a garden and a long pool. After the officers' clubs of the old Pacific bases."""
    p = lot(base, 91, 79)
    p.floor(0, 0, 90, 78, GRASS)
    c = 45
    top = wing(p, 21, 12, 69, 30, 2, WHITE, WHITE, STONE, high=4, every=3, hip=6, roof=SLATE, rooms=False)
    for a, b in ((8, 21), (69, 82)):                                   # low side wings
        p.room(a, 0, 14, b, 4, 28, WHITE, TEAK, SLATE)
        for z in range(16, 27, 4):
            p.fill(a if a == 8 else b, 1, z, a if a == 8 else b, 3, z + 1, CURTAIN_GLASS)
        for x in range(a + 3, b - 2, 4):
            p.fill(x, 1, 28, x + 1, 3, 28, CURTAIN_GLASS)
        side = 21 if a == 8 else 69
        p.clear(side, 0, 20, side, 2, 22)
        p.set((a + b) // 2, 4, 21, CEILING_LAMP)
        p.fill((a + b) // 2 - 3, 0, 16, (a + b) // 2 + 3, 0, 17, TEAK)
    p.floor(17, 31, 73, 36, TEAK)                                      # the verandas
    p.floor(17, 31, 73, 36, TEAK, 4)
    p.floor(16, 30, 74, 37, WHITE, 10)
    for x in range(17, 74, 7):
        p.fill(x, 0, 36, x, 9, 36, COLUMN)
        p.set(x, 0, 36, MARBLE)
        p.set(x, 9, 36, MARBLE)
    p.fill(18, 5, 36, 72, 5, 36, HANDRAIL)
    for x in range(17, 74, 7):
        p.set(x, 5, 36, COLUMN)
    for x in (17, 73):
        p.fill(x, 5, 31, x, 5, 35, HANDRAIL)
    for x in (30, c, 60):
        for y in (0, 5):
            p.fill(x - 1, y, 30, x + 1, y + 2, 30, WHITE)
            p.clear(x, y, 30, x, y + 1, 30)
            p.door(x, y, 30, OFFICE_DOOR, 'south')
    for x in range(24, 70, 7):
        p.set(x, 3, 34, CEILING_LAMP)
        p.set(x, 9, 34, CEILING_LAMP)
        p.put('office/bench', x, 5, 32, 0) if x % 2 else None
    p.floor(22, 16, 68, 29, TEAK)                                      # the ballroom: open to the roof in the middle
    p.fill(36, 4, 18, 54, 4, 28, 'air')
    p.frame(35, 17, 55, 29, 5, HANDRAIL)
    p.fill(35, 5, 29, 55, 5, 29, 'air')
    p.fill(c, 7, 23, c, 8, 23, 'copper_chain[axis=y]')
    p.fill(c - 1, 6, 22, c + 1, 6, 24, 'sea_lantern')
    p.fill(24, 0, 17, 30, 0, 17, TEAK)                                 # the bar
    p.fill(24, 0, 15, 24, 0, 16, TEAK)
    furnish(p, 21, 12, 34, 30, 2, 0, 5, stairs=False, mix=('office', 'meeting'), first=1)
    way(p, c - 2, 37, c + 2, 44, 'cobblestone')
    p.floor(c - 18, 45, c + 18, 63, 'smooth_stone')                    # the pool
    p.clear(c - 14, -3, 49, c + 14, -1, 59)
    p.fill(c - 14, -4, 49, c + 14, -4, 59, 'light_blue_concrete')
    for x in range(c - 15, c + 16):
        for z in range(48, 61):
            if x in (c - 15, c + 15) or z in (48, 60):
                p.fill(x, -3, z, x, -1, z, WHITE)
    p.fill(c - 14, -3, 49, c + 14, -1, 59, 'water')
    for x in range(c - 16, c + 17, 8):
        p.put('office/bench', x, 0, 62, 180)
    for x in (12, 24, 66, 78):
        for z in (44, 56, 68):
            p.tree(x, z, 0, 5)
    hedge(p, 4, 74, c - 5, 74, 2)
    hedge(p, c + 5, 74, 86, 74, 2)
    hedge(p, 4, 40, 4, 73, 2)
    hedge(p, 86, 40, 86, 73, 2)
    way(p, c - 2, 64, c + 2, 78, 'cobblestone')
    flag(p, 34, 68, 12, RED_PAINT, WHITE_PAINT, BLUE_PAINT)
    lamps(p, ((c - 5, 66), (c + 5, 66), (c - 5, 72), (c + 5, 72)))
    del top
    return p


def soldiers_dome(base):
    """A courtyard of arcades and behind it a church with a golden dome 46 high, where a nation keeps its captured flags. After the Invalides in Paris (1706), at a third of its size."""
    p = lot(base, 85, 111)
    p.floor(0, 0, 84, 110, 'cobblestone')
    c = 42
    wall = MARBLE
    for a, z0, b, z1 in ((8, 88, 76, 100), (8, 46, 20, 88), (64, 46, 76, 88)):                 # three ranges round the court
        wing(p, a, z0, b, z1, 3, wall, STONE, STONE, high=4, every=3, hip=5, roof=SLATE, rooms=False)
    for f in range(3):
        for x in (14, 70):
            p.clear(x - 1, f * 5, 88, x + 1, f * 5 + 2, 88)
    for z in range(48, 86, 5):                                         # arcades on the court side
        for x in (24, 60):
            p.fill(x, 0, z, x, 9, z, wall)
            for y in (3, 8):
                p.fill(x, y, z, x, y, min(86, z + 5), wall)
    for y in (4, 9):
        p.floor(21, 46, 24, 87, STONE, y)
        p.floor(60, 46, 63, 87, STONE, y)
        p.fill(24, y + 1, 46, 24, y + 1, 87, HANDRAIL)
        p.fill(60, y + 1, 46, 60, y + 1, 87, HANDRAIL)
    for x in range(c - 5, c + 6):                                      # the gate
        h = 6 + round(4 * math.sqrt(max(0, 1 - ((x - c) / 5.6) ** 2)))
        p.fill(x, 0, 86, x, h, 102, 'air')
        p.fill(x, h + 1, 88, x, h + 1, 100, wall)
        p.floor(x, 86, x, 102, 'cobblestone')
    for x in (c - 6, c + 6):
        p.fill(x, 0, 88, x, 11, 100, wall)
        p.fill(x, 0, 101, x, 14, 101, COLUMN)
    p.door(c - 6, 0, 92, OFFICE_DOOR, 'east')
    p.door(c + 6, 0, 92, OFFICE_DOOR, 'west')
    for x, side in ((20, 'east'), (64, 'west')):
        p.fill(x, 5, 66, x, 7, 68, wall)
        p.door(x, 5, 67, OFFICE_DOOR, side)
    for a, z0, b, z1 in ((8, 88, c - 6, 100), (c + 6, 88, 76, 100), (8, 46, 20, 88), (64, 46, 76, 88)):
        furnish(p, a, z0, b, z1, 2, 0, 5, mix=('office', 'meeting', 'office', 'store'))
    pediment(p, c - 8, c + 8, 15, 101, 2, wall, SLATE)
    # the church
    r, cz = 13, 24
    p.room(c - 17, 0, cz - 17, c + 17, 17, cz + 17, wall, TILE, STONE)
    for x in range(c - 12, c + 13, 6):
        for z in (cz - 17, cz + 17):
            p.fill(x - 1, 4, z, x + 1, 9, z, CURTAIN_GLASS)
    for z in range(cz - 12, cz + 13, 6):
        for x in (c - 17, c + 17):
            p.fill(x, 4, z - 1, x, 9, z + 1, CURTAIN_GLASS)
    for x in range(c - r, c + r + 1):
        for z in range(cz - r, cz + r + 1):
            if math.hypot(x - c, z - cz) < r - 1.5:
                p.fill(x, 17, z, x, 18, z, 'air')
    p.frame(c - 18, cz - 18, c + 18, cz + 18, 17, wall)
    p.floor(c - 9, cz + 18, c + 9, cz + 21, MARBLE)                    # the front
    columns(p, (c - 8, c - 4, c + 4, c + 8), cz + 21, 0, 15)
    p.floor(c - 9, cz + 18, c + 9, cz + 21, wall, 16)
    pediment(p, c - 10, c + 10, 17, cz + 21, 3, wall, SLATE, GOLD)
    p.fill(c - 2, 0, cz + 17, c + 2, 6, cz + 17, BRONZE)
    p.clear(c - 1, 0, cz + 17, c + 1, 4, cz + 17)
    for y in range(18, 29):
        p.disc(c, cz, r - 1, y, wall, r - 2)
    for t in range(0, 360, 30):
        for dt in (-1, 0, 1):
            a = math.radians(t + dt * 4.5)
            p.fill(c + round((r - 1) * math.cos(a)), 20, cz + round((r - 1) * math.sin(a)), c + round((r - 1) * math.cos(a)), 26, cz + round((r - 1) * math.sin(a)), CURTAIN_GLASS)
        a = math.radians(t + 15)
        p.fill(c + round(r * math.cos(a)), 18, cz + round(r * math.sin(a)), c + round(r * math.cos(a)), 28, cz + round(r * math.sin(a)), COLUMN)
    p.disc(c, cz, r, 29, wall, r - 3)
    curve = lambda q: round(15 * math.sqrt(max(0, 1 - (q / (r - 0.4)) ** 2)))
    for x in range(c - r, c + r + 1):
        for z in range(cz - r, cz + r + 1):
            d = math.hypot(x - c, z - cz)
            if d < r - 0.5:
                a = math.degrees(math.atan2(z - cz, x - c)) % 30
                rib = min(a, 30 - a) * math.pi / 180 * d < 0.8
                p.fill(x, 30 + min(curve(d), curve(d + 1) + 1), z, x, 30 + curve(d), z, GOLD if rib or d < 3 else SLATE if round(d) % 5 == 0 else GOLD)
    p.tube(c, cz, 2, 45, 48, COLUMN, None)
    for y, q in ((49, 2), (50, 1), (51, 1)):
        p.disc(c, cz, q, y, GOLD)
    p.fill(c, 52, cz, c, 56, cz, GOLD)
    p.disc(c, cz, 8, -1, WHITE, 7)                                     # an open crypt with a red tomb
    for x in range(c - 7, c + 8):
        for z in range(cz - 7, cz + 8):
            d = math.hypot(x - c, z - cz)
            if d < 6.6:
                p.clear(x, -5, z, x, -1, z)
                p.set(x, -6, z, WHITE if d > 4 else 'light_blue_concrete')
            elif d < 7.8:
                p.fill(x, -6, z, x, -1, z, MARBLE)
                p.set(x, 0, z, HANDRAIL)
    p.fill(c - 2, -5, cz - 1, c + 2, -4, cz + 1, HULL_RED)
    p.fill(c - 1, -3, cz, c + 1, -3, cz, HULL_RED)
    p.fill(c, -5, cz - 6, c, 0, cz - 6, 'ladder[facing=south]')
    p.fill(c, -5, cz - 7, c, 0, cz - 7, MARBLE)
    p.set(c, 0, cz - 7, 'air')
    for x, z in ((c - 13, cz - 13), (c + 13, cz - 13), (c - 13, cz + 13), (c + 13, cz + 13)):
        p.set(x, 17, z, 'sea_lantern')
        p.set(x, 0, z, LANTERN)
    for i, z in enumerate(range(cz - 12, cz + 13, 4)):                 # the flags
        for x in (c - 16, c + 16):
            p.fill(x, 11, z, x, 14, z, (RED_PAINT, BLUE_PAINT, YELLOW_PAINT, WHITE_PAINT, OLIVE)[i % 5])
    p.floor(26, 48, 58, 84, 'smooth_stone')
    lawn(p, 2, 104, c - 8, 109, ((8, 107), (20, 107), (31, 107)))
    lawn(p, c + 8, 104, 82, 109, ((53, 107), (64, 107), (76, 107)))
    return p


# ---------------------------------------------------------------- memorials

def memorial_amphitheater(base):
    """A white ring of columns open to the sky with a stage and rows of marble seats, and in front of it one plain tomb that a guard walks past. After the Memorial Amphitheater at Arlington, Virginia (1920), at half its size."""
    p = lot(base, 83, 105)
    p.floor(0, 0, 82, 104, GRASS)
    c, cz, rx, rz = 41, 38, 32, 28
    for x in range(c - rx - 4, c + rx + 5):
        for z in range(cz - rz - 4, cz + rz + 5):
            d = math.hypot((x - c) / rx, (z - cz) / rz)
            if d < 1.1:
                p.set(x, -1, z, MARBLE)
            if 0.86 < d < 1.08:
                p.fill(x, 0, z, x, 1, z, MARBLE)
                p.set(x, 10, z, WHITE)
                if d > 1.02 or d < 0.92:
                    p.set(x, 11, z, WHITE)
            elif d <= 0.86 and z > cz - 14:                            # the bowl, stepping down toward the stage
                k = max(0, min(4, round((d - 0.3) / 0.56 * 4)))
                p.fill(x, -5, z, x, k - 5 if k < 4 else -1, z, MARBLE) if k < 4 else None
                p.clear(x, k - 4, z, x, -1, z) if k < 4 else None
            elif d <= 0.86:
                p.fill(x, -5, z, x, -3, z, MARBLE)
                p.clear(x, -2, z, x, -1, z)
    for t in range(0, 360, 8):                                         # two rings of columns
        for q in (0.89, 1.05):
            a = math.radians(t)
            x, z = c + round(rx * q * math.cos(a)), cz + round(rz * q * math.sin(a))
            p.fill(x, 2, z, x, 9, z, COLUMN)
    for i in range(7):                                                 # a broad stair from the ring to the bowl, south
        z = cz + round(rz * 0.86) - i
        y = 1 - i
        if y >= -5:
            p.fill(c - 2, max(-6, y - 1), z, c + 2, y - 1, z, MARBLE)
            p.fill(c - 2, y, z, c + 2, y, z, stair('quartz', 'south')) if y > -5 else None
            p.clear(c - 2, y + 1, z, c + 2, y + 4, z)
    p.fill(c - 9, -2, cz - 22, c + 9, -1, cz - 14, MARBLE)             # the stage, with a half dome behind the speaker
    for x in range(c - 9, c + 10):
        for y in range(0, 12):
            for z in range(cz - 24, cz - 14):
                q = math.sqrt((x - c) ** 2 + (y * 0.85) ** 2 + ((z - cz + 14) * 1.0) ** 2)
                if 8.6 < q < 9.9:
                    p.set(x, y, z, WHITE)
                elif q <= 8.6:
                    p.set(x, y, z, 'air')
    p.put('office/lectern_flag', c, 0, cz - 17, 0)
    p.fill(c - 1, -4, cz - 13, c + 1, -3, cz - 13, MARBLE)
    p.fill(c - 1, -2, cz - 13, c + 1, -2, cz - 13, stair('quartz', 'north'))
    p.fill(c - 1, -3, cz - 12, c + 1, -3, cz - 12, stair('quartz', 'north'))
    p.room(c - 14, 0, cz + rz - 1, c + 14, 13, cz + rz + 8, WHITE, MARBLE, WHITE)
    for z in (cz + rz - 1, cz + rz + 8):
        for x in range(c - 11, c + 12, 11):
            p.clear(x - 2, 0, z, x + 2, 7, z)
            p.fill(x - 1, 8, z, x + 1, 8, z, 'air')
    for x in range(c - 13, c + 14):                                    # from the hall up to the ring
        for z in range(cz + rz - 6, cz + rz):
            if p.get(x, 1, z) == MARBLE and p.get(x, 1, z + 1) != MARBLE and abs(x - c) < 13:
                p.set(x, 0, z + 1, MARBLE) if p.get(x, 0, z + 1) == 'air' else None
                p.set(x, 1, z, MARBLE)
    p.fill(c - 13, 0, cz + rz, c + 13, 0, cz + rz, MARBLE)
    p.fill(c - 13, 0, cz + rz + 1, c + 13, 0, cz + rz + 1, stair('quartz', 'north'))
    p.fill(c - 13, 1, cz + rz - 1, c + 13, 1, cz + rz - 1, MARBLE)
    p.fill(c - 13, 1, cz + rz, c + 13, 1, cz + rz, stair('quartz', 'north'))
    p.clear(c - 13, 2, cz + rz - 1, c + 13, 7, cz + rz - 1)
    for x in range(c - 13, c + 14, 6):
        p.fill(x, 2, cz + rz - 1, x, 9, cz + rz - 1, COLUMN)
    p.set(c - 7, 13, cz + rz + 4, 'sea_lantern')
    p.set(c + 7, 13, cz + rz + 4, 'sea_lantern')
    pediment(p, c - 14, c + 14, 14, cz + rz + 8, 8, WHITE, WHITE)
    z0 = cz + rz + 9                                                   # the plaza and the tomb
    p.floor(c - 18, z0, c + 18, z0 + 20, MARBLE)
    p.fill(c - 3, 0, z0 + 10, c + 3, 0, z0 + 14, MARBLE)
    p.fill(c - 2, 1, z0 + 11, c + 2, 3, z0 + 13, WHITE)
    p.fill(c - 3, 4, z0 + 10, c + 3, 4, z0 + 14, 'quartz_slab[type=bottom]')
    p.fill(c - 14, -1, z0 + 18, c + 14, -1, z0 + 18, BLACK)
    for x in (c - 9, c, c + 9):
        p.fill(x - 1, -1, z0 + 5, x + 1, -1, z0 + 7, STONE)
    p.put('base/guard_booth', c + 15, 0, z0 + 14, 0)
    for x in (6, 14, 68, 76):
        for z in (76, 88, 98):
            p.tree(x, z, 0, 7)
    return p


def pillars_and_pool(base):
    """Forty stone pillars with bronze wreaths round a pool with fountains, a pavilion at each end and a wall of gold stars. After the plan of the great war memorials in Washington, our own version."""
    p = lot(base, 111, 87)
    p.floor(0, 0, 110, 86, GRASS)
    c, cz, rx, rz = 55, 42, 44, 30
    for x in range(c - rx - 3, c + rx + 4):
        for z in range(cz - rz - 3, cz + rz + 4):
            d = math.hypot((x - c) / rx, (z - cz) / rz)
            if d < 1.06:
                p.set(x, -1, z, 'smooth_stone' if d < 0.8 else MARBLE)
            if (x - c) ** 2 / (rx * 0.62) ** 2 + (z - cz) ** 2 / (rz * 0.56) ** 2 < 1:
                p.clear(x, -2, z, x, -1, z)
                p.set(x, -3, z, 'light_blue_concrete')
                p.fill(x, -2, z, x, -2, z, 'water')
            elif (x - c) ** 2 / (rx * 0.65) ** 2 + (z - cz) ** 2 / (rz * 0.61) ** 2 < 1:
                p.fill(x, -3, z, x, -1, z, STONE)
    n = 40
    for i in range(n):
        t = math.radians(360 * (i + 0.5) / n)
        x, z = c + round(rx * 0.97 * math.cos(t)), cz + round(rz * 0.97 * math.sin(t))
        if abs(x - c) < 7 or abs(z - cz) < 6:
            continue
        p.fill(x - 1, 0, z, x + 1, 7, z, STONE)
        p.fill(x, 0, z, x, 5, z, 'air')
        p.fill(x, 0, z, x, 0, z, STONE)
        p.fill(x - 1, 8, z, x + 1, 8, z, WHITE)
        p.set(x, 6, z, BRONZE)
        p.set(x, 7, z, GOLD if i % 4 == 0 else STONE)
    for s in (-1, 1):                                                  # the pavilions
        x = c + s * rx
        x0, x1 = x - 5, x + 5
        p.fill(x0, 0, cz - 5, x1, 13, cz + 5, STONE)
        p.fill(x0, 0, cz - 2, x1, 8, cz + 2, 'air')
        p.fill(x - 2, 0, cz - 5, x + 2, 8, cz + 5, 'air')
        p.fill(x0 + 1, 1, cz - 4, x1 - 1, 11, cz + 4, 'air')
        p.fill(x0 + 1, 0, cz - 4, x1 - 1, 0, cz + 4, 'air')
        p.fill(x - 2, 12, cz - 2, x + 2, 13, cz + 2, 'air')            # open to the sky
        p.frame(x0 - 1, cz - 6, x1 + 1, cz + 6, 13, WHITE)
        for dx in (-2, 2):
            for dz in (-2, 2):
                p.fill(x + dx, 0, cz + dz, x + dx, 8, cz + dz, BRONZE)
        p.frame(x - 2, cz - 2, x + 2, cz + 2, 9, GOLD)
        p.disc(x, cz, 2, -1, GOLD, 1)
    for z, dx in ((cz - 7, 0), (cz + 7, 0), (cz, -14), (cz, 14)):      # fountains
        for k in range(-4, 5, 4):
            p.set(c + dx + k, -2, z, 'sea_lantern')
            p.fill(c + dx + k, -1, z, c + dx + k, 2 + (k == 0) * 2, z, 'white_stained_glass')
            p.set(c + dx + k, 3 + (k == 0) * 2, z, 'light_blue_stained_glass')
    zf = cz - rz + 2                                                   # the wall of stars
    p.fill(c - 11, 0, zf - 2, c + 11, 5, zf - 1, STONE)
    for x in range(c - 10, c + 11, 2):
        for y in (1, 3):
            p.set(x + (y == 3) * 0, y, zf - 1, GOLD)
    p.fill(c - 11, 6, zf - 2, c + 11, 6, zf - 1, WHITE)
    p.fill(c - 9, -1, zf + 1, c + 9, -1, zf + 2, 'light_blue_concrete')
    for k in range(3):
        p.fill(c - 8, 0, 80 + k, c + 8, 0, 80 + k, 'air')
    way(p, c - 5, cz + rz, c + 5, 86, MARBLE)
    for x in (c - 8, c + 8):
        flag(p, x, 80, 13, RED_PAINT, WHITE_PAINT, BLUE_PAINT)
    lamps(p, ((c - 6, 76), (c + 6, 76), (20, 10), (90, 10)))
    for x, z in ((6, 6), (6, 78), (16, 82), (94, 82), (104, 78), (104, 6), (18, 5), (92, 5)):
        p.tree(x, z, 0, 7)
    return p


def wall_of_names(base):
    """A ramp that winds down between two walls of black stone covered in names to a small round court with a single light. Our own design."""
    p = lot(base, 71, 79)
    p.floor(0, 0, 70, 78, GRASS)
    c, cz = 35, 34
    r = 29
    turns = 1.25
    depth = 9
    path = {}
    n = 1400
    for i in range(n):                                                 # a spiral from the rim to the middle, 5 wide
        t = i / (n - 1)
        a = math.pi / 2 + t * turns * 2 * math.pi
        q = r - t * (r - 8)
        y = -1 - t * depth
        for w in (-2.4, -1.8, -1.2, -0.6, 0, 0.6, 1.2, 1.8, 2.4):
            x, z = c + round((q + w) * math.cos(a)), cz + round((q + w) * math.sin(a))
            path[(x, z)] = min(path.get((x, z), 0), y)
    for (x, z), y in path.items():
        f = math.floor(y + 0.5)
        p.fill(x, f, z, x, f, z, 'smooth_stone')
        if f < -1:
            p.clear(x, f + 1, z, x, -1, z)
    for x in range(c - 6, c + 7):                                      # the court
        for z in range(cz - 6, cz + 7):
            if math.hypot(x - c, z - cz) < 6.6:
                p.set(x, -1 - depth, z, 'smooth_stone')
                p.clear(x, -depth, z, x, -1, z)
                path[(x, z)] = -1 - depth
    a = math.pi / 2 + turns * 2 * math.pi
    for k in range(0, 9):                                              # from the end of the ramp into the court
        for w in (-2, -1, 0, 1, 2):
            x, z = c + round((8.5 - k) * math.cos(a) - w * math.sin(a)), cz + round((8.5 - k) * math.sin(a) + w * math.cos(a))
            p.set(x, -1 - depth, z, 'smooth_stone')
            p.clear(x, -depth, z, x, -1, z)
            path[(x, z)] = -1 - depth
    for x in range(1, 70):                                             # the walls: black stone, polished, with bands of names
        for z in range(1, 78):
            if (x, z) in path:
                continue
            near = [path[(x + dx, z + dz)] for dx in (-1, 0, 1) for dz in (-1, 0, 1) if (x + dx, z + dz) in path]
            if near and min(near) < -1.6:
                f = math.floor(min(near) + 0.5)
                p.fill(x, f, z, x, -1, z, BLACK)
                for y in range(f + 2, 0):
                    if (x + z + y) % 3:
                        p.set(x, y, z, 'black_concrete')
                p.set(x, 0, z, 'black_concrete')
    p.fill(c - 1, -depth, cz - 1, c + 1, -depth, cz + 1, BLACK)
    p.set(c, 1 - depth, cz, 'campfire[lit=true,signal_fire=false]')
    for t in range(0, 360, 60):
        x, z = c + round(5 * math.cos(math.radians(t))), cz + round(5 * math.sin(math.radians(t)))
        p.set(x, -1 - depth, z, PANEL_LAMP)
    for x, z in list(path):                                            # small lights along the ramp
        if (x * 5 + z * 3) % 41 == 0 and math.hypot(x - c, z - cz) > 9:
            p.set(x, math.floor(path[(x, z)] + 0.5), z, PANEL_LAMP)
    way(p, c - 3, cz + r - 2, c + 3, 78, 'smooth_stone')
    for x, z in ((5, 70), (15, 74), (55, 74), (65, 70), (5, 5), (65, 5), (35, 3)):
        p.tree(x, z, 0, 7)
    p.put('office/bench', c - 7, 0, 72, 180)
    p.put('office/bench', c + 7, 0, 72, 180)
    return p


def victory_obelisk(base):
    """A needle of red granite 57 high on a five-pointed star, with an eternal flame in front and a half circle of flags. Our own design, in the spirit of the hero cities of the east."""
    p = lot(base, 83, 91)
    p.floor(0, 0, 82, 90, 'polished_andesite')
    c, cz = 41, 34
    for y, r in ((0, 20), (1, 18), (2, 16)):                           # the star it stands on
        for x in range(c - r, c + r + 1):
            for z in range(cz - r, cz + r + 1):
                d = math.hypot(x - c, z - cz)
                a = (math.degrees(math.atan2(z - cz, x - c)) + 90) % 72
                a = min(a, 72 - a)
                edge = r * math.cos(math.radians(36)) * 0.62 / math.cos(math.radians(max(0, 36 - a)) * 0.9) if a > 0 else r
                edge = r * (0.42 + 0.58 * (1 - a / 36) ** 1.3)
                if d <= edge:
                    p.set(x, y, z, HULL_RED if y < 2 else MARBLE)
    for y in range(3, 58):
        r = 4 if y < 8 else 3 if y < 28 else 2 if y < 48 else 1 if y < 55 else 0
        p.fill(c - r, y, cz - r, c + r, y, cz + r, HULL_RED if y > 7 else STONE)
        if r and y % 8 == 7:
            p.frame(c - r, cz - r, c + r, cz + r, y, GOLD)
    p.fill(c, 58, cz, c, 59, cz, GOLD)
    for dx, dy in ((0, 63), (-1, 62), (0, 62), (1, 62), (-3, 61), (-2, 61), (-1, 61), (0, 61), (1, 61), (2, 61), (3, 61), (-1, 60), (0, 60), (1, 60), (-2, 59), (2, 59)):
        p.set(c + dx, dy, cz, GOLD)
    p.words('1945', c + 0.5, 11, cz + 3.06 + 1, 0, 6, 'yellow')
    fz = cz + 26                                                       # the flame
    p.fill(c - 5, 0, fz - 3, c + 5, 0, fz + 3, HULL_RED)
    flame(p, c, fz, 1)
    for s in (-1, 1):
        for k in range(6):                                             # stones for the hero cities
            x, z = c + s * (10 + k * 5), fz - k
            p.fill(x - 1, 0, z - 1, x + 1, 2, z + 1, HULL_RED)
            p.set(x, 3, z, GOLD)
        for k in range(5):
            t = math.radians(200 + k * 15) if s < 0 else math.radians(340 - k * 15)
            x, z = c + round(35 * math.cos(t)), cz + round(30 * math.sin(t)) + 4
            if 1 <= x <= 76 and z > 0:
                flag(p, x, z, 14, *((RED_PAINT,) * 3 if k % 2 else (WHITE_PAINT, BLUE_PAINT, RED_PAINT)))
    way(p, c - 5, fz + 4, c + 5, 90, MARBLE)
    lawn(p, 3, 70, c - 9, 86, ((9, 78), (19, 78), (28, 78)))
    lawn(p, c + 9, 70, 79, 86, ((54, 78), (63, 78), (73, 78)))
    lamps(p, ((c - 7, 70), (c + 7, 70), (c - 7, 84), (c + 7, 84)))
    return p


def memorial_gate(base):
    """A gate of brick and white stone over a road, 41 long and one great vault inside, its walls covered with the names of the missing. After the Menin Gate at Ypres, Belgium (1927), at real size."""
    p = lot(base, 61, 75)
    p.floor(0, 0, 60, 74, 'cobblestone')
    x0, x1, z0, z1 = 9, 51, 16, 58
    c = 30
    brick = 'bricks'
    p.fill(x0, 0, z0, x1, 19, z1, brick)
    for z in range(z0, z1 + 1):                                        # the vault
        for x in range(c - 10, c + 11):
            y = 7 + round(8 * math.sqrt(max(0, 1 - ((x - c) / 10.6) ** 2)))
            p.fill(x, 0, z, x, y, z, 'air')
            p.set(x, y + 1, z, WHITE if (z - z0) % 6 == 0 else MARBLE)
            p.set(x, -1, z, 'cobblestone' if abs(x - c) < 6 else MARBLE)
            if abs(x - c) < 7 and (z - z0) % 12 in (5, 6, 7) and abs(x - c) < 3:
                p.fill(x, y + 1, z, x, 20, z, 'air')
                p.set(x, 19, z, FROSTED)
        for x in (c - 11, c + 11):
            p.fill(x, 0, z, x, 8, z, WHITE)
            if (z - z0) % 6:
                p.fill(x, 1, z, x, 6, z, MARBLE)
                for y in range(2, 7):
                    if (z * 3 + y) % 4:
                        p.set(x, y, z, 'diorite')
    for s in (-1, 1):                                                  # side stairs up to the ramparts
        for i in range(12):
            x = c + s * (12 + i) if i < 9 else c + s * 20
            if i < 9:
                p.fill(x, i, 36, x, i + 4, 38, 'air')
                p.fill(x, i, 36, x, i, 38, stair(PLATE, 'east' if s > 0 else 'west'))
        a, b = sorted((c + s * 21, c + s * 21))
        p.fill(a, 9, 36, b, 13, 38, 'air')
        p.fill(c + s * 11, 0, 36, c + s * 11, 4, 38, 'air')
        for z in range(z0 + 3, z1 - 2, 4):                             # a loggia outside
            x = x0 if s < 0 else x1
            p.fill(x, 9, z, x, 14, z + 2, 'air')
            p.fill(x - s, 9, z, x - s, 14, z + 2, 'air')
        p.fill((x0 if s < 0 else x1), 9, z0 + 3, (x0 if s < 0 else x1), 9, z1 - 3, HANDRAIL)
        xx = x0 + 1 if s < 0 else x1 - 1
        p.fill(xx, 9, z0 + 3, xx, 14, z1 - 3, 'air')
        p.fill(xx, 9, z0 + 3, xx, 9, z0 + 3, 'air')
    for z, face in ((z0, z0 - 1), (z1, z1 + 1)):                       # the two fronts: columns, a deep cornice, a lion's block
        p.fill(x0, 0, z, c - 11, 17, z, WHITE)
        p.fill(c + 11, 0, z, x1, 17, z, WHITE)
        for x in (x0 + 1, x0 + 7, x1 - 7, x1 - 1):
            p.fill(x, 0, face, x, 15, face, COLUMN)
        p.fill(x0 - 1, 16, face, x1 + 1, 17, face, WHITE)
        p.fill(x0 + 6, 18, min(z, face), x1 - 6, 23, max(z, face), WHITE)
        for x in range(c - 11, c + 12):
            for y in range(7, 17):
                if p.get(x, y, z) not in ('air',):
                    p.set(x, y, z, WHITE)
        p.words('TO THE MISSING', c + 0.5, 20.6, (face + 1.06) if z == z1 else face - 0.06, 0 if z == z1 else 180, 4, 'black')
    p.fill(x0, 18, z0, x1, 19, z1, brick)
    p.floor(x0, z0, x1, z1, SLATE, 20)
    p.frame(x0 - 1, z0 - 1, x1 + 1, z1 + 1, 18, WHITE)
    for z in (z0 + 5, z0 + 6, z0 + 7, z0 + 17, z0 + 18, z0 + 19, z0 + 29, z0 + 30, z0 + 31):
        p.fill(c - 2, 20, z, c + 2, 20, z, FROSTED)
        p.fill(c - 2, 16, z, c + 2, 19, z, 'air')
    p.fill(c - 5, 24, z1 - 2, c + 5, 25, z1 + 1, WHITE)
    p.fill(c - 3, 26, z1 - 1, c + 3, 27, z1, WHITE)
    p.fill(c + 2, 28, z1 - 1, c + 4, 30, z1, WHITE)                    # a lion, resting
    for z in range(z0 + 4, z1, 9):
        for x in (c - 9, c + 9):
            p.set(x, 0, z, LANTERN)
    for x in (c - 7, c + 7):
        p.fill(x, 0, 62, x, 0, 72, 'stone_brick_wall')
        p.fill(x, 0, 2, x, 0, 12, 'stone_brick_wall')
    for x in (4, 14, 46, 56):
        for z in (6, 68):
            p.tree(x, z, 0, 7) if x in (4, 56) else p.set(x, 0, z, LANTERN)
    return p


def field_of_honor(base):
    """Two hundred and twenty white stones in curved rows on a lawn, a round chapel in the middle and a pool that points at the sea. After the American cemeteries in Normandy, in our own layout."""
    p = lot(base, 109, 121)
    p.floor(0, 0, 108, 120, GRASS)
    c = 54
    way(p, c - 3, 30, c + 3, 120, 'smooth_stone')
    way(p, 6, 60, 102, 63, 'smooth_stone')
    n = 0
    for s in (-1, 1):
        for row in range(13):
            for k in range(9):
                x = c + s * (9 + k * 5)
                z = 34 + row * 6 + round(k * k * 0.05)
                if 58 <= z <= 65 or z > 114:
                    continue
                p.set(x, 0, z, 'diorite_wall')
                p.set(x, 1, z, 'quartz_slab[type=bottom]')
                n += 1
    p.fill(c - 2, -2, 76, c + 2, -1, 108, 'smooth_stone')              # the pool
    p.clear(c - 1, -1, 77, c + 1, -1, 107)
    p.fill(c - 1, -2, 77, c + 1, -2, 107, 'light_blue_concrete')
    p.fill(c - 1, -1, 77, c + 1, -1, 107, 'water')
    way(p, c - 5, 74, c - 3, 110, 'smooth_stone')
    way(p, c + 3, 74, c + 5, 110, 'smooth_stone')
    cz = 62                                                            # the chapel
    p.disc(c, cz, 9, -1, MARBLE)
    p.disc(c, cz, 8, 0, MARBLE, 6)
    for a, b, d0, d1 in ((c - 2, c + 2, cz - 9, cz + 9), (c - 9, c + 9, cz - 1, cz + 1)):
        p.clear(a, 0, d0, b, 0, d1)
    for t in range(0, 360, 30):
        x, z = c + round(7 * math.cos(math.radians(t + 15))), cz + round(7 * math.sin(math.radians(t + 15)))
        p.fill(x, 0, z, x, 7, z, COLUMN)
    p.disc(c, cz, 8, 8, WHITE, 6)
    p.dome(c, cz, 7, 9, WHITE)
    p.disc(c, cz, 6, 8, 'air')
    p.fill(c - 1, 0, cz - 1, c + 1, 0, cz + 1, BLACK)
    p.set(c, 1, cz, GOLD)
    p.set(c, 14, cz, LAMP)
    z0 = 8                                                             # a half circle of columns with maps of the campaigns
    for t in range(180, 361, 12):
        x, z = c + round(26 * math.cos(math.radians(t))), 28 + round(20 * math.sin(math.radians(t)))
        p.fill(x, 0, z, x, 8, z, COLUMN)
        for dx in (-1, 0, 1):
            for dz in (-1, 0, 1):
                p.set(x + dx, 9, z + dz, WHITE)
    for t in range(180, 361, 2):
        for q in (0, 1):
            x, z = c + round((26 + q) * math.cos(math.radians(t))), 28 + round((20 + q) * math.sin(math.radians(t)))
            p.set(x, 9, z, WHITE)
            p.set(x, 10, z, MARBLE)
            p.set(x, -1, z, MARBLE)
        for q in range(-20, 0):
            x, z = c + round((26 + q) * math.cos(math.radians(t))), 28 + round((20 + q * 0.77) * math.sin(math.radians(t)))
            p.set(x, -1, z, 'smooth_stone')
    for s in (-1, 1):                                                  # two loggias with the maps
        x = c + s * 26
        p.room(x - 5, 0, 26, x + 5, 9, 34, WHITE, MARBLE, MARBLE)
        p.fill(x - 3, 0, 34, x + 3, 7, 34, 'air')
        p.fill(x - 5, 0, 26, x - 5, 7, 34, WHITE)
        p.fill(x - 3, 2, 26, x + 3, 6, 26, 'light_blue_concrete')
        for dx, y in ((-2, 3), (-1, 4), (0, 3), (1, 5), (2, 4), (0, 4)):
            p.set(x + dx, y, 26, OLIVE)
        p.set(x, 9, 30, 'sea_lantern')
    p.fill(c - 2, 0, z0 + 12, c + 2, 1, z0 + 16, MARBLE)               # a figure of bronze, rising
    p.fill(c, 2, z0 + 14, c, 6, z0 + 14, BRONZE)
    p.set(c - 1, 6, z0 + 14, BRONZE)
    p.set(c - 2, 7, z0 + 14, BRONZE)
    p.set(c + 1, 6, z0 + 14, BRONZE)
    p.set(c + 1, 7, z0 + 14, BRONZE)
    p.fill(c + 1, 8, z0 + 14, c + 1, 9, z0 + 14, BRONZE)
    p.set(c, 7, z0 + 14, BRONZE)
    for x in (c - 12, c + 12):
        flag(p, x, 113, 16, RED_PAINT, WHITE_PAINT, BLUE_PAINT)
    for x in (3, 105):
        for z in range(36, 116, 9):
            p.tree(x, z, 0, 7)
    return p


def naval_tower(base):
    """A tower like the bow of a ship, 72 high, curving up out of a round court, with a lookout on top and a hall of flags under the ground. After the naval memorial at Laboe, Germany (1936), a little smaller."""
    p = lot(base, 79, 97)
    p.floor(0, 0, 78, 96, GRASS)
    c = 39
    cz = 62                                                            # the court
    p.disc(c, cz, 26, -1, HULL_RED)
    p.disc(c, cz, 20, -1, 'cobblestone')
    p.disc(c, cz, 12, -1, HULL_RED, 11)
    p.tube(c, cz, 27, 0, 3, HULL_RED, None)
    p.disc(c, cz, 27, 4, STONE, 26)
    p.clear(c - 5, 0, cz + 22, c + 5, 4, cz + 28)
    way(p, c - 4, cz + 25, c + 4, 96, 'cobblestone')
    p.clear(c - 5, 0, cz - 28, c + 5, 4, cz - 22)
    way(p, c - 4, 26, c + 4, cz - 24, 'cobblestone')
    high = 72
    for y in range(0, high + 1):                                       # the tower: its south side rises straight, its back sweeps up like a stem
        t = y / high
        back = round(16 * (1 - t) ** 2.2)
        half = 6 - round(3 * t ** 1.5)
        z0, z1 = 18 - back, 30
        for z in range(z0, z1 + 1):
            u = (z1 - z) / (z1 - z0) if z1 > z0 else 0
            w = max(0, round(half * (1 - max(0, u - 0.35) / 0.65 * 0.85)))
            if not y:
                p.fill(c - w, -1, z, c + w, -1, z, STONE)
            for x in (c - w, c + w):
                p.set(x, y, z, HULL_RED if (y // 6) % 4 else STONE)
            if z in (z0, z1):
                p.fill(c - w, y, z, c + w, y, z, HULL_RED if (y // 6) % 4 else STONE)
            elif y % 9 == 8 or y == high:
                p.fill(c - w + 1, y, z, c + w - 1, y, z, TEAK if y < high else STONE)
        if t > 0.05:                                                   # fill the slope of the back between two rows
            b2 = round(16 * (1 - (y - 1) / high) ** 2.2)
            for z in range(18 - b2, z0):
                p.fill(c - 1, y, z, c + 1, y, z, STONE)
    for y in range(3, high - 4, 9):                                    # slits of light, and landings
        for x in (c - 3, c, c + 3):
            if p.get(x, y + 1, 30) in (HULL_RED, STONE):
                p.fill(x, y, 30, x, y + 3, 30, CURTAIN_GLASS)
        p.set(c, y + 4, 24, CEILING_LAMP) if y % 9 == 3 and p.get(c, y + 5, 24) != 'air' else None
    lx = c - 1
    p.fill(lx, 0, 28, lx, high, 28, 'ladder[facing=north]')            # the climb
    p.fill(lx, 0, 29, lx, high - 1, 29, STONE)
    p.fill(c - 1, 0, 30, c + 1, 3, 30, STONE)
    p.clear(c, 0, 30, c, 1, 30)
    p.door(c, 0, 30, OFFICE_DOOR, 'south')
    p.floor(c - 4, 15, c + 4, 31, STONE, high)
    p.set(lx, high, 28, 'ladder[facing=north]')
    for x in range(c - 4, c + 5):
        for z in (15, 31):
            p.set(x, high + 1, z, HANDRAIL)
    for z in range(15, 32):
        for x in (c - 4, c + 4):
            p.set(x, high + 1, z, HANDRAIL)
    p.fill(c, high + 1, 18, c, high + 9, 18, HANDRAIL)
    p.set(c, high + 10, 18, RED_LAMP)
    # the hall of flags
    p.clear(c - 11, -7, cz - 11, c + 11, -2, cz + 11)
    for x in range(c - 13, c + 14):
        for z in range(cz - 13, cz + 14):
            d = math.hypot(x - c, z - cz)
            if d < 13.4:
                if d >= 11.4:
                    p.fill(x, -8, z, x, -2, z, STONE)
                else:
                    p.set(x, -8, z, 'smooth_stone')
                    p.clear(x, -7, z, x, -3, z)
                    p.set(x, -2, z, STONE)
                    p.set(x, -1, z, FROSTED if d < 3.5 else 'cobblestone' if d < 11 else HULL_RED)
                    if d < 3.5:
                        p.set(x, -2, z, FROSTED)
            elif max(abs(x - c), abs(z - cz)) <= 11:
                p.fill(x, -8, z, x, -2, z, DIRT)
    for t in range(0, 360, 30):
        x, z = c + round(10 * math.cos(math.radians(t))), cz + round(10 * math.sin(math.radians(t)))
        p.fill(x, -5, z, x, -4, z, (RED_PAINT, WHITE_PAINT, BLUE_PAINT, BLACK, YELLOW_PAINT, FOREST)[t // 30 % 6])
        x, z = c + round(8 * math.cos(math.radians(t + 15))), cz + round(8 * math.sin(math.radians(t + 15)))
        p.set(x, -8, z, PANEL_LAMP)
    p.fill(c - 1, -7, cz - 1, c + 1, -7, cz + 1, BLACK)
    for i in range(7):                                                 # the stair down, on the west side
        x = c - 19 + i
        p.clear(x, -1 - i, cz - 1, x, 2 - i if i > 3 else -1, cz + 1)
        p.fill(x, -1 - i, cz - 1, x, -1 - i, cz + 1, stair(PLATE, 'west'))
        p.fill(x, -2 - i, cz - 1, x, -2 - i, cz + 1, STONE)
        for z in (cz - 2, cz + 2):
            p.fill(x, -2 - i, z, x, -2, z, STONE)
            p.set(x, 0, z, HANDRAIL)
    p.clear(c - 12, -7, cz - 1, c - 11, -4, cz + 1)
    p.fill(c - 12, -8, cz - 1, c - 12, -8, cz + 1, STONE)
    p.fill(c - 12, 0, cz - 2, c - 12, 0, cz + 2, HANDRAIL)
    p.put('base/statue_anchor', c + 14, 0, cz + 6, 0)
    for x, z in ((6, 90), (18, 93), (60, 93), (72, 90), (6, 10), (72, 10), (8, 30), (70, 30)):
        p.tree(x, z, 0, 7)
    return p


def arch_of_the_missing(base):
    """Arches on arches in red brick and white stone, climbing to a tower 40 high, with sixteen piers for the names. After the Thiepval memorial on the Somme, France (1932), at about three quarters of its size."""
    p = lot(base, 65, 77)
    p.floor(0, 0, 64, 76, GRASS)
    c, cz = 32, 30
    brick = 'bricks'
    p.fill(c - 23, 0, cz - 20, c + 23, 1, cz + 20, MARBLE)             # the platform
    for k in range(2):
        p.fill(c - 9, k, cz + 22 - k, c + 9, k, cz + 22 - k, stair('quartz', 'north'))
        p.fill(c - 9, k, cz - 22 + k, c + 9, k, cz - 22 + k, stair('quartz', 'south'))
    p.fill(c - 9, 0, cz + 21, c + 9, 0, cz + 21, MARBLE)
    p.fill(c - 9, 1, cz + 21, c + 9, 1, cz + 21, stair('quartz', 'north'))
    p.fill(c - 9, 0, cz - 21, c + 9, 0, cz - 21, MARBLE)
    p.fill(c - 9, 1, cz - 21, c + 9, 1, cz - 21, stair('quartz', 'south'))
    p.fill(c - 9, 0, cz + 22, c + 9, 0, cz + 22, stair('quartz', 'north'))
    p.fill(c - 9, 0, cz - 22, c + 9, 0, cz - 22, stair('quartz', 'south'))
    y0 = 2

    def mass(rx, rz, y1, y2):
        p.fill(c - rx, y1, cz - rz, c + rx, y2, cz + rz, brick)
        for y in (y2 - 1, y2):
            p.frame(c - rx, cz - rz, c + rx, cz + rz, y, WHITE)
        for x in (c - rx, c + rx):
            for z in (cz - rz, cz + rz):
                p.fill(x, y1, z, x, y2, z, WHITE)

    def cut(axis, at, r, y1, spring, reach):
        """An arch right through."""
        for a in range(-r - 1, r + 2):
            h = spring + round(r * math.sqrt(max(0, 1 - (a / (r + 0.6)) ** 2))) if abs(a) <= r else None
            for k in range(-reach, reach + 1):
                x, z = (at + a, cz + k) if axis == 'z' else (c + k, at + a)
                if h is None:
                    for y in range(y1, spring + 1):
                        if p.get(x, y, z) == brick and (k in (-reach, reach) or abs(k) % 6 == 0):
                            p.set(x, y, z, WHITE)
                    continue
                if p.get(x, h + 1, z) == brick:
                    p.set(x, h + 1, z, WHITE)
                p.fill(x, y1, z, x, h, z, 'air')
    mass(21, 15, y0, 16)
    mass(16, 17, y0, 22)
    mass(11, 13, 16, 32)
    mass(7, 9, 30, 38)
    cut('z', c, 5, y0, 17, 18)                                         # the great arch
    cut('x', cz, 4, y0, 12, 22)
    for s in (-1, 1):
        cut('z', c + s * 13, 2, y0, 8, 18)
        cut('x', cz + s * 10, 2, y0, 7, 22)
    p.floor(c - 6, cz - 8, c + 6, cz + 8, SLATE, 39)
    p.fill(c - 2, 39, cz - 2, c + 2, 40, cz + 2, WHITE)
    flag(p, c, cz + 6, 8, BLUE_PAINT, WHITE_PAINT, RED_PAINT, y=39)
    for x in range(c - 21, c + 22):                                    # the names: pale panels on every pier
        for z in range(cz - 18, cz + 19):
            if p.get(x, 3, z) == brick and any(p.get(x + dx, 3, z + dz) == 'air' for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                for y in range(3, 8):
                    p.set(x, y, z, 'diorite' if (x + z + y) % 5 else MARBLE)
    p.fill(c - 2, 2, cz - 1, c + 2, 2, cz + 1, WHITE)                  # the stone of remembrance
    p.fill(c - 2, 3, cz, c + 2, 3, cz, WHITE)
    for x, z in ((c - 4, cz - 14), (c + 4, cz - 14), (c - 4, cz + 14), (c + 4, cz + 14)):
        p.set(x, 2, z, LANTERN)
    way(p, c - 5, cz + 23, c + 5, 76, MARBLE)
    for s in (-1, 1):
        for i in range(4):
            for k in range(3):
                x, z = c + s * (9 + i * 4), 58 + k * 5
                p.set(x, 0, z, 'diorite_wall')
                p.set(x, 1, z, 'quartz_slab[type=bottom]')
    for x, z in ((4, 4), (60, 4), (4, 70), (60, 70)):
        p.tree(x, z, 0, 7)
    return p


# ---------------------------------------------------------------- the companies that build the weapons

def aerospace_campus(base):
    """A headquarters of curved white bands and glass round a pool, with a hall behind it where the next aircraft is shown to generals, and an empty plinth out front. Our own design for an aircraft company."""
    p = lot(base, 121, 107)
    p.floor(0, 0, 120, 106, GRASS)
    c = 60
    x0, x1, z0, z1 = 28, 92, 6, 44                                     # the show hall
    p.floor(18, 46, 102, 50, TILE)
    hall(p, x0, z0, x1, z1, 14, 'bow', 7, WHITE, PRECAST, HAZE, WHITE, trim=BLUE_PAINT, ribs=9, sky=0)
    gate(p, x0 + 6, x1 - 6, z1, 11, 'glass', WHITE, 0.6, 7, CURTAIN_GLASS, BLUE_PAINT)
    p.disc(c, 24, 14, -1, LIGHT_GRAY, 13)
    p.disc(c, 24, 11, -1, BLUE_PAINT, 10)
    for t in range(0, 360, 45):
        p.set(c + round(13 * math.cos(math.radians(t))), -1, 24 + round(13 * math.sin(math.radians(t))), PANEL_LAMP)
    for k in range(1, 4):                                              # a stand for guests
        z = z0 + 5 - k
        p.fill(x0 + 8, 0, z, x1 - 8, k - 1, z, PRECAST)
        for x in range(x0 + 10, x1 - 8, 4):
            if k != 2:
                p.put('hangar/ready_room_chair', x, k, z, 0)
    r0, r1, cz = 32, 44, 52                                            # the crescent, opening south
    for x in range(c - r1 - 1, c + r1 + 2):
        for z in range(cz - 2, cz + r1 + 2):
            d = math.hypot(x - c, z - cz)
            a = math.degrees(math.atan2(z - cz, x - c))
            if not (r0 - 0.5 <= d < r1 + 0.5) or z < cz or 58 < a < 122:
                continue
            edge = d >= r1 - 0.5 or d < r0 + 0.5 or z == cz or not (58 - 1.6 > a or a > 122 + 1.6)
            for f in range(4):
                y = f * 5
                p.set(x, y - 1, z, TILE if f == 0 else WHITE)
                if edge:
                    p.fill(x, y, z, x, y + 3, z, CURTAIN_GLASS)
                    p.set(x, y, z, WHITE)
                    p.set(x, y + 4, z, WHITE)
            p.set(x, 19, z, WHITE)
            if edge:
                p.set(x, 20, z, WHITE)
            elif round(d) % 4 and round(a) % 6:
                p.set(x, 20, z, NAVY)
    for s in (-1, 1):
        for f in range(4):
            for a in (12, 26, 40, 52):
                t = math.radians(a if s > 0 else 180 - a)
                x, z = c + round((r0 + r1) / 2 * math.cos(t)), cz + round((r0 + r1) / 2 * math.sin(t))
                p.set(x, f * 5 + 3, z, CEILING_LAMP)
                x, z = c + round((r1 - 3) * math.cos(t)), cz + round((r1 - 3) * math.sin(t))
                if f < 2:
                    p.put('office/desk_ops' if a % 4 else 'office/desk', x, f * 5, z, (math.degrees(t) + 90) % 360)
        for f in range(3):                                             # stairs at the wide end
            for i in range(5):
                x = c + s * (r0 + 2 + i) if f % 2 == 0 else c + s * (r0 + 6 - i)
                z = cz + 1 + f % 2
                way_up = ('east' if s > 0 else 'west') if f % 2 == 0 else ('west' if s > 0 else 'east')
                p.set(x, f * 5 + i, z, stair(PLATE, way_up))
                p.clear(x, max(f * 5 + 4, f * 5 + i + 1), z, x, f * 5 + i + 3, z)
        x = c + s * (r0 + r1) // 2
        p.fill(x - 1, 0, cz, x + 1, 3, cz, WHITE)
        p.clear(x, 0, cz, x, 1, cz)
        p.door(x, 0, cz, OFFICE_DOOR, 'north')
        t = math.radians(57 if s > 0 else 123)
        x, z = c + round((r0 + 6) * math.cos(t)), cz + round((r0 + 6) * math.sin(t))
        p.clear(min(x, x - s * 3), 0, z, max(x, x - s * 3), 2, z + 1)
    p.disc(c, cz + 14, 15, -1, 'smooth_stone')                         # the pool and the plinth
    p.disc(c, cz + 14, 12, -3, 'light_blue_concrete')
    p.disc(c, cz + 14, 12, -2, 'water')
    p.disc(c, cz + 14, 12, -1, 'air')
    p.disc(c, cz + 14, 13, -2, 'smooth_stone', 12)
    p.disc(c, cz + 14, 4, -3, WHITE)
    for y in (-2, -1, 0, 1):
        p.disc(c, cz + 14, 4, y, WHITE)
    p.fill(c, 2, cz + 14, c, 7, cz + 14, HAZE)
    p.fill(c - 2, 8, cz + 14, c + 2, 8, cz + 14, HAZE)                 # hang your own aircraft here
    way(p, c - 3, cz + 29, c + 3, 106)
    for i in range(3):
        flag(p, c - 26 + i * 7, 100, 11, BLUE_PAINT, WHITE_PAINT)
        flag(p, c + 8 + i * 7, 100, 11, WHITE_PAINT, BLUE_PAINT)
    for x, z in ((6, 98), (16, 102), (104, 102), (114, 98), (8, 10), (18, 20), (112, 10), (102, 20), (8, 34), (112, 34)):
        p.tree(x, z, 0, 7)
    return p


def missile_works(base):
    """Where missiles are put together: a clean hall with rails for the bodies, four cells behind thick walls that would blow outward, lightning masts all round. Our own design for a missile company."""
    p = lot(base, 107, 91)
    p.floor(0, 0, 106, 90, CONCRETE)
    x0, x1, z0, z1 = 8, 68, 30, 72
    hall(p, x0, z0, x1, z1, 9, 'south', 3, WHITE, HAZE, LIGHT_GRAY, WHITE, trim=ORANGE_PAINT, ribs=10, band=CURTAIN_GLASS, band_y=(4, 6), gap=5, lamps=11)
    for x, up in ((20, 1), (38, 1), (56, 0)):
        gate(p, x - 4, x + 4, z1, 6, 'roll', HAZE, up, 9, HANGAR_GLASS, ORANGE_PAINT)
    for k, x in enumerate((20, 38, 56)):                               # three lines on rails with cradles
        for dx in (-2, 2):
            p.fill(x + dx, -1, z0 + 3, x + dx, -1, z1 + 4, girder('z'))
        for z in range(z0 + 6, z1 - 4, 9):
            p.fill(x - 1, 0, z, x + 1, 0, z, HAZARD)
            if (z // 9 + k) % 2:
                p.put('cargo/missile_crate', x, 0, z + 3, 90)
        p.put('hangar/tool_chest', x + 6, 0, z0 + 12, 90)
        p.put('hangar/hoist', x - 7, 0, z0 + 24, 0)
        p.words(('SEEKER', 'BODY', 'MOTOR')[k], x + 0.5, 5.4, z0 + 1.06, 0, 4, 'black')
    for i in range(4):                                                 # the cells: three thick walls and one of glass, looking away
        a = 8 + i * 15
        b = a + 15
        p.fill(a, 0, 10, b, 7, 28, CONCRETE)
        p.clear(a + 2, 0, 10, b - 2, 6, 25)
        p.floor(a + 2, 10, b - 2, 25, EPOXY)
        p.fill(a + 2, 0, 10, b - 2, 6, 10, HANGAR_GLASS)
        p.fill(a + 2, 7, 11, b - 2, 7, 25, HAZE)
        p.clear(a + 6, 0, 26, a + 8, 2, 29)
        p.fill(a + 6, 0, 28, a + 8, 2, 28, HAZE)
        p.door(a + 7, 0, 28, BLAST_DOOR, 'south')
        p.fill(a + 6, 0, 29, a + 8, 2, z0, 'air')
        p.set(a + 7, 6, 18, LAMP)
        p.put(('cargo/missile_crates', 'hangar/missile_rack')[i % 2], a + 5, 0, 16, 0)
        p.put('hangar/work_stand', a + 11, 0, 20, 0)
        p.words(str(i + 1), a + 8, 7.4, 9.94, 180, 5, 'red')
    for x in range(8, 69):                                             # a bank in front of the cells
        for z in range(1, 7):
            h = 5 - abs(z - 3) * 2
            if h > 0:
                p.fill(x, 0, z, x, h - 1, z, DIRT)
                p.set(x, h - 1, z, GRASS)
    top = shops(p, 74, 34, 100, 66, 3, WHITE, ORANGE_PAINT)
    p.room(68, 0, 46, 74, 3, 50, CURTAIN_GLASS, TILE, WHITE)
    p.fill(68, 0, 45, 68, 4, 51, WHITE)
    p.fill(74, 0, 45, 74, 3, 51, WHITE)
    p.clear(68, 0, 47, 68, 2, 49)
    p.clear(74, 0, 47, 74, 2, 49)
    furnish(p, 74, 34, 100, 66, 3)
    p.words('PRECISION SYSTEMS', 87.5, top + 0.4, 67.06, 0, 4, 'black')
    for x, z in ((4, 14), (72, 14), (4, 44), (72, 74), (4, 76), (102, 30)):                  # lightning masts
        p.fill(x, 0, z, x, 23, z, girder('y'))
        p.set(x, 24, z, 'lightning_rod')
        p.fill(x - 1 if x > 0 else x, 0, z, x + 1, 0, z, PRECAST)
    p.fence_line(1, 84, 40, 84)
    p.fence_line(52, 84, 105, 84)
    p.put('base/guard_booth', 50, 0, 82, 0)
    p.put('base/barrier_arm', 47, 0, 84, 0)
    lawn(p, 76, 72, 100, 80, ((82, 76), (94, 76)))
    return p


def shipbuilder_headquarters(base):
    """An office of nine floors shaped like the bow of a ship cutting through a fountain, with a long shop behind it where hull plates are cut and bent. Our own design for a naval shipbuilder."""
    p = lot(base, 79, 121)
    p.floor(0, 0, 78, 120, 'smooth_stone')
    c = 39
    x0, x1, z0, z1 = 9, 69, 6, 52                                      # the plate shop
    p.floor(x0 - 4, z0 - 2, x1 + 4, z1 + 6, CONCRETE)
    hall(p, x0, z0, x1, z1, 13, 'gable', 4, CORRUGATED, NAVY, HAZE, SHOP_FLOOR, trim=HULL_RED, waves=3, ribs=9, sky=9, band=HANGAR_GLASS, band_y=(6, 10), gap=5)
    for x in (19, c, 59):
        gate(p, x - 5, x + 5, z0, 9, 'open', NAVY, 1, 9, None, HULL_RED)
    for x, mid in ((19, 'cargo/steel_beams'), (c, 'cargo/steel_coil'), (59, 'cargo/pipe_stack')):
        for z in (14, 26, 38):
            p.put(mid, x, 0, z, 0)
            p.put('hangar/tool_chest', x + 7, 0, z + 4, 90)
        for zz in (20, 23):
            p.fill(x - 9, 11, zz, x + 9, 11, zz, YELLOW_PAINT)
        p.set(x, 10, 21, HAZARD)
    floors, step = 9, 4                                                # the bow
    zb, zt = 56, 104
    for f in range(floors):
        for k in range(step):
            y = f * step + k
            flare = y / (floors * step)
            for z in range(zb, zt + 7):
                tip = zt - 8 + flare * 12                              # it leans forward as it rises
                if z > tip:
                    continue
                t = (z - zb) / (tip - zb)
                half = round((13 + 3 * flare) * math.sqrt(max(0, 1 - max(0, (t - 0.35) / 0.65) ** 2.2)))
                for x in (c - half, c + half):
                    p.set(x, y, z, NAVY if y < 5 else WHITE if k == step - 1 or (z - zb) % 6 == 0 else CURTAIN_GLASS)
                t2 = (z + 1 - zb) / (tip - zb)
                half2 = round((13 + 3 * flare) * math.sqrt(max(0, 1 - max(0, (t2 - 0.35) / 0.65) ** 2.2))) if t2 <= 1 else 0
                for dx in range(half2, half + 1):                      # close the steps of the curve
                    for x in (c - dx, c + dx):
                        p.set(x, y, z, NAVY if y < 5 else WHITE if k == step - 1 else CURTAIN_GLASS)
                if z == zb:
                    p.fill(c - half, y, z, c + half, y, z, WHITE if k == step - 1 else CURTAIN_GLASS)
                elif k == step - 1:
                    p.fill(c - half + 1, y, z, c + half - 1, y, z, PRECAST if f < floors - 1 else DECK_GRAY)
                if f == 0 and k == 0:
                    p.fill(c - half, -1, z, c + half, -1, z, TILE)
    top = floors * step - 1
    for f in range(floors - 1):                                        # stairs at the back
        z = zb + 2 + f % 2
        for i in range(4):
            x = c - 6 + i if f % 2 == 0 else c - 3 - i
            p.set(x, f * 4 + i, z, stair(PLATE, 'east' if f % 2 == 0 else 'west'))
            p.clear(x, max(f * 4 + 3, f * 4 + i + 1), z, x, f * 4 + i + 3, z)
    for f in range(floors):
        for z in range(zb + 8, zt - 8, 9):
            p.set(c, f * 4 + 2, z, CEILING_LAMP)
        for k, z in enumerate((zb + 12, zb + 20, zb + 28)):
            if f % 3 == k % 3:
                p.put('office/desk_ops', c - 8, f * 4, z, 90)
                p.put('office/desk', c + 8, f * 4, z, 270)
    p.room(c - 9, top + 1, zb + 6, c + 9, top + 5, zb + 20, BRIDGE_GLASS, LINO, WHITE)          # a bridge on the roof, and a mast
    p.fill(c - 9, top + 1, zb + 6, c + 9, top + 1, zb + 6, WHITE)
    p.fill(c - 1, top + 1, zb + 6, c + 1, top + 3, zb + 6, WHITE)
    p.door(c, top + 1, zb + 6, OFFICE_DOOR, 'north')
    tower(p, c - 2, zb + 10, c + 2, zb + 14, top + 7, top + 18)
    p.set(c, top + 19, zb + 12, RED_LAMP)
    y = (floors - 2) * 4                                               # the last flight, up to the deck
    for i in range(4):
        x = c + 3 + i
        p.set(x, top - 3 + i, zb + 3, stair(PLATE, 'east'))
        p.clear(x, max(top, top - 2 + i), zb + 3, x, top + i, zb + 3)
    del y
    p.clear(c - 1, 0, zb, c + 1, 2, zb)
    for s in (-1, 1):                                                  # the doors
        x = c + s * 13
        p.fill(x, 0, zb + 10, x, 3, zb + 14, WHITE)
        p.clear(x, 0, zb + 11, x, 2, zb + 13)
    p.disc(c, 104, 12, -1, WHITE)                                      # the fountain at the stem
    for x in range(c - 11, c + 12):
        for z in range(93, 116):
            if math.hypot(x - c, z - 104) < 11 and p.get(x, 0, z) == 'air' and p.get(x, -1, z) != TILE:
                p.set(x, -3, z, 'light_blue_concrete')
                p.set(x, -2, z, 'water')
                p.clear(x, -1, z, x, -1, z)
    for x in range(c - 12, c + 13):
        for z in range(92, 117):
            if p.get(x, -2, z) != 'water' and any(p.get(x + dx, -2, z + dz) == 'water' for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                p.set(x, -2, z, 'smooth_stone')
    for s in (-1, 1):
        for k in range(5):
            p.fill(c + s * (3 + k), -1, 102 + k * 2 - 4 * 0, c + s * (3 + k), k, 102 + k * 2, 'white_stained_glass') if p.get(c + s * (3 + k), 0, 102 + k * 2) == 'air' else None
    lawn(p, 4, 66, 16, 110, ((10, 72), (10, 84), (10, 96), (10, 106)))
    lawn(p, 62, 66, 74, 110, ((68, 72), (68, 84), (68, 96), (68, 106)))
    p.put('base/statue_anchor', 20, 0, 112, 0)
    p.put('base/statue_anchor', 58, 0, 112, 0)
    return p


def wind_tunnel(base):
    """A closed loop of steel pipe up to 17 wide that blows air round and round past a small room with windows, where models are tested. After the great wind tunnels of NASA Ames, California, and Zhukovsky, Russia, at a third of their size."""
    p = lot(base, 107, 83)
    p.floor(0, 0, 106, 82, GRASS)
    p.floor(3, 3, 103, 62, CONCRETE)

    def pipe(x0, x1, z, r0, r1, axis='x', cy=9):
        """A round pipe that widens from r0 to r1."""
        n = x1 - x0
        for k in range(n + 1):
            r = r0 + (r1 - r0) * k / n if n else r0
            q = math.ceil(r) + 1
            for a in range(-q, q + 1):
                for b in range(-q, q + 1):
                    d = math.hypot(a, b)
                    if d < r + 0.5:
                        at = (x0 + k, cy + b, z + a) if axis == 'x' else (z + a, cy + b, x0 + k)
                        ring = (x0 + k) % 6 == 0
                        if d >= r - 0.6:
                            p.set(*at, HAZE if ring else WHITE)
                        else:
                            p.set(*at, 'air')
    cy = 9
    pipe(10, 40, 16, 5, 8)                                             # back run: slow and wide
    pipe(40, 92, 16, 8, 8)
    pipe(10, 34, 50, 6, 4)
    pipe(34, 62, 50, 4, 4)                                             # the narrow throat
    pipe(62, 92, 50, 4, 8)
    pipe(16, 50, 92, 8, 8, 'z')
    pipe(16, 50, 10, 6, 5, 'z')
    for x, z, r in ((92, 16, 8), (92, 50, 8), (10, 16, 5), (10, 50, 6)):                       # the corners
        for a in range(-r - 1, r + 2):
            for b in range(-r - 1, r + 2):
                for y in range(-r - 1, r + 2):
                    m = max(abs(a), abs(b))
                    d = math.hypot(m, y)
                    if r - 0.6 <= d < r + 0.5 and (x + a in (x - r, x + r) or z + b in (z - r, z + r) or abs(y) > r - 3):
                        here = p.get(x + a, cy + y, z + b)
                        inward_x = a < 0 if x > 50 else a > 0
                        inward_z = b > 0 if z < 30 else b < 0
                        if not (inward_x and abs(b) < r - 1 and math.hypot(b, y) < r - 0.6) and not (inward_z and abs(a) < r - 1 and math.hypot(a, y) < r - 0.6):
                            if here == 'air':
                                p.set(x + a, cy + y, z + b, WHITE)
        for k in range(-r + 2, r - 1, 2):                              # turning vanes
            s = 1 if (x > 50) == (z < 30) else -1
            p.fill(x + k, cy - r + 3, z + s * k, x + k, cy + r - 3, z + s * k, girder('y'))
    for x in range(16, 90, 12):                                        # saddles
        for z, r in ((16, 8 if x > 40 else round(5 + 3 * (x - 10) / 30)), (50, 8 if x > 91 else 4 if 34 <= x <= 62 else round(6 - 2 * (x - 10) / 24) if x < 34 else round(4 + 4 * (x - 62) / 30))):
            p.fill(x, 0, z - 3, x + 1, cy - r - 1, z + 3, PRECAST) if not 36 < x < 60 or z == 16 else None
    for z in (28, 38):
        p.fill(89, 0, z, 95, cy - 9, z + 1, PRECAST)
        p.fill(7, 0, z, 13, cy - 7, z + 1, PRECAST)
    # the fan, in the back run
    for a in range(-7, 8):
        for b in range(-7, 8):
            d = math.hypot(a, b)
            if d < 7.2:
                t = math.degrees(math.atan2(b, a)) % 60
                if d < 2 or t < 18:
                    p.set(66, cy + b, 16 + a, BROWN if d >= 2 else HAZE)
    p.fill(66, cy + 9, 13, 72, cy + 13, 19, ORANGE_PAINT)
    p.fill(66, cy + 11, 13, 72, cy + 12, 13, LOUVERS)
    # the test house round the throat
    p.room(36, 0, 42, 60, 17, 60, PANEL, EPOXY, BLUE_PAINT)
    pipe(36, 60, 50, 4, 4)
    for x in range(41, 56):                                            # a glass test section
        for a in range(-5, 6):
            for b in range(-5, 6):
                if p.get(x, cy + b, 50 + a) in (WHITE, HAZE) and math.hypot(a, b) < 4.6:
                    p.set(x, cy + b, 50 + a, CLEAR if x % 5 else HAZE)
    p.fill(48, cy - 4, 50, 48, cy - 1, 50, HAZE)                       # a stand for your model
    p.floor(37, 55, 59, 59, PLATE, 5)
    p.fill(37, 6, 55, 59, 6, 55, HANDRAIL)
    for i in range(6):
        p.fill(38 + i, i, 58, 38 + i, i, 59, stair(PLATE, 'east'))
        p.clear(38 + i, max(5, i + 1), 58, 38 + i, max(5, i + 3), 59)
    for x in (47, 51, 55):
        p.put('office/desk_ops', x, 6, 57, 180)
        p.set(x, 14, 58, LAMP)
        p.set(x, 15, 58, girder('y'))
    p.fill(48, 5, 51, 48, 5, 54, PLATE)                                # a hatch into the glass section
    p.clear(48, cy - 3, 51, 48, cy - 1, 55)
    for x in range(39, 58, 5):
        p.fill(x, 8, 60, x + 2, 12, 60, CURTAIN_GLASS)
    p.fill(46, 0, 60, 50, 3, 60, BLUE_PAINT)
    p.clear(47, 0, 60, 49, 2, 60)
    p.words('WIND TUNNEL', 48.5, 14.4, 61.06, 0, 5, 'black')
    shops(p, 66, 60, 100, 74, 2, PANEL, BLUE_PAINT)
    furnish(p, 66, 60, 100, 74, 2)
    way(p, 45, 61, 51, 82, CONCRETE)
    way(p, 80, 75, 86, 82, CONCRETE)
    for x, z in ((8, 70), (20, 74), (32, 70), (62, 78), (100, 79)):
        p.tree(x, z, 0, 6)
    return p


def engine_test_house(base):
    """Three cells where jet engines run at full power day and night: air comes in through tall towers of baffles at one end and goes out through chimneys at the other. Our own design for an engine company."""
    p = lot(base, 83, 95)
    p.floor(0, 0, 82, 94, CONCRETE)
    for i in range(3):
        x0 = 6 + i * 24
        x1 = x0 + 22
        c = x0 + 11
        p.fill(x0, 0, 14, x1, 13, 66, CONCRETE)                        # the cell: walls two thick
        p.clear(x0 + 3, 0, 26, x1 - 3, 10, 54)
        p.floor(x0 + 3, 26, x1 - 3, 54, EPOXY)
        p.fill(x0, 14, 14, x1, 14, 66, PRECAST)
        # intake tower, front
        p.fill(x0 + 1, 14, 55, x1 - 1, 27, 66, PRECAST)
        p.clear(x0 + 3, 1, 57, x1 - 3, 27, 64)
        p.clear(x0 + 3, 1, 54, x1 - 3, 10, 57)
        for x in range(x0 + 4, x1 - 3, 3):                             # baffles that swallow the noise
            p.fill(x, 14, 57, x, 25, 64, HAZE)
        for x in range(x0 + 3, x1 - 2):
            p.fill(x, 27, 57, x, 27, 64, LOUVERS)
        for y in range(17, 26, 4):
            p.fill(x0 + 3, y, 66, x1 - 3, y + 1, 66, ORANGE_PAINT)
        # exhaust stack, back
        p.fill(x0 + 5, 0, 26, x1 - 5, 0, 26, 'air')
        for z in range(16, 27):
            for a in range(-4, 5):
                for b in range(-4, 5):
                    if math.hypot(a, b) < 4.4:
                        p.set(c + a, 5 + b, z, 'air' if math.hypot(a, b) < 3.5 else HAZE) if 5 + b >= 0 else None
        p.clear(c - 4, 0, 14, c + 4, 13, 21)
        p.tube(c, 17, 6, 0, 36, LIGHT_GRAY, None)
        for z in range(17, 24):
            for a in range(-3, 4):
                for b in range(-3, 4):
                    if math.hypot(a, b) < 3.5:
                        p.set(c + a, 5 + b, z, 'air')
        for y in (33, 35):
            p.tube(c, 17, 6, y, y, RED_PAINT, None)
        p.tube(c, 17, 6, 34, 34, WHITE_PAINT, None)
        for y in range(0, 33, 8):
            p.tube(c, 17, 6, y, y, HAZE, None)
        # the thrust frame: hang your own engine here
        for x in (c - 5, c + 5):
            p.fill(x, 0, 38, x, 9, 38, YELLOW_PAINT)
            p.fill(x, 0, 44, x, 9, 44, YELLOW_PAINT)
            p.fill(x, 9, 38, x, 9, 44, YELLOW_PAINT)
        p.fill(c - 5, 9, 38, c + 5, 9, 38, YELLOW_PAINT)
        p.fill(c - 5, 9, 44, c + 5, 9, 44, YELLOW_PAINT)
        p.fill(c - 1, 8, 39, c + 1, 9, 43, HAZE)
        p.fill(c, 7, 41, c, 7, 41, HAZARD)
        p.set(c, 0, 27, HAZARD)
        for z in (32, 48):
            for x in (x0 + 4, x1 - 4):
                p.set(x, 9, z, LAMP)
        p.put('hangar/engine_stand', c - 5, 0, 50, 0)
        p.words(f'CELL {i + 1}', c + 0.5, 15.2, 67.06, 0, 5, 'black')
        if i < 2:                                                      # a control room between two cells
            z0 = 34
            p.clear(x1 - 2, 0, z0, x1 + 4, 3, z0 + 12)
            p.fill(x1 - 2, 0, z0, x1 - 2, 4, z0 + 12, CONCRETE)
            p.fill(x1 + 4, 0, z0, x1 + 4, 4, z0 + 12, CONCRETE)
            p.fill(x1 - 2, 1, z0 + 2, x1 - 2, 2, z0 + 8, ARMOR_GLASS)
            p.fill(x1 + 4, 1, z0 + 2, x1 + 4, 2, z0 + 8, ARMOR_GLASS)
            p.floor(x1 - 2, z0, x1 + 4, z0 + 12, LINO)
            p.fill(x1 - 1, 4, z0, x1 + 3, 4, z0 + 12, CONCRETE)
            p.set(x1 + 1, 3, z0 + 4, CEILING_LAMP)
            p.set(x1 + 1, 3, z0 + 9, CEILING_LAMP)
            for z in (z0 + 3, z0 + 7):
                p.set(x1 - 1, 0, z, 'target')
                p.set(x1 + 3, 0, z, 'target')
                p.set(x1 - 1, 0, z + 1, 'loom[facing=east]')
                p.set(x1 + 3, 0, z + 1, 'loom[facing=west]')
            p.door(x1 - 2, 0, z0 + 10, BLAST_DOOR, 'west')
            p.door(x1 + 4, 0, z0 + 10, BLAST_DOOR, 'east')
            p.fill(x1 + 1, 0, 14, x1 + 1, 13, z0 - 1, CONCRETE)
            p.fill(x1 + 1, 0, z0 + 13, x1 + 1, 13, 66, CONCRETE)
            p.fill(x1 + 1, 4, z0, x1 + 1, 13, z0 + 12, CONCRETE)
        zz = 54                                                        # a big door for the engine at the side of the intake
        p.fill(c - 4, 0, 55, c + 4, 7, 66, 'air')
        p.fill(c - 5, 0, 66, c + 5, 8, 66, PRECAST)
        gate(p, c - 4, c + 4, 66, 7, 'roll', ORANGE_PAINT, 1 if i != 1 else 0, 9, None, HAZE)
        p.door(c + 3, 0, 66, FIRE_DOOR, 'south') if i == 1 else None
        p.fill(c, -1, 40, c, -1, 94, girder('z'))
        del zz
    lawn(p, 6, 78, 26, 90, ((12, 84), (21, 84)))
    lawn(p, 56, 78, 76, 90, ((62, 84), (71, 84)))
    p.put('cargo/tank_container', 41, 0, 8, 0)
    p.put('hangar/fuel_cart', 32, 0, 76, 0)
    return p


def radar_works(base):
    """A factory for radars: a room lined with blue spikes that swallow every echo, a tower to try antennas in the wind, and a bright shop under a saw-tooth roof with solar panels. Our own design."""
    p = lot(base, 103, 91)
    p.floor(0, 0, 102, 90, CONCRETE)
    x0, x1, z0, z1 = 6, 60, 8, 56

    def saw(x, z):
        return 0 if z in (z0, z1) else 5 - (z1 - z) % 12 * 5 / 12
    over = hall(p, x0, z0, x1, z1, 9, wall=PANEL, base=PRECAST, top=WHITE, floor=EPOXY, trim=BLUE_PAINT, ribs=12, shape=saw, band=CURTAIN_GLASS, band_y=(3, 6), gap=5)
    for z in range(z1 - 12, z0, -12):
        for x in range(x0 + 1, x1):
            for y in range(11, 15):
                if p.get(x, y, z) == WHITE:
                    p.set(x, y, z, CURTAIN_GLASS if (x - x0) % 6 else BLUE_PAINT)
    solar(p, over, x0 + 3, z0 + 2, x1 - 3, z1 - 3)
    for k in (15, 33, 51):
        gate(p, k - 4, k + 4, z1, 6, 'roll', BLUE_PAINT, k != 33, 9, HANGAR_GLASS, PRECAST)
        for z in range(z0 + 6, z1 - 6, 10):
            p.fill(k - 3, 0, z, k + 3, 0, z + 1, 'smithing_table')
            p.put('hangar/work_stand' if z % 20 else 'hangar/tool_chest', k + 6, 0, z, 90)
    # the quiet room
    a0, a1, b0, b1 = 66, 96, 8, 38
    p.fill(a0, 0, b0, a1, 21, b1, NAVY)
    p.clear(a0 + 2, 0, b0 + 2, a1 - 2, 18, b1 - 2)
    p.floor(a0 + 2, b0 + 2, a1 - 2, b1 - 2, 'blue_concrete')
    for x in range(a0 + 2, a1 - 1):
        for y in range(0, 19):
            if (x + y) % 2 == 0:
                p.set(x, y, b0 + 2, BLUE_PAINT)
            if (x + y) % 2 == 0 and not (abs(x - 81) < 6 and y < 9):
                p.set(x, y, b1 - 2, BLUE_PAINT)
    for z in range(b0 + 3, b1 - 2):
        for y in range(0, 19):
            if (z + y) % 2 == 0:
                p.set(a0 + 2, y, z, BLUE_PAINT)
                p.set(a1 - 2, y, z, BLUE_PAINT)
        for x in range(a0 + 3, a1 - 2):
            if (x + z) % 2 == 0:
                p.set(x, 18, z, BLUE_PAINT)
    p.clear(76, 0, b1 - 1, 86, 8, b1)                                  # a thick door that stands open
    p.fill(75, 0, b1, 75, 9, b1, HAZARD)
    p.fill(87, 0, b1, 87, 9, b1, HAZARD)
    p.fill(75, 9, b1, 87, 9, b1, HAZARD)
    p.fill(88, 0, b1 + 1, 98, 8, b1 + 2, HAZE)
    p.disc(81, 20, 4, -1, HAZE)                                        # a turntable for your antenna
    p.disc(81, 20, 4, 0, HAZARD, 3)
    p.fill(81, 0, 20, 81, 3, 20, HAZE)
    for x in (72, 90):
        for z in (14, 32):
            p.set(x, 17, z, LAMP)
    # the antenna range
    tower(p, 88, 60, 94, 66, 0, 34)
    p.floor(86, 58, 96, 68, PLATE, 35)
    for x in range(86, 97):
        for z in (58, 68):
            p.set(x, 36, z, YELLOW_RAIL)
    for z in range(58, 69):
        for x in (86, 96):
            p.set(x, 36, z, YELLOW_RAIL)
    p.fill(91, 0, 63, 91, 36, 63, 'ladder[facing=south]')
    p.fill(91, 0, 62, 91, 35, 62, girder('y'))
    p.set(91, 36, 62, YELLOW_RAIL)
    p.set(86, 37, 58, RED_LAMP)
    top = shops(p, 14, 62, 60, 78, 3, PANEL, BLUE_PAINT)
    furnish(p, 14, 62, 60, 78, 3)
    p.words('RADAR SYSTEMS', 37.5, top + 0.2, 79.06, 0, 5, 'black')
    lawn(p, 66, 74, 98, 86, ((72, 80), (82, 80), (92, 80)))
    lawn(p, 6, 82, 30, 88, ((12, 85), (24, 85)))
    return p


BUILDINGS = [(f.__name__, title, 'military', f) for f, title in (
    (admiralty, 'Admiralty with a gold spire'), (twin_tower_ministry, 'Ministry of defense, twin towers'), (alliance_headquarters, 'Alliance headquarters'), (strategic_command, 'Strategic command with a deep command floor'),
    (horse_guards, 'Guards headquarters with parade ground'), (intelligence_headquarters, 'Intelligence headquarters in black glass'), (space_operations, 'Space operations center'), (cadet_castle, 'Military academy'),
    (academy_chapel, 'Naval academy chapel'), (officers_club, 'Officers’ club'), (soldiers_dome, 'Soldiers’ church with a golden dome'), (memorial_amphitheater, 'Memorial amphitheater and tomb'),
    (pillars_and_pool, 'Memorial with pillars and a pool'), (wall_of_names, 'Wall of names'), (victory_obelisk, 'Victory obelisk with eternal flame'), (memorial_gate, 'Memorial gate'), (field_of_honor, 'Military cemetery'),
    (naval_tower, 'Naval memorial tower'), (arch_of_the_missing, 'Arch of the missing'), (aerospace_campus, 'Defense contractor: aircraft company'), (missile_works, 'Defense contractor: missile works'),
    (shipbuilder_headquarters, 'Defense contractor: shipbuilder'), (wind_tunnel, 'Defense contractor: wind tunnel'), (engine_test_house, 'Defense contractor: engine test house'), (radar_works, 'Defense contractor: radar works'))]
