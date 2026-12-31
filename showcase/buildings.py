"""Every building of the showcase, by kind. They are ideas to look at, copy or change."""
import airfields
import american_hangars
import bases
import docks
import drydocks
import hangars
import hangars_more
import headquarters
import russian_hangars
import shipyard
import shipyards_more
import strongholds
import tank_garages
import tank_halls

GROUPS = [('standard', 'Dry docks, one for every class'), ('docks', 'Dry docks with a design'), ('hangars', 'Hangars'), ('tanks', 'Tank garages'), ('military', 'Military buildings'), ('civilian', 'Civilian buildings'),
          ('airfield', 'Airfield'), ('harbour', 'Harbour'), ('american', 'Modern American hangars'), ('russian', 'Modern Russian hangars'), ('garages', 'More tank garages'),
          ('rear', 'Headquarters, memorials and defense contractors'), ('yards', 'More shipyards')]
KIND = {**{n: 'harbour' for n in ('naval_pier', 'timber_wharf', 'container_terminal', 'sectional_dock', 'concrete_battleship', 'ship_memorial')},
        **{n: 'civilian' for n in ('air_terminal', 'warehouse', 'fuel_depot')}, 'hardened_shelter': 'hangars', 'motor_pool': 'tanks',
        **{n: 'military' for n in ('naval_headquarters', 'parade_plaza', 'operations_center', 'main_gate', 'ammo_bunker', 'desert_outpost', 'coastal_battery', 'pentagon_hq', 'radome_station')}}
ALL = [(name, title, KIND.get(name, group), draw) for name, title, group, draw in
       drydocks.BUILDINGS + hangars.BUILDINGS + hangars_more.BUILDINGS + tank_halls.BUILDINGS + docks.BUILDINGS + shipyard.BUILDINGS + airfields.BUILDINGS + strongholds.BUILDINGS + bases.BUILDINGS
       + american_hangars.BUILDINGS + russian_hangars.BUILDINGS + tank_garages.BUILDINGS + headquarters.BUILDINGS + shipyards_more.BUILDINGS]
assert len({name for name, *_ in ALL}) == len(ALL)
assert {group for _, _, group, _ in ALL} <= {group for group, _ in GROUPS}


def make(name, base):
    return next(f for n, _, _, f in ALL if n == name)(base)
