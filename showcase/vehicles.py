"""Example vehicles: a modern tank, a WW2 tank, a jet fighter and a WW2 fighter.

Each is built with its front to the north (-z). at = the middle block of the vehicle, at ground level.
"""
import random

import gallery
from displays import attached, put
from gallery import person


class Build:
    def __init__(self, w, at):
        self.w, self.at = w, at

    def s(self, x, y, z, state):
        self.w.set(self.at[0] + x, self.at[1] + y, self.at[2] + z, state)

    def f(self, x0, y0, z0, x1, y1, z1, state):
        a = self.at
        self.w.fill(a[0] + x0, a[1] + y0, a[2] + z0, a[0] + x1, a[1] + y1, a[2] + z1, state)

    def two(self, x, y, z, state):
        """The same on both sides; state is written for the left (west) side."""
        self.s(-x, y, z, state)
        self.s(x, y, z, state.replace('facing=west', 'facing=#').replace('facing=east', 'facing=west').replace('facing=#', 'facing=east'))

    def p(self, x, y, z):
        """A point measured from the middle of the middle block."""
        return (self.at[0] + 0.5 + x, self.at[1] + y, self.at[2] + 0.5 + z)


def _running_gear(b, z0, z1):
    for z in range(z0, z1 + 1):
        b.two(2, 0, z, f'{"bee_nest" if z in (z0, z1) else "beehive"}[facing=west]')


def _mix_camo(b, pattern, box):
    """Swaps some of a camouflage's main blocks for its mix blocks, so the pattern runs on from block to block."""
    _, block, _, _, mix = gallery.extra.CAMO[pattern]
    r = random.Random(pattern)
    for x in range(box[0], box[3] + 1):
        for y in range(box[1], box[4] + 1):
            for z in range(box[2], box[5] + 1):
                if b.w.get(b.at[0] + x, b.at[1] + y, b.at[2] + z) == block:
                    b.s(x, y, z, r.choice([block] + [f'{mix}[axis={a}]' for a in 'xyz']))


def modern_tank(w, at):
    """5 wide, 10 long, desert camouflage, 120 mm gun."""
    b = Build(w, at)
    camo, step, slab = 'waxed_exposed_cut_copper', 'waxed_exposed_cut_copper_stairs', 'waxed_exposed_cut_copper_slab'
    _running_gear(b, -4, 4)
    b.f(-1, 0, -4, 1, 0, 4, camo)
    for x in (-1, 0, 1):
        b.s(x, 0, -5, f'{step}[facing=south,half=top]')            # nose
        b.s(x, 1, -4, f'{slab}[type=bottom]')                      # sloped front
        b.s(x, 1, -3, f'{step}[facing=south,half=bottom]')
        b.f(x, 1, -2, x, 1, 4, camo)
    for z in range(-4, 5):                                         # track guards
        b.two(2, 1, z, f'{slab}[type=bottom]' if z < -2 or z == 4 else f'{step}[facing=east,half=bottom]' if z in (-2, 3) else camo)
    for x in (-1, 0, 1):                                           # engine deck and exhaust
        b.s(x, 1, 3, 'chiseled_tuff_bricks')
        b.s(x, 0, 5, f'{step}[facing=north,half=top]')
    b.s(0, 1, 4, 'chiseled_tuff_bricks')
    b.s(0, 1, 5, 'warped_trapdoor[facing=south,half=top,open=true]')
    b.two(1, 1, 5, 'crimson_button[face=wall,facing=south]')
    b.s(0, 1, -5, 'air')
    b.two(1, 1, -5, 'air')
    _mix_camo(b, 'desert', (-2, 0, -5, 2, 1, 5))
    # The turret is blocks too, so every tank can have its own; only the gun is a model.
    b.f(-1, 2, -1, 1, 2, 2, camo)
    for z in range(-1, 3):
        b.two(2, 2, z, f'{step}[facing=east,half=bottom]')
    b.two(1, 2, -2, f'{step}[facing=south,half=bottom]')
    b.s(0, 2, -2, 'polished_blackstone')                           # mantlet
    for x in (-1, 0, 1):
        b.s(x, 2, 3, f'{step}[facing=north,half=top]')             # stowage bustle
    b.s(-1, 3, 1, 'crimson_trapdoor[facing=south,half=bottom,open=false]')
    b.s(-1, 3, -1, f'{slab}[type=bottom]')                         # sight
    b.s(1, 3, 2, 'waxed_lightning_rod[facing=up]')
    _mix_camo(b, 'desert', (-2, 2, -2, 2, 3, 3))
    put(w, 'tank/gun_modern', b.p(0, 2.55, -2.3), 180, 2)
    put(w, 'tank/roof_gun', b.p(1, 3.0, 0.4), 180)
    b.two(2, 2, 3, 'lime_candle[candles=2]')                       # stowage on the guards
    person(w, 'tanker_1', *b.p(-3.6, 0, -1.4), 60)
    person(w, 'tanker_3', *b.p(3.4, 0, 2.2), 250)


