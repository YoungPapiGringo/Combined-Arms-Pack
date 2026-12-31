"""Finds everywhere a player can get to on foot: walking, one-block jumps, ladders, hand-opened doors, short drops."""
from collections import deque

OPEN = ('air', 'water', 'ladder', 'vine', 'glow_lichen', 'sculk_vein', 'resin_clump', 'tripwire_hook', 'end_rod', 'cobweb', 'flower_pot')


def passable(state):
    n = state.split('[')[0]
    return n in OPEN or n.endswith(('_door', '_button', '_lantern', '_sign', '_chain', 'lightning_rod', '_amethyst_bud', '_candle', '_banner')) or (n.endswith('trapdoor') and 'open=true' in state)


def half(state):
    n = state.split('[')[0]
    return n.endswith('_slab') and 'type=bottom' in state or n.endswith('_stairs') and 'half=bottom' in state


def walk(w, start, box):
    def ok(p):
        return all(box[i] <= p[i] <= box[i + 3] for i in range(3))

    def room(x, y, z):
        return passable(w.get(x, y, z)) and passable(w.get(x, y + 1, z))

    def ladder(x, y, z):
        return w.get(x, y, z).startswith('ladder')

    def stand(x, y, z):
        low = w.get(x, y - 1, z)
        return room(x, y, z) and (not passable(low) or ladder(x, y, z) or low.startswith('ladder') or low == 'water') and not low.split('[')[0].endswith(('_bars', '_fence', '_wall'))

    seen, todo = {start}, deque([start])
    while todo:
        x, y, z = todo.popleft()
        nxt = []
        if ladder(x, y, z) or w.get(x, y - 1, z).startswith('ladder'):
            nxt += [(x, y + 1, z), (x, y - 1, z)]
        for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            for dy in (1, 0, -1, -2, -3):
                p = (x + dx, y + dy, z + dz)
                if stand(*p):
                    if dy == 1 and not passable(w.get(x, y + 2, z)):
                        continue
                    if dy < 0 and not all(passable(w.get(p[0], k, p[2])) for k in range(p[1], y + 2)):
                        continue
                    nxt.append(p)
                    break
        for p in nxt:
            if p not in seen and ok(p) and room(*p):
                seen.add(p)
                todo.append(p)
    return seen
