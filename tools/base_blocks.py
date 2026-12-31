"""Sixth batch: blocks for modern bases, ports and airfields. extra_blocks.py says which vanilla block shows which."""
import math

import numpy as np

from engine_blocks import YELLOW, draw
from textures import S, frame, hline, metal, noise, rng, solid, vline

CONCRETE, WHITE, SAND = (158, 158, 152), (226, 229, 228), (196, 172, 124)


# ---------------------------------------------------------------- walls and roofs

def wall_panel(name='wall_panel'):
    """White insulated wall panel with shallow ribs."""
    a = solid(WHITE, name, 0.015, 0.008)
    for x in range(0, S, 8):
        vline(a, x, 0.86)
        vline(a, x + 1, 1.03)
        vline(a, x + 4, 0.95)
    return a


def metal_roof(colour, name):
    """Standing-seam roof: narrow raised seams, running up and down the slope."""
    a = solid(colour, name, 0.03, 0.014)
    for x in range(0, S, 8):
        vline(a, x, 1.26)
        vline(a, x + 1, 1.08)
        vline(a, x + 2, 0.66)
        vline(a, x + 3, 0.90)
    hline(a, 0, 0.86)
    return a


def stucco(name='khaki_stucco'):
    a = solid((190, 168, 124), name, 0.035, 0.045)
    return a


def precast(name='precast'):
    """Smooth white concrete panel with a joint and four filled bolt holes."""
    a = solid((206, 206, 200), name, 0.025, 0.012)
    hline(a, 0, 0.74)
    vline(a, 0, 0.74)
    hline(a, 1, 1.05)
    vline(a, 1, 1.05)
    for y in (7, 23):
        for x in (7, 23):
            a[y:y + 2, x:x + 2, :3] *= 0.80
    return a


def hesco(name='hesco'):
    """Wire basket filled with earth."""
    a = solid((168, 142, 98), name, 0.10, 0.06)
    for k in range(0, S, 4):
        a[k, :, :3] = np.array((128, 132, 130)) * noise(name + 'w', 0.05, 0.03)[k, :, None]
        a[:, k, :3] = np.array((128, 132, 130)) * noise(name + 'w', 0.05, 0.03)[:, k, None]
        a[(k + 1) % S, :, :3] *= 0.84
    for x in (0, 1, 30, 31):
        a[:, x, :3] = (104, 108, 106)
    return a


def hesco_top(name='hesco_top'):
    a = solid((180, 154, 108), name, 0.12, 0.08)
    for k in (0, 1, 30, 31):
        a[k, :, :3] = a[:, k, :3] = (104, 108, 106)
    return a


def blast_wall(name='blast_wall'):
    """Precast blast wall: tall ribbed slabs with lifting eyes."""
    a = solid(CONCRETE, name, 0.05, 0.03)
    vline(a, 0, 0.50)
    vline(a, 1, 1.10)
    vline(a, 31, 0.76)
    for x in (9, 21):
        vline(a, x, 0.80)
        vline(a, x + 1, 1.08)
    r = rng(name)
    for _ in range(26):
        x, y = r.integers(S, size=2)
        a[y, x, :3] *= 0.76
    for x in (5, 26):
        a[4:6, x:x + 2, :3] = (70, 72, 72)
    return a


def garage_door(name='garage_door'):
    """Sectional door with a row of small windows is left to the builder: this is the plain leaf."""
    a = solid((196, 201, 203), name, 0.015, 0.008)
    for y in range(0, S, 8):
        hline(a, y, 0.60)
        hline(a, y + 1, 1.10)
        hline(a, y + 7, 0.86)
        hline(a, y + 4, 0.95)
    return a


def plain_end(colour, name):
    a = metal(colour, name, seams=False)
    frame(a, 0, 1.15, 0.72)
    return a


# ---------------------------------------------------------------- stores and machinery

def cargo_crate(part, name='cargo_crate'):
    import part_textures as pt
    return pt.crate((172, 136, 90), name + part, (74, 58, 40) if part == 'side' else None)


