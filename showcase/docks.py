"""Docks and dry docks. The water is always in the north: stand on the shore, look out to sea, and put them down."""
from plan import *  # noqa: F401,F403
from plan import Plan, girder, piling, slab, stair

WATER = -2                                # the water's top block, one below the ground


def _light_line(p, x, zs):
    for z in zs:
        p.lamp_post(x, z)


def _shed(p, x0, z0, x1, z1, wall, roof, high=4, door='south', axis='x'):
    """A small gabled building with a door and a few windows."""
    p.room(x0, 0, z0, x1, high - 1, z1, wall, EPOXY)
    p.gable(x0, z0, x1, z1, high, roof, axis, 1, wall)
    cx, cz = (x0 + x1) // 2, (z0 + z1) // 2
    for z in range(z0 + 2, z1 - 1, 3):
        for x in (x0, x1):
            p.set(x, 1, z, CURTAIN_GLASS)
    for x in range(x0 + 2, x1 - 1, 3):
        for z in (z0, z1):
            p.set(x, 1, z, CURTAIN_GLASS)
    x, z = {'south': (cx, z1), 'north': (cx, z0), 'east': (x1, cz), 'west': (x0, cz)}[door]
    p.door(x, 0, z, SECURITY_DOOR, door)
    p.set(cx, high - 1, cz, 'copper_lantern[hanging=true]')


