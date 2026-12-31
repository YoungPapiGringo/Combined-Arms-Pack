"""Transport aircraft: seats for troops and crew, cargo ramps, bay doors and side doors.

Seats stand with their back against the rear edge of their block and face its front, so a row stands flush against a cabin wall.
A block of width holds two seats, as in the real cabins. Ramps and bay doors are two parts, like a gun and its barrel: a
hinge that stays put and a door that turns about it. The hinge lies on the front edge of the block they stand on, the door
reaches out past it, and up is how far it is raised: 0 is level with the floor.
"""
from spec import model

SEATS, DOORS = 'transport_seats', 'transport_doors'


def each(blocks, spec, step=8.0):
    """Repeats a piece of a model written for the seat between x = 0 and 8, side by side over a row of blocks round x = 8."""
    n, out = round(blocks * 16 / step), []
    for i in range(n):
        dx = 8 - blocks * 8 + i * step
        for line in spec.replace(';', '\n').split('\n'):
            w = line.split()
            if not w:
                continue
            for k in {'b': (1, 4), 'x': (4, 5), 'y': (1,), 'z': (1,)}[w[0]]:
                w[k] = f'{float(w[k]) + dx:g}'
            for k, a in enumerate(w):                                  # the point a box turns about moves along
                if a.startswith('@'):
                    axis, angle, *at = a.split(',')
                    if at:
                        w[k] = ','.join([axis, angle, f'{float(at[0]) + dx:g}', *at[1:]])
            out.append(' '.join(w))
    return '\n'.join(out) + '\n'


def tubes(blocks, *lines):
    """Tubes along the whole row: (height, depth, thickness, paint)."""
    x0, x1 = 8 - blocks * 8, 8 + blocks * 8
    return ''.join(f'x {y} {z} {r} {x0:g} {x1:g} {paint}\n' for y, z, r, paint in lines)


BELT = 'b 0.6 7 11 7.4 7.35 12.3 bk; b 3.3 7.2 10.7 4.7 7.75 12.6 ml\n'


def webbed(blocks, web):
    """Fold-down seats of webbing on aluminium tubes, as along the walls of a C-130 or an older Chinook."""
    return (tubes(blocks, (6.6, 7.9, 0.4, 'al'), (6.6, 15.2, 0.4, 'al'), (24.6, 15.3, 0.4, 'al'))
            + each(blocks, f'b 0.35 6.5 7.7 7.65 6.95 15.3 {web}; b 0.35 8 14.9 7.65 24.8 15.35 {web}\n' + BELT)
            + each(blocks, 'b 7.6 0 7.5 8.4 6.4 8.3 al; b 7.6 0 7.4 8.4 0.5 9.6 md; b 7.75 1.4 8 8.25 7 8.6 ml @x,38,8,1.4,8.3; b 7.6 24.4 14.9 8.4 27 15.9 md', 16))


def folded(blocks, web):
    return (tubes(blocks, (14.6, 14, 0.4, 'al'), (7, 14.6, 0.4, 'al'), (24.6, 15.3, 0.4, 'al'))
            + each(blocks, f'b 0.35 7 14 7.65 14.6 14.45 {web}; b 0.35 8 14.9 7.65 24.8 15.35 {web}; b 1.6 9.4 13.7 6.4 10.6 14 bk; b 3.3 9.2 13.45 4.7 10.8 13.9 ml')
            + each(blocks, 'b 7.6 8 13.2 8.4 14.6 13.9 al; b 7.6 24.4 14.9 8.4 27 15.9 md; b 7.6 6 14.4 8.4 7 15.9 md', 16))


