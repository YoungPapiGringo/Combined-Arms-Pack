"""Opens the showcase world in a real Minecraft server, tries every command of its data pack, then saves and stops.

python3 showcase/server_test.py <vanilla|paper> <version> <folder holding the world>
python3 showcase/server_test.py convert <version> <folder holding the world>     only brings it into the version's own format
python3 showcase/server_test.py update-<vanilla|paper> <version> <folder holding an older world> <update zip> <first|second|third>     which older version it is

Used by the "Showcase world" build on GitHub, where the servers can be downloaded.
"""
import glob
import json
import os
import re
import subprocess
import sys
import threading
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
WORLD = 'CombinedArmsShowcase'
AGENT = {'User-Agent': 'combined-arms-pack world test (github.com/YoungPapiGringo)'}


def fetch(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=120).read()


def server_jar(kind, version):
    if kind == 'paper':
        build = json.loads(fetch(f'https://fill.papermc.io/v3/projects/paper/versions/{version}/builds/latest'))
        print('Paper', version, 'build', build.get('id'))
        return build['downloads']['server:default']['url']
    listing = json.loads(fetch('https://piston-meta.mojang.com/mc/game/version_manifest_v2.json'))
    entry = next(v for v in listing['versions'] if v['id'] == version)
    return json.loads(fetch(entry['url']))['downloads']['server']['url']


class Server:
    def __init__(self, folder, *extra):
        self.lines = []
        self.process = subprocess.Popen(['java', '-Xmx8G', '-jar', 'server.jar', 'nogui', *extra], cwd=folder, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                        stderr=subprocess.STDOUT, text=True, bufsize=1, errors='replace')
        threading.Thread(target=self._read, daemon=True).start()

    def _read(self):
        for line in self.process.stdout:
            self.lines.append(line.rstrip())

    def send(self, *commands):
        for c in commands:
            self.process.stdin.write(c + '\n')
        self.process.stdin.flush()

    def wait(self, pattern, seconds, start=0):
        end = time.time() + seconds
        while time.time() < end:
            for i in range(start, len(self.lines)):
                if re.search(pattern, self.lines[i]):
                    return i
            if self.process.poll() is not None:
                break
            time.sleep(0.3)
        print('\n'.join(self.lines[-80:]))
        raise SystemExit(f'waited for {pattern!r}, but it never came')


def prepare(kind, version, folder):
    with open(os.path.join(folder, 'server.jar'), 'wb') as f:
        f.write(fetch(server_jar(kind, version)))
    with open(os.path.join(folder, 'eula.txt'), 'w') as f:
        f.write('eula=true\n')
    with open(os.path.join(folder, 'server.properties'), 'w') as f:
        f.write(f'level-name={WORLD}\nonline-mode=false\ngamemode=creative\ndifficulty=peaceful\nserver-port=25599\nview-distance=4\nsimulation-distance=4\npause-when-empty-seconds=-1\nmax-tick-time=-1\n')


def convert(version, folder):
    """Opens the world once so it's saved in the version's own format, and nobody has to wait for an upgrade."""
    prepare('vanilla', version, folder)
    s = Server(folder, '--forceUpgrade')
    s.wait(r'Done \(', 900)
    s.send('save-all flush')
    time.sleep(5)
    s.send('stop')
    s.process.wait(180)
    print('\n'.join(line[:200] for line in s.lines if 'pgrad' in line))
    for name in ('session.lock', 'level.dat_old'):
        if os.path.exists(os.path.join(folder, WORLD, name)):
            os.remove(os.path.join(folder, WORLD, name))
    import tags
    print('level.dat:', str(tags.load(open(os.path.join(folder, WORLD, 'level.dat'), 'rb').read()))[:1500])
    for path in sorted(glob.glob(os.path.join(folder, WORLD, 'data', 'minecraft', '*.dat'))):
        if os.path.basename(path)[:-4] in ('game_rules', 'world_gen_settings', 'world_clocks', 'weather'):
            print(os.path.basename(path), str(tags.load(open(path, 'rb').read()))[:1200])
    return 0


