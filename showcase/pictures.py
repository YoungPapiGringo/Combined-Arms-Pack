"""Draws the showcase world: python3 showcase/pictures.py <folder for the pictures>"""
import os
import sys

import make_world as mw
import view

SCENES = {
    'world_frigate': dict(box=(-60, -14, 34, -8, 26, 140), yaw=60, pitch=22, size=2400),
    'world_frigate_cutaway': dict(box=(-28, -8, 39, -19, 26, 133), yaw=-90, pitch=10, size=2600, skip=('water', 'polished_granite', 'honeycomb_block'), cut=True),
    'world_tanks_and_planes': dict(box=(28, -1, 18, 130, 12, 60), yaw=-35, pitch=30, size=2400),
    'world_blocks': dict(box=(-64, -1, -130, 4, 9, -84), yaw=165, pitch=32, size=2200),
    'world_weapons': dict(box=(76, -1, -231, 176, 14, -150), yaw=162, pitch=32, size=2400),
    'world_new_weapons': dict(box=(182, -1, -206, 280, 16, -120), yaw=162, pitch=32, size=2600),
    'world_base_gear': dict(box=(182, -1, -88, 280, 16, -12), yaw=162, pitch=32, size=2600),
    'world_hangar_and_medical': dict(box=(288, -1, -104, 386, 12, -12), yaw=162, pitch=32, size=2600),
    'world_ship_blocks': dict(box=(-208, -1, -116, -100, 9, -90), yaw=165, pitch=32, size=2400),
}

if __name__ == '__main__':
    w, _ = mw.build()
    for name, how in SCENES.items():
        if len(sys.argv) > 2 and name not in sys.argv[2:]:
            continue
        print(name, view.picture(w, how['box'], os.path.join(sys.argv[1], name + '.png'), **{k: v for k, v in how.items() if k != 'box'}))
