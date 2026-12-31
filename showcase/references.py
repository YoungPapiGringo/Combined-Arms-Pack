"""The real place behind every design that has one: (place, what it measures, what fits in the copy, where to read about it if there is one good page).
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
    'ship_memorial': ('USS Arizona Memorial, Pearl Harbor (1962)', '56 m long over the wreck: real size here', 'a memorial or a harbor spawn', W + 'USS_Arizona_Memorial'),
    'belfast_hangar': ('the double hangar at Duxford, England (1917)', 'two spans of 30 m, 52 m long: real size here', _air('Medium bomber, WW2') + ', four times', ''),
    'blue_glass_hangar': ('Hangar 79, Ford Island, Pearl Harbor (1941)', 'some panes still have bullet holes', _hangar('HANGAR2') + '. ' + _air('Heavy bomber, WW2') + ', twice', ''),
    'arch_hangar': ('the arch hangar at Loring, Maine (1940s)', '104 x 96 m, for the B-36 bomber', _hangar('HANGAR3') + '. ' + _air('Strategic bomber'), ''),
    'bomber_hall': ('the bomber shelters at Engels, Russia (2026)', '63 x 63 m and 17 m high: real size here', _air('Strategic bomber'), ''),
    'arctic_hangar': ('the Arctic Trefoil base, Franz Josef Land', 'its colours and round shapes', _hangar('HANGAR1') + '. ' + _air('Large jet fighter') + ', twice', ''),
    'soviet_shelters': ('the Soviet AU-13 jet shelter (1970s)', '13 m wide inside, under earth; 17 here', _air('Jet fighter') + ', twice', ''),
    'shukhov_hangar': ('Shukhov’s steel hall, Vyksa, Russia (1897)', '38 x 73 m: real size here', _air('Medium bomber, WW2') + ', twice', ''),
    'shuttle_hall': ('the Buran shuttle hall, Baikonur', '150 x 80 m and 70 m high: half size here', 'a space shuttle, or anything tall', 'https://www.russianspaceweb.com/baikonur_energia_112.html'),
    'tank_warehouse': ('the US Army tank depot, Eygelshoven, Netherlands', 'dry halls for a whole brigade', _tanks(24), 'https://www.army.mil/article/179831'),
    'panzer_barracks': ('the tank school at Wünsdorf, Germany (1935)', 'garages below, rooms above', _tanks(8), ''),
    'tank_arsenal': ('Detroit Arsenal Tank Plant, Michigan (1941)', 'a factory of glass, five blocks long', _tanks(8), W + 'Detroit_Arsenal'),
    'ural_works': ('the tank works at Chelyabinsk, Russia (1941)', 'called Tankograd, Tank City', _tanks(12), W + 'Chelyabinsk_Tractor_Plant'),
    'soviet_boxes': ('the tank hangars at Kubinka, Russia (1972)', 'plain army garages, now a museum', _tanks(20), ''),
    # modern American hangars
    'raptor_row': ('the stealth fighter hangars at Elmendorf, Alaska', 'home of the F-22 in the north', 'six bays, ' + _air('Jet fighter'), ''),
    'sunport': ('the fighter sunshades of the Arizona desert', 'the solar roof is our own idea', 'ten bays, ' + _air('Jet fighter'), ''),
    'jumpjet_hangar': ('Cherry Point, North Carolina', 'home of Marine jets that land straight down', _air('Jet fighter'), ''),
    'navy_spine': ('Naval Air Station Lemoore, California', "the Navy's strike fighter base in the west", 'eight of ' + _air('Jet fighter'), ''),
    'alert_barn': ("the Air National Guard's alert hangars", 'fighters ready around the clock', _air('Large jet fighter'), ''),
    'blue_team': ('Naval Air Station Pensacola, Florida', 'home of the Blue Angels', 'six of ' + _air('Jet fighter'), ''),
    'aloha_hangar': ('Pearl Harbor-Hickam, Hawaii', "home of the Hawaii Air National Guard's F-22s", _air('Jet fighter'), ''),
    'frost_hangar': ('Eielson, Alaska', 'home of the F-35 near Fairbanks', _air('Jet fighter'), ''),
    'raider_shelters': ('the B-21 shelter at Ellsworth, South Dakota', '61 x 30 m, peaked roof, open at both ends', _air('Flying-wing bomber'), ''),
    'spirit_docks': ('Whiteman, Missouri', 'home of the B-2 bomber', _air('Flying-wing bomber'), ''),
    'stealth_paint': ('the coating shop at Ellsworth, South Dakota', 'two bays, 8,400 square meters', _air('Flying-wing bomber'), ''),
    'black_hangar': ('the test base at Groom Lake, Nevada', "a place that didn't officially exist until 2013", _air('Flying-wing bomber'), ''),
    'reaper_row': ('Creech, Nevada', 'where the Air Force flies its drones from', _air('Drone'), ''),
    'triton_hangar': ('the drone hangar at Mayport, Florida', "the Navy's patrol drone spans 40 m", _air('Large drone'), ''),
    'apache_line': ('Fort Bliss, Texas', 'home of the 1st Armored Division', _air('Attack helicopter'), ''),
    'chinook_barn': ('Fort Campbell, Kentucky', 'home of the 101st Airborne Division', _air('Heavy helicopter'), ''),
    'osprey_hangar': ('Marine Corps Air Station Miramar, California', 'home of Marine tiltrotors in the west', _air('Tiltrotor'), ''),
    'coast_guard': ('Kodiak, Alaska', "the Coast Guard's largest base", _air('Transport', 'Naval helicopter'), ''),
    'globemaster': ('Charleston, South Carolina', 'home of the first C-17s', _air('Heavy transport'), ''),
    'tanker_pair': ('McConnell, Kansas', 'first base to fly the KC-46 tanker', _air('Tanker'), ''),
    'galaxy_canopy': ('the cable-stayed hangars of the first jet airliners', 'cables carry the roof, so the front needs no column', _air('Giant transport'), ''),
    'presidential': ("the new home of the president's jets at Andrews, Maryland", 'two bays, 201 x 175 m in all', _air('Heavy transport'), ''),
    'depot_line': ('Tinker, Oklahoma', 'where the B-52 is overhauled', 'two of ' + _air('Strategic bomber'), ''),
    'flight_test': ('Edwards, California', 'beside a dry lake that serves as a runway', _air('Patrol aircraft'), ''),
    'spaceplane': ('Kennedy Space Center, Florida', 'the old space shuttle hangars serve a robot spaceplane now', 'bay 27 x 41', ''),
    # modern Russian hangars
    'felon_hall': ('the test center at Akhtubinsk', 'a new hangar for the Su-57 went up in 2025', _air('Heavy fighter'), ''),
    'concrete_row': ("the concrete shelters at Russia's southern air bases", 'ten at one base alone by 2024', _air('Heavy fighter'), ''),
    'caponiers': ('the earth pens of Soviet air bases', 'banks on three sides stop fragments', _air('Heavy fighter'), ''),
    'light_shelters': ('Marinovka, near Volgograd', 'twelve light hangars put up in 2024', _air('Heavy fighter'), ''),
    'foxhound_alert': ('the MiG-31 regiments of the Arctic and the Pacific', 'the fastest fighter in service', _air('Interceptor'), ''),
    'volcano_hangar': ('Yelizovo, Kamchatka', 'an air base below two volcanoes', _air('Interceptor'), ''),
    'trefoil_station': ('Nagurskoye, Franz Josef Land', "Russia's northernmost base, 80 degrees north", _air('Heavy fighter'), ''),
    'desert_row': ('Khmeimim, Syria', 'the hangars were built in 2018', _air('Heavy fighter'), ''),
    'display_team': ('Kubinka, near Moscow', 'home of the Russian Knights and the Swifts', 'six of ' + _air('Heavy fighter'), ''),
    'swan_hall': ('Engels, on the Volga', 'home of the Tu-160', _air('Supersonic bomber'), ''),
    'backfire_docks': ('Shaykovka and Olenya', 'bases of the Tu-22M3', _air('Swing-wing bomber'), ''),
    'bear_dock': ('Kipelovo, near Vologda', 'home of the Tu-142 patrol bomber', _air('Naval bomber'), ''),
    'ruslan_hall': ('Ulyanovsk, on the Volga', 'where the An-124 was built', _air('Giant transport'), ''),
    'alligator_court': ('Pushkin and Torzhok', "bases of the army's attack helicopters", 'seven of ' + _air('Attack helicopter'), ''),
    'rescue_hall': ("the emergency ministry's airfield at Zhukovsky", 'aircraft that fight fires and fetch people home', _air('Transport helicopter'), ''),
    'giant_rotor_hall': ('Rostov-on-Don', 'where the Mi-26 is built', _air('Giant helicopter'), ''),
    'presidential_flight': ('the special flight unit at Vnukovo, Moscow', "it flies the president's Il-96", _air('Long-range airliner'), ''),
    'flying_boat_hall': ('the Beriev works, Taganrog', 'builders of flying boats since 1934', _air('Amphibian'), ''),
    'shell_halls': ('the flight research institute at Zhukovsky', 'its runway is more than 5 km long', _air('Business jet', 'Heavy fighter'), ''),
    'amur_line': ('the aircraft works at Komsomolsk-on-Amur', 'where the Su-35 and Su-57 are built', 'ten of ' + _air('Heavy fighter'), ''),
    'cosmodrome_hall': ('Vostochny, in the Russian far east', 'first launch in 2016', 'hall 41 x 83, 27 high', ''),
    # tank garages
    'maintenance_shop': ("the US Army's standard maintenance shop", 'doors 7.4 m wide and 4.3 m high, a 32-ton crane', _tanks(12), ''),
    'brick_quadrangle': ('the cavalry barracks at Tidworth, England', 'built for horses, then full of tanks', _tanks(14), ''),
    'village_garages': ('the disguised bunkers of the Swiss Alps', 'some still look like barns and chalets', _tanks(6), ''),
    'range_line': ('Grafenwöhr, Germany', "the US Army's largest training area in Europe", _tanks(6), ''),
    'splash_shed': ("the Marines' boat basin at Camp Pendleton, California", 'home of the school for swimming vehicles', _tanks(6), ''),
    'tank_tower': ('the car towers of Wolfsburg, Germany', '48 m high, 400 cars in each', _tanks(16), ''),
    'timber_museum': ('the conservation center at Bovington, England', "part of Britain's Tank Museum", _tanks(8), ''),
    'tank_rebuild_plant': ('Anniston Army Depot, Alabama', 'where worn-out tanks are made new', _tanks(10), ''),
    'tank_factory': ('the tank plant at Lima, Ohio', 'the only one that builds the M1 Abrams', _tanks(9), ''),
    'modern_ural_line': ('the tank works at Nizhny Tagil', 'builder of the T-72 and T-90', _tanks(12), ''),
    'clapboard_shops': ('Fort Knox, Kentucky (1940)', 'first home of the Armored Force', _tanks(8), ''),
    'romney_huts': ('the British Romney hut (1941)', '10.7 x 29 m; ours is twice as wide', _tanks(12), ''),
    # headquarters and memorials
    'admiralty': ('the Admiralty, St Petersburg (1823)', 'front 407 m long, spire 72 m high', 'a parade in front', ''),
    'alliance_headquarters': ('NATO headquarters, Brussels (2017)', 'eight wings, 254,000 square meters', 'a street 107 long under glass', ''),
    'strategic_command': ('US Strategic Command, Offutt, Nebraska (2019)', '85,000 square meters', 'a command floor 12 below the ground', ''),
    'horse_guards': ('Horse Guards, London (1759)', 'the parade ground behind it once was a tiltyard', 'a parade ground 79 x 29', ''),
    'intelligence_headquarters': ('the NSA at Fort Meade, Maryland (1986)', 'two blocks of dark glass', 'nine and seven floors', ''),
    'cadet_castle': ('the military academy at West Point, New York', 'founded in 1802, gray granite above the Hudson', 'a square 51 x 37', ''),
    'academy_chapel': ('the chapel of the Naval Academy, Annapolis (1908)', 'John Paul Jones lies in the crypt', 'a dome 30 across', ''),
    'officers_club': ("the officers' clubs of the old Pacific bases", 'verandas, a ballroom and a pool', 'a pool 29 x 11', ''),
    'soldiers_dome': ('the Invalides, Paris (1706)', 'dome 107 m high and covered in gold', 'a court 33 x 37', ''),
    'memorial_amphitheater': ('the Memorial Amphitheater, Arlington, Virginia (1920)', 'the Tomb of the Unknown Soldier stands in front', 'a bowl 55 x 48', ''),
    'memorial_gate': ('the Menin Gate, Ypres, Belgium (1927)', 'names of more than 54,000 missing', 'a road 21 wide', ''),
    'field_of_honor': ('the American cemetery in Normandy (1956)', 'more than 9,300 graves above Omaha Beach', 'our own layout', ''),
    'naval_tower': ('the naval memorial at Laboe, Germany (1936)', '72 m high, with a round hall under the ground', 'a court 53 across', ''),
    'arch_of_the_missing': ('Thiepval, France (1932)', '43 m high, names of more than 72,000 missing', 'about three quarters of its size', ''),
    'wind_tunnel': ('NASA Ames, California, and Zhukovsky, Russia', 'the largest test section in the world: 37 x 24 m', 'models up to 7 across', ''),
    # shipyards
    'puget_dock': ('Dry Dock 6, Puget Sound, Washington (1962)', 'built for aircraft carriers', _ship('Aircraft carrier'), ''),
    'pearl_dock': ('Dry Dock 1, Pearl Harbor, Hawaii (1919)', '305 x 42 m and 11 m deep', _ship('Battleship'), ''),
    'island_dock': ('the Captain Cook dock, Sydney (1945)', 'made for the largest battleships', _ship('Battleship'), ''),
    'twin_build_dock': ('the shipyard at Ulsan, Korea', 'the largest in the world', _ship('Amphibious ship', 'Frigate'), ''),
    'three_in_a_row': ('the shipyard on Changxing island, Shanghai', 'several warships in one dock at once', 'three of ' + _ship('Destroyer, modern'), ''),
    'joined_docks': ('the 35th yard at Murmansk, Russia (2022)', 'two docks made into one of about 400 x 70 m', _ship('Aircraft carrier', 'Submarine, modern'), ''),
    'malta_tandem': ('Docks 1 and 2, Cospicua, Malta (1847)', 'made into a double dock ten years later', 'two of ' + _ship('Destroyer, WW2'), ''),
    'brooklyn_dock': ('Dry Dock 1, Brooklyn Navy Yard, New York (1851)', 'granite, still in use', _ship('Destroyer, WW2'), ''),
    'nelson_dock': ('No. 2 Dock, Portsmouth, England (1802)', 'HMS Victory has stood in it since 1922', _ship('Corvette'), ''),
    'cross_dock': ("Peter the Great's dock, Kronstadt, Russia (1752)", 'the water ran off into a pool below its floor', 'four of ' + _ship('Corvette'), ''),
    'star_docks': ('the Five Finger docks, Karlskrona, Sweden (1775)', 'the oldest ones still have their roofs on stone pillars', 'five of ' + _ship('PT boat'), ''),
    'venice_sheds': ('the Arsenal of Venice, Italy', 'a shipyard since the 12th century', 'four of ' + _ship('PT boat'), ''),
    'cherry_dock': ('Dry Dock 1, Yokosuka, Japan (1871)', "Japan's oldest dry dock, still in use", _ship('Destroyer, WW2'), ''),
    'refit_sheds': ('the frigate docks at Devonport, England (1977)', 'three docks under cover', 'three of ' + _ship('Frigate'), ''),
    'groton_hall': ('Electric Boat, Groton, Connecticut', 'finished slices of submarine come by barge', _ship('Submarine, modern'), ''),
    'northern_hall': ('Sevmash, Severodvinsk, Russia', 'the only Russian yard that builds nuclear submarines', 'two of ' + _ship('Submarine, modern'), ''),
    'glass_sea': ('the SS Great Britain, Bristol, England', 'glass at the waterline keeps her old iron dry', _ship('Corvette'), ''),
}

FITS = {
    'boat_dock_hall': _ship('PT boat') + ', three times', 'brick_dock_hall': _ship('Submarine, WW2'), 'sliding_roof_dock': _ship('Submarine, modern'), 'twin_docks': _ship('Destroyer, WW2') + ', twice', 'arched_dock': _ship('Cruiser'),
    'sunshade_line': _air('Jet fighter') + ', five times', 'stealth_hangar': _air('Large jet fighter') + ', four times', 'tail_hangar': _hangar('HANGAR2') + '. ' + _air('Heavy transport'),
    'mig_workshop': _hangar('HANGAR1') + '. ' + _air('Jet fighter') + ', twice', 'lift_hangar': _air('Jet fighter') + ', four times', 'turntable_hangar': 'nine fighters round a turntable',
    'nato_tank_hall': _tanks(14, 'TANK2'), 'armata_hall': _tanks(5), 'tank_bunker': _tanks(12), 'underground_park': _tanks(14), 'ww1_shed': _tanks(3), 'motor_pool': _tanks(6),
    'air_hall': 'two of ' + _air('Heavy fighter'), 'stealth_drone_den': _air('Stealth drone'), 'radar_plane_hall': _air('Airborne radar'), 'nose_dock': 'the nose and wings of one ' + _air('Airborne radar'),
    'green_roof_garage': _tanks(10), 'wave_garage': _tanks(8), 'shade_yard': _tanks(14), 'dome_garages': _tanks(18), 'hanok_garage': _tanks(6), 'snow_country_garage': _tanks(6), 'red_barns': _tanks(8), 'viaduct_garages': _tanks(9),
    'simulator_center': _tanks(6), 'wash_hall': 'three lanes 12 wide', 'rail_hall': _tanks(3), 'round_museum': 'ten places of 9 x 15', 'timbered_workshop': _tanks(3),
    'twin_tower_ministry': 'fourteen floors, a hall and a bridge', 'space_operations': 'a ring 77 across', 'pillars_and_pool': 'a pool 55 x 34', 'wall_of_names': 'nine blocks deep', 'victory_obelisk': 'a needle 63 high',
    'aerospace_campus': 'a show hall 63 x 37', 'missile_works': 'three lines and four test cells', 'shipbuilder_headquarters': 'nine floors, a plate shop 59 x 45', 'engine_test_house': 'three cells 17 x 29', 'radar_works': 'a quiet room 27 x 27',
    'hanseatic_docks': _ship('Frigate', 'Corvette'), 'dome_dock': 'two of ' + _ship('Submarine, WW2'), 'ring_dock': 'five of ' + _ship('PT boat'), 'gallery_dock': _ship('Cruiser'), 'petal_dock': _ship('Submarine, modern'), 'tent_dock': _ship('Frigate'),
    'village_dock': 'two of ' + _ship('Submarine, WW2'), 'cutter_docks': _ship('Corvette', 'PT boat'),
}