def update(kind, version, folder, pack, older):
    """Plays someone who has already built in an older showcase world, then runs the update over it."""
    import shutil
    prepare(kind, version, folder)
    s = Server(folder)
    s.wait(r'Done \(', 600)
    near = ('forceload add -32 -32 100 32', 'forceload add 80 -96 100 -80', 'forceload add 290 -104 386 -8', 'forceload add 544 -70 575 -50', 'forceload add 24 130 100 184', 'forceload add 190 400 210 425')
    s.send(*near)
    time.sleep(25)
    third = older == 'third'
    craft = [f'execute positioned {x} 0 9 as @n[type=mannequin] run function weapon:{n}' for x, n in ((-28, 'landing_craft'), (24, 'hovercraft'))] if third else [
        'execute positioned -14 0 9 as @n[type=mannequin] run function weapon:modern_tank_turret']
    s.send('setblock 560 0 -60 diamond_block', 'setblock 60 0 150 diamond_block', 'setblock 84 -1 -92 gold_block', 'setblock 30 0 5 emerald_block',
           'execute positioned 5 0 9 as @n[type=mannequin] run function weapon:ciws', 'execute positioned 12 0 9 as @n[type=mannequin] run function weapon:missile_rail',
           'execute positioned -8 0 9 as @n[type=mannequin] run function munition:aam', *craft,
           'execute positioned -22 0 9 as @n[type=mannequin] run function weapon:heavy_missile_tubes', 'execute if entity @e[tag=ca_model]')
    time.sleep(3)
    shutil.copy(pack, os.path.join(folder, WORLD, 'datapacks'))
    s.send('reload')
    time.sleep(20)
    s.send('datapack list enabled', 'function ca:update')
    started = time.time()
    for _ in range(300):
        time.sleep(3)
        begin = len(s.lines)
        s.send('scoreboard players get #updated ca_id')
        time.sleep(1)
        if any('#updated has 4' in line for line in s.lines[begin:]):
            break
    else:
        print('\n'.join(line[:300] for line in s.lines[-60:]))
        raise SystemExit('the update never finished')
    print(f'--- the update took {time.time() - started:.0f} seconds')
    begin = len(s.lines)
    s.send('forceload query', *near)
    time.sleep(20)
    print('\n'.join(line[:300] for line in s.lines[begin:begin + 2]))
    models = json.load(open(os.path.join(os.path.dirname(HERE), 'models.json')))['models']
    tall = f"{models['combinedarms:naval/ciws_mount']['scale'][1]:g}"
    checks = [('it knew the version', 'scoreboard players get #from ca_id', f"has {['first', 'second', 'third'].index(older) + 1} "),
              ('your block on new land', 'execute if block 560 0 -60 diamond_block', 'Test passed'),
              ('the new stand there was left out', 'execute if block 561 -1 -60 grass_block', 'Test passed'),
              ('your block on a lot', 'execute if block 60 0 150 diamond_block', 'Test passed'),
              ('that building was left out', 'execute if block 60 -1 178 grass_block', 'Test passed'),
              ('one lot left out', 'scoreboard players get #lots ca_id', 'has 1 '),
              ('one chunk left out', 'scoreboard players get #kept ca_id', 'has 1 '),
              ('another building stands', 'execute if block 196 0 409 stripped_bamboo_block', 'Test passed'),
              ('your block in the gallery', 'execute if block 84 -1 -92 gold_block', 'Test passed'),
              ('your block elsewhere', 'execute if block 30 0 5 emerald_block', 'Test passed'),
              ('your weapons are there, what left the pack is gone', 'execute if entity @e[tag=ca_model]', 'ount: 7' if third else 'ount: 8'),
              ('all this version\'s', 'execute if entity @e[tag=ca_model,tag=!ca_v3]', 'Test failed'),
              ('the CIWS is 4.7 m tall', 'data get entity @n[type=item_display,tag=ca_model,x=5,y=0,z=9] transformation.scale', re.escape(tall)),
              ('new models are up', 'execute if entity @e[type=item_display,tag=ca_b4,x=290,y=-2,z=-104,dx=96,dy=20,dz=96]', 'ount: [2-9][0-9]'),
              ('no old showcase models', 'execute if entity @e[tag=ca_show,tag=!ca_b4]', 'Test failed'),
              ('nothing left without a tag', 'execute if entity @e[type=item_display,tag=!ca_model,tag=!ca_show]', 'Test failed'),
              ('the old names explain themselves', 'function weapon:' + ('hovercraft' if third else 'modern_tank_turret'), ''),
              ('a camouflage wall', 'fill 20 0 -9 28 6 -9 waxed_cut_copper', '63 block'),
              ('mixing it', 'execute positioned 24 3 -6 run function ca:mix_camo', ''),
              ('about three quarters became mix blocks', 'fill 20 0 -9 28 6 -9 air replace crimson_hyphae', r'filled (3[2-9]|4\d|5[0-9]) block'),
              ('the rest cleared', 'fill 20 0 -9 28 6 -9 air replace waxed_cut_copper', 'block'),
              ('the update pack is on', 'datapack list enabled', 'CombinedArms-World-Update'),
              ('a second time does nothing', 'function ca:update', '')]
    wrong = 0
    for what, command, expect in checks:
        begin = len(s.lines)
        s.send(command)
        time.sleep(1.5)
        got = [line for line in s.lines[begin:]]
        ok = not expect or any(re.search(expect, line) for line in got)
        wrong += not ok
        print('ok   ' if ok else 'WRONG', what, '' if ok else [line[:300] for line in got])
        if not ok and 'old showcase' in what:
            begin = len(s.lines)
            s.send('execute as @e[tag=ca_show,tag=!ca_b4] run data get entity @s')
            time.sleep(2)
            print('\n'.join('        ' + line[:900] for line in s.lines[begin:]))
    s.send('kill @e[tag=ca_model]', 'save-all flush')
    time.sleep(30)
    s.send('stop')
    s.process.wait(180)
    for line in [line for line in s.lines if re.search(r'ERROR|Exception|Failed|Couldn.t|Unknown|Invalid|not loaded', line)][:40]:
        print('   ', line[:400])
    return 1 if wrong else 0


