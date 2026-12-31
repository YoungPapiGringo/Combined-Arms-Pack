"""Draws preview pictures of the pack's models and materials, straight from the files in pack/.

Run from the repository root:  python3 tools/preview.py
Writes, in previews/:
  materials.png     every retextured block with its naval name
  markings.png      insignia, deck markings and hull numbers
  fittings.png      placed helm, engines and ship fittings
  weapons.png       guns and launchers assembled, as the plugin will put them together
  sensors.png, aircraft.png, munitions.png, vehicles.png, submarine_and_deck.png, effects.png
  camouflage.png    waxed-copper camouflage, containers, fences, doors and flags
  parts.png         placed vehicle parts, cargo and furniture
  crew.png          one of each crew role, and the four faces
  warship.png, harbour.png   example scenes built only from the pack
It's a simple renderer (orthographic camera, one light, depth buffer), meant to check shapes,
proportions and textures before testing in Minecraft.
"""
import json
import math
import os

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFont

import blocks as bk
import generate as gen
import skins
import extra_blocks
import extra_models
import waxed

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACK = os.path.join(ROOT, 'pack')
OUT = os.path.join(ROOT, 'previews')
BG = (226, 230, 233, 255)

_tex_cache = {}
try:
    FONT = ImageFont.truetype('DejaVuSans.ttf', 12)
    SMALL = ImageFont.truetype('DejaVuSans.ttf', 10)
except OSError:
    FONT = SMALL = ImageFont.load_default()


def texture(ref):
    ns, path = ref.split(':', 1) if ':' in ref else ('minecraft', ref)
    if ns == 'cache':
        return _tex_cache[path]
    file = os.path.join(PACK, 'assets', ns, 'textures', path + '.png')
    if file not in _tex_cache:
        im = Image.open(file).convert('RGBA')
        if os.path.exists(file + '.mcmeta'):              # animated: show the first frame
            im = im.crop((0, 0, im.width, im.width))
        _tex_cache[file] = im
    return _tex_cache[file]


def load_model(mid, folder='item'):
    ns, path = mid.split(':', 1)
    return json.load(open(os.path.join(PACK, 'assets', ns, 'models', folder, path + '.json')))


def block_model(path):
    return load_model('combinedarms:' + path, 'block')


def rot_matrix(axis, angle):
    a = math.radians(angle)
    c, s = math.cos(a), math.sin(a)
    if axis == 'x':
        return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
    if axis == 'y':
        return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def face_corners(face, f, t):
    """Corners in texture order: top-left, top-right, bottom-right, bottom-left."""
    x0, y0, z0 = f
    x1, y1, z1 = t
    return np.array({
        'north': [(x1, y1, z0), (x0, y1, z0), (x0, y0, z0), (x1, y0, z0)],
        'south': [(x0, y1, z1), (x1, y1, z1), (x1, y0, z1), (x0, y0, z1)],
        'west': [(x0, y1, z0), (x0, y1, z1), (x0, y0, z1), (x0, y0, z0)],
        'east': [(x1, y1, z1), (x1, y1, z0), (x1, y0, z0), (x1, y0, z1)],
        'up': [(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)],
        'down': [(x0, y0, z1), (x1, y0, z1), (x1, y0, z0), (x0, y0, z0)],
    }[face], dtype=float)


def model_faces(model, pivot=(8, 8, 8), scale=(1, 1, 1), position=(0, 0, 0), yaw=0.0, pitch=0.0):
    """World-space faces of a model: units become blocks (/16), scaled about the pivot, then
    pitched (about X) and turned (about Y) at the pivot, then moved to position."""
    tex = model['textures']

    def resolve(var):
        while var.startswith('#'):
            var = tex[var[1:]]
        return var

    pv = np.array(pivot, dtype=float)
    sc = np.array(scale, dtype=float)
    turn = rot_matrix('y', yaw) @ rot_matrix('x', pitch)
    out = []
    for e in model['elements']:
        r = e.get('rotation')
        for face, spec in e.get('faces', {}).items():
            p = face_corners(face, e['from'], e['to'])
            if r:
                o = np.array(r['origin'], dtype=float)
                p = (p - o) @ rot_matrix(r['axis'], r['angle']).T + o
            p = ((p - pv) * sc / 16.0) @ turn.T + np.array(position, dtype=float)
            out.append((p, resolve(spec['texture']), list(spec.get('uv', [0, 0, 16, 16])) + [spec.get('rotation', 0)]))
    return out


def cube_faces(block_texture, pos, sides=None):
    """A full block at integer position pos, textured like a vanilla cube (optional per-face textures)."""
    x, y, z = pos
    out = []
    for face in ('north', 'south', 'west', 'east', 'up', 'down'):
        t = (sides or {}).get(face, block_texture)
        if t is None:
            continue
        p = face_corners(face, (0, 0, 0), (16, 16, 16)) / 16.0 + np.array([x, y, z], dtype=float)
        out.append((p, t, [0, 0, 16, 16]))
    return out


def homography(src, dst):
    """Coefficients for PIL's PERSPECTIVE transform mapping dst (output) points to src (input) points."""
    a, b = [], []
    for (x, y), (u, v) in zip(dst, src):
        a.append([x, y, 1, 0, 0, 0, -u * x, -u * y])
        a.append([0, 0, 0, x, y, 1, -v * x, -v * y])
        b += [u, v]
    return np.linalg.solve(np.array(a, dtype=float), np.array(b, dtype=float))