def center(blocks, web):
    """Two rows back to back down the middle of the cabin."""
    half = lambda s: (f'b 0.35 6.5 {8.9 if s > 0 else 0.3} 7.65 6.95 {15.7 if s > 0 else 7.1} {web}; b 0.35 8 {8.35 if s > 0 else 7.2} 7.65 24.8 {8.8 if s > 0 else 7.65} {web}'
                      f'; b 0.6 7 {11 if s > 0 else 3.7} 7.4 7.35 {12.3 if s > 0 else 5} bk; b 3.3 7.2 {10.7 if s > 0 else 3.4} 4.7 7.75 {12.6 if s > 0 else 5.3} ml')
    return (tubes(blocks, (6.6, 0.5, 0.4, 'al'), (6.6, 15.5, 0.4, 'al'), (24.8, 8, 0.45, 'al'), (6.6, 8, 0.45, 'al')) + each(blocks, half(1)) + each(blocks, half(-1))
            + each(blocks, 'b 7.6 0 7.6 8.4 30 8.4 al; b 7.6 0 0.2 8.4 6.4 1 al; b 7.6 0 15 8.4 6.4 15.8 al; b 7 0 6.4 9 0.6 9.6 md', 16))


def crashworthy(blocks):
    """Single seats that give way in a crash, with a high back and a harness: Chinook and Black Hawk today."""
    return tubes(blocks, (30.4, 14.9, 0.5, 'md')) + each(blocks, '''
        b 0.7 6 7.6 7.3 7.2 14.6 web_tan; b 0.5 5.4 7.4 0.9 7.6 14.8 md; b 7.1 5.4 7.4 7.5 7.6 14.8 md; b 0.7 7.2 14 7.3 23 14.9 web_tan; b 1.5 23 13.6 6.5 27.4 14.8 cushion_black
        b 0.6 5.6 14.4 1.2 30.4 15.2 md; b 6.8 5.6 14.4 7.4 30.4 15.2 md; b 1 0.4 14.6 1.6 5.6 15.2 ml; b 6.4 0.4 14.6 7 5.6 15.2 ml; b 0.8 0 13.8 7.2 0.5 15.6 md
        b 1.9 12 13.65 2.7 23.4 14 bk; b 5.3 12 13.65 6.1 23.4 14 bk; b 1 11 13.2 7 12 13.9 bk; b 3.2 10.7 12.9 4.8 12.3 13.8 ml; b 1.4 3 12.6 6.6 5.6 14.6 ol''')


def sidewall(blocks):
    """Padded fold-down seats, as along the walls of a C-17."""
    return each(blocks, '''
        b 0.5 5.6 7.4 7.5 6.4 15 gp; b 0.7 6.4 7.2 7.3 8 14.6 cushion_blue; b 0.7 9 13.6 7.3 22 15 cushion_blue; b 1.4 22.4 13.4 6.6 26.4 15 cushion_blue; b 0.5 8 14.9 7.5 27 15.7 gp
        b 0.25 8 9 0.65 11.6 15 gp; b 0.2 11.2 8.6 0.8 12 15 cushion_black; b 7.35 8 9 7.75 11.6 15 gp; b 7.2 11.2 8.6 7.8 12 15 cushion_black
        b 1 8 10.8 7 8.3 12 bk; b 3.3 8.1 10.5 4.7 8.6 12.3 ml; b 3.6 0 13.6 4.4 5.6 14.6 md; b 3.7 1 9 4.3 6.4 9.7 md @x,40,4,5.8,9.4; b 2 27.4 14 6 31 15.6 yellow; b 2.6 28.4 13.9 5.4 29.8 14 wh''')


def passenger(x, z, wide=8.6):
    """One airliner seat; x, z is its left front corner."""
    r = lambda a, b, c, d, e, f, paint, more='': f'b {x + a:g} {b:g} {z + c:g} {x + d:g} {e:g} {z + f:g} {paint}{more}\n'
    w = wide
    return (r(0.5, 5.4, 0, w - 0.5, 7.6, 8, 'cushion_blue') + r(0.6, 7.6, 7.2, w - 0.6, 19, 9.4, 'cushion_blue', f' @x,-8,8,7.6,{z + 8:g}') + r(1.2, 18.6, 8.4, w - 1.2, 22.6, 10.6, 'cushion_blue', f' @x,-8,8,18.6,{z + 9:g}')
            + r(1.3, 19.4, 7.9, w - 1.3, 22.7, 8.5, 'wh', f' @x,-8,8,18.6,{z + 9:g}') + r(-0.35, 10, 1, 0.45, 10.8, 8.4, 'cushion_black') + r(-0.25, 5, 6.6, 0.35, 10, 8, 'gp') + r(1, 7.55, 3.4, w - 1, 7.9, 4.6, 'bk')
            + r(w / 2 - 0.7, 7.7, 3.1, w / 2 + 0.7, 8.2, 4.9, 'ml'))