def supply_crate(part, name='supply_crate'):
    import part_textures as pt
    return pt.crate((94, 100, 60), name + part, (218, 208, 150) if part == 'side' else None)


def server_rack(name='server_rack'):
    """Two racks to a block: blades, drives and blinking lights behind a mesh door."""
    a = solid((30, 33, 37), name, 0.02, 0.012)
    r = rng(name)
    for x0 in (1, 17):
        a[1:31, x0:x0 + 14, :3] = (20, 22, 25)
        for y in range(2, 30, 3):
            a[y:y + 2, x0 + 1:x0 + 13, :3] = (58, 63, 69)
            a[y, x0 + 1:x0 + 13, :3] = (78, 84, 91)
            for x in range(x0 + 6, x0 + 12, 2):
                a[y + 1, x, :3] = (34, 37, 41)
            a[y + 1, x0 + 2, :3] = [(80, 230, 120), (80, 230, 120), (90, 170, 250), (240, 170, 60)][int(r.integers(4))]
            a[y + 1, x0 + 4, :3] = [(80, 230, 120), (30, 60, 40), (90, 170, 250)][int(r.integers(3))]
    return a


def hvac_side(name='hvac_side'):
    a = metal((196, 201, 202), name, seams=False)
    frame(a, 0, 1.10, 0.72)
    for y in range(6, 27, 2):
        a[y, 4:28, :3] = (92, 98, 102)
        a[y + 1, 4:28, :3] = (170, 176, 178)
    a[2:4, 4:12, :3] = (60, 96, 140)
    return a


def hvac_top(name='hvac_top'):
    a = metal((196, 201, 202), name, seams=False)
    frame(a, 0, 1.10, 0.72)

    def fn(p):
        p.disc(16, 16, 12.6, (70, 76, 80))
        p.disc(16, 16, 11.6, (28, 31, 34))
        for k in range(5):
            t = k * 2 * math.pi / 5
            for s in range(6):
                p.line(16, 16, 16 + 11 * math.cos(t + s * 0.09), 16 + 11 * math.sin(t + s * 0.09), 1.4, (126, 133, 137))
        for k in (4, 8, 12):
            p.d.ellipse([(16 - k) * p.k, (16 - k) * p.k, (16 + k) * p.k, (16 + k) * p.k], outline=(168, 174, 177, 255), width=max(1, int(p.k * 0.5)))
        p.line(4, 16, 28, 16, 0.6, (168, 174, 177))
        p.line(16, 4, 16, 28, 0.6, (168, 174, 177))
        p.disc(16, 16, 2.6, (150, 156, 160))
    return draw(a, fn)


def transformer(name='transformer'):
    """Power transformer: deep cooling fins and a warning label."""
    a = solid((112, 124, 118), name, 0.03, 0.015)
    for x in range(0, S, 4):
        for dx, k in enumerate((1.22, 1.02, 0.62, 0.42)):
            a[:, x + dx, :3] *= k
    a[:4, :, :3] = np.array((128, 140, 134)) * noise(name + 't')[:4, :, None]
    a[28:, :, :3] = np.array((90, 100, 95)) * noise(name + 'b')[28:, :, None]

    def fn(p):
        p.box(11, 10, 21, 20, (30, 30, 32))
        p.d.polygon([v * p.k for v in (16, 11, 20.2, 19, 11.8, 19)], fill=YELLOW + (255,))
        p.line(16.6, 13, 15, 16, 0.9, (30, 30, 32))
        p.line(15, 16, 17, 16, 0.9, (30, 30, 32))
        p.line(17, 16, 15.4, 18.6, 0.9, (30, 30, 32))
    return draw(a, fn)


def transformer_top(name='transformer_top'):
    a = metal((120, 132, 126), name, seams=False)
    frame(a, 0, 1.15, 0.72)

    def fn(p):
        for x in (7, 16, 25):
            p.disc(x, 11, 3.0, (120, 70, 50))
            p.disc(x, 11, 2.2, (156, 94, 68))
            p.disc(x, 11, 1.0, (206, 210, 212))
        p.box(4, 20, 28, 27, (92, 102, 97))
        p.box(5, 21, 27, 26, (140, 152, 146))
    return draw(a, fn)


