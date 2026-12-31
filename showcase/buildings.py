"""Every building of the showcase, by group. They are ideas to look at, copy or change."""
import airfields
import bases
import docks
import hangars
import shipyard
import strongholds
import waterfront

GROUPS = [('shipyard', 'Shipyard, one plot for every class'), ('hangars', 'Hangars, by plot size'), ('docks', 'Harbours and docks'), ('airfield', 'Airfield'), ('spawn', 'Spawn and headquarters'),
          ('forts', 'Forts and radar stations'), ('base', 'Base')]
ALL = shipyard.BUILDINGS + hangars.BUILDINGS + waterfront.BUILDINGS + docks.BUILDINGS + airfields.BUILDINGS + strongholds.BUILDINGS + bases.BUILDINGS


def make(name, base):
    return next(f for n, _, _, f in ALL if n == name)(base)
