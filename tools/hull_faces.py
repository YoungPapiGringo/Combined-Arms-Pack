"""Works out which blocks a smoothly sailing ship can show as flat pictures, and with which texture on which side.

A ship under way isn't made of blocks: the plugin draws it. Full blocks, slabs and stairs become pictures in a font (see
hull_font.py), which is far lighter for the game than one entity for every block. This reads the game's own models, and this
pack's, and writes hull-faces.json: names of textures and where they go, never the textures themselves.

    python3 tools/hull_faces.py <the game's client.jar> <the pack folder> hull-faces.json

Needs the real game, so it runs on GitHub (the plugin's "peek" workflow). Run it again after a new version of the game or after
changing what a block of this pack looks like.
"""
import io
import json
import os
import sys
import zipfile

from PIL import Image, ImageChops, ImageStat

DOWN, UP, NORTH, SOUTH, WEST, EAST = range(6)
NAMES = {'down': DOWN, 'up': UP, 'north': NORTH, 'south': SOUTH, 'west': WEST, 'east': EAST}
OUT = [(0, -1, 0), (0, 1, 0), (0, 0, -1), (0, 0, 1), (-1, 0, 0), (1, 0, 0)]
# Seen from outside: which way is right, and which way is down.
RIGHT = [(1, 0, 0), (1, 0, 0), (-1, 0, 0), (1, 0, 0), (0, 0, 1), (0, 0, -1)]
BELOW = [(0, 0, -1), (0, 0, 1), (0, -1, 0), (0, -1, 0), (0, -1, 0), (0, -1, 0)]


class Files:
    """The game's files, with the pack's on top."""

    def __init__(self, jar, pack):
        self.jar = zipfile.ZipFile(jar)
        self.names = set(self.jar.namelist())
        self.pack = pack

    def read(self, path):
        own = os.path.join(self.pack, path)
        if os.path.exists(own):
            return open(own, 'rb').read()
        return self.jar.read(path) if path in self.names else None

    def blocks(self):
        start = 'assets/minecraft/blockstates/'
        return sorted(n[len(start):-5] for n in self.names if n.startswith(start) and n.endswith('.json'))


def split(name):
    return name.split(':', 1) if ':' in name else ('minecraft', name)


class Models:
    def __init__(self, files):
        self.files = files
        self.cache = {}

    def get(self, name):
        """A model with its parents worked in: its elements, and its textures by slot."""
        if name not in self.cache:
            space, path = split(name)
            data = self.files.read(f'assets/{space}/models/{path}.json')
            own = json.loads(data) if data else {}
            parent = self.get(own['parent']) if own.get('parent') and not own['parent'].startswith('builtin') else {'elements': None, 'textures': {}}
            self.cache[name] = {'elements': own.get('elements', parent['elements']), 'textures': {**parent['textures'], **own.get('textures', {})}}
        return self.cache[name]

    def texture(self, model, ref):
        for _ in range(12):
            if isinstance(ref, dict):
                ref = ref.get('sprite')
            if ref is None or not ref.startswith('#'):
                break
            ref = model['textures'].get(ref[1:])
        return None if ref is None or ref.startswith('#') else ':'.join(split(ref))


