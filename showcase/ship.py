"""An example frigate that fits a SHIP2 plot: 13 wide, 91 long, 7 below the waterline.

Local coordinates: x across (0 is the centre line, west is port), z from the bow (0) to the stern (90), y as in the
world. The water's top block is y = -2. Decks: engine-room floor -5, lower deck -1, main deck 3, then 7, 11 and 15.
"""
import math

from displays import put, weapon
from gallery import person
from world import DIRS

HAZE, DECK, RED, BLACK, PLATE, FLIGHT = 'polished_tuff', 'polished_blackstone_bricks', 'resin_bricks', 'nether_bricks', 'tuff_bricks', 'polished_blackstone'
LIGHT, TILE, INNER, WHITE = 'end_stone_bricks', 'bamboo_mosaic', 'warped_planks', 'quartz_bricks'
LENGTH = 91


def _half(z, y):
    """Half the hull's width at a station and height, or -1 outside the hull."""
    if 20 <= z <= 24:
        z_ = 22                                                   # a flat stretch for the hull number
    else:
        z_ = z
    deck = 6 * math.sin(math.pi / 2 * min(1, (z_ + 1.6) / 32)) ** 0.72 if z_ < 32 else 6 if z_ <= 76 else 6 - (z_ - 76) / 14 * 0.9
    line = 6 * math.sin(math.pi / 2 * max(0.0, min(1, (z_ - 3.5) / 37))) ** 0.85 if z_ < 41 else 6 if z_ <= 74 else 6 - (z_ - 74) / 16 * 1.4
    stem = {3: 0, 2: 0.6, 1: 1.6, 0: 2.6, -1: 3.6, -2: 4.6}
    if y > 3 or z < 0 or z >= LENGTH:
        return -1
    if y >= -2:
        if z < stem[y]:
            return -1
        k = (y + 2) / 5
        return int(line * (1 - k) + deck * k + 0.5)
    bottom = -7 if z <= 66 else -7 + (z - 66) / 22 * 4.4
    if y < bottom - 0.5:
        return -1
    if y in (-6, -5) and 3 <= z <= 9:                              # bulbous bow
        return 1 if 4 <= z <= 8 else 0
    if z < 7:
        return -1
    f = {-3: 1.0, -4: 0.96, -5: 0.88, -6: 0.72, -7: 0.42}[y]
    f **= 1 + max(0, 34 - z) / 12
    return int(line * f + 0.5)


