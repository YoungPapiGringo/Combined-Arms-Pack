"""Every building that can be put down with /function build:<name>, by group."""
import airfields
import bases
import docks
import hangars
import shipyard

GROUPS = [('shipyard', 'Shipyard, one plot for every class'), ('hangars', 'Hangars, by plot size'), ('docks', 'Docks and dry docks'), ('airfield', 'Airfield'), ('spawn', 'Spawn and headquarters'), ('base', 'Base')]
ALL = shipyard.BUILDINGS + hangars.BUILDINGS + docks.BUILDINGS + airfields.BUILDINGS + bases.BUILDINGS


def make(name, base):
    return next(f for n, _, _, f in ALL if n == name)(base)