# ---------------------------------------------------------------- floors, ceilings, glass

def epoxy(name='epoxy'):
    """Sealed gray floor of a hangar, a workshop or a server room."""
    a = solid((150, 158, 162), name, 0.018, 0.008)
    r = rng(name)
    for _ in range(40):
        x, y = r.integers(S, size=2)
        a[y, x, :3] *= 1.07
    return a


def ceiling_light(on, name='ceiling_light'):
    """Office ceiling tile with a light panel."""
    a = solid((224, 226, 222), name, 0.02, 0.03)
    frame(a, 0, 0.80, 0.80)
    a[8:24, 4:28, :3] = (252, 253, 255) if on else (176, 182, 184)
    a[7, 4:28, :3] = a[24, 4:28, :3] = (150, 154, 156)
    a[8:24, 3, :3] = a[8:24, 28, :3] = (150, 154, 156)
    if not on:
        for y in (12, 16, 20):
            a[y, 4:28, :3] = (158, 164, 166)
    return a


def glass(colour, alpha, name, edge=None, streak=1.35):
    a = np.zeros((S, S, 4))
    a[:, :, :3] = colour
    a[:, :, 3] = alpha
    for i in range(9):
        for w in range(3):
            a[4 + i, 22 - i + w, :3] = np.clip(np.array(colour) * streak, 0, 255)
            a[4 + i, 22 - i + w, 3] = min(255, alpha + 26)
    if edge:
        a[0, :] = a[:, 0] = a[31, :] = a[:, 31] = edge + (255,)
    return a


def bulletproof():
    a = glass((92, 128, 116), 170, 'bulletproof', (54, 60, 62), 1.5)
    a[1, 1:31] = a[1:31, 1] = (120, 156, 144, 210)
    return a


def frosted():
    a = glass((222, 230, 232), 196, 'frosted', (150, 156, 158), 1.08)
    a[14:18, 1:31] = (236, 242, 243, 226)
    return a


def curtain_wall():
    a = glass((104, 156, 190), 120, 'curtain_wall', None, 1.4)
    a[0, :] = a[:, 0] = (206, 210, 212, 255)
    return a


def one_way():
    return glass((24, 28, 32), 224, 'one_way', (44, 48, 52), 2.2)


# ---------------------------------------------------------------- doors and hatches

def office_door(part, name='office_door'):
    """Glass door in a steel frame."""
    a = np.zeros((S, S, 4))                                        # doors can't be half see-through, so the pane is clear with a few glints
    top = part == 'top'
    for i in range(9):
        a[3 + i, 14 - i] = a[8 + i, 24 - i] = (226, 238, 244, 255)
    for x in (0, 1, 2, 29, 30, 31):
        a[:, x] = ((186, 191, 194) if x in (1, 30) else (124, 130, 134)) + (255,)
    if top:
        a[0:3] = (150, 156, 160, 255)
    else:
        a[25:] = (150, 156, 160, 255)
        a[25, 3:29] = (196, 201, 204, 255)
    for y in (range(20, 32) if top else range(0, 8)):
        a[y, 25:27] = (206, 210, 212, 255)
    if top:
        a[14:16, 3:29:2] = (232, 238, 240, 255)                    # dotted band, so nobody walks into it
    return a


def security_door(part, name='security_door'):
    """Heavy steel door with a card reader and a small barred window."""
    a = metal((74, 84, 94), name + part, seams=False)
    top = part == 'top'
    vline(a, 0, 0.6)
    vline(a, 31, 0.6)
    hline(a, 0 if top else 31, 0.6)

    def fn(p):
        if top:
            p.box(9, 6, 21, 15, (36, 41, 46))
            p.box(10, 7, 20, 14, (110, 150, 166))
            for x in (12.6, 15, 17.4):
                p.line(x, 7, x, 14, 0.8, (36, 41, 46))
            p.box(23.6, 20, 28, 28, (28, 31, 35))
            p.box(24.4, 21, 27.2, 23, (80, 230, 120))
            for y in (24.4, 26.2):
                for x in (24.8, 26.4):
                    p.box(x, y, x + 0.9, y + 0.9, (190, 195, 198))
        else:
            p.pipe([(25.6, 2), (25.6, 9)], 1.4, (178, 184, 188))
            p.box(3, 22, 29, 30, (112, 120, 126))
        p.line(4, 2 if not top else 30, 4, 20 if not top else 18, 0.6, (56, 64, 72))
    return draw(a, fn)


