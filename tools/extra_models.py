"""Loads the models written with spec.py, their real sizes, and where they stand in the showcase."""
import base_gear
import cargo
import controls
import deck_gear
import hangar
import landing_gear
import medical
import munitions_more
import ship_weapons
import props
import spec
import transport
import wing_weapons

PARTS = (ship_weapons, deck_gear, base_gear, medical, hangar, landing_gear, transport, wing_weapons, cargo, props, munitions_more)
controls.build()
_built = [m for part in PARTS for m in part.build()]
RENAME = {'weapons_modern': 'weapons_new', 'munitions': 'munitions_new'}          # the first batches have groups of their own
SHOW = {RENAME.get(group, group): list(items) for group, items in spec.SHOW.items()}
SIZES = dict(spec.SIZES)


def build():
    return [m for part in PARTS for m in part.build()]
