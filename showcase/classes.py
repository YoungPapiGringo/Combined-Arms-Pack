"""Plot sizes for every class of ship and aircraft. The docks and hangars are drawn from these numbers, so they always fit."""
import math

# class, an example, its real length and beam in metres, and how deep it sits
SHIPS = [
    ('PT boat', 'Elco 80 ft', 24, 6, 2), ('Submarine, WW2', 'U-boat Type VII', 67, 6, 5), ('Submarine, modern', 'Virginia class', 115, 10, 9), ('Corvette', 'Visby to Sa’ar 6', 90, 13, 4),
    ('Destroyer, WW2', 'Fletcher class', 115, 12, 5), ('Frigate', 'Constellation class', 151, 20, 6), ('Destroyer, modern', 'Arleigh Burke class', 155, 20, 7), ('Cruiser', 'Ticonderoga class', 173, 17, 7),
    ('Amphibious ship', 'Wasp class', 257, 32, 8), ('Battleship', 'Iowa class', 270, 33, 11), ('Aircraft carrier', 'Nimitz class', 333, 77, 12),
]
PICK = 1.5                                                             # the scale proposed for every class but one
CARRIER = 2.0
# class, an example, wingspan (or rotor) and length in metres. Aircraft are 1:1.
AIRCRAFT = [
    ('Fighter, WW2', 'P-51 Mustang', 11.3, 9.8), ('Torpedo bomber, WW2', 'TBF Avenger', 16.5, 12.5), ('Medium bomber, WW2', 'B-25 Mitchell', 20.6, 16.1), ('Heavy bomber, WW2', 'B-17', 31.6, 22.7),
    ('Jet fighter', 'F/A-18E', 13.6, 18.3), ('Large jet fighter', 'F-14', 19.5, 19.1), ('Attack helicopter', 'AH-64', 14.6, 17.7), ('Naval helicopter', 'SH-60', 16.4, 19.8),
    ('Interceptor', 'MiG-31', 13.5, 22.7), ('Heavy fighter', 'Su-35', 15.3, 21.9), ('Drone', 'MQ-9 Reaper', 20.1, 11.0), ('Large drone', 'RQ-4 Global Hawk', 39.9, 14.5), ('Tiltrotor', 'V-22 Osprey', 25.8, 17.5),
    ('Heavy helicopter', 'CH-47 Chinook', 18.3, 30.1), ('Giant helicopter', 'Mi-26', 32.0, 40.0), ('Flying-wing bomber', 'B-2', 52.4, 21.0), ('Supersonic bomber', 'Tu-160', 55.7, 54.1), ('Tanker', 'KC-46', 47.6, 50.5),
    ('Airborne radar', 'A-50', 50.5, 46.6), ('Amphibian', 'Be-200', 32.8, 32.0), ('Giant transport', 'An-124', 73.3, 69.1), ('Business jet', 'C-37', 28.5, 29.4),
    ('Swing-wing bomber', 'Tu-22M3', 34.3, 42.5), ('Naval bomber', 'Tu-142', 50.0, 53.1), ('Transport helicopter', 'Mi-8', 21.3, 25.3), ('Stealth drone', 'S-70', 20.0, 14.0), ('Long-range airliner', 'Il-96-300', 60.1, 55.3),
    ('Patrol aircraft', 'P-8', 37.6, 39.5), ('Transport', 'C-130J', 40.4, 29.8), ('Heavy transport', 'C-17', 51.7, 53.0), ('Strategic bomber', 'B-52', 56.4, 48.5),
]
# How deep the dry dock for each class is, from the edge to the floor, in blocks. One block is one metre here, as in real docks:
# Puget Sound's first one is 9.2 m deep, Pearl Harbor's two for battleships 14.2 and 14.8 m, Kings Bay's for submarines 20 m.
DOCK_DEPTH = {'PT boat': 9, 'Submarine, WW2': 11, 'Submarine, modern': 17, 'Corvette': 11, 'Destroyer, WW2': 12, 'Frigate': 13, 'Destroyer, modern': 14, 'Cruiser': 14, 'Amphibious ship': 16,
              'Battleship': 16, 'Aircraft carrier': 19}
HANGARS = {'HANGAR1': (47, 47), 'HANGAR2': (69, 81), 'HANGAR3': (77, 81)}          # your NBZ hangar plots, made odd
TANK_HALLS = {'TANK1': (25, 31), 'TANK2': (45, 63)}                                # the clear floor of your NBZ tank halls
TANK_BAY = (9, 15)                                                                 # one main battle tank at 1:1 with room to walk round it


def odd(v):
    return 2 * round((v - 1) / 2) + 1


def sizes(ship, scale):
    """(hull width, hull length, plot width, plot length, blocks below the water), all sides odd."""
    _, _, long, wide, deep = ship
    b, l = max(3, odd(wide / scale)), odd(long / scale)
    margin = 2 if b < 23 else 3 if b < 45 else 4
    return b, l, b + 2 * margin, l + 2 * margin, max(2, math.ceil(deep / scale))


def plot(name):
    """(plot width, plot length, blocks below the water) of a ship class at the proposed scale."""
    ship = next(s for s in SHIPS if s[0] == name)
    _, _, w, l, d = sizes(ship, CARRIER if 'carrier' in name else PICK)
    return w, l, d


def hull(name):
    ship = next(s for s in SHIPS if s[0] == name)
    return sizes(ship, CARRIER if 'carrier' in name else PICK)[:2]


def air_plot(name):
    """(width, length) of an aircraft's parking space at 1:1."""
    _, _, span, long = next(a for a in AIRCRAFT if a[0] == name)
    s, l = odd(span), odd(long)
    m = 2 if s < 21 else 3
    return s + 2 * m, l + 2 * m


def outline(t, wide, carrier=False):
    """Half the width of a hull at t (0 bow, 1 stern)."""
    if carrier:
        return wide / 2 * (0.42 + 0.58 * min(1, t / 0.28) if t < 0.28 else 1 if t < 0.86 else 0.72)
    return wide / 2 * (math.sin(math.pi / 2 * min(1, (t + 0.015) / 0.36)) ** 0.75 if t < 0.36 else 1 if t < 0.8 else 1 - (t - 0.8) * 0.8)