class Textures:
    def __init__(self, files):
        self.files = files
        self.cache = {}

    def image(self, name):
        if name not in self.cache:
            space, path = split(name)
            data = self.files.read(f'assets/{space}/textures/{path}.png')
            self.cache[name] = Image.open(io.BytesIO(data)).convert('RGBA') if data else None
        return self.cache[name]

    def frame(self, name):
        im = self.image(name)
        return im.crop((0, 0, im.width, im.width)) if im and im.height >= im.width else None

    def turns_well(self, name):
        """Whether it looks about the same a quarter turn round, so nobody sees that it wasn't turned."""
        im = self.frame(name)
        if im is None:
            return False
        rgb = im.convert('RGB')
        return max(sum(ImageStat.Stat(ImageChops.difference(rgb, rgb.rotate(a))).mean) / 3 for a in (90, 180, 270)) < 14

    def about(self, name):
        """Its width, how many pictures are in it, whether it can be looked through, and how wide the font will think it is:
        the whole of it, and its four quarters."""
        im = self.image(name)
        size = im.width
        first = self.frame(name)
        alpha = first.getchannel('A')
        half = size // 2
        cells = [(0, 0, size, size)] + [(x, y, x + half, y + half) for y in (0, half) for x in (0, half)]
        wide = []
        for c in cells:
            box = alpha.crop(c).point(lambda a: 255 if a else 0).getbbox()
            wide.append(box[2] if box else 0)
        return [size, im.height // size, int(alpha.getextrema()[0] < 255), *wide]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def quads(model, models, textures):
    """The quarter faces of a model that is made of half blocks: (direction, middle, texture, quarter), or None."""
    out = []
    if not model['elements']:
        return None
    for e in model['elements']:
        if e.get('rotation') or any(c not in (0, 8, 16) for c in e['from'] + e['to']) or any(a >= b for a, b in zip(e['from'], e['to'])):
            return None
        for side, face in e['faces'].items():
            d = NAMES[side]
            if 'tintindex' in face or face.get('rotation', 0):
                return None
            name = models.texture(model, face['texture'])
            if name is None or textures.frame(name) is None or textures.image(name).width not in (16, 32, 64):
                return None
            # Where it is on the side of the block, in pixels from its top left corner as seen from outside.
            lo, hi = e['from'], e['to']
            plane = hi if sum(OUT[d]) > 0 else lo
            def across(v, axis):
                n = dot(v, axis)
                return n if sum(axis) > 0 else 16 + n
            ps = sorted((across(lo, RIGHT[d]), across(hi, RIGHT[d])))
            qs = sorted((across(lo, BELOW[d]), across(hi, BELOW[d])))
            uv = face.get('uv') or [ps[0], qs[0], ps[1], qs[1]]
            if uv[2] - uv[0] != ps[1] - ps[0] or uv[3] - uv[1] != qs[1] - qs[0] or uv[0] % 8 or uv[1] % 8:
                return None
            axis = next(i for i in range(3) if OUT[d][i])
            for p in range(int(ps[0]), int(ps[1]), 8):
                for q in range(int(qs[0]), int(qs[1]), 8):
                    u, v = int(uv[0] + p - ps[0]) // 8, int(uv[1] + q - qs[0]) // 8
                    if not (0 <= u < 2 and 0 <= v < 2):
                        return None
                    at = [0, 0, 0]
                    at[axis] = plane[axis]
                    for way, n in ((RIGHT[d], p + 4), (BELOW[d], q + 4)):
                        i = next(i for i in range(3) if way[i])
                        at[i] = n if way[i] > 0 else 16 - n
                    out.append((d, tuple(at), name, u + 2 * v))
    return out


def turn(v, x, y):
    """Turns a direction or a place (from the middle of the block) the way blockstates do: first round x, then round y."""
    a, b, c = v
    for _ in range(x // 90 % 4):
        b, c = c, -b                                     # up becomes north
    for _ in range(y // 90 % 4):
        a, c = -c, a                                     # north becomes east
    return a, b, c


def turned(faces, x, y, lock, textures):
    if not x % 360 and not y % 360:
        return faces
    out = []
    for d, at, name, quarter in faces:
        now = OUT.index(turn(OUT[d], x, y))
        place = tuple(n + 8 for n in turn(tuple(n - 8 for n in at), x, y))
        level = now > UP
        if not lock and level and d > UP and not x % 360:
            out.append((now, place, name, quarter))      # it went round with the block, still upright
            continue
        if not lock and not textures.turns_well(name):
            return None
        p = dot(place, RIGHT[now]) % 16 // 8
        q = dot(place, BELOW[now]) % 16 // 8
        out.append((now, place, name, int(p + 2 * q)))
    return out


def main(jar, pack, path):
    files = Files(jar, pack)
    models, textures = Models(files), Textures(files)
    names, shapes, blocks = [], [], {}
    index, known = {}, {}
    for block in files.blocks():
        states = json.loads(files.read(f'assets/minecraft/blockstates/{block}.json'))
        kept = {}
        for when, use in states.get('variants', {}).items():
            use = use[0] if isinstance(use, list) else use
            faces = quads(models.get(use['model']), models, textures)
            faces = faces and turned(faces, use.get('x', 0), use.get('y', 0), use.get('uvlock', False), textures)
            if not faces:
                continue
            slots = []
            shape = []
            for d, at, name, quarter in faces:
                if name not in slots:
                    slots.append(name)
                axis = next(i for i in range(3) if OUT[d][i])
                a, b = (int(at[i]) // 8 for i in range(3) if i != axis)
                shape.append((d, int(at[axis]) // 8, a, b, slots.index(name), quarter))
            shape = tuple(sorted(shape))
            if shape not in known:
                known[shape] = len(shapes)
                shapes.append(shape)
            for name in slots:
                if name not in index:
                    index[name] = len(names)
                    names.append(name)
            kept[when] = [known[shape]] + [index[n] for n in slots]
        if kept:
            blocks[block] = kept
    with open(path, 'w') as f:
        f.write('{\n"textures": ' + json.dumps(names) + ',\n"about": ' + json.dumps([textures.about(n) for n in names], separators=(',', ':')))
        f.write(',\n"shapes": [\n' + ',\n'.join(json.dumps(s, separators=(',', ':')) for s in shapes) + '],\n"blocks": {\n')
        f.write(',\n'.join(f'{json.dumps(b)}: {json.dumps(v, separators=(",", ":"))}' for b, v in blocks.items()) + '}}\n')
    print(len(blocks), 'of', len(files.blocks()), 'blocks;', len(names), 'textures;', len(shapes), 'shapes')
    print('not:', ' '.join(b for b in files.blocks() if b not in blocks))


if __name__ == '__main__':
    main(*sys.argv[1:])
