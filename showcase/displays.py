"""Puts the pack's weapon models together from item displays, the way the plugin will."""
import json
import math
import os

import numpy as np

from world import quaternion, transformation

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODELS = json.load(open(os.path.join(ROOT, 'models.json')))['models']


def info(mid):
    return MODELS['combinedarms:' + mid]


def _flip(v):
    """An item display turns its item half round, so the model's front (-Z) looks the way the entity faces."""
    return np.array([-v[0], v[1], -v[2]])


def _local(mid, point, size=1.0):
    """A model point, measured from the model's pivot, in blocks, in the entity's own frame (front = +Z)."""
    m = info(mid)
    return _flip((np.array(point, dtype=float) - np.array(m['pivot'])) * np.array(m['scale']) * size / 16.0)


def _turn(v, yaw):
    a = math.radians(-yaw)
    c, s = math.cos(a), math.sin(a)
    return np.array([c * v[0] + s * v[2], v[1], -s * v[0] + c * v[2]])


def _pitch(v, up):
    a = math.radians(up)
    c, s = math.cos(a), math.sin(a)
    return np.array([v[0], c * v[1] + s * v[2], -s * v[1] + c * v[2]])


def put(world, mid, pos, yaw=0.0, up=0.0, size=1.0, glow=False, billboard='fixed'):
    """Shows one model with its pivot at pos, looking toward yaw (0 south, 90 west, 180 north, 270 east), raised by up."""
    m = info(mid)
    scale = [k * size for k in m['scale']]
    offset = _flip((np.array([8, 8, 8]) - np.array(m['pivot'])) * np.array(scale) / 16.0)
    world.model('combinedarms:' + mid, *pos, yaw, transformation(translation=_pitch(offset, up), left=quaternion('x', -up), scale=scale), glow, billboard=billboard)


def weapon(world, mount, pos, second=None, key=None, yaw=0.0, up=0.0, size=1.0):
    """A mount, and the part that elevates on it. pos is where the mount's pivot stands."""
    put(world, mount, pos, yaw, 0.0, size)
    if second:
        at = np.array(pos, dtype=float) + _turn(_local(mount, info(mount)['attach'][key], size), yaw)
        put(world, second, tuple(at), yaw, up, size)


def attached(world, mount, key, what, pos, yaw=0.0, size=1.0):
    """Hangs a model at one of another model's attach points (a missile on a rail)."""
    at = np.array(pos, dtype=float) + _turn(_local(mount, info(mount)['attach'][key], size), yaw)
    put(world, what, tuple(at), yaw)


def extent(mount, second=None, key=None, up=0.0, size=1.0):
    """How far it reaches: (left, right, back, front, bottom, top) in blocks from its pivot, facing front."""
    pts = []
    for mid, base, tilt in ((mount, np.zeros(3), 0.0),) + (((second, _local(mount, info(mount)['attach'][key], size), up),) if second else ()):
        lo, hi = info(mid)['bounds']
        for x in (lo[0], hi[0]):
            for y in (lo[1], hi[1]):
                for z in (lo[2], hi[2]):
                    pts.append(base + _pitch(_local(mid, (x, y, z), size), tilt))
    p = np.array(pts)
    return p[:, 0].min(), p[:, 0].max(), p[:, 2].min(), p[:, 2].max(), p[:, 1].min(), p[:, 1].max()
