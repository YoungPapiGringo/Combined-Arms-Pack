"""Writes a Minecraft world: a superflat with blocks, block entities and entities placed in it.

The files use the save layout of Minecraft 1.21 (level.dat of 1.21.4, chunks of 1.21.10). Minecraft and
Paper 26.x convert older worlds when they open them, so they do the move to the new layout themselves.
Blocks are written as "name[prop=value,...]"; anything left out gets the block's default.
"""
import math
import os
import struct
import time
import uuid
import zlib
from random import Random

import tags as n

LEVEL_VERSION, LEVEL_NAME = 4189, '1.21.4'
CHUNK_VERSION = 4556                       # 1.21.10
GROUND = 0                                 # you stand at this height; the grass block is just below
LAYERS = [('bedrock', 1), ('stone', 60), ('dirt', 2), ('grass_block', 1)]     # from y = -64 up to y = -1

DIRS = {'north': (0, 0, -1), 'south': (0, 0, 1), 'west': (-1, 0, 0), 'east': (1, 0, 0), 'up': (0, 1, 0), 'down': (0, -1, 0)}
OPPOSITE = {'north': 'south', 'south': 'north', 'west': 'east', 'east': 'west', 'up': 'down', 'down': 'up'}
LEFT = {'north': 'west', 'west': 'south', 'south': 'east', 'east': 'north'}      # counter-clockwise, seen from above
BLOCK_ENTITIES = {
    'blast_furnace': 'blast_furnace', 'smoker': 'smoker', 'dropper': 'dropper', 'beacon': 'beacon', 'crafter': 'crafter', 'dispenser': 'dispenser',
    'brewing_stand': 'brewing_stand', 'daylight_detector': 'daylight_detector', 'lectern': 'lectern', 'soul_campfire': 'campfire', 'beehive': 'beehive',
    'bee_nest': 'beehive', 'jukebox': 'jukebox', 'barrel': 'barrel',
}


def parse(state):
    if '[' not in state:
        return state, {}
    name, rest = state[:-1].split('[', 1)
    return name, dict(p.split('=') for p in rest.split(',') if p)


def join(name, props):
    return name + ('[' + ','.join(f'{k}={v}' for k, v in sorted(props.items())) + ']' if props else '')


# Copper that would slowly age gets its waxed version, which looks the same in the pack and never changes.
AGES = ('copper_bars', 'copper_bulb', 'copper_chain', 'copper_chest', 'copper_grate', 'copper_lantern', 'lightning_rod')


def lasting(state):
    return 'waxed_' + state if state.split('[')[0] in AGES else state


