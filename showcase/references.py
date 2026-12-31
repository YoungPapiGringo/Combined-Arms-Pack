"""The real place behind every design that has one: (place, what it measures, what fits in the copy, where to read about it)."""
from classes import HANGARS, air_plot, plot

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


REAL = {
    'pt_boat_shop': ('Elco PT boat works, Bayonne, New Jersey (1940s)', '20 boats at a time on one floor, put in the water by crane', _ship('PT boat'), W + 'Electric_Launch_Company'),
    'uboat_pens': ('U-boat base, Saint-Nazaire, France', '300 x 130 m, 14 pens, roof 8 m thick', _ship('Submarine, WW2'), W + 'Saint-Nazaire_submarine_base'),
    'submarine_hall': ('Devonshire Dock Hall, Barrow, England', '260 x 58 m and 51 m high', _ship('Submarine, modern'), W + 'Devonshire_Dock_Hall'),
    'covered_slip': ('No. 3 Covered Slip, Chatham, England (1838)', '91 x 45 m, all timber', _ship('Corvette'), W + 'Chatham_Dockyard'),
    'destroyer_ways': ('Shipways of Boston Navy Yard (1941)', 'two new berths with new cranes, for wartime destroyers', _ship('Destroyer, WW2'), W + 'Boston_Navy_Yard'),
    'stepped_dock': ('Dry Dock One, Norfolk, Virginia (1834)', '97 x 12 m, stepped granite', _ship('Frigate'), W + 'Drydock_Number_One,_Norfolk_Naval_Shipyard'),
    'land_level_yard': ('Bath Iron Works, Maine (2001)', 'level berths for ships of 243 x 32 m, 229 m floating dock', _ship('Destroyer, modern'), W + 'Bath_Iron_Works'),
    'gantry_slip': ('Arrol Gantry, Belfast (1908), where Titanic was built', '260 x 82 m and 69 m high', _ship('Cruiser'), W + 'Arrol_Gantry'),
    'goliath_dock': ('Harland & Wolff building dock, Belfast', '556 x 93 m, cranes 96 and 106 m high', _ship('Amphibious ship'), W + 'Harland_%26_Wolff'),
    'battleship_lock': ('Normandie Dock, Saint-Nazaire, France', '350 x 50 m, sliding gates 11 m thick', _ship('Battleship'), W + 'Louis_Joubert_Lock'),
    'carrier_dock': ('Dry Dock 12, Newport News, Virginia', '662 x 76 m, crane 71 m high', _ship('Aircraft carrier'), W + 'Newport_News_Shipbuilding'),
    'sectional_dock': ('USS Artisan (ABSD-1), 1943', '283 m long, ten sections joined at sea', _ship('Battleship'), W + 'USS_Artisan_(ABSD-1)'),
    'covered_dock': ('Trident Refit Facility, Kings Bay, Georgia', 'basin 213 x 30 m and 20 m deep, hall 40 m high', _ship('Frigate', 'Submarine, modern'), 'https://www.globalsecurity.org/wmd/facility/kings_bay_trf.htm'),
    'submarine_tunnel': ('Submarine base in the hill, Balaklava, Crimea (1961)', 'canal 602 m long, 12 to 22 m wide', _ship('Submarine, modern'), W + 'Balaklava'),
    'hammerhead_quay': ('Titan crane, Clydebank, Scotland (1907)', '49 m high, arms of 46 and 27 m: real size here', 'any ship tied up at a quay', W + 'Titan_Clydebank'),
    'canal_lock': ('Miraflores Locks, Panama Canal', 'chambers 320 x 33.5 m, 16.5 m up in two steps', _ship('Corvette') + ' in each lock', W + 'Panama_Canal_locks'),
    'mulberry_harbour': ('Mulberry harbour, Normandy (1944)', 'hollow concrete caissons, pierheads on legs, bridges of 24 m', 'landing ships and PT boats', W + 'Mulberry_harbour'),
    'escape_tower': ('Submarine escape training tank, Gosport, England', '30 m of water: real size here', 'training or a spawn', W + 'Submarine_Escape_Training_Facility'),
    'lattice_hangar': ('Nervi’s hangar, Orvieto, Italy (1935)', '45 m wide and 112 m long, crossing concrete ribs', _hangar('HANGAR1'), W + 'Pier_Luigi_Nervi'),
    'type_c_hangar': ('RAF Type C hangar (1934)', '91 x 46 m and 11 m high', _hangar('HANGAR1', ', half the length of the real one'), W + 'Type-C_hangar'),
    'bellman_hangar': ('Bellman hangar (1936)', '53 x 29 m and 7.6 m high: real size here', _air('Medium bomber, WW2') + ', twice', W + 'Bellman_hangar'),
    'blister_pen': ('RAF fighter pens with blister hangars (1940)', 'arches 20 m wide and 14 m long: real size here', _air('Fighter, WW2') + ', twice', W + 'Blister_hangar'),
    'quonset_camp': ('Quonset huts, Rhode Island (1941)', '6 x 15 m, stores 12 x 30 m: real size here', 'barracks, workshops, stores', W + 'Quonset_hut'),
    'seaplane_hangar': ('Seaplane hangars, Tallinn, Estonia (1917)', '116 x 36 m under three concrete domes: real size here', _air('Heavy bomber, WW2') + ', three times', 'https://koko.ee/projects/old-new/seaplane-harbour'),
    'patrol_hangar': ('Hangar 511, NAS Jacksonville, Florida (2009)', 'six P-8s or eight P-3s under box trusses', _hangar('HANGAR2') + '. ' + _air('Heavy transport'), 'https://www.aisc.org/globalassets/modern-steel/archives/2009/08/2009v08_hangar_life.pdf'),
    'airship_hangar': ('Hangar One, Moffett Field, California (1933)', '345 x 94 m and 60 m high', _hangar('HANGAR3', ', two end to end') + '. ' + _air('Strategic bomber') + ', twice', W + 'Hangar_One_(Mountain_View,_California)'),
    'bomber_shelter': ('B-2 Shelter System, Diego Garcia', '76 x 38 m and 17 m high: real size here', _air('Jet fighter') + ', three abreast, or a flying-wing bomber', 'https://www.globalsecurity.org/military/systems/aircraft/systems/xldahs.htm'),
    'alert_hangar': ('Fighter alert hangars of the US Air Defense Command (1950s)', 'four or eight pockets, crew in the middle', _air('Jet fighter') + ', four times', 'https://core.tdar.org/document/470151/inventory-of-cold-war-properties-at-andrews-air-force-base-camp-springs-maryland'),
    'mountain_airbase': ('Željava Air Base, Yugoslavia (1968)', '3.5 km of tunnels, 100-ton doors', _air('Jet fighter') + ' all along the tunnel', W + '%C5%BDeljava_Air_Base'),
    'star_fort': ('Fort McHenry, Baltimore (1800)', 'five points and a dry ditch', 'a spawn or a point to capture', W + 'Fort_McHenry'),
    'concrete_battleship': ('Fort Drum, Manila Bay (1918)', '107 x 44 m, four 14-inch guns: real size here', 'a point to capture at sea', W + 'Fort_Drum_(Philippines)'),
    'flak_tower': ('Flak towers of Berlin and Hamburg (1942)', '57 x 57 m and 42 m high: real size here', 'a faction base or a city’s air defence', W + 'Flak_tower'),
    'sea_forts': ('Maunsell army forts, Thames Estuary (1943)', 'seven towers joined by catwalks', 'a point to capture at sea', W + 'Maunsell_Forts'),
    'gun_casemates': ('Longues-sur-Mer battery, Normandy (1944)', 'four 15 cm guns behind 2 m of concrete', 'coastal defence', W + 'Longues-sur-Mer_battery'),
    'texas_tower': ('Texas Towers off New England (1955)', '61 m a side, 20 m above the sea: real size here', 'a radar outpost at sea', W + 'Texas_Towers'),
    'phased_radar': ('PAVE PAWS, Cape Cod (1979)', '32 m high, faces 22 m across: real size here', 'a radar station', W + 'PAVE_PAWS'),
    'radome_station': ('RAF Fylingdales, England (1963)', 'three balls 40 m across: real size here', 'a radar station', W + 'RAF_Fylingdales'),
    'mountain_command': ('Cheyenne Mountain Complex, Colorado (1966)', '15 steel buildings on springs, 25-ton doors', 'a faction headquarters', W + 'Cheyenne_Mountain_Complex'),
    'pentagon_hq': ('The Pentagon, Virginia (1943)', '281 m a side, five floors, five rings', 'the main spawn or a headquarters', W + 'The_Pentagon'),
    'ship_memorial': ('USS Arizona Memorial, Pearl Harbor (1962)', '56 m long over the wreck: real size here', 'a memorial or a harbour spawn', W + 'USS_Arizona_Memorial'),
}