def naval_pier(base):
    """Concrete pier on piles with power, fuel and lights for ships on both sides, behind a guarded gate."""
    p = Plan(base, 27, 141)
    x0, x1 = 1, 25
    p.fill(x0, -2, 0, x1, -2, 126, CONCRETE)
    p.floor(x0, 0, x1, 140, QUAY)
    p.fill(x0 + 5, -1, 0, x1 - 5, -1, 140, ASPHALT)
    for z in range(3, 126, 8):
        for x in (x0 + 1, x1 - 1, 9, 17):
            p.fill(x, -13, z, x, -3, z, CONCRETE)
        p.fill(x0 + 1, -3, z, x1 - 1, -3, z, CONCRETE)
    p.floor(0, 127, 26, 140, QUAY)
    p.fill(x0 + 5, -1, 127, x1 - 5, -1, 140, ASPHALT)
    p.dashes(13, 2, 13, 124, WHITE, 3, 3)
    for x, out in ((x0, 0), (x1, 26)):
        p.fill(x, -1, 0, x, -1, 126, HAZARD)
        for z in range(6, 124, 12):                                    # rubber fenders and bollards
            p.fill(out, -4, z, out, -1, z, 'stripped_poplar_log[axis=y]')
            p.put('port/bollard_big', x + (1 if out == 0 else -1), 0, z + 6 if z < 118 else z + 3, 90 if out == 0 else 270)
        for z in range(18, 120, 24):
            y_ = x + (2 if out == 0 else -2)
            p.put('port/shore_power', y_, 0, z, 90 if out == 0 else 270)
        for z in (30, 78):
            y_ = x + (3 if out == 0 else -3)
            p.fill(y_, 0, z, y_, 0, z + 16, 'purpur_pillar[axis=z]')
            p.set(y_, 0, z - 1, 'pale_oak_button[face=floor,facing=north]')
    for z in range(10, 125, 20):
        for x, yaw in ((x0 + 4, 270), (x1 - 4, 90)):
            if (z // 20) % 2 == (x < 13):
                p.put('base/street_light', x, 0, z, yaw)
    # the end of the pier: a light and mooring dolphins
    p.fill(11, 0, 1, 15, 0, 3, CONCRETE)
    p.tube(13, 2, 1, 1, 5, WHITE, None)
    p.fill(13, 1, 2, 13, 5, 2, WHITE)
    p.disc(13, 2, 2, 6, HAZARD)
    p.set(13, 7, 2, GREEN_LAMP)
    p.set(13, 8, 2, slab(HAZE))
    p.put('port/fender_big', 5, -2, 0, 0)
    p.put('port/fender_big', 21, -2, 0, 0)
    # gate, guard booth, fence
    p.fence_line(0, 128, 5, 128)
    p.fence_line(21, 128, 26, 128)
    for x in (6, 20):
        p.fill(x, 0, 128, x, 5, 128, CONCRETE)
        p.set(x, 6, 128, LAMP)
    p.fill(6, 6, 128, 20, 7, 128, HAZE)
    p.words('PIER 4', 13.5, 6.3, 129.05, 0, 5)
    p.put('base/guard_booth', 13, 0, 131, 0)
    p.put('base/barrier_arm', 9, 0, 130, 0)
    p.put('base/barrier_arm', 17, 0, 130, 180)
    p.put('base/camera_pole', 23, 0, 130, 0)
    for x in (4, 22):
        p.fill(x, 0, 133, x, 0, 139, 'jungle_fence')
    # stores along the middle
    p.container(8, 0, 40, 7, CONTAINERS[1])
    p.container(16, 0, 62, 7, CONTAINERS[3])
    p.crates(17, 0, 44)
    p.crates(8, 0, 88, 'hay_block[axis=y]')
    p.put('cargo/missile_crates', 17, 0, 92, 0)
    p.put('cargo/pallet_boxes', 9, 0, 66, 0)
    return p


def timber_wharf(base):
    """Old wooden wharf with a net shed, a hand crane and lanterns. For fishing ports and WW2 harbours."""
    p = Plan(base, 33, 47)
    p.floor(0, 36, 32, 46, QUAY)
    p.floor(2, 0, 30, 35, DOCK_WOOD)
    p.fill(2, -2, 0, 30, -2, 0, piling('x'))
    p.clear(13, -1, 0, 19, -1, 19)                                     # a slip between two arms
    for z in range(1, 36, 5):
        for x in (2, 7, 12, 20, 25, 30):
            p.fill(x, -9, z, x, -2, z, piling())
            if x in (2, 30, 12, 20) and z < 34:
                p.set(x, -1, z, piling())
                p.set(x, 0, z, piling())
                if x in (2, 30):
                    p.set(x, 1, z, 'copper_lantern[hanging=false]' if z % 10 == 1 else slab(DOCK_WOOD))
        p.fill(2, -2, z, 12, -2, z, piling('x'))
        p.fill(20, -2, z, 30, -2, z, piling('x'))
    p.fill(12, -2, 20, 20, -2, 20, piling('x'))
    for z in range(2, 34):
        for x in (2, 30):
            if z % 5 != 1:
                p.set(x, 0, z, 'cherry_fence')
    for z in (6, 12):
        for x, d in ((13, 'east'), (19, 'west')):
            for y in range(-5, 0):
                p.set(x, y, z, f'ladder[facing={d}' + (',waterlogged=true]' if y < -1 else ']'))
    # net shed
    p.room(21, 0, 22, 29, 3, 34, RED_ROOF, DOCK_WOOD)
    p.gable(21, 22, 29, 34, 4, GREEN_ROOF, 'z', 1, RED_ROOF)
    for z in (24, 27, 31):
        p.set(29, 1, z, CURTAIN_GLASS)
        p.set(29, 2, z, CURTAIN_GLASS)
    p.clear(21, 0, 27, 21, 2, 29)
    p.set(25, 3, 28, 'copper_lantern[hanging=true]')
    p.fill(27, 0, 32, 28, 1, 33, 'stripped_cherry_log[axis=y]')
    p.put('cargo/barrels', 27, 0, 25, 90)
    p.put('cargo/fruit_crates', 23, 0, 32, 180)
    # hand crane and cargo
    p.put('naval/crane_mount', 9, 0, 5, 180, 'naval/crane_jib', 'jib', 30)
    p.put('cargo/barrels', 5, 0, 12, 90)
    p.put('cargo/crate_stack', 5, 0, 18, 0)
    p.put('cargo/fruit_crates', 9, 0, 18, 0)
    p.put('cargo/timber_stack', 7, 0, 28, 0)
    p.put('cargo/pallet_sacks', 11, 0, 25, 0)
    for x in (4, 28):
        p.lamp_post(x, 38)
    p.put('office/bench', 16, 0, 38, 180)
    return p


def quay_crane(p, x, z, colour='blue_concrete'):
    """A container crane built from blocks: four legs on rails, its long arm raised, as they stand when there is no ship."""
    for a in (-5, 5):
        for b in (0, 10):
            p.fill(x + a, 0, z + b, x + a, 21, z + b, colour)
            p.fill(x + a - 1, 0, z + b, x + a + 1, 0, z + b, HAZARD)
        p.fill(x + a, 8, z, x + a, 8, z + 10, colour)
        p.fill(x + a, 21, z, x + a, 21, z + 10, colour)
        for k in range(1, 10):
            p.set(x + a, 9 + k, z + k, LATTICE)
    for b in (0, 10):
        p.fill(x - 5, 21, z + b, x + 5, 21, z + b, colour)
        p.fill(x - 5, 8, z + b, x + 5, 8, z + b, colour)
    for a in (-2, 2):                                                  # the fixed arm behind, the raised one in front, and the stays
        p.fill(x + a, 22, z, x + a, 22, z + 20, colour)
        p.fill(x + a, 23, z + 3, x + a, 33, z + 3, colour)
        for k in range(1, 9):
            p.set(x + a, 32 - k, z + 3 + k * 2, girder('z'))
            p.set(x + a, 32 - k, z + 2 + k * 2, girder('z'))
        for k in range(27):
            p.set(x + a, 22 + k, z - 1 - k // 8, colour)
            if k % 5 == 0:
                p.fill(x - 1, 22 + k, z - 1 - k // 8, x + 1, 22 + k, z - 1 - k // 8, girder('x'))
        p.fill(x + a, 33, z - 1, x + a, 33, z + 2, girder('z'))
    for b in range(0, 21, 4):
        p.fill(x - 1, 22, z + b, x + 1, 22, z + b, girder('x'))
    p.fill(x - 2, 33, z + 3, x + 2, 33, z + 3, colour)
    p.fill(x - 2, 23, z + 9, x + 2, 26, z + 16, HAZE)                  # machinery
    p.fill(x - 1, 21, z + 4, x + 1, 21, z + 6, HAZARD)                 # trolley, chains and spreader
    p.fill(x - 1, 18, z + 1, x + 1, 20, z + 2, WHITE)
    p.fill(x - 1, 19, z + 1, x + 1, 19, z + 1, BRIDGE_GLASS)
    for a in (-1, 1):
        p.fill(x + a, 13, z + 5, x + a, 20, z + 5, 'copper_chain[axis=y]')
    p.fill(x - 3, 12, z + 5, x + 3, 12, z + 5, HAZARD)
    p.set(x, 49, z - 4, RED_LAMP)
    p.ladder(x + 4, 0, 21, z + 10, 'west')


def container_terminal(base):
    """Quay with a tall ship-to-shore crane, stacks of containers, traffic lanes and a gate. Room for a cargo ship alongside."""
    p = Plan(base, 101, 95)
    p.floor(0, 0, 100, 94, ASPHALT)
    p.floor(0, 0, 100, 5, QUAY)
    p.fill(0, -13, 0, 100, -2, 1, CONCRETE)
    p.fill(0, -1, 0, 100, -1, 0, HAZARD)
    for x in range(6, 100, 11):
        p.put('port/bollard_big', x, 0, 1, 180)
    for z in (5, 15):
        p.fill(0, -1, z, 100, -1, z, girder('x'))
    for x in (26, 72):
        quay_crane(p, x, 5)
    # stacks: four long blocks of containers, two to four high
    import random
    r = random.Random(5)
    for bx in (8, 31, 57, 80):
        for row in range(3):
            for k in range(4):
                z = 37 + k * 9
                for h in range(r.choice((1, 2, 2, 3, 3))):
                    p.container(bx + row * 4, h * 3, z, 8, r.choice(CONTAINERS), opened=False)
        p.frame(bx - 1, 36, bx + 11, 73, -1, WHITE)
    for z in (33, 76):
        p.dashes(2, z, 98, z, WHITE, 3, 3)
    for x in (26, 52, 75):
        p.dashes(x, 38, x, 72, WHITE, 3, 3)
    p.put('cargo/tank_container', 50, 0, 60, 0)
    p.put('cargo/reefer_container', 50, 0, 46, 0)
    p.put('cargo/container_open', 50, 0, 53, 0)
    for x, z in ((4, 34), (96, 34), (4, 74), (96, 74)):
        p.mast(x, z)
    # office
    p.room(4, 0, 80, 24, 7, 90, PANEL, TILE, CONCRETE)
    p.floor(5, 81, 23, 89, TILE, 3)
    for y in (1, 5):
        p.fill(4, y, 82, 4, y + 1, 88, CURTAIN_GLASS)
        p.fill(24, y, 82, 24, y + 1, 88, CURTAIN_GLASS)
        p.fill(6, y, 80, 22, y + 1, 80, CURTAIN_GLASS)
        p.fill(6, y, 90, 22, y + 1, 90, CURTAIN_GLASS)
    p.fill(13, 0, 90, 15, 2, 90, PANEL)
    p.door(14, 0, 90, OFFICE_DOOR, 'south')
    p.frame(4, 80, 24, 90, 9, slab(HAZE))
    for i in range(4):
        p.set(18 + i, i, 82, stair(PLATE, 'east'))
        p.set(18 + i, 3, 82, 'air')
    p.fill(17, 3, 82, 18, 3, 82, 'air')
    for x in (8, 12, 16):
        for y in (0, 4):
            p.put('office/desk', x, y, 85, 180)
        p.set(x, 7, 85, LAMP)
        p.set(x, 3, 85, LAMP)
    for x in (8, 20):
        p.set(x, 9, 85, 'stripped_birch_wood[axis=y]')
    # gate
    p.fence_line(0, 94, 60, 94)
    p.fence_line(84, 94, 100, 94)
    for x in (61, 83):
        p.fill(x, 0, 94, x, 6, 94, CONCRETE)
    p.fill(61, 6, 93, 83, 7, 94, PANEL)
    p.fill(61, 8, 93, 83, 8, 94, slab(PANEL))
    p.words('CONTAINER TERMINAL', 72.5, 6.2, 95.05, 0, 4, 'dark_blue')
    for x in (66, 78):
        p.put('base/guard_booth', x + 1 if x < 70 else x - 1, 0, 90, 0)
        p.put('base/barrier_arm', x - 3 if x < 70 else x + 3, 0, 91, 0 if x < 70 else 180)
        p.set(x if x < 70 else x, 7, 92, LAMP)
    for x in range(61, 84, 11):
        p.fill(x, 0, 84, x, 0, 92, 'jungle_fence')
    return p


BUILDINGS = [
    ('naval_pier', 'Naval pier', 'docks', naval_pier), ('timber_wharf', 'Wooden wharf (WW2)', 'docks', timber_wharf), ('container_terminal', 'Container terminal', 'docks', container_terminal),
]