def ww2_tank(w, at):
    """5 wide, 9 long, olive drab, 75 mm gun."""
    b = Build(w, at)
    paint, step, slab = 'red_nether_bricks', 'red_nether_brick_stairs', 'red_nether_brick_slab'
    _running_gear(b, -3, 3)
    b.f(-1, 0, -3, 1, 0, 3, paint)
    b.f(-1, 1, -3, 1, 1, 3, paint)
    for x in (-1, 0, 1):
        b.s(x, 0, -4, f'{step}[facing=south,half=top]')
        b.s(x, 1, -4, f'{step}[facing=south,half=bottom]')
        b.s(x, 2, -3, f'{slab}[type=bottom]')
        b.s(x, 0, 4, f'{step}[facing=north,half=top]')
        b.s(x, 1, 4, f'{step}[facing=north,half=bottom]')
    for z in range(-3, 4):
        b.two(2, 1, z, f'{step}[facing=east,half=bottom]' if z in (-3, 3) else paint)
    b.two(2, 1, 0, 'white_glazed_terracotta[facing=south]')
    b.f(-1, 1, 3, 1, 1, 3, 'chiseled_tuff_bricks')
    b.f(-1, 2, -1, 1, 2, 1, paint)                                 # turret
    b.two(1, 2, -2, f'{step}[facing=south,half=bottom]')
    b.s(0, 2, -2, 'polished_blackstone')
    for x in (-1, 0, 1):
        b.s(x, 2, 2, f'{step}[facing=north,half=top]')
    b.s(1, 3, 0, 'crimson_trapdoor[facing=south,half=bottom,open=false]')
    b.s(-1, 3, 0, f'{slab}[type=bottom]')
    b.s(-1, 3, 1, 'waxed_lightning_rod[facing=up]')
    put(w, 'tank/gun', b.p(0, 2.5, -2.3), 180, 3)
    put(w, 'tank/roof_gun', b.p(1, 3.19, 1.0), 180)
    b.s(-1, 2, 3, 'green_candle[candles=3]')
    b.s(0, 2, 3, 'barrel[facing=north]')
    b.s(1, 2, 3, 'fletching_table')
    b.s(1, 2, -3, f'{slab}[type=bottom]')
    person(w, 'tanker_ww2_2', *b.p(3.5, 0, 0.6), 270)
    person(w, 'soldier_ww2_1', *b.p(-3.5, 0, -1.8), 120)
    person(w, 'soldier_ww2_4', *b.p(-3.6, 0, 1.1), 60)


def jet(w, at):
    """A twin-engined, twin-tailed fighter in ghost gray: 15 across, 19 long."""
    b = Build(w, at)
    skin, step, slab, dark = 'polished_diorite', 'polished_diorite_stairs', 'polished_diorite_slab', 'polished_tuff'
    # nose
    b.s(0, 1, -9, f'{dark}_stairs[facing=south,half=top]')
    b.s(0, 1, -10, 'lightning_rod[facing=north]')
    b.s(0, 1, -8, dark)
    b.s(0, 1, -7, skin)
    b.s(0, 2, -8, f'{slab}[type=bottom]')
    b.s(0, 2, -7, f'{step}[facing=south,half=bottom]')
    # cockpit
    for z in (-6, -5, -4):
        b.s(0, 1, z, skin if z == -6 else f'{slab}[type=bottom]')
        b.s(0, 2, z, 'brown_stained_glass')
        b.two(1, 1, z, f'{step}[facing=east,half={"top" if z == -6 else "bottom"}]')
    put(w, 'aircraft/ejection_seat', b.p(0, 1.5, -4.3), 180, size=0.85)
    # body
    for z in range(-3, 8):
        b.s(0, 1, z, skin)
        b.s(0, 2, z, skin if z < 5 else f'{slab}[type=bottom]')
        b.two(1, 1, z, skin)
        b.two(1, 2, z, f'{step}[facing=east,half=bottom]' if z < 6 else f'{slab}[type=bottom]')
    b.s(0, 3, -3, f'{step}[facing=north,half=bottom]')
    b.s(0, 3, -3, f'{slab}[type=bottom]')
    # intakes
    b.two(2, 1, -3, 'nether_bricks')
    b.two(2, 2, -3, f'{slab}[type=bottom]')
    for z in range(-2, 7):
        b.two(2, 1, z, skin)
        b.two(2, 2, z, f'{slab}[type=bottom]' if z < 5 else 'air')
    b.two(2, 1, -1, 'gray_glazed_terracotta[facing=south]')
    b.two(2, 1, 7, f'{step}[facing=north,half=top]')
    # wings, tailplanes
    for x, z0, z1 in ((3, 0, 5), (4, 1, 5), (5, 2, 5), (6, 3, 5), (7, 4, 5)):
        for z in range(z0, z1 + 1):
            b.two(x, 1, z, f'{slab}[type=top]')
    for x, z0, z1 in ((3, 7, 8), (4, 8, 9), (5, 9, 9)):
        for z in range(z0, z1 + 1):
            b.two(x, 1, z, f'{slab}[type=top]')
    # twin fins
    for y, z0, z1 in ((2, 5, 8), (3, 6, 8), (4, 7, 8)):
        for z in range(z0, z1 + 1):
            b.two(2, y, z, f'{dark}_wall')
    b.two(2, 1, 8, f'{slab}[type=top]')
    for x in (-0.72, 0.72):
        put(w, 'aircraft/jet_nozzle', b.p(x, 1.5, 7.45), 180)
    # undercarriage
    b.s(0, 0, -6, 'cherry_button[face=ceiling,facing=north]')
    b.two(1, 0, 3, 'cherry_button[face=ceiling,facing=north]')
    # stores
    for side in (-1, 1):
        put(w, 'aircraft/drop_tank', b.p(3.0 * side, 1.5, 2.4), 180, size=0.8)
        for x, z in ((5.0, 3.4),):
            put(w, 'aircraft/missile_rail', b.p(x * side, 1.5, z), 180)
            attached(w, 'aircraft/missile_rail', 'missile', 'munition/aam', b.p(x * side, 1.5, z), 180)
        put(w, 'munition/aam', b.p(7.62 * side, 1.74, 3.6), 180)
    put(w, 'aircraft/targeting_pod', b.p(-2.0, 1.02, 0.2), 180)
    person(w, 'pilot_2', *b.p(-2.6, 0, -6.2), 100)
    person(w, 'deck_green_2', *b.p(3.2, 0, -5.0), 290)
    person(w, 'deck_red_3', *b.p(-6.0, 0, 0.6), 150)


