"""Cargo for ports, depots and holds: civilian and military."""
from spec import model

C, M = 'cargo_civil', 'cargo_military'
PALLET = 'b 0 1.4 0 16 2.2 16 pallet_wood; b 0 0 0 16 1.4 2 wd; b 0 0 7 16 1.4 9 wd; b 0 0 14 16 1.4 16 wd; '
FRAME = 'bb -8 0 -16 -6 20 -14 {c}; bb -8 0 30 -6 20 32 {c}; b -8 0 -16 24 2 -14 {c}; b -8 18 -16 24 20 -14 {c}; b -8 0 30 24 2 32 {c}; b -8 18 30 24 20 32 {c}; bb -8 0 -14 -6 2 30 {c}; bb -8 18 -14 -6 20 30 {c}; '


def build():
    out = []

    def civil(name, label, notes, spec, size):
        model(out, 'cargo/' + name, notes, spec, size, (C, label))

    def army(name, label, notes, spec, size):
        model(out, 'cargo/' + name, notes, spec, size, (M, label))

    # ------------------------------------------------------------ civilian
    civil('pallet_boxes', 'Pallet of boxes', 'Cardboard boxes strapped to a pallet.', PALLET + 'b 0.6 2.2 0.6 15.4 16 15.4 cardboard; b 0.4 2.2 5 15.6 16.2 5.6 bk; b 0.4 2.2 10.4 15.6 16.2 11 bk', dict(W=1.2))
    civil('pallet_sacks', 'Pallet of sacks', 'Grain or cement in sacks.', PALLET + 'b 0.4 2.2 0.4 15.6 11 15.6 sacks; b 1.4 11 1.4 14.6 13.4 14.6 sacks', dict(W=1.2))
    civil('crate_large', 'Large wooden crate', 'Crate for machinery, on runners.', 'b 0 1.4 -6 16 16 22 crate_wood; b 1 0 -4 15 1.4 -1 wd; b 1 0 17 15 1.4 20 wd; b 1 0 6.6 15 1.4 9.4 wd', dict(W=2.0))
    civil('crate_stack', 'Stack of crates', 'Three crates, one on top of the others.', 'b -6 0 0 7 12 13 crate_wood; b 8.4 0 1.6 20.4 11 13 crate_wood; b 0 12 1 12 23 12.6 crate_wood @y,14,6,17,7', dict(H=1.7))
    civil('bulk_bag', 'Bulk bags', 'Two big white bags of sand or salt.', '''
        b -7 0 0 7 13 14 white_metal; bb -6 0 0 -5 0.1 1 wd; b -6 13 1 6 14.6 13 dm; b -2 14.6 5 2 16 9 dm; b -7.2 4 4 7.2 7 5 blue_metal; b 9 0 1 23 12 15 white_metal; b 10 12 2 22 13.6 14 dm; b 14 13.6 6 18 15 10 dm; b 8.8 4 6 23.2 7 7 blue_metal''', dict(H=1.2))
    civil('drums_pallet', 'Pallet of drums', 'Four blue chemical drums.', PALLET + 'y 4 4 3.7 2.2 15 blue_metal; y 12 4 3.7 2.2 15 blue_metal; y 4 12 3.7 2.2 15 blue_metal; y 12 12 3.7 2.2 15 blue_metal; y 4 4 3.9 6 6.8 blue_metal; y 12 4 3.9 6 6.8 blue_metal; y 4 12 3.9 6 6.8 blue_metal; y 12 12 3.9 10 10.8 blue_metal; y 4 4 1 15 15.6 wh; y 12 4 1 15 15.6 wh; y 4 12 1 15 15.6 wh; y 12 12 1 15 15.6 wh; b 0.2 11 0.2 15.8 11.6 15.8 yl', dict(W=1.2))
    civil('timber_stack', 'Timber stack', 'Sawn timber on bearers.', '''
        b -4 0 -8 20 1.6 -6 wd; b -4 0 22 20 1.6 24 wd; b -4 0 7 20 1.6 9 wd; b -3 1.6 -16 19 13.6 32 timber north=timber_end south=timber_end up=timber; bb -3.2 1.6 -7 -3 13.8 -6 md; b -3.2 13.6 -7 19.2 13.9 -6 md; bb -3.2 1.6 22 -3 13.8 23 md; b -3.2 13.6 22 19.2 13.9 23 md''', dict(L=4.8))
    civil('steel_beams', 'Steel beams', 'Bundle of I-beams.', '''
        b -2 0 -8 18 1.6 -6 wd; b -2 0 22 18 1.6 24 wd; bb -1 1.6 -16 4 2.4 32 red_metal; bb 1 2.4 -16 2 5.6 32 red_metal; bb -1 5.6 -16 4 6.4 32 red_metal; b 5.6 1.6 -16 10.4 2.4 32 red_metal; b 7.5 2.4 -16 8.5 5.6 32 red_metal; b 5.6 5.6 -16 10.4 6.4 32 red_metal
        b 2 6.8 -14 7 7.6 32 red_metal; b 4 7.6 -14 5 10.8 32 red_metal; b 2 10.8 -14 7 11.6 32 red_metal; b 9 6.8 -14 14 7.6 32 red_metal; b 11 7.6 -14 12 10.8 32 red_metal; b 9 10.8 -14 14 11.6 32 red_metal''', dict(L=6.0))
    civil('pipe_stack', 'Pipe stack', 'Steel pipes held by posts.', '''
        b -4 0 -8 20 1.4 -6 wd; b -4 0 22 20 1.4 24 wd; bb -4 1.4 -8 -3 14 -6.6 md; bb -4 1.4 22.6 -3 14 24 md; z 0 4.6 3.2 -16 32 pi front=bo back=bo; z 6.4 4.6 3.2 -16 32 pi front=bo back=bo; z 12.8 4.6 3.2 -16 32 pi front=bo back=bo; z 3.2 10 3.2 -16 32 pi front=bo back=bo; z 9.6 10 3.2 -16 32 pi front=bo back=bo; z 16 4.6 3.1 -16 32 pi front=bo back=bo''', dict(L=6.0))
    civil('steel_coil', 'Steel coil', 'Rolled sheet steel in its cradle.', 'b -2 0 2 18 2 14 wd; b -2 2 0 18 5 3 wd; b -2 2 13 18 5 16 wd; x 10 8 8.4 -1 17 st; x 10 8 7 -1.4 17.4 ml; x 10 8 3 -1.6 17.6 bo; bb 3 1.4 7.6 4 18.8 8.4 bk', dict(H=1.6))
    civil('cable_drum', 'Cable drum', 'Wooden drum of heavy cable.', 'x 9 8 9 1 3 pallet_wood; x 9 8 9 13 15 pallet_wood; x 9 8 6.6 3 13 cable_black; x 9 8 1.6 0.6 15.4 md; bb 0.8 6 -1 3.2 8 1 wd; b 1 0 -2 15 1.4 0 wd', dict(H=1.7))
    civil('gas_cage', 'Gas bottle cage', 'Caged bottles of welding gas.', '''
        b 0 0 0 16 1.2 16 md; bb 0 1.2 0 0.8 22 0.8 yl; bb 0 1.2 15.2 0.8 22 16 yl; b 0 21.2 0 16 22 0.8 yl; b 0 21.2 15.2 16 22 16 yl; bb 0 21.2 0 0.8 22 16 yl; b 0 10 0 16 10.8 0.6 yl; b 0 10 15.4 16 10.8 16 yl; bb 0 10 0 0.6 10.8 16 yl
        y 4 4 2.4 1.2 17 red_metal; y 9 4 2.4 1.2 17 blue_metal; y 4 9.4 2.4 1.2 17 blue_metal; y 12 9.4 2.4 1.2 17 dm; y 8 12.6 2.2 1.2 17 red_metal; y 4 4 1 17 19.6 brass; y 9 4 1 17 19.6 brass; y 4 9.4 1 17 19.6 brass; y 12 9.4 1 17 19.6 brass; y 8 12.6 1 17 19.6 brass''', dict(H=1.9))
    civil('tank_container', 'Tank container', 'Six-metre tank in a container frame.', FRAME.format(c='blue_metal') + 'z 8 10 8.4 -13 29 st; z 8 10 6 -14 -13 st; z 8 10 6 29 30 st; z 8 10 8.7 -4 -3 md; z 8 10 8.7 8 9 md; z 8 10 8.7 19 20 md; y 8 8 2.4 18 19.6 md; b 4 19 -12 12 19.6 28 lt; b 7 2 28 9 18 31 ml; b 5 8 -14.6 11 13 -14.2 hz', dict(L=6.1))
    civil('reefer_container', 'Refrigerated container', 'Six-metre cold container with its cooling unit.', 'b -8 0 -16 24 20 30 ribs_white up=white_metal; b -7.6 0.4 30 23.6 19.6 32 dm; x 13.6 31.6 0.1 0 0.2 md; b -5 9 31.8 6 18 32.4 fan_part; p south; b 10 9 31.8 21 18 32.4 fan_part; p south; b -5 2 31.8 21 7 32.4 screen; p south; bb -8.2 0 -16.2 -7 20 -15 ml; b -0.4 1 -16.4 0.4 19 -16 md; b 15.6 1 -16.4 16.4 19 -16 md; b 7.8 0.4 -16.2 8.2 19.6 -16 md', dict(L=6.1))
    civil('container_open', 'Open container', 'Open-topped container full of scrap.', 'b -8 0 -16 24 1.4 32 md; bb -8 1.4 -16 -6.6 19 32 ribs_red; b -8 1.4 -16 24 19 -14.6 ribs_red; b -8 1.4 30.6 24 19 32 ribs_red; b -6.6 1.4 -14.6 22.6 13 30.6 dark_prism; b -4 13 -10 6 16 2 pi @y,24,1,14,-4; b 6 13 6 18 15 20 red_metal @y,-18,12,14,13; b -2 13 14 5 17 24 st @y,40,1,15,19; z 12 15 1.6 -12 4 pi'.replace('dark_prism', 'md'), dict(L=6.1))
    civil('tarp_load', 'Load under a tarp', 'Something big, roped down under a blue sheet.', 'b -6 0 -8 22 2 24 pallet_wood; frustum -5 2 -7 21 17 23 3 tarp_blue; b -2 17 -4 18 19 12 tarp_blue; bb -5.4 1.4 0 -5 9 0.6 rope; b -5 9.4 0 21 10 0.6 rope @x,0,8,9,0; b 1 19 -3 1.6 19.4 12 rope; b 14 19 -3 14.6 19.4 12 rope', dict(L=3.4))
    civil('fruit_crates', 'Market crates', 'Stacked crates of fruit.', 'b -4 0 1 8 9 14 fruit up=fruit; b 9 0 1 21 9 14 fruit up=fruit; b -3 9 2 9 15 13 fruit up=fruit; b 10 9 1.4 20 12 12 pallet_wood up=fruit', dict(H=0.95))
    civil('barrels', 'Wooden barrels', 'Barrels stacked on their sides.', '''
        b -2 0 1 18 1 3 wd; b -2 0 13 18 1 15 wd; z 3 5 4.4 0 16 barrel_wood; z 13 5 4.4 0 16 barrel_wood; z 8 12.6 4.4 0 16 barrel_wood; z 3 5 4.6 2 3 md; z 3 5 4.6 13 14 md; z 13 5 4.6 2 3 md; z 13 5 4.6 13 14 md; z 8 12.6 4.6 2 3 md; z 8 12.6 4.6 13 14 md
        z 3 5 4.9 6 10 barrel_wood; z 13 5 4.9 6 10 barrel_wood; z 8 12.6 4.9 6 10 barrel_wood''', dict(H=1.4))
    civil('parcels_cage', 'Parcel cage', 'Rolling cage of parcels and mail.', 'bb 1 0 1 3 1.8 3 ty; bb 1 0 13 3 1.8 15 ty; b 0 1.8 0 16 2.6 16 md; bb 0 2.6 0 0.6 26 16 lt; b 0 2.6 15.4 16 26 16 lt; b 1.4 2.6 1 9 10 14 cardboard; b 9.6 2.6 2 14.6 8 13 blue_metal; b 2 10 2 12 17 13 cardboard; b 4 17 3 13 21 12 pallet_goods', dict(H=1.8))
    # ------------------------------------------------------------ military
    army('ammo_stack', 'Ammunition crates', 'Green ammunition crates with rope handles.', 'b -4 0 2 8 6 14 crate_green; b 9 0 2 21 6 14 crate_red; b -3 6 3 9 12 13 crate_red; b 10 6 2.6 20 11 12.6 crate_green; b 2 12 3 14 17 13 crate_green; bb -4.6 2.4 6 -4 3.4 10 rope; bb 8.4 0 6 8.8 1 10 rope', dict(H=1.2))
    army('missile_crate', 'Missile container', 'Long sealed container for one missile.', 'b 0 2 -16 16 14 32 ribs_olive; b -0.4 7.4 -16.2 16.4 8.6 32.2 md; b 0 0 -12 16 2 -8 wd; b 0 0 24 16 2 28 wd; bb -0.8 7 -10 -0.2 9.4 -8 yl; bb -0.8 7 4 -0.2 9.4 6 yl; bb -0.8 7 20 -0.2 9.4 22 yl; b 2 10 -16.4 14 12.6 -16 hz; b 1 14 -6 15 14.6 -4 or; b 1 14 20 15 14.6 22 or', dict(L=4.6))
    army('missile_crates', 'Stack of missile containers', 'Four sealed missile containers.', 'bb -2 1 -16 7.4 9 32 ribs_olive; bb -2 10 -16 7.4 18 32 ribs_olive; b -3 0 -10 19 1 -8 wd; b -3 0 22 19 1 24 wd; b -3 9 -10 19 10 -8 wd; b -3 9 22 19 10 24 wd; bb -2 4 -16.3 7.4 6 -16 yl; bb -2 13 -16.3 7.4 15 -16 yl', dict(L=4.6))
    army('fuel_bladder', 'Fuel bladder', 'Big rubber fuel bag inside a low wall of sandbags.', 'b -12 0 -14 28 1 30 cn; b -9 1 -11 25 4.4 27 bk; b -7 4.4 -9 23 6 25 bk; b -4 6 -6 20 7 22 bk; bb -13 0 -15 -10.6 4 31 sacks; b -13 0 -15 29 4 -12.6 sacks; b -13 0 28.6 29 4 31 sacks; y 8 8 1.4 7 9 brass; z 8 8 0.9 -15 6 cable_black', dict(W=6.0))
    army('drums_olive', 'Fuel drums', 'Olive fuel drums, some lying down.', 'y 0 4 3.8 0 13 ol; y 8 4 3.8 0 13 ol; y 0 12 3.8 0 13 ol; y 8 12 3.8 0 13 ol; y 0 4 4 4 4.8 ol; y 8 4 4 8 8.8 ol; y 0 12 4 8 8.8 ol; y 8 12 4 4 4.8 ol; y 0 4 1 13 13.5 rd; y 8 12 1 13 13.5 rd; z 17 3.8 3.8 1 14 ol; z 17 3.8 4 5 5.8 ol; z 17 3.8 4 9.4 10.2 ol', dict(H=0.9))
    army('airdrop', 'Air-drop crate', 'Supply crate with its parachute packed on top.', 'b -4 0 -4 20 2.6 20 cardboard; b -3 2.6 -3 19 16 19 crate_green; b 1 16 1 15 21 15 cn; b 3 21 3 13 23 13 cn; bb -3.4 2 2 -3 16.4 3.4 or; bb -3.4 2 12.6 -3 16.4 14 or; b -3.4 16 2 19.4 16.6 3.4 or; b -3.4 16 12.6 19.4 16.6 14 or', dict(H=1.9))
    army('generator', 'Field generator', 'Generator on a skid, to power a camp.', 'b -2 0 -8 18 1.6 24 md; b 0 1.6 -6 16 14 22 ol; b -0.2 4 -2 16.2 11 6 grille; b 2 6 -6.4 14 12 -6 screen; p north; b 4 14 12 12 15.4 20 md; y 5 4 1.2 14 18 ex; b 0 14 -4 16 14.8 0 gp; bb -0.6 2 14 0 6 18 yl; b 2 2 22 14 8 22.6 cable_black', dict(L=2.4))
    army('water_trailer', 'Water trailer', 'Two-wheeled drinking-water trailer.', 'b 1 5 -4 15 6.4 22 ol; z 8 11 5.6 -3 20 np; z 8 11 5.8 2 3 md; z 8 11 5.8 14 15 md; y 8 8 2 16 17.6 md; xx 4 10 4 -2 0.6 ty front=wo; b 7 5 -14 9 6.4 -4 md; b 6.4 0 -13 9.6 5 -11.6 md; b 4 8 20 12 12 20.6 wh; z 6 6.6 0.6 20 22 brass; z 10 6.6 0.6 20 22 brass; z 8 6.6 0.6 20 22 brass', dict(L=3.6))
    army('engine_can', 'Engine container', 'Steel can that ships a jet engine.', 'z 8 9 8 -14 30 gp; z 8 9 8.4 -14.6 -12.6 md; z 8 9 8.4 28.6 30.6 md; b -1 8.4 -14 17 9.6 30 md; b 0 0 -8 16 3 -5 md; b 0 0 21 16 3 24 md; b 5 17 0 11 17.6 14 hz; bb -0.6 8 -4 0.2 10 -2 yl; bb -0.6 8 18 0.2 10 20 yl', dict(L=4.4))
    army('rifle_cases', 'Weapon cases', 'Hard cases for small arms.', 'b -4 0 3 20 3.6 13 bk; b -3 3.6 3.4 19 7 12.6 ol; b -4 7 3 18 10.4 13 bk; bb -2 1.4 2.6 1 2.2 3 ml; bb -1 4.8 3 2 5.6 3.4 ml; bb -2 8.4 2.6 1 9.2 3 ml; b 6 10.4 7.4 10 11.4 8.6 grip', dict(W=1.4))
    army('jerrycan_rack', 'Jerry-can rack', 'Rack of fuel cans.', 'b -4 0 2 20 1 14 md; bb -4 1 2 -3 18 3 yl; bb -4 1 13 -3 18 14 yl; b -4 9 2 20 10 14 md; b -2 1 4 1 8 12 ol; b 2.4 1 4 5.4 8 12 ol; b 6.8 1 4 9.8 8 12 rd; b 11 1 4 14 8 12 ol; b 15 1 4 18 8 12 ol; b -2 10 4 1 17 12 rd; b 2.4 10 4 5.4 17 12 rd; b 6.8 10 4 9.8 17 12 ol; b 11 10 4 14 17 12 ol; b 15 10 4 18 17 12 rd', dict(W=1.5))
    army('medical_crates', 'Medical supplies', 'White crates with a red cross.', 'b -3 0 1 9 8 13 first_aid_part; b 10 0 2 20 7 12 first_aid_part; b 0 8 2 11 15 12 first_aid_part; b 12 7 3 19 11 10 green_cloth', dict(H=1.0))
    army('sling_load', 'Helicopter sling load', 'Netted load with its lifting straps.', 'b -2 0 -2 18 15 18 pallet_goods; b 2 15 2 14 17 14 pallet_goods; bb -2 15 -2 -1.2 33 -1.2 or @x,24,-1.6,15,-1.6; bb -1.6 15 16.8 -0.8 33 17.6 or @x,-24,-1.2,15,17.2; b 6.4 30.6 6.4 9.6 34 9.6 md; b 7.4 34 7.4 8.6 36.4 8.6 ml', dict(H=3.2))
    return out