def render(faces, size=360, yaw=-45, pitch=30, frame=None, background=None):
    """faces: list of (corners 4x3 in blocks, texture id, uv). Returns an RGBA image."""
    allp = np.vstack([f[0] for f in faces])
    lo, hi = allp.min(0), allp.max(0)
    centre = (lo + hi) / 2
    yr, pr = math.radians(yaw), math.radians(pitch)
    fwd = np.array([math.sin(-yr) * math.cos(pr), -math.sin(pr), math.cos(-yr) * math.cos(pr)])
    fwd /= np.linalg.norm(fwd)
    right = np.cross(fwd, [0, 1, 0])
    right /= np.linalg.norm(right)
    up = np.cross(right, fwd)
    extent = frame or (np.linalg.norm(hi - lo) * 1.05)
    k = 2
    W = size * k
    px = W / extent
    light = np.array([-0.4, 0.9, -0.6])
    light /= np.linalg.norm(light)
    colour = np.zeros((W, W, 4), dtype=float)
    if background:
        colour[:, :] = background
    zbuf = np.full((W, W), np.inf)
    for corners, tex_id, uv in faces:
        normal = np.cross(corners[1] - corners[0], corners[3] - corners[0])
        n = np.linalg.norm(normal)
        if n < 1e-12:
            continue
        normal = -normal / n          # texture corner order runs clockwise seen from outside
        if np.dot(normal, -fwd) <= 1e-6:
            continue
        rel = corners - centre
        sx = rel @ right * px + W / 2
        sy = -(rel @ up) * px + W / 2
        pd = rel @ fwd
        quad = list(zip(sx, sy))
        img = texture(tex_id)
        w, h = img.size
        u0, v0, u1, v1 = uv[:4]
        src = [(u0 * w / 16, v0 * h / 16), (u1 * w / 16, v0 * h / 16), (u1 * w / 16, v1 * h / 16), (u0 * w / 16, v1 * h / 16)]
        turns = (uv[4] // 90 if len(uv) > 4 else 0) % 4             # a face's picture can be turned
        src = src[4 - turns:] + src[:4 - turns]
        if sx.max() - sx.min() < 0.5 or sy.max() - sy.min() < 0.5:
            continue
        bx0, by0 = max(0, int(math.floor(sx.min()))), max(0, int(math.floor(sy.min())))
        bx1, by1 = min(W, int(math.ceil(sx.max())) + 1), min(W, int(math.ceil(sy.max())) + 1)
        if bx1 <= bx0 or by1 <= by0:
            continue
        local = [(qx - bx0, qy - by0) for qx, qy in quad]
        try:
            coeffs = homography(src, local)
            a, b, c = np.linalg.solve(np.array([[sx[0], sy[0], 1], [sx[1], sy[1], 1], [sx[2], sy[2], 1]]), pd[:3])
        except np.linalg.LinAlgError:
            continue
        box = (bx1 - bx0, by1 - by0)
        warped = np.asarray(img.transform(box, Image.PERSPECTIVE, tuple(coeffs), Image.NEAREST)).astype(float)
        mask = Image.new('L', box, 0)
        ImageDraw.Draw(mask).polygon(local, fill=255)
        alpha = warped[:, :, 3] / 255.0
        inside = (np.asarray(mask) > 0) & (alpha > 0.03)
        gy, gx = np.mgrid[by0:by1, bx0:bx1]
        dz = a * (gx + 0.5) + b * (gy + 0.5) + c
        region = zbuf[by0:by1, bx0:bx1]
        write = inside & (dz < region - 1e-4)
        shade = 0.55 + 0.45 * max(0.0, float(np.dot(normal, light)))
        col = colour[by0:by1, bx0:bx1]
        rgb = warped[:, :, :3] * shade
        al = alpha[..., None]
        blended = rgb * al + col[:, :, :3] * (1 - al)      # see-through textures (glass, grating)
        col[write, :3] = blended[write]
        col[write, 3] = np.maximum(col[write, 3], 255 * alpha[write])
        opaque = write & (alpha > 0.9)
        region[opaque] = dz[opaque]
    colour = close_cracks(colour)
    img = Image.fromarray(np.clip(colour, 0, 255).astype(np.uint8), 'RGBA')
    return img.resize((size, size), Image.LANCZOS)


def close_cracks(c):
    """Fills single-pixel gaps between neighbouring faces (a drawing artefact, not in the models)."""
    empty = c[:, :, 3] < 1
    total, count = np.zeros_like(c), np.zeros(c.shape[:2])
    for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)):
        n = np.roll(c, (dy, dx), (0, 1))
        solid = n[:, :, 3] > 200
        total += n * solid[..., None]
        count += solid
    fill = empty & (count >= 5)
    c[fill] = total[fill] / count[fill][:, None]
    return c


def on_background(img):
    bg = Image.new('RGBA', img.size, BG)
    bg.alpha_composite(img)
    return bg


def label(img, text):
    d = ImageDraw.Draw(img)
    d.rectangle([0, img.height - 18, img.width, img.height], fill=(255, 255, 255, 230))
    d.text((6, img.height - 16), text, fill=(0, 0, 0, 255), font=FONT)
    return img


