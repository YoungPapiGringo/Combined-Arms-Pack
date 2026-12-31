"""Draws the showcase world: python3 showcase/pictures.py <folder for the pictures>"""
import os
import sys

import make_world as mw
import view

SCENES = {
    'world_dry_docks': dict(box=(-745, -14, 400, 20, 66, 870), yaw=170, pitch=48, size=2000),
    'world_modern_hangars': dict(box=(4, -14, 88, 585, 45, 315), yaw=170, pitch=48, size=2000),
    'world_older_hangars': dict(box=(4, -13, 330, 800, 50, 660), yaw=170, pitch=48, size=2000),
    'world_airfield': dict(box=(585, -2, 88, 790, 45, 430), yaw=170, pitch=48, size=2000),
    'world_tank_garages': dict(box=(-560, -14, 860, 20, 45, 1090), yaw=170, pitch=48, size=2000),
    'world_buildings': dict(box=(4, -13, 780, 810, 45, 1010), yaw=170, pitch=48, size=2000),
    'world_harbor': dict(box=(4, -13, 530, 345, 55, 785), yaw=170, pitch=48, size=2000),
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
