"""Every building that can be put down with /function build:<name>, by group."""
import airfields
import bases
import docks

GROUPS = [('docks', 'Docks and dry docks'), ('airfield', 'Airfield'), ('spawn', 'Spawn and headquarters'), ('base', 'Base')]
ALL = docks.BUILDINGS + airfields.BUILDINGS + bases.BUILDINGS                         # (name, what it's called, group, function that draws it)


def make(name, base):
    return next(f for n, _, _, f in ALL if n == name)(base)
