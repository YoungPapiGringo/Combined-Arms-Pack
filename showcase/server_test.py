"""Opens the showcase world in a real Minecraft server, tries every command of its data pack, then saves and stops.

python3 showcase/server_test.py <vanilla|paper> <version> <folder holding the world>
python3 showcase/server_test.py convert <version> <folder holding the world>     only brings it into the version's own format
python3 showcase/server_test.py update-<vanilla|paper> <version> <folder holding an older world> <update zip> <first|second|third|fourth|fifth>     which older version it is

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
import zipfile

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
    near = ('forceload add -32 -32 100 32', 'forceload add 80 -96 100 -80', 'forceload add 290 -104 386 -8', 'forceload add 544 -70 575 -50', 'forceload add 24 160 100 208', 'forceload add 144 960 159 975', 'forceload add 176 764 224 830',
            'forceload add -416 704 -384 736', 'forceload add 48 848 64 864', 'forceload add 400 912 415 927', 'forceload add 688 496 712 512', 'forceload add 704 872 728 888', 'forceload add -560 696 -550 704')
    s.send(*near)
    time.sleep(25)
    third, fourth, fifth = older == 'third', older == 'fourth', older == 'fifth'
    craft = [f'execute positioned {x} 0 9 as @n[type=mannequin] run function weapon:{n}' for x, n in ((-28, 'landing_craft'), (24, 'hovercraft'))] if third else [] if fourth else [
        f'execute positioned {x} 0 9 as @n[type=mannequin] run function weapon:{n}' for x, n in ((-28, 'army_tent'), (24, 'over_the_horizon_array'))] if fifth else [
        'execute positioned -14 0 9 as @n[type=mannequin] run function weapon:modern_tank_turret']
    # on land that was empty, on an empty lot, and in an older building
    blocks = {'fourth': ('405 0 922', '-400 0 720', '190 3 800'), 'fifth': ('405 0 922', '720 0 880', '700 3 500')}.get(older, ('560 0 -60', '60 0 180'))
    s.send(*(f'setblock {b} diamond_block' for b in blocks), 'setblock 84 -1 -92 gold_block', 'setblock 30 0 5 emerald_block',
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
        if any('#updated has 6' in line for line in s.lines[begin:]):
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
    own = [('your block is still there', f'execute if block {b} diamond_block', 'Test passed') for b in blocks]
    own += [('the new stand there was left out', 'execute if block 561 -1 -60 grass_block', 'Test passed'), ('that building was left out', 'execute if block 60 -1 200 grass_block', 'Test passed')] if older in ('first', 'second', 'third') else [
        ('the road there was left out', 'execute if block 406 -1 922 grass_block', 'Test passed'), ('the building you changed still stands', 'scoreboard players get #altered ca_id', 'has 1 ')]
    own += [('the lot you built on was left alone', 'execute if block -399 -1 720 grass_block', 'Test passed'), ('the dry dock is gone', 'execute if block 62 -12 850 stone', 'Test passed'),
            ('the build commands are gone', 'function build:naval_pier', '(?i)unknown|find')] if fourth else [
           ('the lot you built on was left alone', 'execute if block 721 -1 880 grass_block', 'Test passed'), ('the shipyard basin is filled in', 'execute if block -555 -2 700 dirt', 'Test passed'),
           ('grass grows on it', 'execute if block -555 -1 700 grass_block', 'Test passed'), ('the free apron is gone', 'execute if block 100 -1 40 #ca:ground', 'Test passed'), ('the old places are gone', 'function go:forts', '(?i)unknown|find')] if fifth else []
    lots = 3 if fifth else 1                                           # the changed fort in the fifth version stands on two new lots
    checks = [('it knew the version', 'scoreboard players get #from ca_id', f"has {['first', 'second', 'third', 'fourth', 'fifth'].index(older) + 1} "),
              *own,
              ('lots left out', 'scoreboard players get #lots ca_id', f'has {lots} '),
              ('one chunk left out', 'scoreboard players get #kept ca_id', 'has 1 '),
              ('another building stands', 'execute if block 151 0 972 fletching_table', 'Test passed'),
              ('your block in the gallery', 'execute if block 84 -1 -92 gold_block', 'Test passed'),
              ('your block elsewhere', 'execute if block 30 0 5 emerald_block', 'Test passed'),
              ('your weapons are there, what left the pack is gone', 'execute if entity @e[tag=ca_model]', 'ount: 7' if older in ('third', 'fourth', 'fifth') else 'ount: 8'),
              ('all this version\'s', 'execute if entity @e[tag=ca_model,tag=!ca_v3]', 'Test failed'),
              ('the CIWS is 4.7 m tall', 'data get entity @n[type=item_display,tag=ca_model,x=5,y=0,z=9] transformation.scale', re.escape(tall)),
              ('new models are up', 'execute if entity @e[type=item_display,tag=ca_b6,x=290,y=-2,z=-104,dx=96,dy=20,dz=96]', 'ount: [2-9][0-9]'),
              ('no old showcase models', 'execute if entity @e[tag=ca_show,tag=!ca_b6]', 'Test failed'),
              ('nothing left without a tag', 'execute if entity @e[type=item_display,tag=!ca_model,tag=!ca_show]', 'Test failed'),
              ('the old names explain themselves', 'function weapon:' + ('hovercraft' if third else 'ciws' if fourth else 'army_tent' if fifth else 'modern_tank_turret'), ''),
              ('a camouflage wall', 'fill 20 0 -9 28 6 -9 waxed_cut_copper', '63 block'),
              ('mixing it', 'execute positioned 24 3 -6 run function ca:mix_camo', ''),
              ('about three quarters became mix blocks', 'fill 20 0 -9 28 6 -9 air replace crimson_hyphae', r'filled (3[2-9]|4\d|5[0-9]) block'),
              ('the rest cleared', 'fill 20 0 -9 28 6 -9 air replace waxed_cut_copper', 'block'),
              ('the update pack is on', 'datapack list enabled', 'CombinedArms-World-Update'),
              ('a second time does nothing', 'function ca:update', '')]
    wrong = 0
    with zipfile.ZipFile(pack) as z:                                   # which older buildings the update found changed
        olds = sorted({os.path.basename(n)[:-11] for n in z.namelist() if f"/update/{'abcde'[['first', 'second', 'third', 'fourth', 'fifth'].index(older)]}/leave/" in n and not n.endswith('_models.mcfunction')})
    begin = len(s.lines)
    s.send(*(f'scoreboard players get #leave_{n} ca_id' for n in olds))
    time.sleep(3)
    print('changed:', [m.group(1) for line in s.lines[begin:] for m in [re.search(r'#leave_(\w+) has 0', line)] if m], 'of', len(olds), 'older buildings')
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
            s.send('execute as @e[tag=ca_show,tag=!ca_b6] run data get entity @s')
            time.sleep(2)
            print('\n'.join('        ' + line[:900] for line in s.lines[begin:]))
    s.send('kill @e[tag=ca_model]', 'save-all flush')
    time.sleep(30)
    s.send('stop')
    s.process.wait(180)
    for line in [line for line in s.lines if re.search(r'ERROR|Exception|Failed|Couldn.t|Unknown|Invalid|not loaded', line)][:40]:
        print('   ', line[:400])
    return 1 if wrong else 0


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
    time.sleep(150)
    asks = ['datapack list', 'gamerule advance_time', 'gamerule spawn_mobs', 'gamerule advance_weather', 'difficulty', 'time query day', 'time query gametime', 'time of minecraft:overworld query time',
            'data get entity @n[type=mannequin,x=0,y=0,z=0]', 'data get entity @n[type=text_display,x=0,y=0,z=0]', 'data get entity @n[type=item_display,x=80,y=0,z=-100] item',
            'data get block 0 0 -5']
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
    begin = len(s.lines)
    s.send('summon armor_stand 0 0 9 {Tags:["tester"],NoGravity:1b}', *(f'execute as @e[tag=tester] run function go:{os.path.basename(p)[:-11]}' for p in sorted(glob.glob(os.path.join(base, 'go', 'function', '*.mcfunction')))),
           'function go:spawn', 'kill @e[tag=tester]')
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