class World:
    def __init__(self, registry, solid):
        self.blocks = {}
        self.extra = {}                    # block-entity data by position
        self.entities = []
        self.registry = registry           # name -> [allowed values, defaults], from Minecraft's own data
        self.solid = solid                 # function: is this block a full, solid cube?
        self.touched = set()
        self.r = Random(26)

    # ------------------------------------------------------------ blocks
    def set(self, x, y, z, state):
        state = lasting(state)
        name, props = parse(state)
        assert name in self.registry, f'no such block: {name}'
        allowed, _ = self.registry[name]
        for k, v in props.items():
            assert k in allowed and v in allowed[k], f'bad state: {state}'
        self.blocks[(x, y, z)] = state
        self.touched.add((x >> 4, z >> 4))

    def get(self, x, y, z):
        s = self.blocks.get((x, y, z))
        if s is not None:
            return s
        if y >= GROUND:
            return 'air'
        return 'grass_block' if y == GROUND - 1 else 'dirt' if y >= GROUND - 3 else 'stone' if y > -64 else 'bedrock'

    def fill(self, x0, y0, z0, x1, y1, z1, state):
        for x in range(min(x0, x1), max(x0, x1) + 1):
            for y in range(min(y0, y1), max(y0, y1) + 1):
                for z in range(min(z0, z1), max(z0, z1) + 1):
                    self.set(x, y, z, state)

    def door(self, x, y, z, name, facing, hinge='left', opened=False):
        for dy, half in ((0, 'lower'), (1, 'upper')):
            self.set(x, y + dy, z, f'{name}[facing={facing},half={half},hinge={hinge},open={"true" if opened else "false"}]')

    def bed(self, x, y, z, name, facing):
        """(x, y, z) is the foot; the head lies one block further toward facing."""
        dx, _, dz = DIRS[facing]
        self.set(x, y, z, f'{name}[facing={facing},part=foot]')
        self.set(x + dx, y, z + dz, f'{name}[facing={facing},part=head]')

    def sign(self, x, y, z, facing, lines, wall=True, colour='black', wood='spruce'):
        if wall:
            self.set(x, y, z, f'{wood}_wall_sign[facing={facing}]')
        else:
            self.set(x, y, z, f'{wood}_sign[rotation={ {"south": 0, "west": 4, "north": 8, "east": 12}[facing]}]')
        lines = (list(lines) + ['', '', '', ''])[:4]
        blank = {'text': ''}
        front = [dict(text=t, color=c) if isinstance(t, str) and t else blank for t, c in ((l if isinstance(l, tuple) else (l, colour)) for l in lines)]
        self.extra[(x, y, z)] = {
            'id': 'minecraft:sign', 'is_waxed': n.byte(1),
            'front_text': {'messages': front, 'color': 'black', 'has_glowing_text': n.byte(0)},
            'back_text': {'messages': [blank] * 4, 'color': 'black', 'has_glowing_text': n.byte(0)}}

    # ------------------------------------------------------------ entities
    def entity(self, kind, x, y, z, data, yaw=0.0, pitch=0.0):
        u = uuid.UUID(int=self.r.getrandbits(128), version=4).int
        parts = [(u >> s) & 0xFFFFFFFF for s in (96, 64, 32, 0)]
        e = {'id': 'minecraft:' + kind, 'Pos': [n.double(v) for v in (x, y, z)], 'Rotation': [n.single(yaw), n.single(pitch)],
             'Motion': [n.double(0)] * 3, 'Tags': ['ca_show'], 'UUID': n.ints([p - (1 << 32) if p >> 31 else p for p in parts])}
        e.update(data)
        self.entities.append(e)
        self.touched.add((math.floor(x) >> 4, math.floor(z) >> 4))
        return e

    def text(self, x, y, z, words, yaw=0.0, scale=1.0, colour='white', background=0x90101820, width=240, billboard='fixed'):
        lines = {'text': words, 'color': colour}
        if background >= 1 << 31:
            background -= 1 << 32
        self.entity('text_display', x, y, z, {
            'text': lines, 'line_width': n.integer(width), 'background': n.integer(background), 'billboard': billboard, 'view_range': n.single(2),
            'brightness': {'sky': n.integer(15), 'block': n.integer(15)},
            'transformation': transformation(scale=(scale,) * 3)}, yaw)

    def model(self, mid, x, y, z, yaw=0.0, transform=None, glow=False, item='paper', billboard='fixed'):
        """An item display showing one of the pack's models, with the pack's (8, 8, 8) point at x, y, z."""
        light = {'sky': n.integer(15), 'block': n.integer(15 if glow else 0)}
        return self.entity('item_display', x, y, z, {
            'item': {'id': 'minecraft:' + item, 'count': n.integer(1), 'components': {'minecraft:item_model': mid}},
            'item_display': 'none', 'billboard': billboard, 'brightness': light, 'view_range': n.single(4),
            'transformation': transform or transformation()}, yaw)

    # ------------------------------------------------------------ joining up: stairs, fences, panes, walls
    def connect(self):
        """Works out the corner of every stair and the arms of every fence, pane, bar and wall."""
        for pos, s in list(self.blocks.items()):
            name, props = parse(s)
            if name.endswith('_stairs') and 'shape' not in props:
                props['shape'] = self._stair_shape(pos, props)
                self.blocks[pos] = join(name, props)
        for pos, s in list(self.blocks.items()):
            name, props = parse(s)
            group = joins(name)
            if not group or any(d in props for d in ('north', 'south', 'east', 'west')):
                continue
            arms = {}
            for d in ('north', 'south', 'east', 'west'):
                dx, _, dz = DIRS[d]
                other = self.get(pos[0] + dx, pos[1], pos[2] + dz)
                oname = parse(other)[0]
                og = joins(oname)
                arms[d] = self.solid(other) or (og and (og == group or {og, group} <= {'pane', 'wall'}))
            if group == 'wall':
                above = parse(self.get(pos[0], pos[1] + 1, pos[2]))[0]
                tall = self.solid(above) or joins(above) == 'wall'
                for d, on in arms.items():
                    props[d] = ('tall' if tall else 'low') if on else 'none'
                straight = (arms['north'] and arms['south'] and not arms['east'] and not arms['west']) or (arms['east'] and arms['west'] and not arms['north'] and not arms['south'])
                props['up'] = 'false' if straight and not (above != 'air' and not self.solid(above) and joins(above) != 'wall') else 'true'
            else:
                for d, on in arms.items():
                    props[d] = 'true' if on else 'false'
            self.blocks[pos] = join(name, props)

    def _stair_at(self, pos, d):
        dx, dy, dz = DIRS[d]
        name, props = parse(self.get(pos[0] + dx, pos[1] + dy, pos[2] + dz))
        return {'facing': props.get('facing', 'north'), 'half': props.get('half', 'bottom')} if name.endswith('_stairs') else None

    def _stair_shape(self, pos, props):
        f, h = props.get('facing', 'north'), props.get('half', 'bottom')
        across = {'north': 'z', 'south': 'z', 'east': 'x', 'west': 'x'}

        def free(d):
            o = self._stair_at(pos, d)
            return not o or o['facing'] != f or o['half'] != h
        front = self._stair_at(pos, f)
        if front and front['half'] == h and across[front['facing']] != across[f] and free(OPPOSITE[front['facing']]):
            return 'outer_left' if front['facing'] == LEFT[f] else 'outer_right'
        back = self._stair_at(pos, OPPOSITE[f])
        if back and back['half'] == h and across[back['facing']] != across[f] and free(back['facing']):
            return 'inner_left' if back['facing'] == LEFT[f] else 'inner_right'
        return 'straight'

    # ------------------------------------------------------------ saving
    def _chunk(self, cx, cz, cells):
        sections = []
        for sy in range(-4, 20):
            base = sy * 16
            palette, index, data = [], {}, []
            flat = sy < 0
            local = cells.get(sy, {})
            if not flat and not local:
                sections.append({'Y': n.byte(sy), 'block_states': {'palette': [{'Name': 'minecraft:air'}]}, 'biomes': {'palette': ['minecraft:plains']}})
                continue
            for y in range(16):
                default = self.get(1 << 28, base + y, 0)
                for z in range(16):
                    for x in range(16):
                        s = local.get((x, y, z), default)
                        i = index.get(s)
                        if i is None:
                            i = index[s] = len(palette)
                            palette.append(s)
                        data.append(i)
            entry = []
            for s in palette:
                name, props = parse(s)
                full = dict(self.registry[name][1])
                full.update(props)
                e = {'Name': 'minecraft:' + name}
                if full:
                    e['Properties'] = dict(sorted(full.items()))
                entry.append(e)
            states = {'palette': entry}
            if len(palette) > 1:
                bits = max(4, (len(palette) - 1).bit_length())
                per = 64 // bits
                words = []
                for i in range(0, 4096, per):
                    w = 0
                    for k, v in enumerate(data[i:i + per]):
                        w |= v << (k * bits)
                    words.append(w - (1 << 64) if w >> 63 else w)
                states['data'] = n.longs(words)
            sections.append({'Y': n.byte(sy), 'block_states': states, 'biomes': {'palette': ['minecraft:plains']}})
        tiles = []
        for (x, y, z), s in self._by_chunk.get((cx, cz), {}).items():
            name = parse(s)[0]
            kind = BLOCK_ENTITIES.get(name) or ('shulker_box' if name.endswith('shulker_box') else 'chest' if name.endswith('_chest') else None)
            data = self.extra.get((x, y, z)) or ({'id': 'minecraft:' + kind} if kind else None)
            if data:
                tiles.append({**data, 'x': n.integer(x), 'y': n.integer(y), 'z': n.integer(z), 'keepPacked': n.byte(0)})
        return {'DataVersion': n.integer(CHUNK_VERSION), 'xPos': n.integer(cx), 'zPos': n.integer(cz), 'yPos': n.integer(-4), 'Status': 'minecraft:full',
                'LastUpdate': n.long(0), 'InhabitedTime': n.long(0), 'isLightOn': n.byte(0), 'sections': sections, 'block_entities': tiles,
                'block_ticks': [], 'fluid_ticks': [], 'structures': {'References': {}, 'starts': {}}}

    def save(self, folder, name, spawn, yaw=0.0, margin=2):
        """Writes level.dat, region/ and entities/. margin: extra flat chunks round everything placed."""
        self.connect()
        os.makedirs(os.path.join(folder, 'region'), exist_ok=True)
        os.makedirs(os.path.join(folder, 'entities'), exist_ok=True)
        self._by_chunk = {}
        for (x, y, z), s in self.blocks.items():
            self._by_chunk.setdefault((x >> 4, z >> 4), {})[(x, y, z)] = s
        wanted = {(cx + dx, cz + dz) for cx, cz in self.touched for dx in range(-margin, margin + 1) for dz in range(-margin, margin + 1)}
        chunks = {}
        for cx, cz in wanted:
            cells = {}
            for (x, y, z), s in self._by_chunk.get((cx, cz), {}).items():
                cells.setdefault(y >> 4, {})[(x & 15, y & 15, z & 15)] = s
            chunks[(cx, cz)] = self._chunk(cx, cz, cells)
        write_regions(os.path.join(folder, 'region'), chunks)
        groups = {}
        for e in self.entities:
            x, _, z = (v.value for v in e['Pos'])
            groups.setdefault((math.floor(x) >> 4, math.floor(z) >> 4), []).append(e)
        write_regions(os.path.join(folder, 'entities'), {
            pos: {'DataVersion': n.integer(CHUNK_VERSION), 'Position': n.ints(pos), 'Entities': es} for pos, es in groups.items()})
        n.save(os.path.join(folder, 'level.dat'), {'Data': level(name, spawn, yaw)})
        return len(chunks)