def sheet(tiles, cols, cell):
    rows = math.ceil(len(tiles) / cols)
    out = Image.new('RGB', (cols * (cell + 4) + 4, rows * (cell + 4) + 4), (255, 255, 255))
    for i, t in enumerate(tiles):
        out.paste(t.convert('RGB'), (4 + (i % cols) * (cell + 4), 4 + (i // cols) * (cell + 4)))
    return out


def assembled(manifest, mount, barrel, attach_key, elevation=10.0, yaw=0.0):
    """Mount and barrel put together the way the plugin will: barrel root at the mount's attach point.
    Positive elevation raises the muzzle."""
    mm, bm = manifest['models'][mount], manifest['models'][barrel]
    mscale, bscale = mm['scale'], bm['scale']
    faces = model_faces(load_model(mount), mm['pivot'], mscale, (0, 0, 0), yaw)
    ax = (np.array(mm['attach'][attach_key], dtype=float) - np.array(mm['pivot'])) * np.array(mscale) / 16.0
    ax = rot_matrix('y', yaw) @ ax
    faces += model_faces(load_model(barrel), bm['pivot'], bscale, ax, yaw, pitch=elevation)
    return faces


def voxel_faces(blocks):
    """Faces of a set of full blocks, leaving out faces hidden between two opaque blocks.
    blocks: {(x, y, z): texture or {face: texture}}; see-through blocks keep all faces."""
    see_through = ('glass', 'copper_grate', 'lattice', 'netting', 'grating')
    out = []
    offsets = {'north': (0, 0, -1), 'south': (0, 0, 1), 'west': (-1, 0, 0), 'east': (1, 0, 0),
               'up': (0, 1, 0), 'down': (0, -1, 0)}
    for pos, tex in blocks.items():
        sides = tex if isinstance(tex, dict) else {}
        base = tex if isinstance(tex, str) else sides.get('all')
        for face, (dx, dy, dz) in offsets.items():
            n = blocks.get((pos[0] + dx, pos[1] + dy, pos[2] + dz))
            nt = n if isinstance(n, str) else (n or {}).get('all', '')
            if n is not None and not any(k in nt for k in see_through):
                continue
            t = sides.get(face, base)
            if t:
                p = face_corners(face, (0, 0, 0), (16, 16, 16)) / 16.0 + np.array(pos, dtype=float)
                out.append((p, t, [0, 0, 16, 16]))
    return out


MB = 'minecraft:block/'
CB = 'combinedarms:block/'

# (label, mount, second part, attach point, elevation)
ASSEMBLIES = {
    'weapons_modern': [
        ('5-inch gun', 'naval/gun_5in_mount', 'naval/gun_5in_barrel', 'barrel', 12),
        ('76 mm gun', 'naval/gun_76mm_mount', 'naval/gun_76mm_barrel', 'barrel', 15),
        ('CIWS', 'naval/ciws_mount', 'naval/ciws_barrels', 'barrels', 12),
        ('30 mm gatling', 'naval/gatling_30mm_mount', 'naval/gatling_30mm_barrels', 'barrels', 12),
        ('30 mm gun', 'naval/gun_30mm_mount', 'naval/gun_30mm_barrel', 'barrel', 10),
        ('Railgun', 'naval/railgun_mount', 'naval/railgun_barrel', 'barrel', 5),
        ('Laser', 'naval/laser_mount', 'naval/laser_head', 'head', 20),
        ('Point-defence missiles', 'naval/sam_launcher_mount', 'naval/sam_launcher_box', 'launcher', 25),
        ('Vertical launcher (8 cells)', 'naval/vls_8cell', None, None, 0),
        ('Twin-arm launcher', 'naval/twin_arm_mount', 'naval/twin_arm_rails', 'arms', 20),
        ('Anti-ship missile launcher', 'naval/ssm_launcher', None, None, 0),
        ('Heavy missile tubes', 'naval/heavy_ssm_ramp', 'naval/heavy_ssm_tubes', 'tubes', 18),
        ('Triple torpedo tubes', 'naval/torpedo_tubes_triple', None, None, 0),
        ('Anti-submarine rockets', 'naval/asw_rocket_mount', 'naval/asw_rocket_launcher', 'launcher', 30),
        ('Decoy launcher', 'naval/decoy_launcher', None, None, 0),
    ],
    'weapons_ww2': [
        ('16-inch triple turret', 'naval/triple_turret_16in', 'naval/triple_turret_16in_barrels', 'barrels', 10),
        ('15-inch twin turret', 'naval/twin_turret_15in', 'naval/twin_turret_15in_barrels', 'barrels', 10),
        ('Twin turret', 'naval/twin_turret_ww2', 'naval/twin_turret_ww2_barrels', 'barrels', 10),
        ('Twin 5-inch/38', 'naval/gun_5in38_twin', 'naval/gun_5in38_twin_barrels', 'barrels', 25),
        ('Casemate gun', 'naval/casemate_gun', None, None, 0),
        ('Quad 40 mm', 'naval/aa_40mm_quad_mount', 'naval/aa_40mm_quad_barrels', 'barrels', 30),
        ('Eight-barrel pom-pom', 'naval/pom_pom_mount', 'naval/pom_pom_barrels', 'barrels', 30),
        ('Quad 20 mm', 'naval/aa_20mm_quad_mount', 'naval/aa_20mm_quad_barrels', 'barrels', 30),
        ('Triple 25 mm', 'naval/aa_25mm_triple_mount', 'naval/aa_25mm_triple_barrels', 'barrels', 35),
        ('20 mm cannon', 'naval/aa_20mm_mount', 'naval/aa_20mm_barrel', 'barrel', 25),
        ('Quintuple torpedo tubes', 'naval/torpedo_tubes_quint', None, None, 0),
        ('Hedgehog', 'naval/hedgehog', None, None, 0),
        ('Depth-charge rack', 'naval/depth_charge_rack', None, None, 0),
        ('Depth-charge thrower', 'naval/k_gun', None, None, 0),
        ('Aircraft catapult', 'naval/catapult', None, None, 0),
    ],
    'submarine_and_deck': [
        ('Submarine deck gun', 'naval/deck_gun_mount', 'naval/deck_gun_barrel', 'barrel', 8),
        ('Periscope', 'submarine/periscope', None, None, 0),
        ('Snorkel', 'submarine/snorkel', None, None, 0),
        ('Sensor mast', 'submarine/sensor_mast', None, None, 0),
        ('Torpedo door', 'submarine/torpedo_door', None, None, 0),
        ('Searchlight', 'naval/searchlight_mount', 'naval/searchlight_lamp', 'lamp', 15),
        ('Inflatable boat', 'naval/rhib', None, None, 0),
        ('Lifeboat', 'naval/lifeboat', None, None, 0),
        ('Deck crane', 'naval/crane_mount', 'naval/crane_jib', 'jib', 30),
        ('Anchor', 'naval/anchor', None, None, 0),
    ],
    'vehicles': [
        ('120 mm tank gun', 'tank/gun_modern', None, None, 0),
        ('125 mm tank gun', 'tank/gun_125mm', None, None, 0),
        ('75 mm tank gun', 'tank/gun', None, None, 0),
        ('88 mm tank gun', 'tank/gun_88mm', None, None, 0),
        ('Tank autocannon', 'tank/autocannon', None, None, 0),
        ('Twin 35 mm tank guns', 'tank/aa_guns', None, None, 0),
        ('155 mm tank howitzer', 'tank/gun_155mm', None, None, 0),
        ('Roof machine gun', 'tank/roof_gun', None, None, 0),
        ('Anti-aircraft gun', 'base/flak_mount', 'base/flak_barrel', 'barrel', 40),
        ('Quad machine guns', 'base/quad_50_mount', 'base/quad_50_guns', 'guns', 25),
        ('Howitzer', 'base/howitzer_carriage', 'base/howitzer_barrel', 'barrel', 25),
        ('Coastal gun', 'base/coastal_gun_mount', 'base/coastal_gun_barrel', 'barrel', 10),
        ('Missile battery', 'base/sam_battery_mount', 'base/sam_battery_launcher', 'launcher', 45),
        ('Rocket artillery', 'base/rocket_artillery_mount', 'base/rocket_artillery_pod', 'launcher', 35),
        ('Anti-tank missile', 'base/atgm_launcher', None, None, 0),
        ('Mortar', 'base/mortar', None, None, 0),
        ('Machine-gun nest', 'base/bunker_gun', None, None, 0),
        ('Tank trap', 'base/tank_trap', None, None, 0),
        ('Shell pallet', 'base/ammo_pallet', None, None, 0),
        ('Ground radar', 'sensor/radar_trailer', None, None, 0),
    ],
    'sensors': [
        ('Air-search radar', 'sensor/radar_base', 'sensor/radar_air_search', 'antenna', 0),
        ('Long-range radar', 'sensor/radar_base', 'sensor/radar_long_range', 'antenna', 0),
        ('Navigation radar', 'sensor/radar_base', 'sensor/radar_navigation', 'antenna', 0),
        ('WW2 radar', 'sensor/radar_base', 'sensor/radar_ww2', 'antenna', 0),
        ('Phased-array panel', 'sensor/radar_phased_array', None, None, 0),
        ('Fire-control radar', 'sensor/fire_control_modern', None, None, 0),
        ('WW2 gun director', 'sensor/gun_director_ww2', None, None, 0),
        ('Camera turret', 'sensor/camera_turret', None, None, 0),
    ],
    'aircraft': [
        ('Helicopter rotor', 'aircraft/main_rotor', None, None, 0),
        ('Tail rotor', 'aircraft/tail_rotor', None, None, 0),
        ('Propeller, 4 blades', 'aircraft/propeller', None, None, 0),
        ('Propeller, 3 blades', 'aircraft/propeller_three_blade', None, None, 0),
        ('Jet nozzle', 'aircraft/jet_nozzle', None, None, 0),
        ('Wing gun', 'aircraft/wing_gun', None, None, 0),
        ('Rocket pod', 'aircraft/rocket_pod', None, None, 0),
        ('Gun pod', 'aircraft/gun_pod', None, None, 0),
        ('Missile rail', 'aircraft/missile_rail', 'munition/aam', 'missile', 0),
        ('Quad launcher', 'aircraft/quad_launcher', None, None, 0),
        ('Bomb rack', 'aircraft/bomb_rack', None, None, 0),
        ('Drop tank', 'aircraft/drop_tank', None, None, 0),
        ('Targeting pod', 'aircraft/targeting_pod', None, None, 0),
        ('Ball turret', 'aircraft/ball_turret', 'aircraft/ball_turret_guns', 'guns', 0),
        ('Tail turret', 'aircraft/tail_turret', 'aircraft/tail_turret_guns', 'guns', 0),
        ('Chin turret', 'aircraft/chin_turret', 'aircraft/chin_gun', 'gun', -8),
        ('Door gun', 'aircraft/door_gun', None, None, 0),
        ('Ejection seat', 'aircraft/ejection_seat', None, None, 0),
    ],
    'munitions': [(n.replace('_', ' '), 'munition/' + n, None, None, 0) for n in (
        'shell', 'shell_heavy', 'tank_shell', 'tank_sabot', 'tracer', 'mortar_round', 'rocket', 'artillery_rocket', 'atgm', 'aam', 'sam', 'missile',
        'missile_heavy', 'cruise_missile', 'missile_hypersonic', 'torpedo', 'torpedo_light', 'torpedo_aerial', 'asw_rocket', 'hedgehog_round',
        'depth_charge', 'bomb', 'bomb_small', 'bomb_heavy', 'bomb_cluster', 'glide_bomb', 'drone_attack', 'drone_recon', 'naval_mine', 'land_mine',
        'sonobuoy', 'flare')],
    'effects': [(n.replace('_', ' '), 'effect/' + n, None, None, 0) for n in (
        'muzzle_flash_1', 'explosion_1', 'explosion_3', 'explosion_4', 'explosion_6', 'smoke_2', 'splash_1', 'splash_3', 'rocket_flame', 'rotor_disc')],
}
ASSEMBLIES.update(extra_models.SHOW)
COLUMNS = {'vehicles': 5, 'sensors': 4, 'aircraft': 6, 'munitions': 8, 'munitions_new': 8, 'effects': 5, 'weapons_new': 6, 'sub_gear': 6, 'deck_gear': 6, 'base_weapons_more': 7, 'base_radars': 7, 'medical': 7, 'hangar': 7, 'flight_deck': 7}


def weapon(manifest, mount, second, key, elevation, yaw=0.0):
    mount = 'combinedarms:' + mount
    if second:
        return assembled(manifest, mount, 'combinedarms:' + second, key, elevation, yaw)
    info = manifest['models'][mount]
    return model_faces(load_model(mount), info['pivot'], info['scale'], (0, 0, 0), yaw)


def block_faces(path, pos=(0, 0, 0), yaw=0, pitch=0):
    """A block model standing at an integer position, turned like a blockstate (y then x rotation)."""
    centre = np.array(pos, dtype=float) + 0.5
    return model_faces(block_model(path), (8, 8, 8), (1, 1, 1), centre, -yaw, -pitch)


def tile(faces, text, size=230, yaw=-40, pitch=25):
    p = np.vstack([f[0] for f in faces])
    fit = np.linalg.norm(p.max(0) - p.min(0)) * 1.16
    return label(on_background(render(faces, size, yaw=yaw, pitch=pitch, frame=fit)), text)


def cube_for(textures):
    """Which of a block's textures goes on which side, for the materials picture."""
    top = next((t for t in textures if t.endswith('_top')), None)
    front = next((t for t in textures if t.endswith('_front')), None)
    side = next((t for t in textures if t.endswith(('_side', '_side1'))), None) or next(iter(textures))
    sides = {f: MB + side for f in ('north', 'south', 'west', 'east')}
    sides['up'] = sides['down'] = MB + (top or side)
    if front:
        sides['north'] = MB + front
    return sides


def materials_sheet():
    entries = [(name, vanilla, cube_faces(MB + vanilla, (0, 0, 0))) for vanilla, _, name, _ in gen.FAMILIES]
    flat = ('door', 'trapdoor', 'copper_bars', 'copper_chain', 'glow_lichen', 'resin_clump', 'sculk_vein', 'cobweb')
    for ids, name, textures in gen.SINGLES:
        if ids[0].endswith(flat):
            entries.append((name, ids[0], list(textures)))
        elif 'copper_bulb' in ids[0]:
            entries.append((name, ids[0], cube_faces(MB + 'copper_bulb_lit', (0, 0, 0))))
        else:
            entries.append((name, ids[0], cube_faces(None, (0, 0, 0), cube_for(textures))))
    cols, w, h = 8, 170, 176
    out = Image.new('RGB', (cols * w, math.ceil(len(entries) / cols) * h), (38, 41, 44))
    d = ImageDraw.Draw(out)
    for i, (name, vanilla, what) in enumerate(entries):
        x, y = (i % cols) * w, (i // cols) * h
        if what and isinstance(what[0], str):          # doors, rails and decals: flat pictures
            pics = [texture(MB + t).resize((64, 64), Image.NEAREST) for t in what[:2 if 'door' in vanilla and 'trap' not in vanilla else 1]]
            if len(pics) == 1:
                pics = [texture(MB + what[0]).resize((104, 104), Image.NEAREST)]
            backing = Image.new('RGBA', (w, 138), (88, 112, 128, 255))
            for k, pic in enumerate(pics):
                backing.alpha_composite(pic, ((w - pic.width) // 2, 5 + 64 * k if len(pics) == 2 else 17))
            out.paste(backing.convert('RGB'), (x, y))
        else:
            out.paste(render(what, 138, yaw=-40, pitch=28).convert('RGB'), (x + 16, y),
                      render(what, 138, yaw=-40, pitch=28).split()[3])
        d.text((x + w / 2, y + 147), name.split(' (')[0], fill=(240, 240, 240), font=FONT, anchor='mm')
        d.text((x + w / 2, y + 162), vanilla.replace('_', ' '), fill=(150, 158, 164), font=SMALL, anchor='mm')
    out.save(os.path.join(OUT, 'materials.png'))
    return len(entries)


def markings_sheet():
    cell = 132
    pics = [(name.replace('Deck Marking: ', ''), CB + tex) for _, name, tex, _ in bk.PICTURE_BLOCKS]
    out = Image.new('RGB', (8 * cell, 2 * (cell + 22) + 5 * 68 + 20), (38, 41, 44))
    d = ImageDraw.Draw(out)
    for i, (name, tex) in enumerate(pics):
        x, y = (i % 8) * cell, (i // 8) * (cell + 22)
        out.paste(texture(tex).resize((124, 124), Image.NEAREST).convert('RGB'), (x + 4, y + 4))
        d.text((x + cell / 2, y + cell + 8), name[:22], fill=(235, 235, 235), font=SMALL, anchor='mm')
    y0 = 2 * (cell + 22) + 10
    for i, (ch, base) in enumerate(bk.HULL_CHARACTERS):
        x, y = 4 + (i % 10) * 104, y0 + (i // 10) * 108
        out.paste(texture(f'{CB}hull_{base}_{ch.lower()}').resize((100, 100), Image.NEAREST).convert('RGB'), (x, y))
    out.save(os.path.join(OUT, 'markings.png'))


def fittings_sheet():
    names = {'control/helm': 'Helm', 'engine/boiler': 'Boiler', 'engine/diesel': 'Diesel engine', 'engine/turbine': 'Gas turbine',
             'engine/reactor': 'Nuclear reactor', 'engine/piston': 'Piston engine', 'engine/jet': 'Jet engine'}
    tiles = [tile(block_faces(p), n) for p, n in names.items()]
    parts = []
    for ids, name in gen.SHAPED:
        path = bk.SHAPES.get(ids[0])
        if path:
            (tiles if path.startswith('fitting/') and ids[0] not in bk.BUTTONS else parts).append(tile(block_faces(path), name.split(' (')[0]))
    for half in (('bunk', 'Crew bunk'), ('cot', 'Field cot')):
        bed = block_faces(f'furniture/{half[0]}_head') + block_faces(f'furniture/{half[0]}_foot', (0, 0, 1))
        parts.append(tile(bed, half[1]))
    sheet(parts, 6, 230).save(os.path.join(OUT, 'parts.png'))
    rail = []
    for x in range(3):                                    # guard rail, as the bars model draws it
        rail += rail_faces((x, 0, 0), ('west', 'east'))
    tiles.append(tile(rail, 'Guard rail'))
    sheet(tiles, 5, 230).save(os.path.join(OUT, 'fittings.png'))


def rail_faces(pos, arms):
    """Guard rail on the vanilla bars model: one flat panel per arm."""
    x, y, z = pos
    out = []
    spans = {'north': ((8, 0, 0), (8, 16, 8)), 'south': ((8, 0, 8), (8, 16, 16)), 'west': ((0, 0, 8), (8, 16, 8)), 'east': ((8, 0, 8), (16, 16, 8))}
    for arm in arms:
        f, t = spans[arm]
        for face in (('west', 'east') if arm in ('north', 'south') else ('north', 'south')):
            p = face_corners(face, f, t) / 16.0 + np.array([x, y, z], dtype=float)
            near_post_first = {'north': face == 'east', 'south': face == 'west', 'west': face == 'north', 'east': face == 'south'}[arm]
            out.append((p, MB + 'copper_bars', [8, 0, 16, 16] if near_post_first else [16, 0, 8, 16]))
    return out


def _wall(pieces, wide, high, seed):
    r = np.random.default_rng(seed)
    out = Image.new('RGB', (32 * wide, 32 * high))
    for x in range(wide):
        for y in range(high):
            out.paste(pieces[r.integers(len(pieces))].convert('RGB'), (x * 32, y * 32))
    return out


def _labelled(cells, columns, cell_w, cell_h, file):
    font = ImageFont.load_default(size=19)
    rows = -(-len(cells) // columns)
    page = Image.new('RGB', (columns * (cell_w + 14) + 14, rows * (cell_h + 40) + 10), BG[:3])
    d = ImageDraw.Draw(page)
    for i, (picture, words) in enumerate(cells):
        x, y = 14 + (i % columns) * (cell_w + 14), 12 + (i // columns) * (cell_h + 40)
        page.paste(picture, (x, y), picture if picture.mode == 'RGBA' else None)
        d.text((x, y + cell_h + 5), words, fill=(30, 36, 42), font=font)
    page.save(os.path.join(OUT, file))


def fourth_batch():
    """camouflage_walls.png: each pattern on a wall 9 blocks wide. surfaces.png: the other new blocks, 3 by 2."""
    ours = os.path.join(PACK, 'assets/combinedarms/textures/block')
    load = lambda name: Image.open(os.path.join(ours, name + '.png')).convert('RGBA')
    cells = []
    for pattern, (name, _, _, _, mix) in extra_blocks.CAMO.items():
        count = 2 if mix == extra_blocks.TIGER_MIX else 4
        wall = _wall([load(extra_blocks.camo_texture(pattern, k)) for k in range(count)], 9, 6, 5)
        cells.append((wall.resize((486, 324), Image.LANCZOS), name))
    _labelled(cells, 4, 486, 324, 'camouflage_walls.png')
    cells = []
    vanilla = os.path.join(PACK, 'assets/minecraft/textures/block')
    view = Image.new('RGB', (96, 64))                              # something to see through the glass
    d = ImageDraw.Draw(view)
    for y in range(64):
        d.line([(0, y), (96, y)], fill=(126 + y, 170 + y // 2, 214) if y < 40 else (52, 96 + (y - 40), 138))
    for colour, name in (('light_gray', 'Porthole'), ('magenta', 'White Porthole'), ('purple', 'Aircraft Canopy'), ('pink', 'Hangar Window')):
        glass = Image.open(os.path.join(vanilla, colour + '_stained_glass.png')).convert('RGBA')
        pane = view.convert('RGBA')
        for x in range(3):
            for y in range(2):
                pane.alpha_composite(glass, (x * 32, y * 32))
        cells.append((pane.convert('RGB').resize((288, 192), Image.NEAREST), name))
    cells.append((_wall([Image.open(os.path.join(vanilla, 'cobbled_deepslate.png'))], 3, 2, 1).resize((288, 192), Image.NEAREST), 'Sky Blue Paint'))
    for _, name, faces in extra_blocks.CUBES:
        cells.append((_wall([load(faces['side'])], 3, 2, 1).resize((288, 192), Image.NEAREST), name))
    for _, name, side, _ in extra_blocks.PILLARS:
        cells.append((_wall([load(side)], 3, 2, 1).resize((288, 192), Image.NEAREST), name))
    _labelled(cells, 6, 288, 192, 'surfaces.png')


def fifth_batch():
    """ship_blocks.png: the blocks for modern ships, 3 by 2. engines.png: the engines from the front and the back."""
    load = lambda name: Image.open(os.path.join(PACK, 'assets/combinedarms/textures/block', name + '.png')).convert('RGBA')
    vanilla = lambda name: Image.open(os.path.join(PACK, 'assets/minecraft/textures/block', name + '.png')).convert('RGBA')
    cells = [(_wall([vanilla('polished_andesite')], 3, 2, 1), 'Stealth Superstructure')]
    cells += [(_wall([load(tex)], 3, 2, 1), name) for _, name, tex, _ in extra_blocks.SHIP_SHAPED]
    cells += [(_wall([load(faces.get('up', faces['side']))], 3, 2, 1), name) for _, name, faces in extra_blocks.SHIP_CUBES]
    cells += [(_wall([load(side)], 3, 2, 1), name) for _, name, side, _ in extra_blocks.SHIP_PILLARS]
    sky = Image.new('RGB', (96, 64), (150, 190, 214))
    for colour, name in (('orange', 'Gold-tinted Bridge Window'), ('cyan', 'Frameless Window')):
        pane = sky.convert('RGBA')
        for x in range(3):
            for y in range(2):
                pane.alpha_composite(vanilla(colour + '_stained_glass'), (x * 32, y * 32))
        cells.append((pane.convert('RGB'), name))
    for door, name in (('pale_oak_door', 'Modern Watertight Door'), ('poplar_door', 'Blast Door')):
        wall = _wall([vanilla('polished_andesite')], 3, 2, 1)
        wall.paste(vanilla(door + '_top').convert('RGB'), (32, 0))
        wall.paste(vanilla(door + '_bottom').convert('RGB'), (32, 32))
        cells.append((wall, name))
    cells += [(_wall([vanilla(b)], 3, 2, 1), name) for b, name in (('pale_oak_trapdoor', 'Flush Deck Hatch'), ('poplar_trapdoor', 'Launch Cell Lid'))]
    _labelled([(im.resize((288, 192), Image.NEAREST), name) for im, name in cells], 6, 288, 192, 'ship_blocks.png')
    names = {'boiler': 'Boiler', 'diesel': 'Diesel engine', 'turbine': 'Gas turbine', 'reactor': 'Nuclear reactor', 'piston': 'Piston engine', 'jet': 'Jet engine'}
    sheet([tile(block_faces('engine/' + p), n if yaw < 0 else n + ', back', 330, yaw=yaw) for yaw in (-35, 145) for p, n in names.items()], 6, 330).save(os.path.join(OUT, 'engines.png'))


def waxed_sheet():
    tiles = []
    for block, tex, name in waxed.FAMILIES + waxed.CUBES:
        side = CB + tex
        sides = {f: side for f in ('north', 'south', 'west', 'east')}
        sides['up'] = sides['down'] = CB + ('container_red' if tex == 'container_door' else tex)
        tiles.append(tile(cube_faces(None, (0, 0, 0), sides), name, 190))
    for block, colour, name in waxed.BULBS:
        tiles.append(tile(cube_faces(f'{CB}signal_{colour}_on', (0, 0, 0)), name, 190))
    for block, colour, name in waxed.LANTERNS:
        tiles.append(tile(block_faces(f'fitting/deck_lamp_{colour}'), name, 190))
    for block, country, name in waxed.RODS:
        tiles.append(tile(block_faces(f'fitting/flagpole_{country}'), name, 190, yaw=20, pitch=10))
    for block, tex, name in waxed.DOORS:
        pic = Image.new('RGBA', (32, 64))
        pic.paste(texture(f'{CB}{tex}_top'), (0, 0))
        pic.paste(texture(f'{CB}{tex}_bottom'), (0, 32))
        tiles.append(label(flat_tile(pic.resize((76, 152), Image.NEAREST), 190), name))
    for _, tex, name in waxed.TRAPDOORS + waxed.BARS + waxed.CHAINS:
        tiles.append(label(flat_tile(texture(CB + tex).resize((128, 128), Image.NEAREST), 190), name))
    for name, colours in (('Shipping box (16 colours)', 'red'), ('Shipping box', 'cyan')):
        tiles.append(tile(chest_faces(Image.open(os.path.join(PACK, f'assets/minecraft/textures/entity/shulker/shulker_{colours}.png'))), name, 190))
    sheet(tiles, 7, 190).save(os.path.join(OUT, 'camouflage.png'))


def flat_tile(pic, size):
    out = Image.new('RGBA', (size, size), (120, 142, 156, 255))
    out.alpha_composite(pic, ((size - pic.width) // 2, (size - 18 - pic.height) // 2))
    return out


def entity_box(image, rects, scale, f, t, key):
    """Faces of an entity-model box: each side shows its own part of the skin."""
    out = []
    names = {'top': 'up', 'bottom': 'down', 'front': 'north', 'back': 'south', 'right': 'east', 'left': 'west'}
    for side, (x, y, w, h) in rects.items():
        ref = f'{key}/{side}'
        if ref not in _tex_cache:
            _tex_cache[ref] = image.crop((x * scale, y * scale, (x + w) * scale, (y + h) * scale)).convert('RGBA')
        out.append((face_corners(names[side], f, t) / 16.0, 'cache:' + ref, [0, 0, 16, 16]))
    return out


def chest_faces(image):
    key = image.filename.replace('/', '_')
    return (entity_box(image, skins.faces(0, 0, 16, 12, 16), 2, (0, 4, 0), (16, 16, 16), key + 'lid')
            + entity_box(image, skins.faces(0, 28, 16, 8, 16), 2, (0.05, 0, 0.05), (15.95, 8, 15.95), key + 'base'))


def person_faces(name, at=(0, 0, 0)):
    """A standing crew member, both skin layers, facing -Z."""
    image = Image.open(os.path.join(PACK, 'assets/combinedarms/textures/entity/crew', name + '.png')).convert('RGBA')
    boxes = {'head': (4, 24, 4), 'body': (4, 12, 6), 'right_arm': (12, 12, 6), 'left_arm': (0, 12, 6), 'right_leg': (8, 0, 6), 'left_leg': (4, 0, 6)}
    out = []
    for part, (x, y, z) in boxes.items():
        for layer, grow in ((0, 0.0), (1, 0.5 if part == 'head' else 0.25)):
            u, v, w, h, d = skins.BODY[part][layer]
            f, t = (x - grow, y - grow, z - grow), (x + w + grow, y + h + grow, z + d + grow)
            out += entity_box(image, skins.faces(u, v, w, h, d), 1, f, t, f'{name}/{part}{layer}')
    return [(p + np.array(at, dtype=float), ref, uv) for p, ref, uv in out]


def crew_sheet():
    tiles = [tile(person_faces(f'{role}_{i % 4 + 1}'), label_.split(' (')[0] if 'deck' in role else label_, 176, yaw=-25, pitch=10) for i, (role, (label_, _)) in enumerate(skins.ROLES.items())]
    group = []
    for i in range(4):
        group += person_faces(f'sailor_{i + 1}', (i * 1.25, 0, 0))
    tiles.append(tile(group, 'Every role has four faces', 176, yaw=-12, pitch=8))
    sheet(tiles, 6, 176).save(os.path.join(OUT, 'crew.png'))


def warship_scene(manifest):
    """A modern destroyer built only from the pack: paints, markings, fittings and weapons."""
    hz, dk, red, blk = MB + 'polished_tuff', MB + 'polished_blackstone', MB + 'resin_bricks', MB + 'nether_bricks'
    blocks, extra = {}, []
    length, beam = 74, 6

    def half(z):
        if z < 20:
            return max(0, int(round(beam * math.sin(math.pi / 2 * (z + 0.6) / 20))))
        return beam if z < 66 else beam - 1

    for z in range(length):
        w = half(z)
        for x in range(-w, w + 1):
            if z > 3:
                blocks[(x, -4, z)] = red
            if z > 1:
                blocks[(x, -3, z)] = blk
            blocks[(x, -2, z)] = hz
            blocks[(x, -1, z)] = {'all': hz, 'up': MB + 'polished_blackstone_bricks'}
    for x in range(-beam + 1, beam):                               # helicopter deck
        for z in range(58, 73):
            if abs(x) <= half(z):
                blocks[(x, -1, z)] = {'all': hz, 'up': dk}
    mark = CB + 'marking_'
    for z in range(58, 73):
        blocks[(0, -1, z)] = {'all': hz, 'up': mark + 'white_line'}
    blocks[(0, -1, 65)] = {'all': hz, 'up': mark + 'helipad'}
    for z in (60, 70):
        for x in (-3, 3):
            blocks[(x, -1, z)] = {'all': hz, 'up': mark + 'tie_down'}
    for i, ch in enumerate('117'):                                 # hull number, readable from both sides
        for side in (-1, 1):
            z = 21 + i if side < 0 else 23 - i
            face = 'west' if side < 0 else 'east'
            blocks[(side * half(z), -2, z)] = {'all': hz, face: f'{CB}hull_haze_{ch}'}

    def house(x0, x1, y0, y1, z0, z1, wall=hz, roof=MB + 'polished_blackstone_bricks'):
        for x in range(x0, x1 + 1):
            for y in range(y0, y1 + 1):
                for z in range(z0, z1 + 1):
                    if x in (x0, x1) or z in (z0, z1) or y == y1:
                        blocks[(x, y, z)] = {'all': wall, 'up': roof}

    house(-5, 5, 0, 2, 27, 40)                                     # forward superstructure
    house(-4, 4, 3, 5, 28, 38)
    house(-3, 3, 6, 6, 29, 36)
    for x in range(-3, 4):                                         # bridge windows
        blocks[(x, 4, 28)] = MB + 'tinted_glass'
        blocks[(x, 4, 29)] = MB + 'warped_planks'
    for z in (29, 30, 31):
        for x in (-4, 4):
            blocks[(x, 4, z)] = MB + 'tinted_glass'
    for z in (31, 34, 37):
        for x in (-5, 5):
            blocks[(x, 1, z)] = MB + 'chiseled_polished_blackstone'
    house(-3, 3, 0, 3, 43, 49)                                     # funnel block
    house(-2, 2, 4, 5, 44, 47)
    for x in (-3, 3):
        blocks[(x, 2, 45)] = blocks[(x, 2, 47)] = {'all': MB + 'chiseled_tuff_bricks', 'up': MB + 'chiseled_tuff_bricks_top'}
    for x in (-1, 0, 1):
        for z in (45, 46):
            extra += block_faces('fitting/funnel_cap', (x, 6, z))
    house(-5, 5, 0, 3, 51, 57)                                     # hangar
    for x in range(-3, 4):
        for y in range(0, 3):
            blocks[(x, y, 57)] = MB + 'prismarine_bricks'
    for y in range(7, 13):                                         # mast
        blocks[(0, y, 34)] = hz
    for x in (-2, -1, 1, 2):
        blocks[(x, 10, 34)] = hz
    for x in (-2, 2):
        extra += block_faces('fitting/whip_antenna', (x, 11, 34))
    extra += block_faces('fitting/deck_lamp', (0, 13, 34))
    for x in (-3, 3):
        extra += block_faces('fitting/satcom_dome', (x, 7, 36))
        extra += block_faces('fitting/searchlight', (x, 6, 28))
    for z in (29, 32, 35):
        extra += block_faces('fitting/life_raft', (5, 3, z), 90)
        extra += block_faces('fitting/life_raft', (-5, 3, z), 90)
    for x in (-1, 1):
        extra += block_faces('fitting/capstan', (x, 0, 7))
        extra += block_faces('fitting/bollard', (x * 2, 0, 9))
        extra += block_faces('fitting/bollard', (x * 5, 0, 24))
    for y, part in ((0, 'bottom'), (1, 'top')):                    # doors
        for x, face in ((-5, 'west'), (5, 'east')):
            p = face_corners(face, (0, 0, 0), (16, 16, 16)) / 16.0 + np.array([x + (-0.02 if x < 0 else 0.02), y, 40], dtype=float)
            extra.append((p, MB + 'crimson_door_' + part, [0, 0, 16, 16]))
    for z in range(2, 73):                                         # guard rails along the deck edge
        w, n = half(z), half(z + 1) if z < 72 else half(z)
        for side in (-1, 1):
            if 12 <= z <= 72:
                extra += rail_faces((side * w, 0, z), ('north', 'south'))
    faces = voxel_faces(blocks) + extra

    def place(mount, second, key, pos, elevation=0, yaw=0):
        for p, t, uv in weapon(manifest, mount, second, key, elevation, yaw):
            faces.append((p + np.array(pos, dtype=float), t, uv))

    place('naval/gun_5in_mount', 'naval/gun_5in_barrel', 'barrel', (0.5, 0, 16.5), 6)
    place('naval/vls_8cell', None, None, (-1.0, 0, 23.0))
    place('naval/vls_8cell', None, None, (2.2, 0, 23.0))
    place('naval/ciws_mount', 'naval/ciws_barrels', 'barrels', (0.5, 7, 30.5), 8)
    place('naval/ssm_launcher', None, None, (0.5, 0, 42.0), 0, 90)
    place('naval/ciws_mount', 'naval/ciws_barrels', 'barrels', (0.5, 4, 54.5), 8, 180)
    place('naval/torpedo_tubes_triple', None, None, (-4.3, 0, 48.0), 0, 50)
    place('naval/torpedo_tubes_triple', None, None, (5.3, 0, 48.0), 0, -50)
    place('naval/gun_30mm_mount', 'naval/gun_30mm_barrel', 'barrel', (-3.5, 4, 53.0), 5, 90)
    place('naval/gun_30mm_mount', 'naval/gun_30mm_barrel', 'barrel', (4.5, 4, 53.0), 5, -90)
    place('sensor/radar_base', 'sensor/radar_air_search', 'antenna', (0.5, 6, 45.0), 0, 30)
    place('sensor/fire_control_modern', None, None, (0.5, 7, 32.8))
    place('sensor/radar_phased_array', None, None, (-1.5, 1.6, 26.0))
    place('sensor/radar_phased_array', None, None, (2.5, 1.6, 26.0))
    return faces


def harbour_scene(manifest):
    """A naval base: a submarine alongside a pier, containers, a crane, a bunker and a camouflaged tank."""
    blocks, extra = {}, []

    def fill(x0, x1, y0, y1, z0, z1, block):
        for x in range(x0, x1 + 1):
            for y in range(y0, y1 + 1):
                for z in range(z0, z1 + 1):
                    if block is None:
                        blocks.pop((x, y, z), None)
                    else:
                        blocks[(x, y, z)] = block

    def flat(tex):
        return CB + tex

    # quay and pier
    fill(8, 34, -2, -1, 0, 46, MB + 'polished_granite')
    fill(8, 34, -1, -1, 0, 46, {'all': MB + 'polished_granite', 'up': flat('asphalt')})
    fill(5, 7, -1, -1, 0, 46, {'all': MB + 'cherry_planks', 'up': MB + 'cherry_planks'})
    for z in range(1, 47, 5):
        fill(5, 5, -4, -2, z, z, {'all': MB + 'bamboo_block', 'up': MB + 'bamboo_block_top'})
        extra += block_faces('fitting/bollard', (6, 0, z))
    fill(8, 8, -1, -1, 0, 46, {'all': MB + 'polished_granite', 'up': MB + 'honeycomb_block'})

    # submarine
    tile_, red = MB + 'polished_deepslate', MB + 'resin_bricks'
    for z in range(-2, 46):
        t = (z + 2) / 47
        r = 3.4 * min(1, math.sqrt(max(0.0, 1 - max(0, (0.16 - t) / 0.16) ** 2))) * (1 if t < 0.72 else max(0.18, 1 - (t - 0.72) / 0.30))
        for x in range(-4, 5):
            for y in range(-4, 1):
                if math.hypot(x, (y + 1.4) * 1.15) <= r + 0.15:
                    blocks[(x, y, z)] = red if y < -2 else tile_
    fill(-1, 1, 1, 5, 14, 20, tile_)
    fill(-1, 1, 5, 5, 14, 20, tile_)
    fill(-4, 4, 3, 3, 16, 17, {'all': tile_, 'up': tile_})
    extra += block_faces('vehicle/ship_propeller', (0, -1, 46), 180, 90)
    fill(0, 0, 0, 2, 41, 43, tile_)
    faces = []

    def place(mount, second, key, pos, elevation=0, yaw=0):
        for p, t, uv in weapon(manifest, mount, second, key, elevation, yaw):
            faces.append((p + np.array(pos, dtype=float), t, uv))
    place('submarine/periscope', None, None, (0.5, 7, 15.5))
    place('submarine/snorkel', None, None, (0.5, 6.6, 18.5))
    place('submarine/sensor_mast', None, None, (0.5, 6.8, 17.0))

    # containers
    for i, (x, y, z, c) in enumerate(((24, 0, 2, 'red'), (24, 0, 6, 'blue'), (24, 3, 3, 'green'), (24, 0, 10, 'gray'), (24, 3, 8, 'red'))):
        for dx in range(9):
            for dy in range(3):
                for dz in range(3):
                    blocks[(x + dx, y + dy, z + dz)] = flat('container_' + c)
        if c == 'red':
            for dy in range(3):
                for dz in range(3):
                    blocks[(x, y + dy, z + dz)] = {'all': flat('container_red'), 'west': flat('container_door')}

    # lattice crane
    for (x, z) in ((11, 6), (11, 12), (17, 6), (17, 12)):
        fill(x, x, 0, 9, z, z, flat('lattice'))
    fill(11, 17, 10, 10, 6, 6, MB + 'stripped_bamboo_block')
    fill(11, 17, 10, 10, 12, 12, MB + 'stripped_bamboo_block')
    fill(0, 20, 11, 11, 9, 9, flat('lattice'))
    fill(14, 17, 12, 13, 8, 10, {'all': flat('container_gray')})
    fill(14, 14, 12, 13, 8, 10, MB + 'brown_stained_glass')
    for z in range(6, 13):
        for x in (11, 17):
            blocks[(x, 10, z)] = MB + 'stripped_bamboo_block'

    # sandbagged gun pit with flag
    for x in range(11, 18):
        for z in (30, 36):
            blocks[(x, 0, z)] = MB + 'mossy_stone_bricks'
    for z in range(30, 37):
        blocks[(11, 0, z)] = blocks[(17, 0, z)] = MB + 'mossy_stone_bricks'
        if z % 2:
            blocks[(11, 1, z)] = MB + 'mossy_stone_bricks'
    fill(14, 14, 0, 0, 36, 36, None)
    place('base/flak_mount', 'base/flak_barrel', 'barrel', (14.5, 0, 33.5), 35, 60)
    extra += block_faces('fitting/flagpole_us', (10, 0, 37))
    for pos, what in (((12, 0, 31), 'cargo/shells_4'), ((13, 0, 31), 'cargo/ammo_cans_4'), ((16, 0, 35), 'cargo/jerry_cans_3')):
        extra += block_faces(what, pos)

    # bunker
    fill(26, 33, 0, 3, 38, 44, MB + 'polished_granite')
    fill(26, 26, 1, 1, 39, 43, MB + 'nether_bricks')
    fill(27, 32, 4, 4, 39, 43, flat('camo_netting'))

    # tank in woodland camouflage
    x0, z0 = 22, 20
    fill(x0, x0 + 4, 1, 1, z0, z0 + 8, flat('camo_woodland'))
    fill(x0 + 1, x0 + 3, 0, 0, z0, z0 + 8, flat('camo_woodland'))
    for side in (x0 - 0, x0 + 4):
        for z in range(z0, z0 + 9):
            kind = 'vehicle/drive_sprocket' if z in (z0, z0 + 8) else 'vehicle/road_wheel'
            blocks.pop((side, 0, z), None)
            extra += block_faces(kind, (side, 0, z), 90)
    for x in range(x0 + 1, x0 + 4):                                  # turret, from blocks
        for z in range(z0 + 3, z0 + 7):
            blocks[(x, 2, z)] = flat('camo_woodland')
    place('tank/gun_modern', None, None, (x0 + 2.5, 2.5, z0 + 2.8), 3, 25)

    # crew and lamps
    for name, at in (('sailor_1', (7, 0, 20)), ('officer_2', (8.4, 0, 21)), ('soldier_3', (19, 0, 27)), ('tanker_1', (20.4, 0, 25)), ('submariner_4', (0, 1, 24)),
                     ('deck_yellow_2', (10, 0, 16)), ('gunner_ww2_1', (15.6, 0, 32))):
        faces += person_faces(name, at)
    for z in (2, 24, 45):
        extra += block_faces('fitting/deck_lamp', (9, 0, z))
    for z in range(0, 47):                                         # fence at the back
        extra += [(p + np.array([34, 0, z], dtype=float), t, uv) for p, t, uv in fence_faces()]
    return voxel_faces(blocks) + extra + faces


def fence_faces():
    out = []
    for f, t, uv in (((8, 0, 0), (8, 16, 8), [8, 0, 16, 16]), ((8, 0, 8), (8, 16, 16), [16, 0, 8, 16])):
        for face in ('west', 'east'):
            u = uv if (face == 'east') == (f[2] == 0) else [uv[2], 0, uv[0], 16]
            out.append((face_corners(face, f, t) / 16.0, CB + 'razor_fence', u))
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    manifest = json.load(open(os.path.join(ROOT, 'models.json')))
    count = materials_sheet()
    markings_sheet()
    fittings_sheet()
    waxed_sheet()
    fourth_batch()
    fifth_batch()
    crew_sheet()
    for name, entries in ASSEMBLIES.items():
        tiles = [tile(weapon(manifest, *e[1:]), e[0], 210, yaw=140 if 'nozzle' in e[1] else -40) for e in entries]
        sheet(tiles, COLUMNS.get(name, 5), 210).save(os.path.join(OUT, name + '.png'))
    for name, scene, yaw, pitch in (('warship', warship_scene, -52, 24), ('harbour', harbour_scene, 52, 30)):
        img = on_background(render(scene(manifest), 1800, yaw=yaw, pitch=pitch)).convert('RGB')
        box = ImageChops.difference(img, Image.new('RGB', img.size, BG[:3])).getbbox()
        img.crop((max(0, box[0] - 24), max(0, box[1] - 24), box[2] + 24, box[3] + 24)).save(os.path.join(OUT, name + '.png'))
    print('previews written:', count, 'materials,', len(manifest['models']), 'item models')


if __name__ == '__main__':
    main()
