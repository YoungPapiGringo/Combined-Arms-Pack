"""Builds the showcase world: python3 showcase/make_world.py <folder to write> [--pictures <folder>]

A superflat for Minecraft 26.3 with every block and model of the pack on labelled stands sorted by use, an example frigate,
two tanks and two planes, 38 buildings to copy, outlines of plot sizes, and open land and water to build on.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(os.path.dirname(HERE), 'tools')]
import catalogue  # noqa: E402
import datapack  # noqa: E402
import gallery  # noqa: E402
import park  # noqa: E402
import templates  # noqa: E402
import vehicles  # noqa: E402
import view  # noqa: E402
import walk  # noqa: E402
import world as wd  # noqa: E402
from ship import Ship  # noqa: E402

NAME = 'Combined Arms Showcase'
ASPHALT, CONCRETE, WHITE, YELLOW = 'waxed_exposed_chiseled_copper', 'polished_granite', 'quartz_bricks', 'honeycomb_block'
BASIN = (-112, 20, -20, 192)                      # west, north, east, south (water)
SHIP = (-28, 0, 40)
EDGE = -12                                         # the galleries end here, on the road that runs past them
BLOCKS = (('ship_blocks', 'Blocks for ships, aircraft and tanks', -60, 60, catalogue.SHIP_BLOCKS), ('base_blocks', 'Blocks for bases, ports and airfields', -204, -72, catalogue.BASE_BLOCKS))
MODELS = (('ship_weapons', 'Ship weapons', 80, 170, catalogue.SHIPS), ('aircraft', 'Aircraft weapons, gear and hangars', 186, 276, catalogue.AIRCRAFT), ('tanks_and_bases', 'Tank weapons, base weapons and radars', 292, 382, catalogue.GROUND),
          ('ship_gear', 'Ship radars, submarines, deck gear and medical', 398, 488, catalogue.GEAR), ('base_and_cargo', 'Base, airfield, office, cargo and port', 504, 594, catalogue.BASES))
PLOTS = (('SHIP1', 15, 61, 5), ('SHIP2', 13, 91, 7), ('SHIP3', 19, 141, 7), ('SHIP4', 27, 161, 9), ('SHIP5', 37, 221, 11))


def spawn_area(w):
    w.fill(-6, -1, -6, 6, -1, 6, ASPHALT)
    for x, z in ((-6, -6), (6, -6), (-6, 6), (6, 6)):
        w.set(x, 0, z, 'polished_tuff_wall')
        w.set(x, 1, z, 'copper_lantern[hanging=false]')
    w.text(0.5, 4.6, -5.5, 'Combined Arms', 0, 3.5)
    w.text(0.5, 3.6, -5.5, 'Click a sign to go straight there.\nBlocks are straight ahead and to the left. Weapons and gear are along the road to the right.\nBehind you: frigate, tanks, planes, then buildings, runways and docks.', 0, 1.1, width=500)
    w.text(-14.5, 5.0, 14.5, 'Frigate and harbour', 135, 3)
    w.text(20.5, 5.0, 14.5, 'Tanks, planes and runway', 180, 3)
    w.text(-24.5, 4.6, -7.5, 'Blocks for bases, ports and airfields', -70, 2, width=400)
    w.text(12.5, 4.6, 26.5, 'Buildings, runways and docks: down this road', 180, 2, width=600)
    w.text(-22.5, 4.2, 9.5, 'Open land and plot sizes: keep going west', 90, 1.6, width=500)
    tips = (('If blocks look', 'vanilla, turn on', 'the Combined', 'Arms pack'), ('Middle-click any', 'block to copy it', 'to your hotbar', ''),
            ('Place a weapon:', '/function', 'weapon:', '(then press Tab)'), ('Take the nearest', 'one away:', '/function', 'ca:remove'),
            ('Helms and engines', 'here are scenery.', 'The plugin makes', 'the working ones'))
    for i, lines in enumerate(tips):
        x = -4 + i * 2
        w.set(x, 0, -6, 'polished_tuff')
        w.set(x, 1, -6, 'polished_tuff_slab[type=bottom]')
        w.sign(x, 0, -5, 'south', [(line, 'dark_blue' if line.startswith(('/', 'weapon:', 'ca:')) else 'black') for line in lines], True)
    # roads
    w.fill(-2, -1, -13, 2, -1, -7, ASPHALT)
    w.fill(-2, -1, 7, 2, -1, 17, ASPHALT)
    w.fill(-13, -1, 13, 150, -1, 17, ASPHALT)
    w.fill(3, -1, -11, 76, -1, -9, ASPHALT)
    w.fill(76, -1, -11, 594, -1, -9, ASPHALT)
    w.fill(-204, -1, -11, -7, -1, -9, ASPHALT)


def harbour(w):
    x0, z0, x1, z1 = BASIN
    w.fill(x0 - 1, -14, z0 - 1, x1 + 1, -14, z1 + 1, CONCRETE)
    w.fill(x0, -13, z0, x1, -2, z1, 'water')
    w.fill(x0, -1, z0, x1, -1, z1, 'air')
    for a, b, c, d in ((x0 - 1, z0 - 1, x1 + 1, z0 - 1), (x0 - 1, z1 + 1, x1 + 1, z1 + 1), (x0 - 1, z0, x0 - 1, z1), (x1 + 1, z0, x1 + 1, z1)):
        w.fill(a, -13, b, c, -1, d, CONCRETE)
    for z in range(z0 + 10, z1, 20):                                 # ways out of the water
        for x, d in ((x0, 'east'), (x1, 'west')):
            for y in range(-5, 0):
                w.set(x, y, z, f'ladder[facing={d}]' if y == -1 else f'ladder[facing={d},waterlogged=true]')
    # the quay
    w.fill(x1 + 1, -1, z0 - 2, x1 + 10, -1, z1 + 1, CONCRETE)
    w.fill(x1 + 1, -1, z0, x1 + 1, -1, z1, YELLOW)
    for z in range(z0 + 5, z1, 12):
        w.set(x1 + 2, 0, z, 'flower_pot')
    for z in range(z0 + 8, z1, 24):
        w.fill(x1 + 8, 0, z, x1 + 8, 4, z, 'polished_tuff_wall')
        w.set(x1 + 8, 5, z, 'polished_tuff')
        w.set(x1 + 7, 5, z, 'polished_tuff_slab[type=top]')
        w.set(x1 + 7, 4, z, 'copper_lantern[hanging=true]')
    # containers
    for (x, z, y), colour in zip(((-14, 142, 0), (-14, 151, 0), (-14, 142, 3), (-14, 163, 0)), ('waxed_copper_block', 'waxed_exposed_copper', 'waxed_weathered_copper', 'waxed_oxidized_copper')):
        w.fill(x, y, z, x + 2, y + 2, z + 7, colour)
        w.fill(x, y, z, x + 2, y + 2, z, 'waxed_chiseled_copper')
        w.fill(x + 1, y, z + 1, x + 1, y + 1, z + 6, 'air')
    w.fill(-13, 6, 143, -13, 6, 148, 'waxed_oxidized_chiseled_copper')
    for x, z, b in ((-15, 171, 'barrel[facing=up]'), (-15, 172, 'barrel[facing=up]'), (-14, 173, 'fletching_table'), (-15, 173, 'fletching_table'), (-15, 174, 'orange_candle[candles=1]'), (-12, 174, 'orange_candle[candles=1]')):
        w.set(x, 0, z, b)
    gallery.weapon(w, 'naval/crane_mount', (-14.5, 0, 137.5), 'naval/crane_jib', 'jib', 90, 35, 1.4)


def frigate(w):
    ship = Ship(w, SHIP)
    ship.build()
    # gangway from the quay: four steps up to the main deck
    zs = [SHIP[2] + 53, SHIP[2] + 54]
    for z in zs:
        for i in range(4):
            w.set(BASIN[2] + 3 - i, i, z, 'polished_tuff_stairs[facing=west,half=bottom]')
            if i:
                w.set(BASIN[2] + 3 - i, i - 1, z, 'polished_tuff_stairs[facing=east,half=top]')
        w.set(BASIN[2] - 1, 3, z, 'polished_tuff_slab[type=top]')
        w.set(SHIP[0] + 6, 4, z, 'air')
    x = BASIN[2] + 5
    w.set(x, 0, SHIP[2] + 52, 'polished_tuff')
    w.sign(x + 1, 0, SHIP[2] + 52, 'east', [('Example frigate', 'black'), ('13 x 91 blocks', 'black'), ('7 below water', 'black'), ('Come aboard!', 'dark_blue')], True)
    w.text(BASIN[2] + 6.5, 4.5, SHIP[2] + 55.5, 'Frigate 72', -90, 3)
    gallery.person(w, 'sailor_3', BASIN[2] + 3.5, 0, SHIP[2] + 55.7, 250)
    return ship


def airfield(w):
    w.fill(28, -1, 18, 150, -1, 60, ASPHALT)
    w.fill(28, -1, 66, 210, -1, 84, ASPHALT)                          # runway
    w.fill(70, -1, 61, 78, -1, 65, ASPHALT)
    w.fill(140, -1, 61, 148, -1, 65, ASPHALT)
    for x in range(48, 192):
        if x % 10 < 6:
            w.set(x, -1, 75, WHITE)
    for x in range(28, 211):
        for z in (67, 83):
            w.set(x, -1, z, WHITE)
    for z in range(69, 82, 2):
        for x in (32, 202):
            w.fill(x, -1, z, x + 6, -1, z, WHITE)
    for x in range(28, 211, 13):
        for z in (65, 85):
            if w.get(x, -1, z) != ASPHALT:
                w.set(x, -1, z, 'sea_lantern' if 'sea_lantern' in names() else 'ochre_froglight')
    for z in range(61, 66):
        for x in (74, 144):
            w.set(x, -1, z, 'orange_glazed_terracotta[facing=south]')
    spots = ((40, 32, vehicles.modern_tank, 'Modern tank', 9, 13), (56, 32, vehicles.ww2_tank, 'WW2 tank', 9, 12),
             (84, 36, vehicles.jet, 'Twin-engine jet', 19, 23), (112, 34, vehicles.ww2_fighter, 'WW2 fighter', 17, 15))
    for x, z, make, name, wide, long in spots:
        a, b = wide // 2, long // 2
        for xx in range(x - a, x + a + 1):
            for zz in (z - b, z + b):
                w.set(xx, -1, zz, WHITE)
        for zz in range(z - b, z + b + 1):
            for xx in (x - a, x + a):
                w.set(xx, -1, zz, WHITE)
        make(w, (x, 0, z))
        w.text(x + 0.5, 6.5, z - b - 1, name, 180, 2.5)
    for x, z in ((68, 24), (68, 44), (98, 24), (98, 46), (126, 24), (126, 46)):
        w.set(x, 0, z, 'orange_candle[candles=1]')
    w.fill(128, 0, 50, 131, 1, 53, 'fletching_table')
    w.fill(134, 0, 50, 136, 0, 52, 'barrel[facing=up]')
    gallery.put(w, 'munition/bomb_heavy', (124.0, 0.95, 51.5), 180)
    w.text(118.5, 5, 60, 'Free apron: park yours here', 180, 2)


def names():
    import generate
    return {ids[0] for ids, *_ in generate.SINGLES}


def size_guides(w):
    """Outlines of the ship plot sizes that were recommended for the Buildyard."""
    x = -140
    w.text(-128.5, 6, 22.5, 'Ship plot sizes (recommended, not final)', -90, 3, width=500)
    for name, wide, long, deep in PLOTS:
        x0 = x - wide - 1
        for zz in range(24, 24 + long + 2):
            w.set(x0, -1, zz, WHITE)
            w.set(x, -1, zz, WHITE)
        for xx in range(x0, x + 1):
            w.set(xx, -1, 24, WHITE)
            w.set(xx, -1, 24 + long + 1, WHITE)
        mid = (x0 + x) // 2
        for zz in range(26, 24 + long, 6):                            # centre line
            w.set(mid, -1, zz, YELLOW)
        w.sign(mid, 0, 23, 'north', [(name, 'black'), (f'{wide} wide', 'black'), (f'{long} long', 'black'), (f'{deep} below water', 'dark_blue')], False)
        w.text(mid + 0.5, 4, 23, name, 180, 2.5)
        x = x0 - 9


def build():
    registry = view.registry()
    w = wd.World(registry, lambda s: view.is_cube(s, registry))
    missing = gallery.covered(catalogue.SHIP_BLOCKS + catalogue.BASE_BLOCKS)
    assert not missing, f'blocks without a stand: {missing}'
    w.plans = templates.drawn(w)
    places, w.sections = [], {}
    for columns, draw in ((BLOCKS, gallery.block_section), (MODELS, gallery.model_section)):
        for slug, title, x0, x1, sections in columns:
            w.sections[slug] = gallery.column(w, x0, x1, EDGE, title, sections, draw)
            places.append((slug, title, (x0 + x1) // 2, -8, 180))
    spawn_area(w)
    harbour(w)
    ship = frigate(w)
    airfield(w)
    size_guides(w)
    places += [('frigate', 'Example frigate', BASIN[2] + 8, SHIP[2] + 56, 90), ('tanks_and_planes', 'Tanks and planes', 76, 16, 0)]
    places += park.draw(w, w.plans) + park.plots(w)
    w.places = places + [('spawn', 'Spawn', 0, 3, 180)]
    park.directory(w, places)
    for e in w.entities:
        if templates.MARK not in e['Tags']:
            e['Tags'] = ['ca_show', templates.MARK]
    w.connect()
    return w, ship


def write(w, folder):
    shutil.rmtree(folder, ignore_errors=True)
    os.makedirs(folder)
    chunks = w.save(folder, NAME, (0, 0, 2), 180.0)
    made = datapack.build(os.path.join(folder, 'datapacks', 'combined-arms-models'), w.plans, w.places)
    return chunks, {k: len(v) for k, v in made.items() if k != 'pieces'}


ROOMS = {'bow': (0, 4, 10), 'operations room': (1, 4, 32), 'mess': (0, 4, 46), 'cabin': (-2, 8, 32), 'radio room': (1, 8, 43), 'bridge': (1, 12, 36), 'port wing': (-5, 12, 35),
         'mast deck': (2, 16, 33), 'berths': (0, 0, 20), 'stores': (0, 0, 32), 'engine room': (0, -4, 55), 'steering gear': (0, 0, 79), 'hangar': (1, 4, 70), 'hangar roof': (2, 10, 69), 'flight deck': (3, 4, 80)}


def check(w):
    """Every room of the ship can be reached on foot from the quay."""
    x, y, z = SHIP
    got = walk.walk(w, (BASIN[2] + 6, 0, z + 50), (x - 9, y - 8, z - 2, BASIN[2] + 9, y + 24, z + 95))
    missed = [n for n, p in ROOMS.items() if (p[0] + x, p[1] + y, p[2] + z) not in got]
    assert not missed, missed


if __name__ == '__main__':
    built, _ = build()
    check(built)
    print(write(built, sys.argv[1]), len(built.blocks), 'blocks', len(built.entities), 'entities')
