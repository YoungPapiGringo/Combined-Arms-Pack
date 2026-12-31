"""Tank garages, modern and old, NATO and Russian, and two of our own. They stand empty, doors to the south.

One bay is 9 × 15: a main battle tank at 1:1 and room to walk round it. TANK1 and TANK2 are the owner's old halls (classes.py).
"""
import math

from classes import TANK_BAY, TANK_HALLS
from hangars import YELLOW_X, YELLOW_Z, curve
from hangars_more import star
from plan import *  # noqa: F401,F403
from plan import Plan, girder, slab, stair
from yard import BLUE_PAINT, RED_PAINT, WHITE_PAINT, YELLOW_PAINT, block, roof_lights, truss

BRICKYARD = 'cracked_stone_bricks'


def bay(p, cx, z0, y=-1, turned=False, number=None):
    """One marked bay with its number on the floor. z0 is its north end; turned lays it across."""
    w, l = TANK_BAY if not turned else TANK_BAY[::-1]
    a, b = cx - w // 2, cx + w // 2
    for x, dx in ((a, 1), (b, -1)):
        for z, dz in ((z0, 1), (z0 + l - 1, -1)):
            for k in range(3):
                p.set(x + dx * k, y, z, WHITE)
                p.set(x, y, z + dz * k, WHITE)
    if number:
        p.set(cx, y, z0 + l // 2, WHITE)


def bench(p, x, z, y=0, yaw=0):
    """What stands at the head of a bay."""
    p.set(x - 1, y, z, 'smithing_table')
    p.set(x, y, z, 'smithing_table')
    p.put('hangar/tool_chest', x + 2, y, z, yaw)


def gate(p, x0, x1, z, high, state, opened, window=None, frame=HAZE):
    """A rolling or folding gate in a wall that faces south. opened: 0 shut, 1 fully up."""
    p.clear(x0, 0, z, x1, high, z)
    p.fill(x0, high + 1, z, x1, high + 1, z, frame)
    low = round(opened * high)
    p.fill(x0, low, z, x1, high, z, state)
    p.fill(x0, low, z, x1, low, z, HAZARD)
    if window and high - low > 3:
        p.fill(x0 + 1, high - 1, z, x1 - 1, high - 1, z, window)


# ---------------------------------------------------------------- modern

def nato_tank_hall(base):
    """TANK2, 45 × 63 clear: seven bays on each side of a road that runs straight through. After the vehicle halls of today's NATO armoured battalions."""
    w, l = TANK_HALLS['TANK2']
    p = Plan(base, w + 14, l + 24)
    c, z0, z1, high = 29, 12, 12 + l - 1, 10
    x0, x1 = c - w // 2 - 1, c + w // 2 + 1
    p.floor(0, 0, p.wide - 1, p.long - 1, ASPHALT)
    p.room(x0, 0, z0 - 1, x1, high, z1 + 1, CORRUGATED, EPOXY)
    p.walls(x0, 0, z0 - 1, x1, 2, z1 + 1, PRECAST)
    p.gable(x0, z0 - 1, x1, z1 + 1, high + 1, 'poplar_planks', 'z', 1, CORRUGATED, step=4)
    for i in range(8):
        z = z0 + i * 9 - 1 if i else z0
        z = min(z, z1)
        for x, s in ((x0 + 1, 1), (x1 - 1, -1)):
            p.fill(x, 0, z, x, high, z, girder('y'))
            if 0 < i < 7:
                p.fill(x, -1, z, x + s * 14, -1, z, WHITE)
        truss(p, x0 + 1, x1 - 1, high - 2, z, 3)
    for i in range(7):
        z = z0 + 4 + i * 9
        for s in (-1, 1):
            bay(p, c + s * 15, z - 4, turned=True)
            wall = x0 if s < 0 else x1
            p.fill(wall, 5, z - 2, wall, 8, z + 2, HANGAR_GLASS)
            p.words(str(i + 1 + (7 if s > 0 else 0)), wall - s * 1.06 + 0.5, 3.4, z + 0.5, 90 if s > 0 else 270, 3, 'yellow')
            p.set(wall - s, 0, z - 1, 'smithing_table')
            p.put('hangar/tool_chest', wall - s, 0, z + 2, 90 if s > 0 else 270)
            p.fill(wall - s, 7, z, wall - s * 4, 7, z, 'purpur_pillar[axis=x]')   # an exhaust hose for every bay
            p.fill(wall - s * 4, 4, z, wall - s * 4, 6, z, 'end_rod[facing=down]')
        roof_lights(p, (c - 14, c, c + 14), (z,), high)
        for x in range(c - 4, c + 5):                                  # translucent sheets along the ridge
            for y in range(high + 1, high + 9):
                if 'poplar' in p.get(x, y, z):
                    p.set(x, y, z, FROSTED)
    for z, out in ((z0 - 1, -1), (z1 + 1, 1)):                         # a gate 15 wide at each end, and windows beside it
        gate(p, c - 7, c + 7, z, 7, GARAGE, 1.0 if out > 0 else 0.85, frame=HAZE)
        for x in (c - 8, c + 8):
            p.fill(x, 0, z, x, 8, z, HAZARD)
        for x in (c - 20, c - 14, c + 10, c + 16):
            p.fill(x, 4, z, x + 3, 6, z, HANGAR_GLASS)
        for x in (c - 9, c + 9):
            p.fill(x, 0, z + out, x, 1, z + out, HAZARD)
    p.door(c + 11, 0, z1 + 1, SECURITY_DOOR, 'south')
    p.fill(c, -1, 0, c, -1, p.long - 1, YELLOW_Z)
    p.words('TANK 2   45 x 63', c + 0.5, 10.0, z1 + 2.05, 0, 3)
    p.put('cargo/drums_pallet', 3, 0, 20, 0)
    p.put('cargo/engine_can', 3, 0, 40, 0)
    p.put('base/light_tower', 3, 0, 80, 0)
    p.put('hangar/forklift', 55, 0, 80, 0)
    return p


def tank_warehouse(base):
    """Three long aisles, each with eight tanks nose to tail, dry and warm, ready for crews who fly in. After the depot at Eygelshoven in the Netherlands."""
    p = Plan(base, 87, 77)
    p.floor(0, 0, 86, 76, CONCRETE)
    p.floor(0, 68, 86, 76, ASPHALT)
    z0, z1, high = 3, 65, 9
    for k in range(3):
        x0, x1 = 3 + k * 27, 29 + k * 27
        c = x0 + 13
        p.room(x0, 0, z0, x1, high, z1, WHITE_PAINT if k % 2 else PANEL, EPOXY)
        p.gable(x0, z0, x1, z1, high + 1, 'pale_oak_planks', 'z', 0, PANEL, step=3)
        for z in range(z0 + 5, z1, 8):
            truss(p, x0 + 1, x1 - 1, high - 1, z, 2)
            roof_lights(p, (c - 7, c + 7), (z + 3,), high)
        for s in (-1, 1):
            for i in range(4):
                bay(p, c + s * 6, z0 + 1 + i * 15 + (1 if i else 0))
            gate(p, c + s * 6 - 4, c + s * 6 + 4, z1, 6, FOREST, 1.0 if (k, s) in ((1, -1), (0, 1)) else 0.0, HANGAR_GLASS)
            for x in (c + s * 6 - 5, c + s * 6 + 5):
                p.fill(x, 0, z1 + 1, x, 1, z1 + 1, HAZARD)
            p.fill(c + s * 6, -1, z1 + 1, c + s * 6, -1, 70, YELLOW_Z)
            p.words(f'{k * 2 + (1 if s < 0 else 2)}', c + s * 6 + 0.5, 7.4, z1 + 1.05, 0, 4, 'white')
        p.fill(x0 + 1, high - 3, z0 + 1, x0 + 2, high - 2, z1 - 1, HAZE)  # the duct with dry air
        for z in range(z0 + 4, z1, 10):
            p.set(x0 + 2, high - 3, z, LOUVERS)
        p.fill(x0, 2, z0, x1, 2, z0, FOREST)
    for x in (29, 30, 56, 57):                                         # openings between the halls
        for z in (18, 48):
            if p.get(x, 1, z) != 'air':
                p.clear(x, 0, z - 2, x, 4, z + 2)
                p.fill(x, 5, z - 2, x, 5, z + 2, HAZARD)
    for x in (12, 40, 68):                                             # the dryers behind it
        p.fill(x, 0, 0, x + 6, 3, 2, HAZE)
        p.fill(x + 1, 1, 0, x + 2, 2, 0, LOUVERS)
        p.fill(x + 4, 1, 0, x + 5, 2, 0, LOUVERS)
        p.fill(x + 3, 4, 1, x + 3, 6, 1, 'purpur_pillar[axis=y]')
    p.put('hangar/forklift', 16, 0, 72, 90)
    p.put('cargo/crate_stack', 84, 0, 72, 0)
    p.fill(0, -1, 73, 86, -1, 73, YELLOW_X)
    return p


def armata_hall(base):
    """Five heated bays behind sectional gates, with a glazed block for the crews, in the light colours of new Russian army towns."""
    p = Plan(base, 81, 53)
    p.floor(0, 0, 80, 52, CONCRETE)
    p.floor(0, 38, 80, 52, ASPHALT)
    x0, x1, z0, z1, high = 2, 62, 4, 32, 11
    p.room(x0, 0, z0, x1, high, z1, PANEL, EPOXY, HAZE)
    p.walls(x0, 0, z0, x1, 1, z1, HAZE)
    p.walls(x0, high - 2, z0, x1, high - 2, z1, WHITE_PAINT)
    p.walls(x0, high - 1, z0, x1, high - 1, z1, BLUE_PAINT)
    p.walls(x0, high, z0, x1, high, z1, RED_PAINT)
    p.frame(x0, z0, x1, z1, high + 2, HAZE)
    for i in range(5):
        c = x0 + 6 + i * 12
        gate(p, c - 4, c + 4, z1, 7, LIGHT_GRAY, (0, 1, 0.5, 0, 1)[i], HANGAR_GLASS)
        bay(p, c, z0 + 9)
        p.fill(c, -1, z0 + 9, c, -1, 38, YELLOW_Z)
        bench(p, c, z0 + 1)
        p.words(str(i + 1), c + 0.5, 8.9, z1 + 1.05, 0, 3)
        for z in (z0 + 7, z0 + 15, z0 + 23):
            truss(p, c - 5, c + 5, high - 2, z, 2)
            p.set(c, high - 3, z, LAMP)
        for x in (c - 6, c + 6):
            p.fill(x, 0, z0 + 1, x, high, z0 + 1, girder('y'))
            p.fill(x, 0, z0 + 18, x, high, z0 + 18, girder('y'))
        p.fill(c - 3, 4, z0, c + 3, 7, z0, HANGAR_GLASS)
        p.fill(c - 4, high - 4, z1 - 1, c + 4, high - 4, z1 - 1, 'purpur_pillar[axis=x]')   # warm air over the gate
    top = block(p, x1, z0 + 2, x1 + 14, z1, 3, PANEL, CURTAIN_GLASS, trim=BLUE_PAINT, floor=LINO, high=3)
    p.door(x1, 0, z0 + 16, FIRE_DOOR, 'west')
    p.fill(x1 + 6, top + 1, z1 - 3, x1 + 6, top + 8, z1 - 3, HANDRAIL)
    p.fill(x1 + 7, top + 6, z1 - 3, x1 + 11, top + 6, z1 - 3, RED_PAINT)
    p.fill(x1 + 7, top + 7, z1 - 3, x1 + 11, top + 7, z1 - 3, BLUE_PAINT)
    p.fill(x1 + 7, top + 8, z1 - 3, x1 + 11, top + 8, z1 - 3, WHITE_PAINT)
    for x in (66, 72, 78):
        p.tree(x, 44, 0, 5)
    p.put('hangar/hoist', x0 + 18, 0, z0 + 6, 0)
    p.put('hangar/fuel_cart', x0 + 42, 0, z0 + 5, 0)
    return p


def tank_bunker(base):
    """Six vaults under one hill, each deep enough for two tanks, with steel gates and vents on top. Our own design, after ammunition bunkers."""
    p = Plan(base, 97, 57)
    p.floor(0, 0, 96, 56, GRASS)
    p.floor(6, 41, 90, 56, CONCRETE)
    z0, z1 = 7, 39
    for z in range(1, z1 + 1):                                         # the hill
        for x in range(1, 96):
            h = min(12, round(min(x * 1.5, (96 - x) * 1.5, z * 1.9)))
            h = min(12, h + (1 if h > 9 and math.sin(x * 0.21) + math.cos(z * 0.33) > 0.9 else 0))
            if h > 0:
                p.fill(x, 0, z, x, h - 1, z, DIRT)
                p.set(x, h - 1, z, GRASS)
    for i in range(6):
        c = 13 + i * 14
        inner = curve(5, 8, 2.4, 0)
        for k in range(-6, 7):
            h = inner[k + 5] if abs(k) < 6 else 0
            p.fill(c + k, 0, z0 - 1, c + k, h + 1, z1, CONCRETE)
            if h:
                p.clear(c + k, 0, z0, c + k, h - 1, z1 + 1)
        p.floor(c - 5, z0, c + 5, z1 + 1, SHOP_FLOOR)
        bay(p, c, z0 + 1)
        bay(p, c, z0 + 17)
        p.fill(c, -1, z0 + 1, c, -1, 54, YELLOW_Z)
        for z in range(z0 + 3, z1, 7):
            p.set(c, 7, z, LAMP)
        p.set(c - 4, 0, z0, 'smithing_table')
        p.put('hangar/tool_chest', c + 4, 0, z0, 0)
        p.fill(c - 2, 8, z0 + 2, c - 2, 13, z0 + 2, 'purpur_pillar[axis=y]')   # a vent through the grass
        p.set(c - 2, 14, z0 + 2, HAZE)
        for x in range(c - 7, c + 8):                                  # the front wall
            for y in range(0, 12):
                if abs(x - c) > 5 or y >= inner[x - c + 5]:
                    p.set(x, y, z1 + 1, CONCRETE)
        p.fill(c - 7, 12, z1 + 1, c + 7, 12, z1 + 1, HAZE)
        shut = i in (1, 4)
        for a in ((c - 5, c + 1) if shut else (c - 7, c + 4)):         # two thick leaves
            wide = (5 if a < c else 4) if shut else 3
            p.fill(a, 0, z1 + 2, a + wide, 7, z1 + 2, OLIVE)
            p.fill(a, 0, z1 + 2, a + wide, 0, z1 + 2, HAZARD)
            p.fill(a + wide // 2, 1, z1 + 2, a + wide // 2, 7, z1 + 2, girder('y'))
        p.words(str(i + 1), c + 0.5, 9.4, z1 + 2.05, 0, 4)
    for i in range(5):                                                 # doors between the vaults
        x = 19 + i * 14
        p.clear(x, 0, 22, x + 2, 2, 24)
        p.floor(x, 22, x + 2, 24, SHOP_FLOOR)
        p.fill(x, 3, 21, x + 2, 3, 25, CONCRETE)
        for z in (21, 25):
            p.fill(x, 0, z, x + 2, 3, z, CONCRETE)
    for k, x in enumerate(range(10, 90, 14)):                          # tank traps and nets
        p.put('base/tank_trap', x + 9, 0, 54, k * 25)
    return p


def underground_park(base):
    """Fourteen bays under the ground: a ramp 11 wide leads down to a hall of 57 × 53. Our own design."""
    p = Plan(base, 71, 97)
    f = -12                                                            # the floor of the hall
    p.floor(0, 0, 70, 96, GRASS)
    p.floor(24, 58, 46, 96, CONCRETE)
    x0, x1, z0, z1 = 7, 63, 5, 57
    p.fill(x0 - 1, f, z0 - 1, x1 + 1, -3, z1 + 1, CONCRETE)
    p.clear(x0, f + 1, z0, x1, -5, z1)
    p.floor(x0, z0, x1, z1, SHOP_FLOOR, f)
    c = 35
    for x in (c - 15, c + 14):                                         # pillars on the lines between the bays
        for z in range(z0 + 10, z1, 10):
            p.fill(x, f + 1, z, x + 1, -5, z, PRECAST)
            p.fill(x, f + 1, z, x + 1, f + 2, z, HAZARD)
            p.fill(x - 2, -5, z, x + 3, -5, z, PRECAST)
    for s in (-1, 1):
        for i in range(5):
            bay(p, c + s * 21, z0 + 1 + i * 10, f, turned=True)
        for i in range(2):
            bay(p, c + s * 6, z0 + 1 + i * 16, f)
    for x in range(x0 + 5, x1, 9):
        for z in range(z0 + 4, z1, 8):
            if p.get(x, -5, z) == 'air':
                p.set(x, -5, z, LAMP)
    p.fill(c, f, z0 + 2, c, f, z1, YELLOW_Z)
    # the ramp: one up for every three along in half steps, open to the sky, with a roof over its foot
    a, b = c - 5, c + 5
    for k in range((-1 - f) * 3 + 1):
        z, y = z1 + 1 + k, f + k // 3
        p.fill(a - 2, f, z, b + 2, y - 1, z, CONCRETE)
        p.fill(a, y, z, b, y, z, ASPHALT)
        p.clear(a, y + 1, z, b, 0, z)
        if k % 3 and y < -1:
            p.fill(a, y + 1, z, b, y + 1, z, 'polished_blackstone_slab[type=bottom]')
        for x in (a - 2, b + 1):
            p.fill(x, y, z, x + 1, 0, z, CONCRETE)
            p.fill(x, 0, z, x + 1, 0, z, HAZARD if k % 4 < 2 else CONCRETE)
    p.clear(a, f + 1, z1 + 1, b, -5, z1 + 1)
    p.fill(a - 2, -4, z1 + 1, b + 2, -1, z1 + 9, CONCRETE)             # the roof over the foot of the ramp
    p.fill(a - 2, 0, z1 + 9, b + 2, 1, z1 + 9, CONCRETE)
    p.fill(a, -4, z1 + 9, b, -4, z1 + 9, HAZARD)
    p.words('UNDERGROUND PARK', c + 0.5, 0.1, z1 + 10.05, 0, 3)
    p.fill(c, -1, z1 + 36, c, -1, 96, YELLOW_Z)
    # a stair in a small house, and vents in the grass
    x, z = 8, 72
    p.floor(x - 1, z - 12, x + 7, 96, CONCRETE)
    m = -1 - f
    p.fill(x, f, z1 + 1, x + 4, -2, z - 13, CONCRETE)
    p.fill(x, f, z - 12, x + 4, -1, z + 1, CONCRETE)
    p.room(x, 0, z - 9, x + 4, 3, z + 3, PRECAST, None, DECK_GRAY)
    p.door(x + 2, 0, z + 3, SECURITY_DOOR, 'south')
    for i in range(m):
        p.fill(x + 1, -1 - i, z - i, x + 3, -1 - i, z - i, stair(PLATE, 'south'))
        p.clear(x + 1, -i, z - i, x + 3, 2 if i < 8 else min(-1, 3 - i), z - i)
    e = z - m
    p.clear(x + 1, f + 1, z1 + 1, x + 3, f + 4, e)
    p.floor(x + 1, z1 + 1, x + 3, e, PLATE, f)
    p.set(x + 2, f + 5, e - 1, LAMP)
    for vx, vz in ((16, 14), (54, 14), (16, 42), (54, 42)):
        p.fill(vx, -4, vz, vx + 2, 1, vz + 2, PRECAST)
        p.fill(vx + 1, -5, vz + 1, vx + 1, 0, vz + 1, 'air')
        p.fill(vx, 1, vz, vx + 2, 1, vz + 2, LOUVERS)
        p.fill(vx, 2, vz, vx + 2, 2, vz + 2, HAZE)
    for tx, tz in ((8, 26), (30, 10), (60, 30), (44, 34), (24, 46), (58, 66), (62, 84), (54, 78)):
        p.tree(tx, tz, 0, 6)
    bench(p, c, z0, f + 1)
    p.put('hangar/hoist', c - 3, f + 1, z0 + 22, 0)
    p.put('cargo/ammo_stack', x0 + 1, f + 1, z1 - 1, 0)
    p.put('hangar/fuel_cart', x1 - 2, f + 1, z1 - 2, 0)
    return p


# ---------------------------------------------------------------- old

def panzer_barracks(base):
    """Eight garages under one steep tiled roof, with rooms above and a clock tower over the gate. After the German tank school at Wünsdorf (1935)."""
    p = Plan(base, 113, 43)
    p.floor(0, 0, 112, 42, BRICKYARD)
    x0, x1, z0, z1 = 4, 108, 5, 25
    p.room(x0, 0, z0, x1, 7, z1, STUCCO, SHOP_FLOOR, CONCRETE)
    p.walls(x0, 0, z0, x1, 1, z1, PLATE)
    p.gable(x0, z0, x1, z1, 8, 'acacia_planks', 'x', 1, STUCCO)
    p.fill(x0 + 1, 7, z0 + 1, x1 - 1, 7, z1 - 1, DOCK_WOOD)
    for i in range(8):
        c = x0 + 6 + i * 12 + (8 if i > 3 else 0)
        p.clear(c - 4, 0, z1, c + 4, 5, z1)
        p.fill(c - 5, 6, z1, c + 5, 6, z1, PLATE)
        for s, a in ((-1, c - 4), (1, c + 1)):                         # wooden gates, two leaves; some stand open
            if i in (1, 4, 6):
                xx = c - 5 if s < 0 else c + 5
                p.fill(xx, 0, z1 + 1, xx, 5, z1 + 4, FOREST)
            else:
                p.fill(a if s < 0 else c, 0, z1, a + 3, 5, z1, FOREST)
                p.fill(a + 1, 3, z1, a + 2, 4, z1, HANGAR_GLASS)
        bay(p, c, z0 + 2)
        p.fill(c - 2, 2, z0, c + 2, 4, z0, HANGAR_GLASS)
        p.words(str(i + 1), c + 0.5, 6.1, z1 + 1.05, 0, 2.4, 'white')
        for x in (c - 6, c + 6):                                       # walls with a passage between the garages
            p.fill(x, 0, z0 + 1, x, 6, z1 - 1, STUCCO)
            p.clear(x, 0, z0 + 3, x, 3, z0 + 6)
        for z in (z0 + 5, z0 + 13):
            p.set(c, 6, z, 'copper_lantern[hanging=true]')
        bench(p, c, z0 + 1)
        # a dormer
        p.fill(c - 1, 11, z1 - 3, c + 1, 13, z1 - 3, STUCCO)
        p.fill(c, 12, z1 - 3, c, 12, z1 - 3, CURTAIN_GLASS)
        for k in range(4):
            p.fill(c - 2, 13, z1 - 3 - k, c - 2, 13, z1 - 3 - k, stair('acacia_planks', 'east'))
            p.fill(c + 2, 13, z1 - 3 - k, c + 2, 13, z1 - 3 - k, stair('acacia_planks', 'west'))
            p.fill(c - 1, 14, z1 - 3 - k, c + 1, 14, z1 - 3 - k, 'acacia_planks')
    c = 56                                                             # the gate tower
    p.fill(c - 5, 0, z0 - 1, c + 5, 21, z1 + 1, 'air')
    p.walls(c - 5, 0, z0 - 1, c + 5, 21, z1 + 1, STUCCO)
    p.walls(c - 5, 0, z0 - 1, c + 5, 1, z1 + 1, PLATE)
    for y in (8, 14, 21):
        p.floor(c - 4, z0, c + 4, z1, DOCK_WOOD, y)
    for z in (z0 - 1, z1 + 1):
        p.clear(c - 3, 0, z, c + 3, 5, z)
        p.clear(c - 2, 6, z, c + 2, 6, z)
        for x in (c - 4, c + 4):
            p.fill(x, 0, z, x, 6, z, PLATE)
        p.fill(c - 3, 7, z, c + 3, 7, z, PLATE)
        for y in (10, 16):
            for x in (c - 3, c, c + 3):
                p.fill(x, y, z, x, y + 1, z, CURTAIN_GLASS)
    p.floor(c - 3, 0, c + 3, 42, BRICKYARD)
    p.gable(c - 5, z0 - 1, c + 5, z1 + 1, 22, 'acacia_planks', 'z', 1, STUCCO)
    for i in range(8):                                                 # stairs up inside
        p.set(c - 4, i, z0 + 3 + i, stair('cherry_planks', 'south'))
        p.clear(c - 4, i + 1, z0 + 3 + i, c - 4, i + 3, z0 + 3 + i)
    p.set(c - 4, 8, z0 + 11, stair('cherry_planks', 'south'))
    p.clear(c - 4, 9, z0 + 11, c - 4, 11, z0 + 11)
    for i in range(6):
        p.set(c + 4, 9 + i, z0 + 14 - i, stair('cherry_planks', 'north'))
        p.clear(c + 4, 10 + i, z0 + 14 - i, c + 4, 12 + i, z0 + 14 - i)
    for i in range(7):
        p.set(c - 4, 15 + i, z0 + 3 + i, stair('cherry_planks', 'south'))
        p.clear(c - 4, 16 + i, z0 + 3 + i, c - 4, 18 + i, z0 + 3 + i)
    for x in (c - 5, c + 5):                                           # and doors into the rooms under the roof
        p.clear(x, 9, 15, x, 10, 15)
        p.set(x, 11, 15, PLATE)
    p.fill(c - 2, 27, 13, c + 2, 32, 17, STUCCO)                       # a lantern with the clock
    for z in (12, 18):
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            p.set(c + dx, 30 + dy, 13 if z == 12 else 17, WHITE_PAINT)
        p.set(c, 30, 13 if z == 12 else 17, BLACK)
    for i in range(4):
        p.walls(c - 3 + i, 33 + i, 12 + i, c + 3 - i, 33 + i, 18 - i, GREEN_ROOF)
    p.fill(c, 36, 15, c, 40, 15, HANDRAIL)
    p.set(c, 7, 15, 'copper_lantern[hanging=true]')
    for y in (13, 20):
        p.set(c, y, 15, 'copper_lantern[hanging=true]')
    for x in (8, 32, 80, 104):
        p.tree(x, 38, 0, 6)
    return p


def tank_arsenal(base):
    """Two crane aisles of 21 × 81 between walls of glass, under raised roof lights: the end of an assembly line. After Albert Kahn's Detroit tank plant (1941)."""
    p = Plan(base, 61, 99)
    p.floor(0, 0, 60, 98, CONCRETE)
    z0, z1, high = 6, 88, 13
    x0, x1 = 6, 52
    p.room(x0, 0, z0, x1, high, z1, HAZE, SHOP_FLOOR, DECK_GRAY)
    p.walls(x0, 0, z0, x1, 1, z1, HULL_RED)
    for x in (x0, x1):                                                 # glass from the brick up to the eaves
        for z in range(z0 + 1, z1):
            for y in range(2, high):
                k = (z - z0) % 9
                p.set(x, y, z, girder('y') if k == 0 else HAZE if y % 4 == 3 else HANGAR_GLASS)
    for z in (z0, z1):
        for x in range(x0 + 1, x1):
            for y in range(8, high):
                p.set(x, y, z, girder('y') if (x - x0) % 8 == 7 else HAZE if y % 4 == 3 else HANGAR_GLASS)
    m = 29
    for z in range(z0 + 9, z1, 9):                                     # columns, trusses and the raised lights across the roof
        p.fill(m, 0, z, m, high, z, girder('y'))
        for a, b in ((x0 + 1, m - 1), (m + 1, x1 - 1)):
            truss(p, a, b, high - 2, z, 3)
        if (z - z0) // 9 % 2:
            p.fill(x0 + 3, high + 1, z + 1, x1 - 3, high + 1, z + 7, 'air')
            p.fill(x0 + 3, high + 2, z, x1 - 3, high + 4, z + 8, HANGAR_GLASS)
            p.fill(x0 + 4, high + 1, z + 1, x1 - 4, high + 4, z + 7, 'air')
            for x in (x0 + 3, m, x1 - 3):
                p.fill(x, high + 1, z, x, high + 4, z, girder('y'))
                p.fill(x, high + 1, z + 8, x, high + 4, z + 8, girder('y'))
            p.fill(x0 + 2, high + 5, z - 1, x1 - 2, high + 5, z + 9, DECK_GRAY)
            p.fill(x0 + 3, high + 1, z, x1 - 3, high + 1, z, HAZE)
            p.fill(x0 + 3, high + 1, z + 8, x1 - 3, high + 1, z + 8, HAZE)
        for x in (18, 40):
            p.set(x, high - 3, z, LAMP)
    for k, (a, b) in enumerate(((x0 + 1, m - 1), (m + 1, x1 - 1))):    # a crane in each aisle
        for x in (a, b):
            p.fill(x, 8, z0 + 1, x, 8, z1 - 1, girder('z'))
        zz = 38 + k * 26
        for z in (zz, zz + 3):
            p.fill(a, 9, z, b, 9, z, YELLOW_PAINT)
        cx = (a + b) // 2 + 3
        p.fill(cx - 1, 9, zz + 1, cx + 1, 9, zz + 2, HAZE)
        p.fill(cx, 6, zz + 1, cx, 8, zz + 1, 'copper_chain[axis=y]')
        p.set(cx, 5, zz + 1, HAZARD)
        c = (a + b) // 2                                               # the line on the floor, with a bay every 17 blocks
        for i in range(4):
            bay(p, c, z0 + 6 + i * 19)
            p.words(f'STATION {i + 1 + k * 4}', a + 0.1 if k == 0 else b + 0.95, 3.2, z0 + 13.5 + i * 19, 270 if k == 0 else 90, 1.6, 'yellow')
            for z in (z0 + 8 + i * 19, z0 + 15 + i * 19):
                p.set(c - 7, 0, z, 'smithing_table')
                p.set(c - 7, 0, z + 1, 'smithing_table')
            p.put('hangar/tool_chest', c + 7, 0, z0 + 10 + i * 19, 90)
        p.fill(c, -1, z0 + 2, c, -1, 98, YELLOW_Z)
        gate(p, c - 5, c + 5, z1, 6, GARAGE, 1.0 if k == 0 else 0.4, frame=HAZARD)
        p.fill(c - 9, 2, z1, c - 7, 5, z1, HANGAR_GLASS)
        p.fill(c + 7, 2, z1, c + 9, 5, z1, HANGAR_GLASS)
    p.words('TANK ARSENAL', m + 0.5, high + 0.1, z1 + 1.05, 0, 6)
    for x, z in ((57, 14), (57, 20), (54, 14), (54, 20)):              # a water tower
        p.fill(x, 0, z, x, 20, z, girder('y'))
    p.tube(56, 17, 4, 21, 27, HAZE, HAZE)
    for i, r in enumerate((4, 3, 1)):
        p.disc(56, 17, r, 28 + i, RED_ROOF)
    p.fill(56, 0, 17, 56, 20, 17, 'purpur_pillar[axis=y]')
    p.put('cargo/steel_beams', 2, 0, 30, 0)
    p.put('cargo/engine_can', 56, 0, 50, 0)
    p.put('cargo/engine_can', 56, 0, 60, 0)
    return p


def ww1_shed(base):
    """Three sheds of timber and tin, open at the front, with duckboards and a parts hut. After the workshops of the British tank corps in France (1917)."""
    p = Plan(base, 73, 47)
    p.floor(0, 0, 72, 46, MAT)
    for x in range(73):                                                # mud, with patches of dirt
        for z in range(47):
            v = math.sin(x * 0.37) + math.cos(z * 0.29) + math.sin((x + z) * 0.17)
            if v > 1.2:
                p.set(x, -1, z, 'coarse_dirt')
            elif v < -1.5:
                p.set(x, -1, z, GRASS)
    z0, z1 = 5, 27
    for i in range(3):
        c = 12 + i * 17
        x0, x1 = c - 8, c + 8
        p.floor(x0, z0, x1, z1, DOCK_WOOD)
        p.fill(x0, 0, z0, x1, 7, z0, 'dark_oak_planks')
        for x in (x0, x1):
            p.fill(x, 0, z0, x, 3, z1, 'dark_oak_planks')
            p.fill(x, 4, z0 + 1, x, 6, z1, 'air')
            for z in range(z0, z1 + 1, 5):
                p.fill(x, 0, z, x, 7, z, 'dark_oak_log[axis=y]')
        for z in range(z0, z1 + 1, 5):
            p.fill(x0, 7, z, x1, 7, z, 'dark_oak_log[axis=x]')
            p.fill(c, 8, z, c, 9, z, 'dark_oak_fence')
            if z > z0:
                p.set(c, 6, z, 'copper_lantern[hanging=true]')
        p.gable(x0, z0, x1, z1, 8, 'crimson_planks', 'z', 1, 'dark_oak_planks', step=2)
        p.fill(c - 5, 3, z0, c - 3, 5, z0, HANGAR_GLASS)
        p.fill(c + 3, 3, z0, c + 5, 5, z0, HANGAR_GLASS)
        bay(p, c, z0 + 5)
        bench(p, c, z0 + 1)
        for x in (c - 2, c + 2):                                       # planks for the tracks, out through the mud
            p.fill(x - 1 if x < c else x, -1, z1 + 1, x if x < c else x + 1, -1, 44, 'dark_oak_planks')
        p.words(str(i + 1), c + 0.5, 8.4, z1 + 1.6, 0, 3)
    p.room(57, 0, 6, 70, 4, 18, 'dark_oak_planks', DOCK_WOOD)          # a round tin hut for parts
    p.gable(57, 6, 70, 18, 5, 'crimson_planks', 'x', 1, 'dark_oak_planks', step=2)
    p.door(63, 0, 18, 'poplar_door', 'south')
    for x in (59, 66):
        p.fill(x, 1, 18, x + 1, 2, 18, HANGAR_GLASS)
        p.set(x + 1, 4, 12, 'copper_lantern[hanging=true]')
    for z in (8, 11, 14):
        p.fill(69, 0, z, 69, 1, z + 1, 'barrel[facing=west]' if 'barrel' in p.registry else DOCK_WOOD)
    for x in range(56, 72):                                            # a wall of sandbags along the road
        p.fill(x, 0, 26, x, 1, 26, SANDBAGS)
        p.set(x, 2, 26, SANDBAGS) if x % 3 else None
    p.put('cargo/barrels', 58, 0, 23, 0)
    p.put('cargo/timber_stack', 64, 0, 32, 0)
    p.put('cargo/crate_stack', 67, 0, 22, 0)
    p.put('hangar/hoist', 29, 0, 31, 0)
    return p


def soviet_boxes(base):
    """Two rows of ten numbered garages of white brick with green steel gates, facing each other over a yard. After the tank hangars at Kubinka (1972)."""
    p = Plan(base, 117, 65)
    p.floor(0, 0, 116, 64, CONCRETE)
    for k in range(9):                                                 # yard of concrete plates
        p.fill(k * 13, -1, 19, k * 13, -1, 45, BRICKYARD)
    for z in (19, 32, 45):
        p.fill(0, -1, z, 116, -1, z, BRICKYARD)
    for row in range(2):
        z0, z1 = (1, 18) if row == 0 else (46, 63)
        front = z1 if row == 0 else z0
        out = 1 if row == 0 else -1
        p.room(3, 0, z0, 113, 7, z1, LIGHT_GRAY, SHOP_FLOOR, DECK_GRAY)
        p.fill(2, 8, min(front, front + out), 114, 8, max(front, front + out), HAZE)
        p.walls(3, 0, z0, 113, 0, z1, PLATE)
        for i in range(10):
            c = 8 + i * 11
            p.clear(c - 4, 0, front, c + 4, 5, front)
            p.fill(c - 5, 0, front, c - 5, 7, front, HULL_RED)
            p.fill(c - 4, 6, front, c + 4, 6, front, HAZE)
            opened = (i * 7 + row * 3) % 5 == 0
            if opened:
                for xx in (c - 4, c + 4):
                    p.fill(xx, 0, front + out, xx, 5, front + out * 4, FOREST)
            else:
                p.fill(c - 4, 0, front, c + 4, 5, front, FOREST)
                p.fill(c, 0, front, c, 5, front, girder('y'))
            p.words(str(i + 1 + row * 10), c + 0.5, 6.1, front + 0.5 + out * 0.55, 0 if out > 0 else 180, 2.4, 'white')
            if i:
                p.fill(c - 5, 0, z0 + 1, c - 5, 7, z1 - 1, LIGHT_GRAY)
                p.clear(c - 5, 0, (z0 + z1) // 2, c - 5, 2, (z0 + z1) // 2 + 1)
            bay(p, c, z0 + 1 if row == 0 else z0 + 2)
            p.set(c, 7, z0 + 5, LAMP)
            p.set(c, 7, z0 + 12, LAMP)
            back = z0 if row == 0 else z1
            p.fill(c - 2, 5, back, c + 2, 6, back, HANGAR_GLASS)
            p.set(c - 3, 0, back + out, 'smithing_table')
            p.put('hangar/tool_chest', c + 3, 0, back + out, 0 if row == 0 else 180)
        p.fill(113, 0, front, 113, 7, front, HULL_RED)
    for x, z in ((26, 30), (90, 30)):                                  # lamps, and a board with a star
        p.lamp_post(x, z)
    p.fill(54, 0, 32, 54, 7, 32, HAZE)
    p.fill(62, 0, 32, 62, 7, 32, HAZE)
    p.fill(53, 2, 32, 63, 8, 32, WHITE_PAINT)
    star(p, 58, 2, 33, 3)
    star(p, 58, 2, 31, 3)
    p.put('hangar/fuel_cart', 40, 0, 36, 0)
    p.put('cargo/drums_olive', 76, 0, 28, 0)
    return p


def ural_works(base):
    """A brick assembly hall of 45 × 69 with a saw-tooth roof, a gantry crane and three tall chimneys. After the wartime tank works of the Urals (1941)."""
    p = Plan(base, 75, 95)
    p.floor(0, 0, 74, 94, BRICKYARD)
    x0, x1, z0, z1, high = 4, 50, 6, 76, 13
    c = 27
    p.room(x0, 0, z0, x1, high, z1, HULL_RED, SHOP_FLOOR, DECK_GRAY)
    for z in range(z0 + 4, z1 - 4, 8):                                 # tall windows between piers
        for x, s in ((x0, -1), (x1, 1)):
            p.fill(x, 3, z, x, 9, z + 4, HANGAR_GLASS)
            p.set(x, 6, z, HAZE)
            for zz in range(z, z + 5):
                p.set(x, 6, zz, HAZE)
            p.set(x, 10, z + 2, HANGAR_GLASS)
            p.fill(x + s, 0, z - 2, x + s, high, z - 2, HULL_RED)
            p.set(x + s, high + 1, z - 2, slab(HULL_RED))
    for z in range(z0 + 1, z1 - 6, 7):                                 # the saw teeth: glass to the north, tin to the south
        p.clear(x0 + 1, high + 1, z, x1 - 1, high + 1, z + 5)
        p.fill(x0 + 1, high + 1, z, x1 - 1, high + 4, z, FROSTED)
        for x in range(x0 + 1, x1, 6):
            p.fill(x, high + 1, z, x, high + 4, z, girder('y'))
        for i in range(6):
            y = high + 5 - (i * 4) // 5
            p.fill(x0 + 1, y, z + i, x1 - 1, y, z + i, DECK_GRAY)
            for x in (x0, x1):
                p.fill(x, high + 1, z + i, x, y, z + i, HULL_RED)
        p.set(c, high - 3, z + 3, LAMP)
        for x in (c - 13, c + 13):
            p.set(x, high - 3, z + 3, LAMP)
        truss(p, x0 + 1, x1 - 1, high - 2, z + 6 if z + 6 < z1 else z1 - 1, 3)
        for x in (c - 13, c, c + 13):
            p.fill(x, high - 2, z + 3, x, high, z + 3, 'copper_chain[axis=y]')
    for x in (x0 + 1, x1 - 1):                                         # the crane
        p.fill(x, 8, z0 + 1, x, 8, z1 - 1, girder('z'))
        for z in range(z0 + 2, z1, 8):
            p.fill(x, 0, z, x, 7, z, girder('y'))
    for z in (40, 44):
        p.fill(x0 + 1, 9, z, x1 - 1, 9, z, FOREST)
    p.fill(c + 5, 9, 41, c + 8, 9, 43, HAZE)
    p.fill(c + 6, 5, 42, c + 6, 8, 42, 'copper_chain[axis=y]')
    p.fill(c + 6, 4, 42, c + 6, 4, 42, HAZARD)
    for i, cx in enumerate((c - 14, c, c + 14)):                       # three lines of bays
        for k in range(4):
            bay(p, cx, z0 + 4 + k * 17)
        for x in (cx - 2, cx + 2):
            p.fill(x, -1, z0 + 2, x, -1, z1 + 4, girder('z'))
        gate(p, cx - 5, cx + 5, z1, 6, FOREST, (0, 1, 0)[i], HANGAR_GLASS, PLATE)
        for k in range(4):
            if i < 2:
                p.set(cx + 7, 0, z0 + 8 + k * 17, 'smithing_table')
    p.fill(c - 13, 8, z1 + 1, c + 13, 10, z1 + 1, RED_PAINT)           # a red banner over the gates
    p.words('ВСЁ ДЛЯ ФРОНТА', c + 0.5, 8.6, z1 + 2.05, 0, 5, 'white')
    for x in range(x0, x1 + 1):                                        # a stepped gable with a star
        h = high + 1 + max(0, 5 - abs(x - c) // 5)
        p.fill(x, high + 1, z1, x, h, z1, HULL_RED)
    star(p, c, high - 1, z1 + 1, 3, YELLOW_PAINT)
    for k, z in enumerate((16, 34, 52)):                               # chimneys and the boiler house
        for y in range(0, 41):
            r = 3 if y < 14 else 2
            p.tube(64, z, r, y, y, WHITE_PAINT if y in (34, 35, 38, 39) else HULL_RED)
        p.disc(64, z, 3, 0, PLATE)
        p.disc(64, z, 2, 40, BLACK, 1)
    p.fill(53, 0, 62, 72, 0, 76, 'coal_block')                         # coal
    p.fill(55, 1, 64, 70, 1, 74, 'coal_block')
    p.fill(58, 2, 66, 67, 2, 72, 'coal_block')
    p.put('cargo/steel_beams', 60, 0, 82, 90)
    p.put('cargo/engine_can', 56, 0, 86, 0)
    p.put('cargo/crate_stack', 68, 0, 87, 0)
    return p


MODERN = [('nato_tank_hall', 'Drive-through hall for 14 tanks', 'tanks', nato_tank_hall), ('tank_warehouse', 'Climate-controlled tank depot', 'tanks', tank_warehouse), ('armata_hall', 'Modern Russian tank garage', 'tanks', armata_hall),
          ('tank_bunker', 'Tank bunkers under a hill', 'tanks', tank_bunker), ('underground_park', 'Underground tank park', 'tanks', underground_park)]
OLD = [('panzer_barracks', 'German tank barracks, 1935', 'tanks', panzer_barracks), ('tank_arsenal', 'American tank arsenal, 1941', 'tanks', tank_arsenal), ('ural_works', 'Soviet tank works, 1941', 'tanks', ural_works),
       ('soviet_boxes', 'Soviet tank garages, 1972', 'tanks', soviet_boxes), ('ww1_shed', 'Tank workshop, 1917', 'tanks', ww1_shed)]
BUILDINGS = MODERN + OLD