class Ship:
    def __init__(self, w, at):
        self.w, self.at = w, at

    # ---------------------------------------------------------------- helpers
    def s(self, x, y, z, state):
        self.w.set(self.at[0] + x, self.at[1] + y, self.at[2] + z, state)

    def g(self, x, y, z):
        return self.w.get(self.at[0] + x, self.at[1] + y, self.at[2] + z)

    def f(self, x0, y0, z0, x1, y1, z1, state):
        a = self.at
        self.w.fill(a[0] + x0, a[1] + y0, a[2] + z0, a[0] + x1, a[1] + y1, a[2] + z1, state)

    def two(self, x, y, z, state):
        """The same thing on both sides; west and east swap."""
        self.s(-x, y, z, state)
        self.s(x, y, z, state.replace('facing=west', 'facing=#').replace('facing=east', 'facing=west').replace('facing=#', 'facing=east')
               .replace('west=true', '#').replace('east=true', 'west=true').replace('#', 'east=true'))

    def door(self, x, y, z, name, facing, hinge='left', opened=False):
        """facing is the side it is seen from; the leaf sits flush with that side."""
        away = {'north': 'south', 'south': 'north', 'east': 'west', 'west': 'east'}[facing]
        self.w.door(self.at[0] + x, self.at[1] + y, self.at[2] + z, name, away, hinge, opened)

    def p(self, x, y, z):
        """World position of a point given in ship coordinates (block x runs from x to x + 1)."""
        return (self.at[0] + x, self.at[1] + y, self.at[2] + z)

    def rails(self, y, x0, z0, x1, z1, state='copper_bars', gaps=(), front=True):
        for x in range(x0, x1 + 1):
            for z in range(z0, z1 + 1):
                if (x in (x0, x1) or z == z1 or z == z0 and front) and (x, z) not in gaps and self.g(x, y, z) == 'air':
                    self.s(x, y, z, state)

    def house(self, half, y0, y1, z0, z1, wall=HAZE, floor=TILE, roof=DECK, bevel=True):
        """A deckhouse: walls from y0 up to a roof at y1, floor laid into the deck below."""
        for z in range(z0, z1 + 1):
            for x in range(-half, half + 1):
                rim = abs(x) == half or z in (z0, z1)
                self.s(x, y0 - 1, z, floor if not rim else wall)
                for y in range(y0, y1):
                    self.s(x, y, z, wall if rim else 'air')
                self.s(x, y1, z, roof)
        if bevel:                                                 # soften the roof's edge
            for z in range(z0, z1 + 1):
                for x in (-half, half):
                    self.s(x, y1, z, f'{wall}_stairs[facing={"east" if x < 0 else "west"},half=bottom]')
            for x in range(-half, half + 1):
                self.s(x, y1, z0, f'{wall}_stairs[facing=south,half=bottom]')
                self.s(x, y1, z1, f'{wall}_stairs[facing=north,half=bottom]')

    # ---------------------------------------------------------------- the hull
    def hull(self):
        inside = {(x, y, z) for z in range(LENGTH) for y in range(-7, 4) for x in range(-6, 7) if abs(x) <= _half(z, y)}
        for (x, y, z) in inside:
            deep = all((x + d[0], y + d[1], z + d[2]) in inside for d in DIRS.values())
            if y == 3:
                self.s(x, y, z, HAZE if any((x + a, y, z + b) not in inside for a in (-1, 0, 1) for b in (-1, 0, 1)) else DECK)
            elif not deep:
                self.s(x, y, z, RED if y <= -3 else BLACK if y <= -1 else HAZE)
            else:
                self.s(x, y, z, PLATE if y == -5 and 42 <= z <= 68 else TILE if y == -1 and not 45 <= z <= 65 else 'air')
        self.inside = inside
        self.deck = {(x, z) for (x, y, z) in inside if y == 3}
        self.edge = {(x, z) for (x, z) in self.deck if any((x + a, z + b) not in self.deck for a in (-1, 0, 1) for b in (-1, 0, 1))}
        # smooth the flare: upside-down stairs where the hull widens going up
        for z in range(2, 34):
            for y in range(0, 3):
                a, b = _half(z, y), _half(z, y + 1)
                if a >= 0 and b == a + 1 and (b, y, z) not in inside:
                    self.two(b, y, z, f'{HAZE}_stairs[facing=east,half=top]')
        # shaft housings, propellers and rudders
        for x in (-3, 3):
            for z in range(74, 83):
                self.s(x, -5 if z > 76 else -5, z, RED)
            self.s(x, -5, 83, 'amethyst_cluster[facing=south,waterlogged=true]')
            self.s(x, -4, 80, RED)
            self.s(x, -4, 87, RED)
            self.s(x, -5, 87, 'large_amethyst_bud[facing=down,waterlogged=true]')
        for z in range(70, 82):                                   # skeg
            for y in range(-6, -3):
                if (0, y, z) not in inside and y > -7 + (z - 70) / 4:
                    self.s(0, y, z, RED)
        self.s(0, -7, 14, 'small_amethyst_bud[facing=down,waterlogged=true]') if self.g(0, -7, 14) == 'water' else None
        # hull numbers, bow and stern
        for i, note in enumerate((7, 2)):
            self.s(-_half(21, 1), 1, 21 + i, f'note_block[note={note}]')
            self.s(_half(21, 1), 1, 22 - i, f'note_block[note={note}]')
            self.s(-1 + 2 * i, 1, 90, f'note_block[note={note}]')
        for z in (27, 30, 33, 36):
            self.two(_half(z, 1), 1, z, 'chiseled_polished_blackstone')
        for z in (54, 55, 58, 59):
            self.two(6, 1, z, 'chiseled_tuff_bricks')

    # ---------------------------------------------------------------- weather deck
    def forecastle(self):
        for (x, z) in self.edge:
            if z <= 7:
                self.s(x, 4, z, HAZE)
            elif z <= 10:
                self.s(x, 4, z, f'{HAZE}_slab[type=bottom]')
        self.s(0, 5, 0, 'lightning_rod[facing=up]')
        for x in (-1, 1):
            self.s(x, 4, 8, 'daylight_detector')
            for z in (5, 6, 7):
                self.s(x, 4, z, 'waxed_exposed_copper_chain[axis=z]')
        for z in (4, 10):
            self.two(2 if z == 4 else 4, 4, z, 'flower_pot')
        for x in range(-4, 5):                                    # breakwater
            self.s(x, 4, 12, f'{HAZE}_stairs[facing=south,half=bottom]')
        self.s(3, 4, 14, 'crimson_trapdoor[facing=north,half=bottom,open=false]')
        for x in (-1, 1):
            side = 90 if x < 0 else 270
            put(self.w, 'naval/anchor', self.p(x * (_half(6, 2) + 0.35) + 0.5, 2.6, 6.5), side, size=0.75)
        weapon(self.w, 'naval/gun_5in_mount', self.p(0.5, 4, 18.2), 'naval/gun_5in_barrel', 'barrel', 180, 8)
        for x in (-0.95, 1.95):
            put(self.w, 'naval/vls_8cell', self.p(x, 3.86, 25.0), 180)
        self.two(5, 4, 26, 'flower_pot')

    def deckhouses(self):
        # ---- first level: operations room and mess
        self.house(4, 4, 7, 29, 50)
        self.house(4, 8, 11, 30, 46)
        self.house(4, 12, 15, 32, 40)
        for x in range(-4, 5):                                    # a sloped front, step by step
            self.s(x, 7, 29, f'{HAZE}_stairs[facing=south,half=bottom]')
            self.s(x, 11, 30, f'{HAZE}_stairs[facing=south,half=bottom]')
        # bridge windows with a visor above
        for x in range(-4, 5):
            self.s(x, 13, 32, 'brown_stained_glass')
            self.s(x, 14, 31, f'{HAZE}_stairs[facing=south,half=top]')
        for z in (33, 34, 36, 37, 38):
            self.two(4, 13, z, 'brown_stained_glass')
        for x in (-3, -2, 2, 3):
            self.s(x, 13, 40, 'brown_stained_glass')
        # bridge wings
        for x in (5, 6):
            for z in range(33, 38):
                self.two(x, 11, z, DECK if x == 5 else f'{HAZE}_stairs[facing=east,half=top]')
        for z in range(33, 38):
            self.two(6, 12, z, 'waxed_weathered_copper_bars')
        self.two(5, 12, 33, 'waxed_weathered_copper_bars')
        self.two(5, 12, 37, 'waxed_weathered_copper_bars')
        for x, facing, hinge in ((-4, 'west', 'left'), (4, 'east', 'right')):
            self.door(x, 12, 35, 'crimson_door', facing, hinge)
        self.s(-6, 13, 33, 'air')
        self.s(-6, 10, 35, 'waxed_exposed_copper_lantern[hanging=true]')
        self.s(6, 10, 35, 'waxed_weathered_copper_lantern[hanging=true]')
        self.s(-5, 10, 33, 'copper_lantern[hanging=true]')
        self.s(5, 10, 33, 'copper_lantern[hanging=true]')
        self.s(-5, 12, 34, 'grindstone[face=floor,facing=north]')
        self.s(5, 12, 34, 'grindstone[face=floor,facing=north]')
        # outside doors on the main deck
        for z in (33, 44):
            self.door(-4, 4, z, 'crimson_door', 'west')
            self.door(4, 4, z, 'crimson_door', 'east', 'right')
            self.two(4, 6, z + 1, 'ochre_froglight')
        self.door(0, 4, 50, 'crimson_door', 'south')
        for z in (31, 38, 47):
            self.two(4, 5, z, 'chiseled_cinnabar' if z == 38 else 'chiseled_tuff_bricks')
        self.two(5, 5, 36, 'glow_lichen[east=true]')
        self.two(5, 5, 41, 'tripwire_hook[facing=west]')
        self.two(5, 5, 46, 'glow_lichen[east=true]')
        for z in (33, 36, 40, 43):
            self.two(4, 9, z, 'chiseled_polished_blackstone')
        # upper decks: rails, life rafts, domes
        self.rails(12, -4, 41, 4, 46, front=False)
        for z in (42, 44):
            self.two(3, 12, z, 'stonecutter[facing=west]')
        self.rails(8, -4, 47, 4, 50, front=False)
        self.rails(16, -4, 32, 4, 40, gaps=((1, 40),))
        for y in (12, 13, 14, 15):                                # up to the mast deck
            self.s(1, y, 41, 'ladder[facing=south]')
        self.two(3, 16, 38, 'heavy_core')
        self.door(0, 8, 46, 'crimson_door', 'south')
        self.door(0, 12, 40, 'crimson_door', 'south')
        for x in (-3, 3):
            put(self.w, 'naval/decoy_launcher', self.p(x + 0.5, 8, 48.6), 180)
        for x in (-1.75, 2.75):                                   # flat radar panels, front and sides
            put(self.w, 'sensor/radar_phased_array', self.p(x, 9.6, 30.0), 180, size=0.78)
        for x, yaw in ((-4.0, 90), (5.0, 270)):
            put(self.w, 'sensor/radar_phased_array', self.p(x, 9.6, 38.0 if x < 0 else 38.0), yaw, size=0.78)
        weapon(self.w, 'naval/ciws_mount', self.p(0.5, 16, 34.0), 'naval/ciws_barrels', 'barrels', 180, 6)

    def mast(self):
        for y in (16, 17, 18):
            for x in (-1, 0, 1):
                for z in (36, 37, 38):
                    if (x, z) != (0, 37):
                        self.s(x, y, z, 'waxed_exposed_copper_grate')
        for x in range(-2, 3):
            for z in range(35, 40):
                self.s(x, 19, z, 'tuff_brick_slab[type=bottom]')
        for y in (19, 20, 21):
            self.s(0, y, 37, HAZE)
        for x, d in ((-3, 'west'), (3, 'east')):
            self.s(x, 19, 37, f'lightning_rod[facing={d}]')
        self.s(-1, 20, 38, 'lightning_rod[facing=up]')
        self.s(1, 20, 38, 'lightning_rod[facing=up]')
        self.s(0, 22, 37, 'copper_lantern')
        self.s(0, 20, 38, 'end_rod[facing=south]')
        weapon(self.w, 'sensor/radar_base', self.p(0.5, 19.5, 35.9), 'sensor/radar_navigation', 'antenna', 200, size=0.8)
        weapon(self.w, 'sensor/radar_base', self.p(0.5, 12, 43.5), 'sensor/radar_air_search', 'antenna', 215, size=0.95)

    def amidships(self):
        # anti-ship missiles, one pair to each side
        put(self.w, 'naval/ssm_launcher', self.p(0.7, 4, 52.6), 90, size=0.85)
        put(self.w, 'naval/ssm_launcher', self.p(0.3, 4, 55.0), 270, size=0.85)
        # funnel
        self.house(3, 4, 8, 57, 63)
        self.door(0, 4, 57, 'crimson_door', 'north')
        for z in range(58, 63):
            for x in range(-2, 3):
                rim = abs(x) == 2 or z in (58, 62)
                for y in range(8, 13):
                    if rim:
                        self.s(x, y, z, HAZE if y < 11 else BLACK)
                    elif y == 12:
                        self.s(x, y, z, 'soul_campfire[lit=true]')
                    else:
                        self.s(x, y, z, 'air' if y < 11 else BLACK)
        for z in (59, 60, 61):
            self.two(2, 9, z, 'chiseled_tuff_bricks')
        for x in (-1, 0, 1):
            self.s(x, 9, 58, 'chiseled_tuff_bricks')
        self.s(-2, 13, 58, 'lightning_rod[facing=up]')
        for x in (-2, 2):                                         # uptakes from the engines, up into the funnel
            for z in (59, 60, 61):
                for y in range(4, 8):
                    self.s(x, y, z, 'purpur_pillar[axis=y]')
        self.s(0, 7, 58, 'end_rod[facing=down]') if self.g(0, 8, 58) != 'air' else None
        for z in (58, 60, 62):
            self.two(3, 5, z, 'chiseled_tuff_bricks')
        for x, yaw in ((-4.7, 90), (5.7, 270)):
            put(self.w, 'naval/torpedo_tubes_triple', self.p(x, 4, 60.5), yaw + (35 if x < 0 else -35), size=0.85)
        put(self.w, 'naval/rhib', self.p(5.7, 4.9, 47.4), 180, size=0.72)
        self.s(5, 4, 44, 'air')

    def hangar(self):
        self.house(5, 4, 9, 64, 73, floor=PLATE)
        for x in range(-4, 5):                                    # roller door, half up
            for y in range(4, 9):
                self.s(x, y, 73, 'prismarine_bricks' if y >= 7 else 'air')
        for x in range(-5, 6):
            self.s(x, 3, 73, 'honeycomb_block' if abs(x) < 5 else HAZE)
        self.rails(10, -5, 64, 5, 73, gaps=((-4, 64),))
        for y in range(4, 10):                                    # up to the hangar roof
            self.s(-4, y, 63, 'ladder[facing=north]')
        weapon(self.w, 'naval/ciws_mount', self.p(0.5, 10, 71.0), 'naval/ciws_barrels', 'barrels', 0, 6)
        weapon(self.w, 'naval/sam_launcher_mount', self.p(-2.6, 10, 67.2), 'naval/sam_launcher_box', 'launcher', 330, 18)
        weapon(self.w, 'naval/gun_30mm_mount', self.p(3.8, 10, 67.2), 'naval/gun_30mm_barrel', 'barrel', 290, 8)
        self.two(5, 5, 67, 'chiseled_cinnabar')
        self.two(5, 6, 70, 'ochre_froglight')
        self.door(0, 4, 64, 'warped_door', 'north')
        self.f(0, 4, 63, 0, 5, 63, 'air')
        for x, b in ((-4, 'smithing_table'), (-3, 'smithing_table'), (4, 'waxed_copper_chest[facing=west]')):
            self.s(x, 4, 65, b)
        self.s(4, 4, 66, 'fletching_table')
        self.s(4, 5, 66, 'fletching_table')
        self.s(4, 4, 67, 'lime_candle[candles=4]')
        self.s(-4, 4, 67, 'yellow_candle[candles=3]')
        self.s(-4, 4, 69, 'red_candle[candles=2]')
        for z in (66, 69, 72):
            self.s(0, 8, z, 'end_rod[facing=down]') if self.g(0, 9, z) != 'air' else None
        put(self.w, 'munition/drone_recon', self.p(0.5, 5.2, 68.5), 0, size=0.7)

    def flight_deck(self):
        for (x, z) in self.deck:
            if z >= 74 and (x, z) not in self.edge:
                self.s(x, 3, z, FLIGHT)
        line, corner = 'light_gray_glazed_terracotta', 'cyan_glazed_terracotta'
        for z in range(74, 90):
            if not 78 <= z <= 86:
                self.s(0, 3, z, f'{line}[facing=south]')
        for k in range(-3, 4):
            for z in (78, 86):
                self.s(k, 3, z, f'{line}[facing=east]')
            for x in (-4, 4):
                self.s(x, 3, 82 + k, f'{line}[facing=south]')
        for (x, z, d) in ((-4, 78, 'south'), (4, 78, 'west'), (4, 86, 'north'), (-4, 86, 'east')):
            self.s(x, 3, z, f'{corner}[facing={d}]')
        self.s(0, 3, 82, 'lime_glazed_terracotta[facing=south]')
        for (x, z) in ((-2, 80), (2, 80), (-2, 84), (2, 84)):
            self.s(x, 3, z, 'brown_glazed_terracotta[facing=south]')
        for (x, z) in ((-5, 76), (5, 76), (-4, 89), (4, 89)):
            if (x, z) in self.deck:
                self.s(x, 3, z, 'verdant_froglight')
        for z in range(75, 90):                                   # safety nets folded out over the side
            h = _half(z, 3)
            self.two(h + 1, 3, z, 'warped_trapdoor[facing=west,half=top,open=false]')
        for x in range(-_half(90, 3), _half(90, 3) + 1):
            self.s(x, 3, 91, 'warped_trapdoor[facing=south,half=top,open=false]') if abs(x) != 0 else None
        self.s(0, 4, 90, 'waxed_exposed_lightning_rod[facing=up]')
        self.helicopter(0, 4, 81)
        person(self.w, 'deck_yellow_1', *self.p(-3.5, 4, 76.5), 0)
        person(self.w, 'deck_green_3', *self.p(4.4, 4, 79.5), 60)
        person(self.w, 'deck_purple_4', *self.p(-3.8, 4, 87.5), 200)

    def helicopter(self, x, y, z):
        """A small ship's helicopter, nose to the bow."""
        body, glass = 'polished_diorite', 'brown_stained_glass'
        for dx in (-1, 0, 1):
            self.s(x + dx, y + 1, z - 2, f'{body}_stairs[facing=south,half=top]' if dx else f'{body}_slab[type=top]')
            self.s(x + dx, y + 2, z - 2, glass if dx == 0 else f'{body}_stairs[facing=south,half=bottom]')
            for dz in (-1, 0, 1):
                self.s(x + dx, y + 1, z + dz, body)
                self.s(x + dx, y + 2, z + dz, 'air' if dx == 0 else glass if dz == -1 else body)
                self.s(x + dx, y + 3, z + dz, body if dx == 0 else f'{body}_stairs[facing={"east" if dx < 0 else "west"},half=bottom]')
        self.s(x, y + 3, z - 2, f'{body}_stairs[facing=south,half=bottom]')
        self.s(x - 1, y + 2, z, 'gray_glazed_terracotta[facing=south]')
        self.s(x + 1, y + 2, z, 'gray_glazed_terracotta[facing=south]')
        self.s(x, y + 2, z + 1, body)
        for dz in range(2, 6):                                    # tail boom and fin
            self.s(x, y + 2, z + dz, body if dz < 3 else f'{body}_slab[type=top]' if dz < 5 else body)
        self.s(x, y + 1, z + 2, f'{body}_stairs[facing=north,half=top]')
        self.s(x, y + 3, z + 2, f'{body}_stairs[facing=north,half=bottom]')
        self.s(x, y + 3, z + 5, f'{body}_stairs[facing=south,half=bottom]')
        self.s(x - 1, y + 2, z + 5, f'{body}_slab[type=top]')
        self.s(x + 1, y + 2, z + 5, f'{body}_slab[type=top]')
        self.s(x, y + 4, z, 'polished_tuff_slab[type=bottom]')
        for dx, dz in ((-1, -1), (1, -1), (0, 2)):
            if dz < 2:
                self.s(x + dx, y, z + dz, 'cherry_button[face=ceiling,facing=north]')
        self.s(x, y + 0, z + 1, 'cherry_button[face=ceiling,facing=north]')
        put(self.w, 'aircraft/main_rotor', self.p(x + 0.5, y + 4.75, z + 0.5), 20, size=0.62)
        put(self.w, 'aircraft/tail_rotor', self.p(x + 1.15, y + 3.2, z + 5.6), 0, size=0.75)
        put(self.w, 'sensor/camera_turret', self.p(x + 0.5, y + 1.5, z - 1.6), 180, size=0.8)
        for sx, yaw in ((-1.45, 180), (2.45, 180)):
            put(self.w, 'munition/torpedo_light', self.p(x + sx, y + 1.15, z + 0.7), yaw, size=0.75)

    def finish_deck(self):
        """Guard rails round the main deck, and small gear."""
        for (x, z) in self.edge:
            if 11 <= z <= 63 and self.g(x, 4, z) == 'air':
                self.s(x, 4, z, 'copper_bars')
        for z in (30, 50, 62):
            self.two(6, 4, z, 'mangrove_button[face=floor,facing=north]')
        person(self.w, 'sailor_1', *self.p(-1.5, 4, 14.5), 200)
        person(self.w, 'gunner_3', *self.p(-4.6, 4, 28.5), 180)
        person(self.w, 'officer_2', *self.p(-4.4, 12, 36.6), 90)

    # ---------------------------------------------------------------- below and inside
    def lights(self, y, cells, kind='ochre_froglight'):
        for x, z in cells:
            self.s(x, y, z, kind)

    def bridge(self):
        y = 12
        for x, b in ((-3, 'loom[facing=south]'), (-2, 'target'), (-1, 'lectern[facing=south]'), (0, 'brewing_stand'), (1, 'target'), (2, 'loom[facing=south]'), (3, 'jukebox')):
            self.s(x, y, 33, b)
        self.s(0, y, 34, 'lodestone')
        for x in (-2, 2):
            self.s(x, y, 36, 'polished_blackstone_brick_stairs[facing=south,half=bottom]')
        self.s(3, y, 39, 'cartography_table')
        self.s(2, y, 39, 'cartography_table')
        self.s(3, y + 2, 39, 'end_rod[facing=down]')
        self.s(-1, y + 1, 39, 'jungle_button[face=wall,facing=north]')
        self.s(1, y + 1, 39, 'warped_button[face=wall,facing=north]')
        self.lights(14, ((-2, 35), (2, 35), (0, 38)), 'waxed_exposed_copper_lantern[hanging=true]')
        person(self.w, 'sailor_2', *self.p(0.5, 12, 35.6), 180)

    def ladder(self):
        """One ladder from the lower deck to the bridge, on the port side."""
        for y in range(0, 12):
            self.s(-4, y, 39, HAZE if y >= 4 else WHITE)
            self.s(-3, y, 39, 'ladder[facing=east]')
        for y in (0, 1, 2):
            for x in (-5, -4):
                self.s(x, y, 39, WHITE)

    def operations(self):
        """First level: the operations room forward, ladder lobby, then the mess."""
        for z, dz in ((37, 0), (42, 0)):
            for x in range(-3, 4):
                for y in (4, 5, 6):
                    self.s(x, y, z, INNER)
            self.door(0, 4, z, 'warped_door', 'south')
        for x, b in ((-3, 'loom[facing=south]'), (-2, 'target'), (-1, 'loom[facing=south]'), (0, 'target'), (1, 'loom[facing=south]'), (2, 'target'), (3, 'loom[facing=south]')):
            self.s(x, 4, 30, b)
        for z, b in ((31, 'target'), (35, 'dried_kelp_block'), (36, 'chiseled_nether_bricks')):
            self.s(-3, 4, z, b)
            self.s(3, 4, z, b)
        for z in (35, 36):
            self.s(-3, 5, z, 'chiseled_nether_bricks')
            self.s(3, 5, z, 'dried_kelp_block')
        self.s(0, 4, 33, 'cartography_table')
        self.s(-1, 4, 33, 'lectern[facing=west]')
        self.s(1, 4, 33, 'lectern[facing=east]')
        for x in (-2, 0, 2):
            self.s(x, 4, 31, 'polished_blackstone_brick_stairs[facing=south,half=bottom]')
        self.lights(6, ((-2, 32), (2, 32), (0, 35)), 'waxed_exposed_copper_lantern[hanging=true]')
        self.lights(6, ((0, 40), (-2, 45), (2, 45), (0, 48)), 'end_rod[facing=down]')
        person(self.w, 'officer_4', *self.p(1.5, 4, 34.8), 160)
        # mess: benches, tables, galley
        for z in (44, 45):
            for x in (-2, 2):
                self.s(x, 4, z, 'mangrove_slab[type=top]')
            self.s(-1, 4, z, 'mangrove_stairs[facing=east,half=bottom]')
            self.s(1, 4, z, 'mangrove_stairs[facing=west,half=bottom]')
        self.s(-2, 5, 45, 'white_candle[candles=3]')
        self.s(2, 5, 45, 'white_candle[candles=2]')
        for z, b in ((47, 'quartz_bricks'), (48, 'cauldron'), (49, 'quartz_bricks')):
            self.s(-3, 4, z, b)
            self.s(3, 4, z, b if b != 'cauldron' else 'quartz_bricks')
        self.s(3, 5, 48, 'white_candle[candles=4]')
        self.s(-3, 6, 48, 'end_rod[facing=down]')

    def cabins(self):
        """Second level: officers' cabins either side of a passage, radio room aft."""
        for z in range(31, 46):
            for x in (-1, 1):
                for y in (8, 9, 10):
                    if z <= 38:
                        self.s(x, y, z, INNER)
        for z in (34, 38):
            for x in range(-3, 4):
                if x != 0:
                    for y in (8, 9, 10):
                        self.s(x, y, z, INNER)
        for z in (32, 36):
            self.door(-1, 8, z, 'warped_door', 'east')
            self.door(1, 8, z, 'warped_door', 'west', 'right')
        for z0 in (31, 35):
            for x, d in ((-3, 'west'), (3, 'east')):
                self.w.bed(self.at[0] + x, self.at[1] + 8, self.at[2] + z0 + 1, 'gray_bed', 'north')
                self.s(x, 8, z0 + 2, 'waxed_copper_chest[facing=north]')
                self.s(x, 10, z0 + 1, 'end_rod[facing=down]')
        self.s(-3, 8, 38, INNER)
        for x, b in ((1, 'jukebox'), (2, 'jukebox'), (3, 'loom[facing=north]')):
            self.s(x, 8, 45, b)
            self.s(x, 9, 45, 'dried_kelp_block')
        self.s(2, 8, 43, 'polished_blackstone_brick_stairs[facing=north,half=bottom]')
        self.s(-3, 8, 44, 'cartography_table')
        self.lights(10, ((0, 33), (0, 37)), 'end_rod[facing=down]')
        self.s(0, 11, 42, DECK)
        self.s(0, 10, 42, 'end_rod[facing=down]')
        person(self.w, 'sailor_4', *self.p(2.5, 8.0, 44.2), 0)

    def lower_deck(self):
        """Crew berths forward, stores amidships, and the way to the engine room."""
        for z in (15, 28, 37, 44):
            for x in range(-5, 6):
                for y in (0, 1, 2):
                    if (x, y, z) in self.inside and self.g(x, y, z) == 'air':
                        self.s(x, y, z, INNER)
            self.door(0, 0, z, 'warped_door', 'south')
        for z in (17, 20, 23, 26):                                # bunks, two high, heads to the hull
            for x, d in ((-2, 'west'), (2, 'east')):
                if abs(x) + 1 < _half(z, 0) and abs(x) + 1 < _half(z, 1):
                    for y in (0, 1):
                        self.w.bed(self.at[0] + x, self.at[1] + y, self.at[2] + z, 'gray_bed', d)
                if abs(x) + 1 < _half(z + 1, 0):
                    self.s(x + (1 if x > 0 else -1), 0, z + 1, f'waxed_copper_chest[facing={"east" if x < 0 else "west"}]')
        for z in (18, 22, 26, 31, 35, 40):
            self.s(0, 2, z, 'end_rod[facing=down]')
        for z in (30, 32, 34):
            for x in (-4, 4):
                self.s(x, 0, z, 'fletching_table')
                self.s(x, 1, z, 'fletching_table') if z != 32 else None
            self.s(-3, 0, z, 'yellow_candle[candles=4]')
            self.s(3, 0, z, 'green_candle[candles=4]')
        self.s(4, 0, 36, 'red_shulker_box')
        self.s(4, 0, 35, 'blue_shulker_box')
        self.s(-4, 0, 36, 'cyan_shulker_box')

    def engine_room(self):
        """Two decks high: turbines, diesels, pipework, and a catwalk round the top."""
        z0, z1 = 45, 65
        for z in range(z0, z1 + 1):
            for x in range(-5, 6):
                for y in range(-4, 3):
                    if (x, y, z) in self.inside and abs(x) < _half(z, y):
                        self.s(x, y, z, 'air')
        for z in (z0 - 1, z1 + 1):
            for x in range(-6, 7):
                for y in range(-6, 3):
                    if (x, y, z) in self.inside and abs(x) < _half(z, y) and not (z == z0 - 1 and y >= 0):
                        self.s(x, y, z, HAZE)
        for x in (-2, 2):                                         # two turbines with their shafts
            for z in (50, 51):
                self.s(x, -4, z, 'dropper[facing=north]')
                self.s(x, -3, z, 'dropper[facing=north]') if z == 51 else self.s(x, -3, z, 'chiseled_tuff')
            for z in range(52, 66):
                self.s(x, -4, z, 'polished_tuff_slab[type=bottom]' if z % 4 else 'tuff_bricks')
            self.s(x, -4, 54, 'smoker[facing=north]')
            self.s(x, -4, 55, 'smoker[facing=north]')
        for z in range(47, 65):
            for x in (-4, 4):
                if z % 3 == 0:
                    self.s(x, -4, z, 'chiseled_nether_bricks' if z % 2 else 'dried_kelp_block')
                elif z % 3 == 1:
                    self.s(x, -4, z, 'purpur_pillar[axis=y]')
                    self.s(x, -3, z, 'purpur_pillar[axis=y]')
        for z in (49, 53, 57, 61):
            self.s(-3, -4, z, 'acacia_button[face=floor,facing=east]')
            self.s(3, -4, z, 'pale_oak_button[face=floor,facing=west]')
        for z in range(z0, z1 + 1):                               # catwalk
            for x in (-5, -4, 4, 5):
                self.s(x, -1, z, 'waxed_oxidized_copper_grate')
            for x in (-3, 3):
                self.s(x, 0, z, 'copper_bars')
        for x in range(-3, 4):
            self.s(x, -1, z0, 'waxed_oxidized_copper_grate')
            self.s(x, 0, z0 + 1, 'copper_bars') if abs(x) < 4 and x != 0 else None
            self.s(x, 0, z0, 'air')
        self.s(-3, 0, z0, 'air')
        self.s(3, 0, z0, 'air')
        for x in (-3, 3):
            self.s(x, 0, z0, 'air')
        for y in range(-4, 0):                                    # ladder down
            self.s(0, y, z0, 'ladder[facing=south]')
        self.s(0, 0, z0 + 1, 'copper_bars')
        for z in (48, 53, 58, 63):
            self.s(0, 3, z, DECK)
            self.s(0, 2, z, 'copper_lantern[hanging=true]')
        self.s(-4, 1, 64, 'purpur_pillar[axis=y]')
        # steering gear, aft of the engine room, reached from the catwalk
        for x in (-4, 4):
            for y in (0, 1):
                self.s(x, y, 66, 'air')
            self.door(x, 0, 66, 'crimson_door', 'south')
        for x in (-3, 3):
            self.s(x, 0, 86, 'crafter[orientation=up_north]')
            self.s(x, 0, 87, 'chiseled_tuff')
            self.s(x, 0, 85, 'purpur_pillar[axis=z]')
            self.s(x, 0, 84, 'purpur_pillar[axis=z]')
        for x in range(-2, 3):
            self.s(x, 0, 86, 'purpur_pillar[axis=x]')
        self.s(0, 0, 82, 'lectern[facing=north]')
        for z in (70, 72, 74):
            self.s(-1, 0, z, 'fletching_table')
            self.s(0, 0, z, 'barrel[facing=up]')
            self.s(1, 0, z, 'fletching_table')
        self.s(0, 1, 72, 'fletching_table')
        for z in (68, 76):
            self.s(-1, 0, z, 'light_blue_candle[candles=4]')
            self.s(1, 0, z, 'light_blue_candle[candles=3]')
        for z in (68, 74, 80, 85):
            self.s(0, 2, z, 'copper_lantern[hanging=true]')
        person(self.w, 'engineer_2', *self.p(1.6, 0, 82.6), 90)
        person(self.w, 'engineer_1', *self.p(0.5, -4, 52.5), 60)
        person(self.w, 'engineer_4', *self.p(-3.6, 0, 60.5), 270)

    def build(self):
        self.hull()
        self.forecastle()
        self.deckhouses()
        self.mast()
        self.amidships()
        self.hangar()
        self.flight_deck()
        self.finish_deck()
        self.engine_room()
        self.lower_deck()
        self.operations()
        self.cabins()
        self.bridge()
        self.ladder()