def manhole(name='manhole'):
    """Manhole cover in a square of asphalt."""
    a = solid((66, 68, 70), name, 0.07, 0.05)

    def fn(p):
        p.disc(16, 16, 13.4, (40, 42, 44))
        p.disc(16, 16, 12.4, (112, 116, 118))
        for y in range(6, 28, 4):
            for x in range(6, 28, 4):
                if math.hypot(x - 16, y - 16) < 10.6:
                    p.box(x - 1.2, y - 1.2, x + 1.2, y + 1.2, (84, 88, 90))
        p.disc(16, 5.6, 1.0, (40, 42, 44))
        p.disc(16, 26.4, 1.0, (40, 42, 44))
    return draw(a, fn)


def roof_vent(name='roof_vent'):
    a = metal((168, 174, 176), name, seams=False)
    frame(a, 0, 1.15, 0.7)
    for y in range(5, 27, 4):
        a[y, 4:28, :3] = (60, 65, 69)
        a[y + 1, 4:28, :3] = (96, 102, 106)
        a[y + 2, 4:28, :3] = (190, 196, 198)
    return a


def drum(part, name='supply_drum'):
    """Steel supply drum (a barrel that still holds items)."""
    a = solid((62, 96, 122), name + part, 0.03, 0.015)
    if part == 'side':
        for y in (0, 10, 21, 31):
            hline(a, y, 1.28)
            hline(a, (y + 1) % S, 0.72)
        x = np.arange(S)
        a[:, :, :3] *= (0.78 + 0.34 * np.exp(-((x - 11) / 10.0) ** 2))[None, :, None]
        a[13:19, 10:22, :3] = (222, 226, 226)
        a[15, 11:20, :3] = a[17, 11:17, :3] = (60, 64, 68)
        return a

    def fn(p):
        p.box(0, 0, 32, 32, (44, 68, 88))
        p.disc(16, 16, 15.4, (84, 122, 150))
        p.disc(16, 16, 14, (62, 96, 122))
        if part == 'open':
            p.disc(16, 16, 13, (20, 24, 28))
        else:
            p.disc(23, 10, 2.4, (190, 196, 198))
            p.disc(9, 21, 1.6, (190, 196, 198))
    return draw(a, fn)


# ---------------------------------------------------------------- fences with a shape of their own

def jersey(name='jersey'):
    a = solid((178, 178, 170), name, 0.05, 0.035)
    return a



TEXTURES = {
    'precast': precast, 'hesco': hesco, 'hesco_top': hesco_top, 'blast_wall': blast_wall, 'blast_wall_end': lambda: solid(CONCRETE, 'blast_wall_end', 0.05, 0.03),
    'garage_door': garage_door, 'garage_door_end': lambda: plain_end((150, 156, 160), 'garage_door_end'),
    'cargo_crate': lambda: cargo_crate('side'), 'cargo_crate_top': lambda: cargo_crate('top'), 'supply_crate': lambda: supply_crate('side'), 'supply_crate_top': lambda: supply_crate('top'),
    'server_rack': server_rack, 'server_rack_top': lambda: plain_end((38, 42, 46), 'server_rack_top'), 'hvac_side': hvac_side, 'hvac_top': hvac_top,
    'transformer': transformer, 'transformer_top': transformer_top, 'epoxy': epoxy, 'jersey': jersey,
    'rail_yellow': lambda: solid((228, 180, 40), 'rail_yellow', 0.03, 0.015), 'rail_steel': lambda: solid((170, 176, 180), 'rail_steel', 0.03, 0.015),
    'arm_red': lambda: solid((196, 40, 34), 'arm_red', 0.03, 0.015), 'arm_white': lambda: solid((236, 238, 236), 'arm_white', 0.02, 0.01),
}