def joins(name):
    if name.endswith('_bars') or name.endswith('_pane'):
        return 'pane'
    if name.endswith('_wall'):
        return 'wall'
    if name.endswith('_fence'):
        return 'fence'
    return None


def quaternion(axis, degrees):
    h = math.radians(degrees) / 2
    s = math.sin(h)
    return tuple(s if a == axis else 0.0 for a in 'xyz') + (math.cos(h),)


def transformation(translation=(0, 0, 0), left=(0, 0, 0, 1), scale=(1, 1, 1), right=(0, 0, 0, 1)):
    f = lambda v: [n.single(k) for k in v]
    return {'translation': f(translation), 'left_rotation': f(left), 'scale': f(scale), 'right_rotation': f(right)}


def write_regions(folder, chunks):
    regions = {}
    for (cx, cz), data in chunks.items():
        regions.setdefault((cx >> 5, cz >> 5), {})[(cx & 31) + (cz & 31) * 32] = data
    stamp = 1767139200
    for (rx, rz), items in regions.items():
        where, when, body, sector = bytearray(4096), bytearray(4096), [], 2
        for i, data in sorted(items.items()):
            raw = zlib.compress(n.dump(data), 6)
            blob = struct.pack('>ib', len(raw) + 1, 2) + raw
            blob += b'\0' * (-len(blob) % 4096)
            count = len(blob) // 4096
            assert count < 256
            struct.pack_into('>I', where, i * 4, (sector << 8) | count)
            struct.pack_into('>I', when, i * 4, stamp)
            body.append(blob)
            sector += count
        with open(os.path.join(folder, f'r.{rx}.{rz}.mca'), 'wb') as f:
            f.write(bytes(where) + bytes(when) + b''.join(body))


