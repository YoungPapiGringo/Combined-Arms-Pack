"""Drawing board for buildings: a small world of its own, with the shapes buildings are made of.

x runs east, z runs south, y = 0 is where you stand and the ground is just below. The front of a building faces south,
toward whoever puts it down; docks have their water end in the north, so you stand on the shore and look out to sea.
Every side is an odd number of blocks.
"""
import math

import displays
from displays import extent, info
from tags import double, single
from world import DIRS, LEFT, OPPOSITE, World, join, parse  # noqa: F401

RIGHT = {v: k for k, v in LEFT.items()}
YAW = {'south': 0, 'west': 90, 'north': 180, 'east': 270}

# The pack's blocks by what they are
CONCRETE, PRECAST, QUAY, ASPHALT = 'polished_granite', 'smooth_quartz', 'chiseled_stone_bricks', 'waxed_exposed_chiseled_copper'
PANEL, GREEN_ROOF, RED_ROOF, STUCCO, CORRUGATED = 'pale_oak_planks', 'poplar_planks', 'acacia_planks', 'jungle_planks', 'prismarine_bricks'
HAZE, LIGHT_GRAY, DECK_GRAY, NAVY, BLACK, HULL_RED = 'polished_tuff', 'end_stone_bricks', 'polished_blackstone_bricks', 'mud_bricks', 'nether_bricks', 'resin_bricks'
OLIVE, FOREST, TAN, BROWN, SKY = 'red_nether_bricks', 'sulfur_bricks', 'polished_sulfur', 'crimson_planks', 'cobbled_deepslate'
EPOXY, SHOP_FLOOR, TILE, LINO, TEAK, DOCK_WOOD = 'emerald_block', 'smooth_basalt', 'bamboo_mosaic', 'cinnabar_bricks', 'mangrove_planks', 'cherry_planks'
STEEL, PLATE, RUST, WHITE, HAZARD, FLIGHT = 'netherite_block', 'tuff_bricks', 'dark_prismarine', 'quartz_bricks', 'honeycomb_block', 'polished_blackstone'
SANDBAGS, HESCO, BLAST, MAT, PRIMER = 'mossy_stone_bricks', 'oak_wood[axis=y]', 'stripped_oak_wood[axis=y]', 'packed_mud', 'nether_wart_block'
GARAGE, LOUVERS = 'stripped_dark_oak_wood[axis=y]', 'stripped_acacia_wood[axis=y]'
LAMP, PANEL_LAMP, RED_LAMP, GREEN_LAMP, CEILING = 'sea_lantern', 'ochre_froglight', 'pearlescent_froglight', 'verdant_froglight', 'redstone_lamp[lit=true]'
YELLOW_RAIL, HANDRAIL, GUARD, CHAINLINK, RAZOR, BOLLARDS = 'poplar_fence', 'pale_oak_fence', 'copper_bars', 'waxed_exposed_copper_bars', 'waxed_oxidized_copper_bars', 'acacia_fence'
LATTICE, NETTING, SAFETY_GRATE, GRATE = 'waxed_exposed_copper_grate', 'waxed_weathered_copper_grate', 'waxed_oxidized_copper_grate', 'copper_grate'
CURTAIN_GLASS, ARMOR_GLASS, BRIDGE_GLASS, HANGAR_GLASS, FROSTED, CLEAR, ONE_WAY = (c + '_stained_glass' for c in ('light_blue', 'gray', 'brown', 'pink', 'white', 'cyan', 'black'))
OFFICE_DOOR, SECURITY_DOOR, HANGAR_DOOR, BLAST_DOOR, WHITE_DOOR, FIRE_DOOR = 'jungle_door', 'acacia_door', 'waxed_oxidized_copper_door', 'poplar_door', 'waxed_exposed_copper_door', 'waxed_weathered_copper_door'
LEAVES, GRASS, DIRT = 'oak_leaves[persistent=true]', 'grass_block', 'dirt'
CONTAINERS = ('waxed_copper_block', 'waxed_exposed_copper', 'waxed_weathered_copper', 'waxed_oxidized_copper')
YELLOW_LINE, WHITE_LINE = 'orange_glazed_terracotta', 'light_gray_glazed_terracotta'


def girder(axis):
    return f'stripped_bamboo_block[axis={axis}]'


def piling(axis='y'):
    return f'bamboo_block[axis={axis}]'


def stair(stem, facing, half='bottom'):
    return f'{STEM.get(stem, stem)}_stairs[facing={facing},half={half}]'