def buildings(s):
    """Puts every building down on empty land with its own command, each facing another way, and compares it with the plan."""
    import random
    sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'tools'))
    import templates
    import view
    import world
    registry = view.registry()
    plans = templates.drawn(world.World(registry, lambda b: view.is_cube(b, registry)))
    r, wrong = random.Random(4), []
    for i, (name, plan) in enumerate(plans.items()):
        face, yaw = (('north', 180), ('east', -90), ('south', 0), ('west', 90))[i % 4]
        px, pz = 3000 + (i % 4) * 500, 3000 + (i // 4) * 500
        spot = {'north': lambda right, ahead: (px + right, pz - ahead), 'south': lambda right, ahead: (px - right, pz + ahead),
                'east': lambda right, ahead: (px + ahead, pz + right), 'west': lambda right, ahead: (px - ahead, pz - right)}[face]
        s.send(f'forceload add {px} {pz}')
        time.sleep(1.5)
        s.send(f'summon armor_stand {px}.5 0 {pz}.5 {{Tags:["tester"],NoGravity:1b,Rotation:[{yaw}f,0f]}}')
        time.sleep(0.3)
        begin = len(s.lines)
        s.send(f'execute as @e[tag=tester] at @s run function build:{name}', 'execute if entity @e[tag=ca_ghost]', 'execute as @e[tag=tester] at @s run function build:yes')
        for _ in range(60):
            time.sleep(1)
            at = len(s.lines)
            s.send('execute if entity @e[type=marker,tag=ca_site]')
            time.sleep(0.4)
            if any('Test failed' in line for line in s.lines[at:]):
                break
        cells = r.sample([(p, b) for p, b in sorted(plan.blocks.items()) if b.split('[')[0] not in ('air', 'water')], 14)
        side, half = max(plan.wide, plan.long) + 16, plan.wide // 2 + 16
        asks = [f'forceload add {px - side} {pz - side} {px + side} {pz + side}'] if side < 120 else [f'forceload add {min(px, spot(0, side)[0]) - half} {min(pz, spot(0, side)[1]) - half} {max(px, spot(0, side)[0]) + half} {max(pz, spot(0, side)[1]) + half}']
        s.send(*asks)
        time.sleep(2.5)
        begin2 = len(s.lines)
        for (x, y, z), block in cells:
            a, b = spot(x - plan.wide // 2, plan.long - 1 - z + templates.AHEAD)
            s.send(f'execute if block {a} {y} {b} {block.split("[")[0]}')
        s.send('execute if entity @e[tag=ca_model,scores={ca_id=1..}]', 'execute if entity @e[tag=ca_new]', 'say counted')
        s.wait('counted', 60, begin2)
        lines = s.lines[begin2:]
        good = sum('Test passed' in line and 'ount' not in line for line in lines)
        count = [line for line in lines if 'ount: ' in line]
        things = len(plan.entities)
        ghosts = any('ount: ' in line for line in s.lines[begin:begin2])
        fine = good == len(cells) and ghosts and (things == 0 or bool(count) and count[0].endswith(f'ount: {things}'))
        if not fine:
            wrong.append((name, face, f'{good} of {len(cells)} blocks', f'{things} things', [c.split(": ", 1)[-1] for c in count], [line[:200] for line in s.lines[begin:] if re.search('rror|not loaded|nknown|nvalid', line)][:4]))
        s.send('kill @e[tag=ca_model]', 'kill @e[tag=tester]', *(a.replace(' add ', ' remove ') for a in asks), f'forceload remove {px} {pz}')
        time.sleep(0.5)
    print(f'--- buildings: {len(plans) - len(wrong)} of {len(plans)} go up as planned')
    for w in wrong:
        print('   ', w)
    return wrong


def main(kind, version, folder, *more):
    if kind == 'convert':
        return convert(version, folder)
    if kind.startswith('update-'):
        return update(kind[7:], version, folder, more[0], more[1])
    prepare(kind, version, folder)
    s = Server(folder)
    s.wait(r'Done \(', 600)
    print('--- the server is up')
    loads = subprocess.run([sys.executable, os.path.join(HERE, 'verify.py'), '--commands'], capture_output=True, text=True, check=True).stdout.split('\n')
    s.send(*[c for c in loads if c])
    time.sleep(60)
    asks = ['datapack list', 'gamerule advance_time', 'gamerule spawn_mobs', 'gamerule advance_weather', 'difficulty', 'time query day', 'time query gametime', 'time of minecraft:overworld query time',
            'data get entity @n[type=mannequin,x=0,y=0,z=0]', 'data get entity @n[type=text_display,x=0,y=0,z=0]', 'data get entity @n[type=item_display,x=80,y=0,z=-100] item',
            'data get block 0 0 -5', 'execute if block -28 12 74 lodestone']
    begin = len(s.lines)
    s.send(*asks, 'say asked')
    s.wait('asked', 60, begin)
    print('\n'.join(line[:700] for line in s.lines[begin:]))

    # the data pack: each placing command should leave its parts behind, and ca:remove should take them away
    base = os.path.join(folder, WORLD, 'datapacks', 'combined-arms-models', 'data')
    failed = []
    names = [(space, os.path.basename(p)[:-11]) for space in ('weapon', 'munition', 'crew') for p in sorted(glob.glob(os.path.join(base, space, 'function', '*.mcfunction')))]
    begin = len(s.lines)
    for space, name in names:
        s.send('execute positioned 0 0 9 as @n[type=mannequin,tag=!ca_model] run function ' + f'{space}:{name}', f'scoreboard players set placed.{space}.{name} ca_id 1', 'execute if entity @e[tag=ca_last]',
               'execute positioned 0 0 9 run function ca:up', 'execute positioned 0 0 9 run function ca:remove', 'execute if entity @e[tag=ca_model]')
        time.sleep(0.02)
    s.send('scoreboard players set finished ca_id 1')
    s.wait('finished', 180, begin)
    time.sleep(2)
    now, seen = None, {}
    for line in s.lines[begin:]:
        m = re.search(r'placed\.(\w+)\.(\w+)', line)
        if m:
            now = m.group(1) + ':' + m.group(2)
        elif now and 'Test' in line:
            seen.setdefault(now, []).append(line.split(': ', 1)[-1].strip())
    for space, name in names:
        parts = 1
        put = os.path.join(base, 'ca', 'function', 'put', space, name + '.mcfunction')
        if os.path.exists(put):
            parts = len(open(put).read().split('\n')) - 1
        got = seen.get(f'{space}:{name}', [])
        got = got[:2] if len(got) == 3 else got
        if len(got) != 2 or not got[0].endswith(f'ount: {parts}') or 'failed' not in got[1]:
            failed.append((space, name, parts, got))
    print(f'--- data pack: {len(names) - len(failed)} of {len(names)} commands place and remove their parts')
    for f in failed[:15]:
        print('   ', f)
    failed += buildings(s)
    begin = len(s.lines)
    s.send('summon armor_stand 0 0 9 {Tags:["tester"],NoGravity:1b}', *(f'execute as @e[tag=tester] run function go:{os.path.basename(p)[:-11]}' for p in sorted(glob.glob(os.path.join(base, 'go', 'function', '*.mcfunction')))),
           'function go:spawn', 'function build:menu', 'function build:no', 'kill @e[tag=tester]')
    time.sleep(3)
    print('--- going places:', *(line[:200] for line in s.lines[begin:begin + 6]), sep='\n    ')
    s.send('save-all flush')
    time.sleep(40)
    s.send('stop')
    s.process.wait(300)
    trouble = [line for line in s.lines if re.search(r'ERROR|Exception|Failed|Couldn.t|Unknown|WARN', line)]
    print(f'--- {len(trouble)} warnings and errors in the log')
    for line in trouble[:60]:
        print('   ', line[:400])
    print('--- first lines of the log')
    print('\n'.join(line[:300] for line in s.lines[:60]))
    for path in sorted(glob.glob(os.path.join(folder, WORLD, '**'), recursive=True)):
        if os.path.isfile(path) and 'datapacks' not in path:
            print(os.path.relpath(path, folder), os.path.getsize(path))
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:]))