def ww2_fighter(w, at):
    """A radial-engined carrier fighter in navy blue: 13 across, 12 long."""
    b = Build(w, at)
    skin, step, slab = 'mud_bricks', 'mud_brick_stairs', 'mud_brick_slab'
    for z in (-5, -4, -3):                                         # engine cowling
        b.s(0, 1, z, skin)
        b.s(0, 2, z, skin)
        b.two(1, 1, z, f'{step}[facing=east,half=top]')
        b.two(1, 2, z, f'{step}[facing=east,half=bottom]')
    b.f(0, 1, -5, 0, 2, -5, 'chiseled_tuff_bricks')
    put(w, 'aircraft/propeller_three_blade', b.p(0, 2.0, -5.75), 180, size=0.95)
    for z in range(-2, 3):
        b.s(0, 1, z, skin)
        b.s(0, 2, z, skin)
    for z in (-2, -1, 0):
        b.two(1, 2, z, f'{slab}[type=bottom]')
        b.two(1, 1, z, skin)
    b.s(0, 3, -2, f'{slab}[type=bottom]')
    b.s(0, 3, -1, 'brown_stained_glass')
    b.s(0, 3, 0, f'{step}[facing=north,half=bottom]')
    b.s(0, 2, 2, 'white_glazed_terracotta[facing=south]')
    b.s(0, 1, 3, f'{step}[facing=north,half=top]')
    for z in (3, 4, 5):                                            # tail
        b.s(0, 2, z, skin)
    b.two(1, 2, 4, f'{slab}[type=top]')
    b.two(1, 2, 5, f'{slab}[type=top]')
    b.two(2, 2, 5, f'{slab}[type=top]')
    b.two(2, 2, 4, f'{slab}[type=top]')
    b.s(0, 3, 4, 'mud_brick_wall')
    b.s(0, 3, 5, 'mud_brick_wall')
    b.s(0, 4, 5, 'mud_brick_wall')
    b.s(0, 1, 5, 'cherry_button[face=ceiling,facing=north]')
    for x in range(2, 7):                                          # wings
        for z in range(-2, 1) if x < 5 else range(-1, 1):
            b.two(x, 1, z, f'{slab}[type=bottom]')
    b.two(4, 1, 0, f'{slab}[type=bottom]')
    b.two(2, 0, -2, 'cherry_button[face=ceiling,facing=north]')
    for side in (-1, 1):
        for x in (3.0, 3.6, 4.2):
            put(w, 'aircraft/wing_gun', b.p(x * side, 1.25, -1.2), 180, size=0.9)
        put(w, 'munition/rocket', b.p(4.9 * side, 0.78, -0.4), 180, size=0.8)
    put(w, 'aircraft/drop_tank', b.p(0, 1.0, -1.4), 180, size=0.6)
    person(w, 'pilot_ww2_4', *b.p(-2.6, 0, 1.6), 160)
    person(w, 'deck_yellow_2', *b.p(3.0, 0, -5.4), 140)