def slab(stem, kind='bottom'):
    return f'{STEM.get(stem, stem)}_slab[type={kind}]'


# how the stairs and slabs of a block are named when it isn't just block + _stairs
STEM = {k: v for k, v in ((b, b[:-7]) for b in (PANEL, GREEN_ROOF, RED_ROOF, STUCCO, TEAK, DOCK_WOOD, BROWN))}
STEM.update({b: b[:-1] for b in (CORRUGATED, HAZE + 's', LIGHT_GRAY, DECK_GRAY, NAVY, BLACK, HULL_RED, OLIVE, FOREST, LINO, PLATE, SANDBAGS)})


class Plan(World):
    def __init__(self, base, wide, long):
        assert wide % 2 and long % 2, (wide, long)
        super().__init__(base.registry, base.solid)
        self.wide, self.long = wide, long
        self.groups = 0

    # ------------------------------------------------------------ boxes
    def clear(self, x0, y0, z0, x1, y1, z1):
        self.fill(x0, y0, z0, x1, y1, z1, 'air')

    def floor(self, x0, z0, x1, z1, state, y=-1):
        self.fill(x0, y, z0, x1, y, z1, state)

    def walls(self, x0, y0, z0, x1, y1, z1, state):
        for a, b, c, d in ((x0, z0, x1, z0), (x0, z1, x1, z1), (x0, z0, x0, z1), (x1, z0, x1, z1)):
            self.fill(a, y0, b, c, y1, d, state)

    def room(self, x0, y0, z0, x1, y1, z1, wall, floor=None, roof=None):
        """A box of a building: outer walls from y0 to y1, floor just under y0, roof just above y1."""
        self.clear(x0 + 1, y0, z0 + 1, x1 - 1, y1, z1 - 1)
        self.walls(x0, y0, z0, x1, y1, z1, wall)
        if floor:
            self.floor(x0, z0, x1, z1, floor, y0 - 1)
        if roof:
            self.floor(x0, z0, x1, z1, roof, y1 + 1)

    def posts(self, points, y0, y1, state):
        for x, z in points:
            self.fill(x, y0, z, x, y1, z, state)

    def frame(self, x0, z0, x1, z1, y, state):
        """A line round a rectangle, one block high."""
        self.walls(x0, y, z0, x1, y, z1, state)

    def dashes(self, x0, z0, x1, z1, state, on=3, off=3, y=-1):
        """A broken line along x or z."""
        n = max(x1 - x0, z1 - z0)
        for i in range(n + 1):
            if i % (on + off) < on:
                self.set(x0 + (i if x1 > x0 else 0), y, z0 + (i if z1 > z0 else 0), state)

    # ------------------------------------------------------------ roofs, stairs, round things
    def gable(self, x0, z0, x1, z1, y, stem, axis='z', over=1, end=None, step=1):
        """A pitched roof whose ridge runs along axis, one up for each `step` blocks in (2 makes it shallow, with slabs)."""
        a0, a1, b0, b1 = (x0, x1, z0, z1) if axis == 'z' else (z0, z1, x0, x1)
        low, high = ('east', 'west') if axis == 'z' else ('south', 'north')
        put = (lambda a, h, b, s: self.set(a, h, b, s)) if axis == 'z' else (lambda a, h, b, s: self.set(b, h, a, s))
        half = (a1 - a0) // 2 + over
        for i in range(half + 1):
            h = y + i // step
            for b in range(b0 - over, b1 + over + 1):
                for a, face in ((a0 - over + i, low), (a1 + over - i, high)):
                    if step == 1:
                        state = stem if i == half else stair(stem, face)
                    else:
                        k = i % step                                   # a level ends with a top slab, so no gap opens to the next
                        state = slab(stem, 'top' if k >= (step + 1) // 2 else 'bottom')
                    put(a, h, b, state)
                if i < half and i >= over and end and b in (b0, b1):
                    for k in range(y, h):
                        put(a0 - over + i, k, b, end)
                        put(a1 + over - i, k, b, end)
            if i == half and end:
                for b in (b0, b1):
                    for k in range(y, h):
                        put(a0 - over + i, k, b, end)
        return y + half // step

    def vault(self, x0, x1, z0, z1, y, rise, state, thick=1, ends=None):
        """A barrel roof along z, from x0 to x1, springing at y."""
        c, half = (x0 + x1) / 2, (x1 - x0) / 2
        inside = lambda x, h, k: ((x - c) / (half - k + 0.35)) ** 2 + (max(0, h - y + 0.5) / (rise - k + 0.35)) ** 2 <= 1 if half > k and rise > k else False
        for x in range(x0, x1 + 1):
            for h in range(y, y + rise + 2):
                if inside(x, h, 0):
                    if not inside(x, h, thick):
                        self.fill(x, h, z0, x, h, z1, state)
                    else:
                        self.clear(x, h, z0, x, h, z1)
                        if ends:
                            for z in ends if isinstance(ends, dict) else {}:
                                self.set(x, h, z, ends[z])

    def ramp(self, x, y, z, way, n, stem, wide=1, under=None):
        """Stairs going up n steps in the direction `way`; wide blocks to the right of it."""
        dx, _, dz = DIRS[way]
        rx, _, rz = DIRS[RIGHT[way]]
        for i in range(n):
            for k in range(wide):
                a, b = x + dx * i + rx * k, z + dz * i + rz * k
                self.set(a, y + i, b, stair(stem, way))
                if under and i:
                    self.fill(a, y, b, a, y + i - 1, b, under)
                elif i and not under:
                    self.set(a, y + i - 1, b, stair(stem, OPPOSITE[way], 'top'))

    def disc(self, cx, cz, r, y, state, inner=None):
        for x in range(math.floor(cx - r), math.ceil(cx + r) + 1):
            for z in range(math.floor(cz - r), math.ceil(cz + r) + 1):
                d = math.hypot(x - cx, z - cz)
                if d <= r + 0.3 and (inner is None or d > inner + 0.3):
                    self.set(x, y, z, state)

    def tube(self, cx, cz, r, y0, y1, state, fill='air'):
        for y in range(y0, y1 + 1):
            if fill:
                self.disc(cx, cz, r - 1, y, fill)
            self.disc(cx, cz, r, y, state, r - 1)

    def dome(self, cx, cz, r, y, state):
        for h in range(r + 1):
            k = math.sqrt(max(0, r * r - h * h))
            self.disc(cx, cz, k, y + h, state, math.sqrt(max(0, (r - 1) ** 2 - h * h)) if h < r else None)

    def ladder(self, x, y0, y1, z, facing):
        for y in range(y0, y1 + 1):
            self.set(x, y, z, f'ladder[facing={facing}]')

    # ------------------------------------------------------------ things
    def put(self, mid, x, y, z, yaw=0.0, second=None, key=None, up=0.0, glow=False):
        """A model standing on the floor at height y, in the middle of block x, z. yaw: 0 south, 90 west, 180 north, 270 east."""
        before = len(self.entities)
        lift = 0.0 if info(mid)['pivot'][1] <= 0 else -extent(mid, second, key, up)[4]
        displays.weapon(self, mid, (x + 0.5, y + lift + 0.01, z + 0.5), second, key, yaw, up) if second else displays.put(self, mid, (x + 0.5, y + lift + 0.01, z + 0.5), yaw, 0.0, 1.0, glow)
        self._group(before)

    def hang(self, mid, x, y, z, yaw=0.0):
        """A model whose top touches the ceiling at height y."""
        before = len(self.entities)
        displays.put(self, mid, (x + 0.5, y - extent(mid)[5] - 0.01, z + 0.5), yaw)
        self._group(before)

    def person(self, role, x, y, z, yaw=0.0):
        import gallery
        before = len(self.entities)
        gallery.person(self, role, x + 0.5, y, z + 0.5, yaw)
        self._group(before)

    def words(self, words, x, y, z, yaw=0.0, scale=2.0, colour='white', background=0):
        before = len(self.entities)
        self.text(x, y, z, words, yaw, scale, colour, background, 600)
        self._group(before)

    def _group(self, before):
        for e in self.entities[before:]:
            e['Tags'] = ['ca_show', f'ca_g{self.groups}']
        self.groups += 1

    def lamp_post(self, x, z, y=0, high=4):
        self.fill(x, y, z, x, y + high - 1, z, 'polished_tuff_wall')
        self.set(x, y + high, z, 'copper_lantern[hanging=false]')

    def mast(self, x, z, y=0, high=16):
        """A tall mast with floodlights on a ring at its top."""
        self.fill(x, y, z, x, y, z, CONCRETE)
        self.fill(x, y + 1, z, x, y + high - 2, z, 'polished_tuff_wall')
        self.fill(x - 1, y + high - 1, z - 1, x + 1, y + high - 1, z + 1, DECK_GRAY)
        for dx, dz, face in ((0, 2, 'south'), (0, -2, 'north'), (2, 0, 'east'), (-2, 0, 'west')):
            self.set(x + dx, y + high - 1, z + dz, f'jack_o_lantern[facing={face}]')
        self.set(x, y + high, z, RED_LAMP)

    def screens(self, x0, y, x1, z, high=2):
        """A wall of screens in a black frame."""
        self.fill(x0 - 1, y - 1, z, x1 + 1, y + high, z, BLACK)
        self.fill(x0, y, z, x1, y + high - 1, z, 'shroomlight')

    def tent(self, x, z, wide=5, long=7, stem=OLIVE, axis='z'):
        """A ridge tent of cloth-colored steps, open at one end. x, z: its north-west corner."""
        half = wide // 2
        for i in range(half + 1):
            for b in range(long):
                for a, face in ((i, 'east' if axis == 'z' else 'south'), (wide - 1 - i, 'west' if axis == 'z' else 'north')):
                    at = (x + a, i, z + b) if axis == 'z' else (x + b, i, z + a)
                    self.set(*at, stem if i == half else stair(stem, face))
        for a in range(1, wide - 1):                                   # the closed end
            for y in range(min(a, wide - 1 - a)):
                self.set(*((x + a, y, z) if axis == 'z' else (x, y, z + a)), stem)

    def tree(self, x, z, y=0, high=5):
        self.fill(x, y + high - 1, z, x, y + high - 1, z, LEAVES)
        for dy, r in ((high - 3, 2.3), (high - 2, 2.3), (high - 1, 1.5), (high, 1.0)):
            self.disc(x, z, r, y + dy, LEAVES)
        self.fill(x, y, z, x, y + high - 2, z, 'oak_log[axis=y]')

    def container(self, x, y, z, long, colour, axis='z', opened=False):
        """A steel box 3 wide and 3 high; its doors are at the near end."""
        x1, z1 = (x + 2, z + long - 1) if axis == 'z' else (x + long - 1, z + 2)
        self.fill(x, y, z, x1, y + 2, z1, colour)
        if axis == 'z':
            self.fill(x, y, z1, x1, y + 2, z1, 'waxed_chiseled_copper')
            if opened:
                self.clear(x + 1, y, z + 1, x + 1, y + 1, z1)
        else:
            self.fill(x1, y, z, x1, y + 2, z1, 'waxed_chiseled_copper')

    def crates(self, x, y, z, state='stripped_spruce_wood[axis=y]', shape=((2, 2), (1, 1))):
        """A small heap of crates: rows of block counts, back to front."""
        for dz, row in enumerate(shape):
            for dx, n in enumerate(row):
                if n:
                    self.fill(x + dx, y, z + dz, x + dx, y + n - 1, z + dz, state)

    def fence_line(self, x0, z0, x1, z1, y=0, high=2, kind=CHAINLINK, top=RAZOR):
        self.fill(x0, y, z0, x1, y + high - 1, z1, kind)
        if top:
            self.fill(x0, y + high, z0, x1, y + high, z1, top)

    def bounds(self):
        ys = [p[1] for p in self.blocks]
        return min(ys), max(ys)


def quarter(plan):
    """The same building turned a quarter to the right."""
    turn = {'north': 'east', 'east': 'south', 'south': 'west', 'west': 'north'}
    out = Plan(plan, plan.long, plan.wide)
    out.groups = plan.groups
    known = {}
    for (x, y, z), state in plan.blocks.items():
        if state not in known:
            name, props = parse(state)
            props = {turn.get(k, k): turn.get(v, v) for k, v in props.items()}
            if 'axis' in props:
                props['axis'] = {'x': 'z', 'z': 'x'}.get(props['axis'], props['axis'])
            if 'rotation' in props:
                props['rotation'] = str((int(props['rotation']) + 4) % 16)
            known[state] = join(name, props)
        at = (plan.long - 1 - z, y, x)
        out.blocks[at] = known[state]
        if (x, y, z) in plan.extra:
            out.extra[at] = plan.extra[(x, y, z)]
    for e in plan.entities:
        x, y, z = (v.value for v in e['Pos'])
        yaw, pitch = (v.value for v in e['Rotation'])
        out.entities.append({**e, 'Pos': [double(plan.long - z), double(y), double(x)], 'Rotation': [single((yaw + 90) % 360), single(pitch)]})
    return out
