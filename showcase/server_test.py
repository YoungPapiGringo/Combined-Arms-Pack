"""Opens the showcase world in a real Minecraft server, tries every command of its data pack, then saves and stops.

python3 showcase/server_test.py <vanilla|paper> <version> <folder holding the world>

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
    def __init__(self, folder):
        self.lines = []
        self.process = subprocess.Popen(['java', '-Xmx4G', '-jar', 'server.jar', 'nogui'], cwd=folder, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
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


def main(kind, version, folder):
    with open(os.path.join(folder, 'server.jar'), 'wb') as f:
        f.write(fetch(server_jar(kind, version)))
    with open(os.path.join(folder, 'eula.txt'), 'w') as f:
        f.write('eula=true\n')
    with open(os.path.join(folder, 'server.properties'), 'w') as f:
        f.write(f'level-name={WORLD}\nonline-mode=false\ngamemode=creative\ndifficulty=peaceful\nserver-port=25599\nview-distance=4\nsimulation-distance=4\nmax-tick-time=-1\n')
    s = Server(folder)
    s.wait(r'Done \(', 600)
    print('--- the server is up')
    loads = subprocess.run([sys.executable, os.path.join(HERE, 'verify.py'), '--commands'], capture_output=True, text=True, check=True).stdout.split('\n')
    s.send(*[c for c in loads if c])
    time.sleep(60)
    asks = ['datapack list', 'gamerule advance_time', 'gamerule spawn_mobs', 'gamerule advance_weather', 'difficulty', 'time query daytime',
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
        s.send('execute positioned 0 0 9 as @n[type=mannequin,tag=!ca_model] run function ' + f'{space}:{name}', f'say placed {space}:{name}', 'execute if entity @e[tag=ca_last]',
               'execute positioned 0 0 9 run function ca:up', 'execute positioned 0 0 9 run function ca:remove', 'execute if entity @e[tag=ca_model]')
        time.sleep(0.02)
    s.send('say finished')
    s.wait('finished', 180, begin)
    now, seen = None, {}
    for line in s.lines[begin:]:
        m = re.search(r'placed (\w+:\w+)', line)
        if m:
            now = m.group(1)
        elif now and 'Test' in line:
            seen.setdefault(now, []).append(line.split(': ', 1)[-1].strip())
    for space, name in names:
        parts = 1
        put = os.path.join(base, 'ca', 'function', 'put', space, name + '.mcfunction')
        if os.path.exists(put):
            parts = len(open(put).read().split('\n')) - 1
        got = seen.get(f'{space}:{name}', [])
        if len(got) != 2 or not got[0].endswith(f'ount: {parts}') or 'failed' not in got[1]:
            failed.append((space, name, parts, got))
    print(f'--- data pack: {len(names) - len(failed)} of {len(names)} commands place and remove their parts')
    for f in failed[:15]:
        print('   ', f)
    s.send('save-all flush')
    time.sleep(20)
    s.send('stop')
    s.process.wait(180)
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
    sys.exit(main(*sys.argv[1:4]))