# (block, naval name, model name): fences and gates with a shape of their own
FENCES = [
    ('jungle_fence', 'Jersey Barrier', 'jersey'),
    ('poplar_fence', 'Yellow Safety Railing', 'safety_rail'),
    ('pale_oak_fence', 'Steel Handrail', 'handrail'),
    ('acacia_fence', 'Bollard and Chain', 'bollard_chain'),
]
GATES = [
    ('acacia_fence_gate', 'Road Barrier (opens by hand)', 'road_barrier'),
    ('jungle_fence_gate', 'Chain-link Gate (opens by hand)', 'link_gate'),
    ('poplar_fence_gate', 'Yellow Railing Gate (opens by hand)', 'safety_gate'),
    ('pale_oak_fence_gate', 'Steel Handrail Gate (opens by hand)', 'handrail_gate'),
]


def build(new):
    """Block models for the fences and gates. new(name, textures, notes) makes an empty model."""
    out = []

    def model(name, tex, boxes, notes):
        m = new('barrier/' + name, tex, notes)
        for f, t, paint, *how in boxes:
            m.box(f, t, paint, **(how[0] if how else {}))
        out.append(m)

    def fence(name, tex, post, side, notes):
        """side reaches north, from the post to the edge of the block."""
        model(name + '_post', tex, post, notes)
        model(name + '_side', tex, side, notes)
        south = [((f[0], f[1], 16 - t[2]), (t[0], t[1], 16 - f[2]), *rest) for f, t, *rest in side]
        model(name + '_whole', tex, post + side + south, notes)

    one = {'a': 'jersey'}
    fence('jersey', one, [((3, 0, 3), (13, 3, 13), 'a'), ((4.5, 3, 4.5), (11.5, 7, 11.5), 'a'), ((6, 7, 6), (10, 15, 10), 'a')],
          [((3, 0, 0), (13, 3, 3), 'a'), ((4.5, 3, 0), (11.5, 7, 4.5), 'a'), ((6, 7, 0), (10, 15, 6), 'a')], 'Jersey barrier (jungle fence).')
    fence('safety_rail', {'a': 'rail_yellow', 'b': 'metal_dark'}, [((7, 0.5, 7), (9, 16, 9), 'a'), ((6, 0, 6), (10, 0.5, 10), 'b')],
          [((7.3, 14, 0), (8.7, 15.4, 7), 'a'), ((7.3, 7.4, 0), (8.7, 8.8, 7), 'a'), ((7.5, 0.6, 0), (8.5, 2.6, 7), 'a')], 'Yellow safety railing (poplar fence).')
    fence('handrail', {'a': 'rail_steel', 'b': 'metal_dark'}, [((7.2, 0.5, 7.2), (8.8, 15, 8.8), 'a'), ((6.4, 0, 6.4), (9.6, 0.5, 9.6), 'b')],
          [((7.2, 13.6, 0), (8.8, 15, 7.2), 'a'), *(((7.7, y, 0), (8.3, y + 0.6, 7.2), 'a') for y in (3, 6, 9))], 'Steel handrail (pale oak fence).')
    fence('bollard_chain', {'a': 'rail_yellow', 'b': 'black', 'c': 'metal_light'}, [((5.6, 0, 5.6), (10.4, 13, 10.4), 'a'), ((5.4, 4, 5.4), (10.6, 6.4, 10.6), 'b'), ((5.4, 9, 5.4), (10.6, 11.4, 10.6), 'b'), ((6.4, 13, 6.4), (9.6, 14, 9.6), 'a')],
          [((7.4, 10, 3.6), (8.6, 11, 5.6), 'c'), ((7.4, 8.6, 1.4), (8.6, 9.8, 3.8), 'c'), ((7.4, 7.6, 0), (8.6, 8.8, 1.6), 'c')], 'Bollard and chain (acacia fence).')

    arm = [((x, 10, 7), (x + 3, 13, 9), 'r' if i % 2 == 0 else 'w') for i, x in enumerate((2, 5, 8, 11))]
    up = [((0.4, y, 7), (3.4, y + 4, 9), 'r' if i % 2 == 0 else 'w') for i, y in enumerate((14, 18, 22, 26))]
    tex = {'r': 'arm_red', 'w': 'arm_white', 'y': 'rail_yellow', 'd': 'metal_dark'}
    post = [((-1, 0, 5), (3, 1, 11), 'd'), ((-0.6, 1, 5.6), (2.6, 14, 10.4), 'y')]
    model('road_barrier', tex, post + arm + [((14, 0, 7.2), (15.6, 10, 8.8), 'd')], 'Road barrier, closed (acacia fence gate).')
    model('road_barrier_open', tex, post + up + [((14, 0, 7.2), (15.6, 10, 8.8), 'd')], 'Road barrier, open.')
    tex = {'m': 'chain_link', 'a': 'rail_steel'}
    flat = {'skip': ('west', 'east', 'up', 'down')}
    side = {'skip': ('north', 'south', 'up', 'down')}
    model('link_gate', tex, [((0, 0, 7), (1, 16, 9), 'a'), ((15, 0, 7), (16, 16, 9), 'a'), ((1, 15, 7.4), (15, 16, 8.6), 'a'), ((1, 0.6, 7.4), (15, 1.6, 8.6), 'a'), ((7.5, 1.6, 7.4), (8.5, 15, 8.6), 'a'), ((1, 1.6, 8), (15, 15, 8), 'm', flat)], 'Chain-link gate, closed (jungle fence gate).')
    swung = []
    for x in (0, 15):
        swung += [((x, 0, 7), (x + 1, 16, 9), 'a'), ((x, 15, 9), (x + 1, 16, 15.6), 'a'), ((x, 0.6, 9), (x + 1, 1.6, 15.6), 'a'), ((x, 1.6, 14.6), (x + 1, 15, 15.6), 'a'), ((x + 0.5, 1.6, 9), (x + 0.5, 15, 14.6), 'm', side)]
    model('link_gate_open', tex, swung, 'Chain-link gate, open.')
    for name, paint, bars in (('safety_gate', 'rail_yellow', (7.4, 14)), ('handrail_gate', 'rail_steel', (3, 6, 9, 13.6))):
        tex = {'a': paint}
        model(name, tex, [((0, 0.6, 7), (1.6, 16, 9), 'a'), ((14.4, 0.6, 7), (16, 16, 9), 'a')] + [((1.6, y, 7.4), (14.4, y + 1.3, 8.6), 'a') for y in bars], 'Railing gate, closed.')
        model(name + '_open', tex, [((x, 0.6, 7), (x + 1.6, 16, 9), 'a') for x in (0, 14.4)] + [((x + 0.2, y, 9), (x + 1.4, y + 1.3, 15.6), 'a') for x in (0, 14.4) for y in bars] + [((x + 0.2, bars[0], 14.4), (x + 1.4, 16, 15.6), 'a') for x in (0, 14.4)], 'Railing gate, open.')
    return out


def files(prefix):
    """{path under assets/minecraft: json} for the fences and gates."""
    out = {}
    turned = {'north': 0, 'east': 90, 'south': 180, 'west': 270}
    for block, _, name in FENCES:
        path = f'{prefix}barrier/{name}'
        parts = [{'apply': {'model': path + '_post'}}]
        for way, y in turned.items():
            parts.append({'apply': {'model': path + '_side', 'uvlock': True, **({'y': y} if y else {})}, 'when': {way: 'true'}})
        out[f'blockstates/{block}.json'] = {'multipart': parts}
        out[f'items/{block}.json'] = {'model': {'type': 'minecraft:model', 'model': path + '_whole'}}
    for block, _, name in GATES:
        path = f'{prefix}barrier/{name}'
        out[f'blockstates/{block}.json'] = {'variants': {
            f'facing={way},open={o}': {'model': path + ('_open' if o == 'true' else ''), **({'y': y} if y else {})}
            for way, y in (('south', 0), ('west', 90), ('north', 180), ('east', 270)) for o in ('false', 'true')}}
        out[f'items/{block}.json'] = {'model': {'type': 'minecraft:model', 'model': path}}
    return out
