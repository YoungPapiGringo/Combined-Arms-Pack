"""The real place behind every design that has one: (place, what it measures, what fits in the copy, where to read about it).
FITS holds what fits in the designs that are our own."""
from classes import HANGARS, TANK_BAY, TANK_HALLS, air_plot, plot

W = 'https://en.wikipedia.org/wiki/'


def said(name):
    """'Destroyer, WW2' as people say it: WW2 destroyer."""
    what, _, era = name.partition(', ')
    return f'{era[0].upper()}{era[1:]} {what.lower()}' if era else name


def _ship(*names):
    return ', '.join(f'{said(n)} plot {plot(n)[0]} x {plot(n)[1]}' for n in names)


def _air(*names):
    return ', '.join(f'{said(n)} space {air_plot(n)[0]} x {air_plot(n)[1]}' for n in names)


def _hangar(name, more=''):
    w, l = HANGARS[name]
    return f'{name} plot {w} x {l}{more}'


def _tanks(n, hall=None):
    size = f'tank bay {TANK_BAY[0]} x {TANK_BAY[1]}, {n} of them'
    return f'{hall} hall {TANK_HALLS[hall][0]} x {TANK_HALLS[hall][1]}. {size}' if hall else size


REAL = {
    'rock_dock': ('the Polhem dock, Karlskrona, Sweden (1724)', 'cut by hand into solid rock', _ship('Corvette'), W + 'Polhem_dry_dock'),
    'glass_dock_hall': ('Meyer Werft dock hall 2, Papenburg, Germany', 'hall 504 x 125 m and 75 m high', _ship('Destroyer, modern'), W + 'Meyer_Werft'),
    'canopy_dock': ('the dock where the Yamato was built, Kure, Japan (1937)', 'a roof over one end kept the ship secret', _ship('Battleship'), W + 'Japanese_battleship_Yamato'),
    'stepped_dock': ('Dry Dock One, Norfolk, Virginia (1834)', '97 x 12 m, stepped granite', _ship('Frigate'), W + 'Drydock_Number_One,_Norfolk_Naval_Shipyard'),
    'goliath_dock': ('Harland & Wolff building dock, Belfast', '556 x 93 m, cranes 96 and 106 m high', _ship('Amphibious ship'), W + 'Harland_%26_Wolff'),
    'carrier_dock': ('Dry Dock 12, Newport News, Virginia', '662 x 76 m, crane 71 m high', _ship('Aircraft carrier'), W + 'Newport_News_Shipbuilding'),
    'sectional_dock': ('USS Artisan (ABSD-1), 1943', '283 m long, ten sections joined at sea', _ship('Battleship'), W + 'USS_Artisan_(ABSD-1)'),
    'covered_dock': ('Trident Refit Facility, Kings Bay, Georgia', 'basin 213 x 30 m and 20 m deep, hall 40 m high', _ship('Frigate', 'Submarine, modern'), 'https://www.globalsecurity.org/wmd/facility/kings_bay_trf.htm'),
    'lattice_hangar': ('Nervi’s hangar, Orvieto, Italy (1935)', '45 m wide and 112 m long, crossing concrete ribs', _hangar('HANGAR1'), W + 'Pier_Luigi_Nervi'),
    'type_c_hangar': ('RAF Type C hangar (1934)', '91 x 46 m and 11 m high', _hangar('HANGAR1', ', half the length of the real one'), W + 'Type-C_hangar'),
    'bellman_hangar': ('Bellman hangar (1936)', '53 x 29 m and 7.6 m high: real size here', _air('Medium bomber, WW2') + ', twice', W + 'Bellman_hangar'),
    'blister_pen': ('RAF fighter pens with blister hangars (1940)', 'arches 20 m wide and 14 m long: real size here', _air('Fighter, WW2') + ', twice', W + 'Blister_hangar'),
    'seaplane_hangar': ('Seaplane hangars, Tallinn, Estonia (1917)', '116 x 36 m under three concrete domes: real size here', _air('Heavy bomber, WW2') + ', three times', 'https://koko.ee/projects/old-new/seaplane-harbour'),
    'patrol_hangar': ('Hangar 511, NAS Jacksonville, Florida (2009)', 'six P-8s or eight P-3s under box trusses', _hangar('HANGAR2') + '. ' + _air('Heavy transport'), 'https://www.aisc.org/globalassets/modern-steel/archives/2009/08/2009v08_hangar_life.pdf'),
    'airship_hangar': ('Hangar One, Moffett Field, California (1933)', '345 x 94 m and 60 m high', _hangar('HANGAR3', ', two end to end') + '. ' + _air('Strategic bomber') + ', twice', W + 'Hangar_One_(Mountain_View,_California)'),
    'bomber_shelter': ('B-2 Shelter System, Diego Garcia', '76 x 38 m and 17 m high: real size here', _air('Jet fighter') + ', three abreast, or a flying-wing bomber', 'https://www.globalsecurity.org/military/systems/aircraft/systems/xldahs.htm'),
    'alert_hangar': ('Fighter alert hangars of the US Air Defense Command (1950s)', 'four or eight pockets, crew in the middle', _air('Jet fighter') + ', four times', 'https://core.tdar.org/document/470151/inventory-of-cold-war-properties-at-andrews-air-force-base-camp-springs-maryland'),
    'concrete_battleship': ('Fort Drum, Manila Bay (1918)', '107 x 44 m, four 14-inch guns: real size here', 'a point to capture at sea', W + 'Fort_Drum_(Philippines)'),
    'radome_station': ('RAF Fylingdales, England (1963)', 'three balls 40 m across: real size here', 'a radar station', W + 'RAF_Fylingdales'),
    'pentagon_hq': ('The Pentagon, Virginia (1943)', '281 m a side, five floors, five rings', 'the main spawn or a headquarters', W + 'The_Pentagon'),
    'ship_memorial': ('USS Arizona Memorial, Pearl Harbor (1962)', '56 m long over the wreck: real size here', 'a memorial or a harbour spawn', W + 'USS_Arizona_Memorial'),
    'belfast_hangar': ('the double hangar at Duxford, England (1917)', 'two spans of 30 m, 52 m long: real size here', _air('Medium bomber, WW2') + ', four times', 'https://www.britishlistedbuildings.co.uk/101128126-building-84-hangar-4-duxford-airfield-duxford'),
    'blue_glass_hangar': ('Hangar 79, Ford Island, Pearl Harbor (1941)', 'some panes still have bullet holes', _hangar('HANGAR2') + '. ' + _air('Heavy bomber, WW2') + ', twice', 'https://www.pearlharboraviationmuseum.org'),
    'arch_hangar': ('the arch hangar at Loring, Maine (1940s)', '104 x 96 m, for the B-36 bomber', _hangar('HANGAR3') + '. ' + _air('Strategic bomber'), 'https://thecounty.me'),
    'bomber_hall': ('the bomber shelters at Engels, Russia (2026)', '63 x 63 m and 17 m high: real size here', _air('Strategic bomber'), 'https://militarywatchmagazine.com'),
    'arctic_hangar': ('the Arctic Trefoil base, Franz Josef Land', 'its colours and round shapes', _hangar('HANGAR1') + '. ' + _air('Large jet fighter') + ', twice', 'https://thebarentsobserver.com'),
    'soviet_shelters': ('the Soviet AU-13 jet shelter (1970s)', '13 m wide inside, under earth; 17 here', _air('Jet fighter') + ', twice', 'https://en.defence-ua.com'),
    'shukhov_hangar': ('Shukhov’s steel hall, Vyksa, Russia (1897)', '38 x 73 m: real size here', _air('Medium bomber, WW2') + ', twice', 'https://structurae.net'),
    'shuttle_hall': ('the Buran shuttle hall, Baikonur', '150 x 80 m and 70 m high: half size here', 'a space shuttle, or anything tall', 'https://www.russianspaceweb.com/baikonur_energia_112.html'),
    'tank_warehouse': ('the US Army tank depot, Eygelshoven, Netherlands', 'dry halls for a whole brigade', _tanks(24), 'https://www.army.mil/article/179831'),
    'panzer_barracks': ('the tank school at Wünsdorf, Germany (1935)', 'garages below, rooms above', _tanks(8), 'https://www.urbex.nl'),
    'tank_arsenal': ('Detroit Arsenal Tank Plant, Michigan (1941)', 'a factory of glass, five blocks long', _tanks(8), W + 'Detroit_Arsenal'),
    'ural_works': ('the tank works at Chelyabinsk, Russia (1941)', 'called Tankograd, Tank City', _tanks(12), W + 'Chelyabinsk_Tractor_Plant'),
    'soviet_boxes': ('the tank hangars at Kubinka, Russia (1972)', 'plain army garages, now a museum', _tanks(20), 'https://paris33.org'),
}

FITS = {
    'boat_dock_hall': _ship('PT boat') + ', three times', 'brick_dock_hall': _ship('Submarine, WW2'), 'sliding_roof_dock': _ship('Submarine, modern'), 'twin_docks': _ship('Destroyer, WW2') + ', twice', 'arched_dock': _ship('Cruiser'),
    'sunshade_line': _air('Jet fighter') + ', five times', 'stealth_hangar': _air('Large jet fighter') + ', four times', 'tail_hangar': _hangar('HANGAR2') + '. ' + _air('Heavy transport'),
    'mig_workshop': _hangar('HANGAR1') + '. ' + _air('Jet fighter') + ', twice', 'lift_hangar': _air('Jet fighter') + ', four times', 'turntable_hangar': 'nine fighters round a turntable',
    'nato_tank_hall': _tanks(14, 'TANK2'), 'armata_hall': _tanks(5), 'tank_bunker': _tanks(12), 'underground_park': _tanks(14), 'ww1_shed': _tanks(3), 'motor_pool': _tanks(6),
}