def level(name, spawn, yaw):
    dims = {
        'minecraft:overworld': {'type': 'minecraft:overworld', 'generator': {'type': 'minecraft:flat', 'settings': {
            'biome': 'minecraft:plains', 'features': n.byte(0), 'lakes': n.byte(0), 'structure_overrides': [],
            'layers': [{'block': 'minecraft:' + b, 'height': n.integer(h)} for b, h in LAYERS]}}},
        'minecraft:the_nether': {'type': 'minecraft:the_nether', 'generator': {'type': 'minecraft:noise', 'settings': 'minecraft:nether',
                                 'biome_source': {'type': 'minecraft:multi_noise', 'preset': 'minecraft:nether'}}},
        'minecraft:the_end': {'type': 'minecraft:the_end', 'generator': {'type': 'minecraft:noise', 'settings': 'minecraft:end', 'biome_source': {'type': 'minecraft:the_end'}}},
    }
    rules = {'doDaylightCycle': 'false', 'doWeatherCycle': 'false', 'doMobSpawning': 'false', 'doPatrolSpawning': 'false', 'doTraderSpawning': 'false',
             'doInsomnia': 'false', 'doFireTick': 'false', 'mobGriefing': 'false', 'keepInventory': 'true', 'spawnRadius': '0', 'commandBlockOutput': 'false'}
    return {
        'DataVersion': n.integer(LEVEL_VERSION), 'version': n.integer(19133), 'initialized': n.byte(1), 'LevelName': name,
        'Version': {'Id': n.integer(LEVEL_VERSION), 'Name': LEVEL_NAME, 'Series': 'main', 'Snapshot': n.byte(0)},
        'GameType': n.integer(1), 'Difficulty': n.byte(0), 'DifficultyLocked': n.byte(0), 'hardcore': n.byte(0), 'allowCommands': n.byte(1),
        'SpawnX': n.integer(spawn[0]), 'SpawnY': n.integer(spawn[1]), 'SpawnZ': n.integer(spawn[2]), 'SpawnAngle': n.single(yaw),
        'Time': n.long(0), 'DayTime': n.long(5000), 'LastPlayed': n.long(int(time.time() * 1000)),
        'clearWeatherTime': n.integer(1000000), 'raining': n.byte(0), 'rainTime': n.integer(1000000), 'thundering': n.byte(0), 'thunderTime': n.integer(1000000),
        'WasModded': n.byte(0), 'ServerBrands': ['vanilla'], 'DataPacks': {'Enabled': ['vanilla'], 'Disabled': []},
        'BorderCenterX': n.double(0), 'BorderCenterZ': n.double(0), 'BorderSize': n.double(59999968), 'BorderSizeLerpTarget': n.double(59999968),
        'BorderSizeLerpTime': n.long(0), 'BorderSafeZone': n.double(5), 'BorderDamagePerBlock': n.double(0.2), 'BorderWarningBlocks': n.double(5), 'BorderWarningTime': n.double(15),
        'GameRules': rules, 'CustomBossEvents': {}, 'ScheduledEvents': [], 'DragonFight': {'NeedsStateScanning': n.byte(1), 'DragonKilled': n.byte(0), 'PreviouslyKilled': n.byte(0)},
        'WanderingTraderSpawnChance': n.integer(25), 'WanderingTraderSpawnDelay': n.integer(24000),
        'WorldGenSettings': {'bonus_chest': n.byte(0), 'generate_features': n.byte(0), 'seed': n.long(26), 'dimensions': dims}}
