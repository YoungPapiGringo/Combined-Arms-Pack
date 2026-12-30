"""Shared pieces for the item models: paint sets, barrels, launch tubes and pictures on faces.

Two-part weapons are a mount (turns about its pivot) and a second part that elevates about its root.
The plugin puts the second part's pivot at the mount's attach point.
"""
T = 'combinedarms:item/'


def paints(**kw):
    return {k: T + v for k, v in kw.items()}


HAZE = paints(house='gun_haze', plain='gun_haze_plain', dark='metal_dark', barrel='barrel', bore='bore', port='black')
OCEAN = paints(house='gun_ocean', plain='gun_ocean_plain', dark='metal_dark', barrel='barrel', bore='bore', port='black',
           bag='blast_bag')

END = ('south', 'up', 'down', 'west', 'east')


def barrel(m, cx, cy, r, z0, z1, tex='barrel', muzzle=0.25, muzzle_len=3, bore=True):
    """A round barrel from its root at z1 to its muzzle at z0, with a slightly thicker muzzle."""
    z0 = max(z0, -15.9)
    m.prism((cx, cy), r, z0 + muzzle_len, z1, tex, axis='z')
    m.prism((cx, cy), r + muzzle, z0, z0 + muzzle_len, tex, axis='z')
    if bore:
        b = r * 0.75
        m.box((cx - b, cy - b, z0 - 0.06), (cx + b, cy + b, z0), 'bore', skip=END)


def tube(m, cx, cy, r, z0, z1, tex, front=None, back=None):
    """A launch tube along Z with pictures on its ends."""
    m.prism((cx, cy), r, z0, z1, tex, axis='z')
    if front:
        m.box((cx - r * 0.92, cy - r * 0.92, z0 - 0.09), (cx + r * 0.92, cy + r * 0.92, z0 - 0.05), front, skip=END)
        m.elements[-1]['faces']['north']['uv'] = [0, 0, 16, 16]
    if back:
        m.box((cx - r * 0.92, cy - r * 0.92, z1 + 0.05), (cx + r * 0.92, cy + r * 0.92, z1 + 0.09), back,
              skip=('north', 'up', 'down', 'west', 'east'))
        m.elements[-1]['faces']['south']['uv'] = [0, 0, 16, 16]


def picture(m, face):
    """Stretches the whole texture over the last box's face."""
    m.elements[-1]['faces'][face]['uv'] = [0, 0, 16, 16]
