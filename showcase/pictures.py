"""Draws the showcase world: python3 showcase/pictures.py <folder for the pictures>"""
import os
import sys

import make_world as mw
import view

SCENES = {
    'world_shipyard': dict(box=(-725, -13, 424, 20, 66, 1040), yaw=165, pitch=40, size=2600),
    'world_harbour_forts': dict(box=(4, -13, 520, 345, 66, 955), yaw=165, pitch=40, size=2600),
    'world_hangars_forts': dict(box=(498, -1, 120, 970, 66, 745), yaw=165, pitch=40, size=2600),
    'world_buildings': dict(box=(4, -13, 95, 500, 46, 525), yaw=165, pitch=40, size=2600),
    'world_plot_sizes': dict(box=(-720, -1, 20, -318, 2, 370), yaw=170, pitch=60, size=2000),
}
for _slug, _, _x0, _x1, _ in mw.BLOCKS + mw.MODELS:
    SCENES['world_' + _slug] = dict(box=(_x0 - 4, -1, -245, _x1 + 4, 46, -8), yaw=165, pitch=32, size=2200)

if __name__ == '__main__':
    w, _ = mw.build()
    for name, how in SCENES.items():
        if len(sys.argv) > 2 and name not in sys.argv[2:]:
            continue
        print(name, view.picture(w, how['box'], os.path.join(sys.argv[1], name + '.png'), **{k: v for k, v in how.items() if k != 'box'}))
