"""The font that draws the hull of a smoothly sailing ship.

A ship under way isn't made of blocks: the plugin shows every flat side of it as a few lines of text, and each letter of this
font is the picture of one side of a block. One line of text replaces hundreds of entities, so a big ship stays light for the
game. The pictures stay where they are, in the game and in this pack: the font only names them.

hull-faces.json (made by hull_faces.py from the real game) says which block needs which pictures. Letters are numbered from
FIRST: five for every picture, the whole side and then its four quarters, for slabs and stairs.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
FIRST = 0xE100
LOWER = 2       # every letter starts this far below the top of its line: the game wants no letter higher than it is tall
SPACES = {0xE001: -1, 0xE002: -5, 0xE003: -10, 0xE004: 5, 0xE005: 10, 0xE006: 20, 0xE007: 40, 0xE008: 80, 0xE009: 160, 0xE00A: 320, 0xE00B: 640}


def write(assets, out):
    """Writes the font into the pack, and what the plugin needs to know about it next to the other lists."""
    with open(os.path.join(HERE, 'hull-faces.json')) as f:
        faces = json.load(f)
    providers = [{'type': 'space', 'advances': {chr(c): n for c, n in SPACES.items()}}]
    for n, (name, about) in enumerate(zip(faces['textures'], faces['about'])):
        size, frames = about[0], about[1]
        if any(w != size for w in about[3:4]) or any(w != size // 2 for w in about[4:]):
            raise SystemExit(f'{name} ends in an empty column, so the letters after it would be out of place')
        at = FIRST + 5 * n
        file = name + '.png'
        none = '\0'
        providers.append({'type': 'bitmap', 'file': file, 'height': 10, 'ascent': 7 - LOWER, 'chars': [chr(at)] + [none] * (frames - 1)})
        rest = [none * 2] * (2 * frames - 2)
        providers.append({'type': 'bitmap', 'file': file, 'height': 5, 'ascent': 7 - LOWER, 'chars': [chr(at + 1) + chr(at + 2), none * 2] + rest})
        providers.append({'type': 'bitmap', 'file': file, 'height': 5, 'ascent': 2 - LOWER, 'chars': [none * 2, chr(at + 3) + chr(at + 4)] + rest})
    if FIRST + 5 * len(faces['textures']) > 0xF8FF:
        raise SystemExit('There are more pictures than letters.')
    os.makedirs(os.path.join(assets, 'combinedarms', 'font'), exist_ok=True)
    with open(os.path.join(assets, 'combinedarms', 'font', 'hull.json'), 'w') as f:
        json.dump({'providers': providers}, f, separators=(',', ':'))
    opaque = [1 - a[2] for a in faces['about']]
    with open(out, 'w') as f:
        f.write('{"first": %d, "textures": %d,\n"opaque": %s,\n"shapes": [\n' % (FIRST, len(opaque), json.dumps(opaque, separators=(',', ':'))))
        f.write(',\n'.join(json.dumps(s, separators=(',', ':')) for s in faces['shapes']) + '],\n"blocks": {\n')
        f.write(',\n'.join(f'{json.dumps(b)}: {json.dumps(v, separators=(",", ":"))}' for b, v in faces['blocks'].items()) + '}}\n')
    return len(opaque)