def bucket(blocks):
    """Dished aluminium seats, as along the walls of a C-47."""
    return tubes(blocks, (6, 7.8, 0.4, 'green_cloth'), (6, 15.2, 0.4, 'green_cloth'), (17.4, 15.2, 0.4, 'green_cloth')) + each(blocks, '''
        b 0.3 6 7.8 7.7 6.5 15.2 al; b 0.3 6.5 7.6 0.8 7.6 15 al; b 7.2 6.5 7.6 7.7 7.6 15 al; b 0.8 6.5 7.6 7.2 7 8.2 al; b 0.4 7.4 14.7 7.6 17 15.2 al; b 0.4 7.4 14.3 0.9 17 14.8 al; b 7.1 7.4 14.3 7.6 17 14.8 al
        b 0.9 6.5 11.4 7.1 6.8 12.4 cn; b 3.4 6.6 11.1 4.6 7.2 12.7 ml''') + each(blocks, 'b 7.6 0 7.4 8.4 5.8 8.2 frames_green; b 7.7 1 8 8.3 6 8.6 frames_green @x,40,8,1,8.3; b 7.4 16.8 14.8 8.6 18.2 15.9 frames_green', 16)


def build():
    out = []

    def seat(name, label, notes, spec, size=None):
        model(out, 'aircraft/' + name, notes, spec, size, (SEATS, label))

    wall = 'Stands against a cabin wall, facing in; set rows side by side.'
    seat('troop_seat_red', 'Troop seats, red webbing', 'Two fold-down seats of red webbing (C-130, C-17). ' + wall, webbed(1, 'web_red'))
    seat('troop_seat_red_row', 'Row of six troop seats, red webbing', 'Six seats of red webbing, three blocks long. ' + wall, webbed(3, 'web_red'))
    seat('troop_seat_red_folded', 'Six troop seats folded away, red', 'The same row folded up against the wall, to leave room for cargo.', folded(3, 'web_red'))
    seat('troop_seat_center', 'Center row of twelve troop seats, red', 'Six seats on each side, back to back, for the middle of the cabin (C-130).', center(3, 'web_red'))
    seat('troop_seat_olive', 'Troop seats, olive webbing', 'Two fold-down seats of olive webbing (Chinook). ' + wall, webbed(1, 'web_olive'))
    seat('troop_seat_olive_row', 'Row of six troop seats, olive webbing', 'Six seats of olive webbing, three blocks long. ' + wall, webbed(3, 'web_olive'))
    seat('troop_seat_olive_folded', 'Six troop seats folded away, olive', 'The same row folded up against the wall.', folded(3, 'web_olive'))
    seat('troop_seat_crashworthy', 'Crash-proof troop seats', 'Two high-backed seats with harnesses (Chinook and Black Hawk today). ' + wall, crashworthy(1))
    seat('troop_seat_crashworthy_row', 'Row of six crash-proof troop seats', 'Six high-backed seats, three blocks long. ' + wall, crashworthy(3))
    seat('troop_seat_padded', 'Padded wall seats', 'Two padded fold-down seats with armrests (C-17). ' + wall, sidewall(1))
    seat('troop_seat_padded_row', 'Row of six padded wall seats', 'Six padded seats, three blocks long. ' + wall, sidewall(3))
    seat('passenger_seats', 'Three passenger seats', 'Airliner seats for transports and airliners.', passenger(-4.9, 2) + passenger(3.7, 2) + passenger(12.3, 2) + '''
        b 20.55 10 3 21.35 10.8 10.4 cushion_black; b 20.65 5 8.6 21.25 10 10 gp; bb -4 4.4 3 -2.6 5.4 11 gp; b -4.6 4.4 4 20.6 5.4 5.2 gp; b -4.6 4.4 8.4 20.6 5.4 9.6 gp; bb -2.8 0 3 -1.8 4.6 4 gp; bb -2.8 0 9.6 -1.8 4.6 10.6 gp; bb -3.2 0 2 -1.4 0.5 11.6 md''')
    seat('passenger_pallet', 'Ten passenger seats on a cargo pallet', 'Two rows of airliner seats on a pallet that rolls up the ramp (C-17, C-130).', ''.join(passenger(-13.6 + i * 8.65, z) for i in range(5) for z in (-8, 6)) + '''
        b -15.8 0 -12 31.8 1.1 20 al; b -14 1.1 -7 30 2.2 -5.6 gp; b -14 1.1 1 30 2.2 2.4 gp; b -14 1.1 7 30 2.2 8.4 gp; b -14 1.1 15 30 2.2 16.4 gp
        b -13.4 2 -6 29.4 5.4 -5 gp; b -13.4 2 1.2 29.4 5.4 2.2 gp; b -13.4 2 8 29.4 5.4 9 gp; b -13.4 2 15.2 29.4 5.4 16.2 gp; b 29.3 10 -7 30.1 10.8 0.4 cushion_black; b 29.4 5 -1.4 30 10 0 gp; b 29.3 10 7 30.1 10.8 14.4 cushion_black; b 29.4 5 12.6 30 10 14 gp
        bb -15.6 1.1 -11 -14.8 1.7 19 yl''')
    seat('bucket_seats', 'Bucket seats (WW2)', 'Two dished aluminium seats, as in a C-47. ' + wall, bucket(1))
    seat('bucket_seats_row', 'Row of six bucket seats (WW2)', 'Six dished aluminium seats, three blocks long. ' + wall, bucket(3))
    seat('pilot_seat', 'Transport pilot’s seat', 'Flight-deck seat on rails, with armrests and a sheepskin cover.', '''
        bb 2.4 0 1 3.8 0.8 16 ml; b 3 0.8 3 13 2.2 14 md; b 5.4 2.2 5 10.6 5.4 12 md; b 2.8 5.4 2.6 13.2 6.6 13.6 gp; b 3.2 6.6 2.4 12.8 8.4 12.6 cn; b 3 6.6 12.2 13 23.4 14.6 gp @x,-7,8,6.6,13
        b 3.4 8 11.2 12.6 21.6 12.8 cn @x,-7,8,6.6,13; b 5 23 13 11 27.6 15.4 cn @x,-7,8,23,14; bb 1.6 11.6 3.4 3 12.6 13 cushion_black; bb 1.8 6.6 11.6 2.8 11.8 13.4 gp; b 4.4 9 10.9 5.4 21.6 11.6 bk @x,-7,8,6.6,13; b 10.6 9 10.9 11.6 21.6 11.6 bk @x,-7,8,6.6,13
        b 3.6 8.3 7.6 12.4 8.7 8.8 bk; b 7.2 8.4 7.2 8.8 9.2 9.2 ml; b 13.2 6 5 13.9 7.4 9 yl''', dict(H=1.35))
    seat('loadmaster_seat', 'Loadmaster’s seat', 'Folding seat on a post, with a control box and a headset, for beside the ramp.', '''
        y 8 9 3.4 0 0.8 md; y 8 9 1.1 0.8 6 ml; b 3.6 6 4.4 12.4 7 13 gp; b 3.8 7 4.2 12.2 8.6 12.6 cushion_gray; b 4 8.6 12 12 20 13.4 cushion_gray; b 3.8 8 13.2 12.2 20.6 14 gp; b 4.6 8.55 8 11.4 8.9 9.2 bk; b 7.3 8.6 7.7 8.7 9.2 9.5 ml
        b 12.8 11 4.6 15.4 14.4 10 md; b 13 14.35 5 15.2 14.7 9.6 instruments; b 12.6 6.4 9 13.6 11.4 10 md; b 5.4 19.4 14 6 22.6 14.6 md; b 5 21 13.8 10.6 22 14.8 bk; b 4.6 19 13.6 5.8 21.6 15 cushion_black; b 10 19 13.6 11.2 21.6 15 cushion_black''', dict(H=1.3))

    # ---------------------------------------------------------------- ramps and doors

    def door(name, label, notes, hinge, spec, up, pivot=(8, 0, 8), at=(8, 0, 8), root=(8, 8, 8)):
        """at: where the hinge line is on the mount. root: the hinge line in the door's own drawing."""
        model(out, f'aircraft/{name}_hinge', notes, hinge + f'\nat door {at[0]} {at[1]} {at[2]}', None, (DOORS, label, f'aircraft/{name}', 'door', up), pivot=pivot)
        model(out, f'aircraft/{name}', f'{label}: the door itself. It turns about its hinge at the pivot.', spec, None, pivot=root)

    def ramp(name, label, notes, blocks, up, skin, toes):
        """As wide as it is long. The top is level with the floor when it is not raised."""
        x0, x1, far = 8 - blocks * 8, 8 + blocks * 8, 8 - blocks * 16
        n = blocks * 2 - 1
        hinge = f'b {x0} 0 -1.2 {x1} 0.3 1.6 hz\n' + ''.join(f'x -1.1 -0.6 0.75 {x0 + 2 + i * (x1 - x0 - 4) / n:g} {x0 + 2 + (i + 0.5) * (x1 - x0 - 4) / n:g} md\n' for i in range(n))
        deck = f'''b {x0 + 0.2} 8.2 {far + 3} {x1 - 0.2} 9 7.2 {skin} up=ramp_deck; b {x0 + 0.6} 6 {far + 5} {x1 - 0.6} 8.2 6.6 frames_white down={skin}; b {x0 + 0.2} 7.4 {far + 1} {x1 - 0.2} 8.7 {far + 3} hz
            b {x0 + 0.2} 9 {far + 3} {x0 + 1} 10.4 6 yl; b {x1 - 1} 9 {far + 3} {x1 - 0.2} 10.4 6 yl\n''' + ''.join(f'x 7.9 7.4 0.75 {x0 + 2 + (i + 0.55) * (x1 - x0 - 4) / n:g} {x0 + 2 + (i + 0.95) * (x1 - x0 - 4) / n:g} ml\n' for i in range(n))
        for i in range(toes):                                          # plates that fold out from the end so vehicles can roll on
            w = (x1 - x0 - 4) / toes
            deck += f'b {x0 + 2 + i * w + 0.6:g} 7.6 {far - 2.4} {x0 + 2 + (i + 1) * w - 0.6:g} 8.3 {far + 1.2} ramp_deck @x,-6,8,8,{far + 1}\n'
        door(name, label, notes, hinge, deck, up, at=(8, -1.1, 0), root=(8, 7.9, 8))

    ramp('ramp_helicopter', 'Helicopter cargo ramp, 3 wide', 'Rear ramp for a Chinook-sized helicopter. Stand it on the last block of the cabin floor.', 3, -17, 'ol', 3)
    ramp('ramp_medium', 'Cargo ramp, 3 wide', 'Rear ramp for a C-130-sized transport. Stand it on the last block of the cabin floor.', 3, -17, 'gh', 2)
    ramp('ramp_large', 'Cargo ramp, 5 wide', 'Rear ramp for a C-17-sized transport, two blocks above the ground. Stand it on the last block of the cabin floor.', 5, -22, 'gh', 4)

    def upper(name, label, notes, blocks):
        """The door above the ramp: hangs from its rear end, folds up under the ceiling."""
        x0, x1, far = 8 - blocks * 8, 8 + blocks * 8, 8 - blocks * 16
        n = blocks * 2 - 1
        hinge = f'b {x0} 14.6 0 {x1} 16 2 gp\n' + ''.join(f'x 14 -0.4 0.75 {x0 + 2 + i * (x1 - x0 - 4) / n:g} {x0 + 2 + (i + 0.5) * (x1 - x0 - 4) / n:g} md\n' for i in range(n)) + f'b {x0 + 1} 13 0.2 {x0 + 3} 14.8 1.6 md; b {x1 - 3} 13 0.2 {x1 - 1} 14.8 1.6 md'
        plate = f'''b {x0 + 0.3} 8.4 {far} {x1 - 0.3} 9.2 7.4 frames_white up=frames_white down=gh; b {x0 + 0.3} 9.2 {far} {x0 + 1.5} 10.6 7 gp; b {x1 - 1.5} 9.2 {far} {x1 - 0.3} 10.6 7 gp; b {x0 + 1.5} 9.2 {far} {x1 - 1.5} 10.4 {far + 1.2} gp
            b {x0 + 1.5} 9.2 5.6 {x1 - 1.5} 10.4 7 gp; b 7.2 9.2 {far + 1.2} 8.8 10.4 5.6 gp\n''' + ''.join(f'x 8 7.4 0.75 {x0 + 2 + (i + 0.55) * (x1 - x0 - 4) / n:g} {x0 + 2 + (i + 0.95) * (x1 - x0 - 4) / n:g} ml\n' for i in range(n))
        for z in range(far + 16, 0, 16):
            plate += f'b {x0 + 1.5} 9.2 {z - 0.6} {x1 - 1.5} 10.4 {z + 0.6} gp\n'
        door(name, label, notes, hinge, plate, -28, pivot=(8, 16, 8), at=(8, 14, -0.4), root=(8, 8, 7.4))

    upper('upper_door_medium', 'Upper cargo door, 3 wide', 'Closes the opening above the ramp of a C-130-sized transport. Hang it from the ceiling at the tail end, facing the nose; raise it to open.', 3)
    upper('upper_door_large', 'Upper cargo door, 5 wide', 'Closes the opening above the ramp of a C-17-sized transport. Hang it from the ceiling at the tail end, facing the nose; raise it to open.', 5)

    door('crew_door', 'Crew door with steps', 'Folds down from its sill and becomes a stair, as beside the nose of a C-130. Raise it to close it.', 'b 0 0 0 16 0.3 1.4 hz; x -0.9 -0.5 0.7 1.4 6 md; x -0.9 -0.5 0.7 10 14.6 md', '''
        b 0.4 7.4 -24 15.6 8.4 7.4 frames_white down=gh; bb 0.4 8.4 -24 1.4 11 7 gp; x 7.9 7.4 0.7 6.2 9.8 ml; b 6.4 6.7 -20 9.6 7.5 -17 bk
        b 1.4 9 3 14.6 9.7 7 ramp_deck @x,-38,8,9,5; b 1.4 9 -4 14.6 9.7 0 ramp_deck @x,-38,8,9,-2; b 1.4 9 -11 14.6 9.7 -7 ramp_deck @x,-38,8,9,-9; b 1.4 9 -18 14.6 9.7 -14 ramp_deck @x,-38,8,9,-16; b 1.4 8.4 -24 14.6 9.2 -22.6 hz
        bb 0.7 11 -19 1.2 17 -18.2 ml; bb 0.7 11 3 1.2 17 3.8 ml; bb 0.6 16.6 -19 1.3 17.3 3.8 ml''', -38, at=(8, -0.9, -0.5), root=(8, 7.9, 7.4))
    model(out, 'aircraft/jump_door', 'Paratroop door for an opening one wide and two high, with a round window, rails to slide on and a step folded up. Close it into the side of the fuselage.', '''
        b 0.4 0.4 6.8 15.6 31.6 8.4 gh south=frames_white; p south; bb 0 0 6 0.9 32 9.4 gp; b 0 31.2 6 16 32 9.4 gp; b 0 0 6 16 0.8 9.4 hz; b 5.4 13.4 6.4 10.6 16 7 md; b 6.2 14.2 6.2 9.8 15 6.6 yl; bb 0.9 1.4 6.5 1.7 30.6 7 yl; b 0.9 30 6.5 15.1 30.8 7 yl; z 8 22 3.2 6.5 8.8 md; z 8 22 2.5 6.4 8.9 gl; bb 0.9 1 8.4 1.9 31 9.6 ml
        b 5 12.4 8.4 11 13.4 9.8 rd; b 5 12.4 9.6 6 15.4 10.4 rd; b 10 12.4 9.6 11 15.4 10.4 rd; b 2.4 1.4 8.4 13.6 9.4 9.4 ramp_deck; b 3 27 8.4 6 30 9 rd; b 10 27 8.4 13 30 9 green_lamp; glow green_lamp''', None, (DOORS, 'Paratroop door'))
    model(out, 'aircraft/sliding_door', 'Sliding cabin door of a transport helicopter, two windows and a rail to slide on.', '''
        b -6 0.6 6.8 22 23 8.2 ol south=frames_white; b -5.4 23 6.9 21.4 24.4 8.1 ol; b -3.6 11 6.6 6.4 20.6 8.4 gl; b 9.6 11 6.6 19.6 20.6 8.4 gl; b -4.2 10.4 6.7 7 11 8.3 bk; b -4.2 20.6 6.7 7 21.2 8.3 bk; b 9 10.4 6.7 20.2 11 8.3 bk; b 9 20.6 6.7 20.2 21.2 8.3 bk
        b -4.2 11 6.7 -3.6 20.6 8.3 bk; b 6.4 11 6.7 7 20.6 8.3 bk; b 9 11 6.7 9.6 20.6 8.3 bk; b 19.6 11 6.7 20.2 20.6 8.3 bk; b -7 0 6.4 23 0.9 8.6 md; b -7 22 6 23 23 6.9 md; b -4.6 6.6 6.2 -1.4 7.6 6.9 ml; b 17.4 6.6 6.2 20.6 7.6 6.9 ml''', None, (DOORS, 'Helicopter sliding door'))

    def leaf(name, label, notes, skin, inside, teeth):
        """One half of a bay: hinged along the belly, three blocks long and one wide. A second one, turned round, closes the other half."""
        hinge = 'b -16 15 0 32 16 1.4 gp\n' + ''.join(f'x 15.4 -0.4 0.55 {-13 + i * 10:g} {-8 + i * 10:g} md\n' for i in range(5))
        x0, x1 = (-12.2, 28.2) if teeth else (-15.8, 31.8)
        plate = f'b {x0} 7.6 -7.8 {x1} 8.4 7.4 {inside} down={skin}; b {x0} 8.4 -7.8 {x1} 9.6 -6.8 {inside}; b {x0} 8.4 6 {x1} 9.4 7 {inside}\n'
        plate += ''.join(f'b {x0 + i * (x1 - x0 - 1) / 4:g} 8.4 -6.8 {x0 + i * (x1 - x0 - 1) / 4 + 1:g} 9.6 6 {inside}\n' for i in range(5)) + ''.join(f'x 8 7.4 0.55 {-7.6 + i * 10:g} {-3.4 + i * 10:g} ml\n' for i in range(4))
        if teeth:                                                      # saw-tooth ends, so radar finds no straight edge
            plate += ''.join(f'b {x - 2.6:g} 7.65 {z - 2.6:g} {x + 2.6:g} 8.35 {z + 2.6:g} {inside} down={skin} @y,45,{x:g},8,{z:g}\n' for x in (x0, x1) for z in (-4.1, 3.7))
        door(name, label, notes, hinge, plate, -70, pivot=(8, 16, 8), at=(8, 15.4, -0.4), root=(8, 8, 7.4))

    leaf('bomb_bay_door', 'Bomb bay door, 3 long (WW2)', 'One half of a bomb bay, three blocks long. Hang it under the belly beside the opening and set a second one across from it, turned round. Raise it to close it.', 'op', 'frames_green', False)
    leaf('weapon_bay_door', 'Weapon bay door, 3 long (stealth)', 'One half of a stealth fighter’s or bomber’s weapon bay, with saw-tooth ends. Works like the older one.', 'array_face_dark', 'frames_white', True)
    return out
