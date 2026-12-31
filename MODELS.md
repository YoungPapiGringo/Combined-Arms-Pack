# Models for the plugin

Ids are `combinedarms:<path>`, put on an item with the `item_model` component and shown with an item display.
`models.json` has each model's suggested scale, the point it turns about, and where parts attach.

**An item display turns its item half round,** so a model's front (−Z here) points the way the entity faces. `showcase/displays.py` has the working sums for placing a mount and the part that elevates on it.

*Written by `tools/generate.py`; edit the models, not this page.*

## Ship weapons, boats and deck gear

| Path | What it is | Attach points |
| --- | --- | --- |
| `naval/gun_5in_mount` | Modern 5-inch gun house: faceted, low radar profile. Turns about its pivot. | barrel |
| `naval/gun_5in_barrel` | Barrel for the 5-inch gun; elevates about its root (pivot), muzzle at -Z. |  |
| `naval/ciws_mount` | Close-in weapon system: turning base, yoke and radar dome. | barrels |
| `naval/ciws_barrels` | CIWS gun: six barrels and an ammunition drum. Elevates about its pivot; can also spin. |  |
| `naval/vls_8cell` | Eight-cell vertical launcher, flush in the deck. Cells are the attach points. | cell1, cell2, cell3, cell4, cell5, cell6, cell7, cell8 |
| `naval/vls_hatch` | One cell lid on its own, hinged at the back, for opening on launch. |  |
| `naval/ssm_launcher` | Four anti-ship missile canisters on a fixed ramp. | tube1, tube2, tube3, tube4 |
| `naval/torpedo_tubes_triple` | Triple lightweight torpedo tubes on a turning base. | tube1, tube2, tube3 |
| `naval/gun_30mm_mount` | Small remote-controlled gun mount with a camera ball. | barrel |
| `naval/gun_30mm_barrel` | Barrel for the 30 mm mount. |  |
| `naval/sam_launcher_mount` | Turning base for the point-defence missile box. | launcher |
| `naval/sam_launcher_box` | Missile box with 21 cells; elevates about its pivot. | cell1, cell2, cell3, cell4, cell5, cell6, cell7, cell8, cell9 |
| `naval/twin_turret_ww2` | WW2 twin main-battery turret: armoured house, sloped face, rangefinder. | barrels |
| `naval/twin_turret_ww2_barrels` | Pair of barrels for the WW2 twin turret; elevate together about the root. |  |
| `naval/triple_turret_16in` | Battleship triple turret. About 9 blocks wide at its default scale. | barrels |
| `naval/triple_turret_16in_barrels` | Three battleship barrels; elevate together about their root. |  |
| `naval/gun_5in38_twin` | WW2 twin 5-inch dual-purpose mount: rounded gun house, high elevation. | barrels |
| `naval/gun_5in38_twin_barrels` | Barrels for the twin 5-inch mount. |  |
| `naval/aa_40mm_quad_mount` | Quadruple 40 mm anti-aircraft mount with a splinter shield and crew seats. | barrels |
| `naval/aa_40mm_quad_barrels` | Four 40 mm barrels with flash cones and loading trays. |  |
| `naval/aa_20mm_mount` | Single 20 mm pedestal with a shield. | barrel |
| `naval/aa_20mm_barrel` | 20 mm gun with its drum and shoulder rests. |  |
| `naval/torpedo_tubes_quint` | WW2 five-tube torpedo mount. Turns to fire over the side. | tube1, tube2, tube3, tube4, tube5 |
| `naval/depth_charge_rack` | Stern rack that rolls depth charges off toward +Z (astern). | release |
| `naval/k_gun` | Depth-charge thrower; throws toward -Z. | charge |
| `naval/gun_76mm_mount` | 76 mm rapid-fire gun: rounded turret. | barrel |
| `naval/gun_76mm_barrel` | Barrel for the 76 mm gun. |  |
| `naval/gatling_30mm_mount` | Drum-shaped 30 mm close-in gun mount. | barrels |
| `naval/gatling_30mm_barrels` | Six-barrel 30 mm gun in its cooling jacket; can spin. |  |
| `naval/laser_mount` | Laser weapon: turning base and yoke. | head |
| `naval/laser_head` | Laser beam director; elevates about its pivot. |  |
| `naval/railgun_mount` | Railgun house: long, low and faceted. | barrel |
| `naval/railgun_barrel` | Railgun barrel: two rails in a square casing. |  |
| `naval/decoy_launcher` | Six-tube launcher for flares and chaff. | tube1, tube2, tube3, tube4, tube5, tube6 |
| `naval/asw_rocket_mount` | Turning base for the anti-submarine rocket launcher. | launcher |
| `naval/asw_rocket_launcher` | Horseshoe of twelve rocket tubes; elevates about its pivot. | tube1, tube2, tube3, tube4, tube5, tube6, tube7, tube8, tube9, tube10, tube11, tube12 |
| `naval/twin_arm_mount` | Cold War twin-arm missile launcher: pedestal. | arms |
| `naval/twin_arm_rails` | Two launch rails; missiles hang at the attach points. | rail1, rail2 |
| `naval/heavy_ssm_tubes` | Pair of very large anti-ship missile tubes, angled up. For the sides of a big cruiser. | tube1, tube2 |
| `naval/twin_turret_15in` | Battleship twin turret with angled roof plates. | barrels |
| `naval/twin_turret_15in_barrels` | Two battleship barrels. |  |
| `naval/casemate_gun` | Secondary gun in a hull casemate; its back (+Z) goes in the ship's side. |  |
| `naval/aa_25mm_triple_mount` | Open triple 25 mm anti-aircraft mount. | barrels |
| `naval/aa_25mm_triple_barrels` | Three 25 mm barrels with box magazines. |  |
| `naval/aa_20mm_quad_mount` | Quad 20 mm anti-aircraft mount with a split shield. | barrels |
| `naval/aa_20mm_quad_barrels` | Four 20 mm barrels, two above two. |  |
| `naval/pom_pom_mount` | Eight-barrel pom-pom: heavy square mount. | barrels |
| `naval/pom_pom_barrels` | Eight 2-pounder barrels with flash cones. |  |
| `naval/deck_gun_mount` | Submarine deck gun: pedestal and cradle. | barrel |
| `naval/deck_gun_barrel` | 88 mm deck-gun barrel. |  |
| `naval/hedgehog` | Hedgehog: 24 anti-submarine bombs on spigots, thrown toward -Z. | bombs |
| `naval/searchlight_mount` | Large signal and search light: turning yoke. | lamp |
| `naval/searchlight_lamp` | Searchlight drum; elevates about its pivot. Its lens stays bright. |  |
| `naval/catapult` | Floatplane catapult on a turntable. | aircraft |
| `naval/rhib` | Rigid inflatable boat, about 6 blocks long. |  |
| `naval/lifeboat` | Covered orange lifeboat, about 7 blocks long. |  |
| `naval/anchor` | Stockless anchor, hanging from its pivot. |  |
| `naval/crane_mount` | Deck crane: turning post and cab. | jib |
| `naval/crane_jib` | Crane jib; lifts about its root. The hook hangs at the attach point. | hook |

## Submarines

| Path | What it is | Attach points |
| --- | --- | --- |
| `submarine/periscope` | Periscope mast; raise it from the sail and turn it about its pivot. |  |
| `submarine/snorkel` | Snorkel mast. |  |
| `submarine/sensor_mast` | Radar and electronic-warfare mast. |  |
| `submarine/torpedo_door` | Bow torpedo tube with its door open; its back (+Z) goes in the hull. | tube |

## Radars and directors

| Path | What it is | Attach points |
| --- | --- | --- |
| `sensor/radar_base` | Pedestal for any turning radar antenna. | antenna |
| `sensor/radar_air_search` | Large open-mesh air-search antenna. Spin it about its pivot. |  |
| `sensor/radar_navigation` | Navigation radar bar. Spin it about its pivot. |  |
| `sensor/radar_phased_array` | Flat phased-array face; put its back (+Z) against a superstructure wall. |  |
| `sensor/radar_ww2` | WW2 "bedspring" air-warning radar. Spin it about its pivot. |  |
| `sensor/gun_director_ww2` | WW2 gun director with its rangefinder and radar dish. |  |
| `sensor/fire_control_modern` | Modern fire-control illuminator: a round dish on a turning yoke. |  |
| `sensor/radar_long_range` | Long-range radar: a wide dark slab. Spin it about its pivot. |  |
| `sensor/camera_turret` | Camera ball for ships, helicopters and drones; hangs from its pivot. |  |
| `sensor/radar_trailer` | Mobile ground radar for bases. |  |

## Aircraft and helicopters

| Path | What it is | Attach points |
| --- | --- | --- |
| `aircraft/wing_gun` | Wing-mounted machine gun or cannon; muzzle at -Z. |  |
| `aircraft/propeller` | Four-bladed propeller with a spinner. Spin it about Z. |  |
| `aircraft/rocket_pod` | Rocket pod with 19 tubes; hangs from its pivot. | muzzle |
| `aircraft/gun_pod` | Cannon pod; hangs from its pivot. |  |
| `aircraft/ball_turret` | Bomber ball turret; turns and elevates about its centre. | guns |
| `aircraft/ball_turret_guns` | Twin machine guns for the ball turret. |  |
| `aircraft/missile_rail` | Launch rail under a wing. A missile hangs at its attach point. | missile |
| `aircraft/main_rotor` | Five-bladed helicopter rotor, about 14 blocks across. Spin it about Y. |  |
| `aircraft/tail_rotor` | Four-bladed tail rotor. Spin it about X. |  |
| `aircraft/propeller_three_blade` | Three-bladed propeller. Spin it about Z. |  |
| `aircraft/drop_tank` | External fuel tank; hangs from its pivot. |  |
| `aircraft/targeting_pod` | Targeting pod with a turning camera nose. |  |
| `aircraft/bomb_rack` | Triple bomb rack; bombs hang at the attach points. | bomb1, bomb2, bomb3 |
| `aircraft/quad_launcher` | Four-rail launcher for anti-tank missiles. | missile1, missile2, missile3, missile4 |
| `aircraft/tail_turret` | Bomber tail turret; its back (+Z) joins the fuselage. | guns |
| `aircraft/tail_turret_guns` | Four machine guns for the tail turret. |  |
| `aircraft/chin_turret` | Gunship chin turret; hangs from its pivot. | gun |
| `aircraft/chin_gun` | 30 mm chain gun for the chin turret. |  |
| `aircraft/door_gun` | Helicopter door gun on a post. |  |
| `aircraft/ejection_seat` | Ejection seat with its yellow handle. |  |
| `aircraft/jet_nozzle` | Jet exhaust nozzle; its front (-Z) joins the fuselage. The flame attaches at the back. | flame |

## Tank turrets and guns

| Path | What it is | Attach points |
| --- | --- | --- |
| `tank/turret` | Medium tank turret with mantlet, cupola and bustle. | barrel |
| `tank/gun` | Tank main gun with muzzle brake; elevates about its root. |  |
| `tank/turret_modern` | Modern main battle tank turret: wedge armour, sights, bustle rack. | barrel, roof_gun |
| `tank/gun_modern` | 120 mm smoothbore with thermal sleeve and bore evacuator. |  |
| `tank/roof_gun` | Heavy machine gun on a ring mount, for tank roofs, trucks and rails. |  |
| `tank/turret_dome` | Low, rounded Soviet-style tank turret with add-on armour blocks. | barrel, roof_gun |
| `tank/gun_125mm` | 125 mm smoothbore for the dome turret. |  |
| `tank/turret_heavy_ww2` | Heavy WW2 tank turret: slab sides, big mantlet, rear stowage bin. | barrel |
| `tank/gun_88mm` | Long 88 mm gun with its double muzzle brake. |  |
| `tank/turret_ifv` | Infantry fighting vehicle turret with a two-missile launcher on its side. | barrel, missiles |
| `tank/autocannon` | 25 to 40 mm autocannon. |  |
| `tank/turret_aa` | Anti-aircraft tank turret with a search radar. | barrels |
| `tank/aa_guns` | Two 35 mm guns, one each side of the turret. |  |
| `tank/turret_howitzer` | Self-propelled howitzer turret. | barrel |
| `tank/gun_155mm` | 155 mm howitzer barrel. |  |

## Base defence

| Path | What it is | Attach points |
| --- | --- | --- |
| `base/flak_mount` | Heavy anti-aircraft gun: cruciform base, pedestal and shield. | barrel |
| `base/flak_barrel` | Long anti-aircraft barrel with its cradle. |  |
| `base/howitzer_carriage` | Field howitzer carriage: split trails, wheels and shield. | barrel |
| `base/howitzer_barrel` | Howitzer barrel, breech and recoil gear. |  |
| `base/sam_battery_mount` | Turning base of a long-range missile battery. | launcher |
| `base/sam_battery_launcher` | Four missile canisters; elevates about its pivot at the back. | cell1, cell2, cell3, cell4 |
| `base/bunker_gun` | Machine gun behind sandbags. |  |
| `base/atgm_launcher` | Anti-tank missile launcher on a tripod. | missile |
| `base/mortar` | Infantry mortar; fires up and toward -Z. | muzzle |
| `base/rocket_artillery_mount` | Rocket artillery: turning base. | launcher |
| `base/rocket_artillery_pod` | Two six-rocket pods; elevate about the pivot at the back. | rocket1, rocket2, rocket3, rocket4, rocket5, rocket6, rocket7, rocket8, rocket9, rocket10, rocket11, rocket12 |
| `base/coastal_gun_mount` | Heavy coastal gun: armoured half-turret on a concrete ring. | barrel |
| `base/coastal_gun_barrel` | Heavy coastal gun barrel. |  |
| `base/quad_50_mount` | Quad heavy machine-gun mount. | guns |
| `base/quad_50_guns` | Four heavy machine guns, two each side, with their drums. |  |
| `base/tank_trap` | Steel anti-tank obstacle. |  |
| `base/ammo_pallet` | Pallet of artillery shells. |  |

## Munitions

| Path | What it is | Attach points |
| --- | --- | --- |
| `munition/shell` | Gun shell in flight. Scale it per calibre (small, medium, large). |  |
| `munition/torpedo` | Torpedo, about 0.6 m across and 7 m long at its default scale. |  |
| `munition/missile` | Anti-ship or air-to-air missile; about 0.5 m across and 5.5 m long at its default scale. |  |
| `munition/bomb` | WW2-style general-purpose bomb with a box tail. |  |
| `munition/shell_heavy` | Battleship armour-piercing shell. |  |
| `munition/tracer` | Tracer round for small and medium guns. Show it at full brightness. |  |
| `munition/rocket` | Unguided aircraft rocket. |  |
| `munition/sam` | Surface-to-air missile: long and thin with strakes. |  |
| `munition/aam` | Short-range air-to-air missile with nose canards. |  |
| `munition/cruise_missile` | Cruise missile with flip-out wings. |  |
| `munition/glide_bomb` | Guided glide bomb: seeker nose, strakes and swing-out wings. |  |
| `munition/depth_charge` | Depth charge drum. |  |
| `munition/naval_mine` | Moored contact mine with its horns. |  |
| `munition/flare` | Countermeasure flare. Show it at full brightness. |  |
| `munition/tank_sabot` | Armour-piercing dart in flight. |  |
| `munition/tank_shell` | High-explosive tank shell. |  |
| `munition/atgm` | Anti-tank guided missile. |  |
| `munition/mortar_round` | Mortar round. |  |
| `munition/artillery_rocket` | Guided artillery rocket. |  |
| `munition/missile_heavy` | Very large anti-ship missile with swept wings and a chin intake. |  |
| `munition/missile_hypersonic` | Hypersonic glide weapon: a flat wedge with a glowing nose. |  |
| `munition/torpedo_light` | Lightweight anti-submarine torpedo. |  |
| `munition/torpedo_aerial` | WW2 air-dropped torpedo with its wooden tail box. |  |
| `munition/bomb_heavy` | Very large streamlined bomb with canted fins. |  |
| `munition/bomb_cluster` | Dispenser bomb with pop-out fins. |  |
| `munition/bomb_small` | Small general-purpose bomb. |  |
| `munition/hedgehog_round` | Hedgehog anti-submarine bomb. |  |
| `munition/asw_rocket` | Anti-submarine rocket. |  |
| `munition/drone_attack` | Delta-wing attack drone. |  |
| `munition/drone_recon` | Long-winged reconnaissance drone. |  |
| `munition/sonobuoy` | Sonar buoy, upright in the water. |  |
| `munition/smoke_canister` | Smoke canister. |  |
| `munition/land_mine` | Anti-tank mine; rests on the ground. |  |

## Battle effects

| Path | What it is | Attach points |
| --- | --- | --- |
| `effect/explosion_1` | Explosion, frame by frame. Billboard; scale it to the weapon. |  |
| `effect/explosion_2` | Explosion, frame by frame. Billboard; scale it to the weapon. |  |
| `effect/explosion_3` | Explosion, frame by frame. Billboard; scale it to the weapon. |  |
| `effect/explosion_4` | Explosion, frame by frame. Billboard; scale it to the weapon. |  |
| `effect/explosion_5` | Explosion, frame by frame. Billboard; scale it to the weapon. |  |
| `effect/explosion_6` | Explosion, frame by frame. Billboard; scale it to the weapon. |  |
| `effect/smoke_1` | Smoke puff, frame by frame. Billboard. |  |
| `effect/smoke_2` | Smoke puff, frame by frame. Billboard. |  |
| `effect/smoke_3` | Smoke puff, frame by frame. Billboard. |  |
| `effect/smoke_4` | Smoke puff, frame by frame. Billboard. |  |
| `effect/muzzle_flash_1` | Muzzle flash, frame by frame: put its pivot at the muzzle and turn it with the barrel. |  |
| `effect/splash_1` | Water column from a near miss, frame by frame; stands on the water. |  |
| `effect/muzzle_flash_2` | Muzzle flash, frame by frame: put its pivot at the muzzle and turn it with the barrel. |  |
| `effect/splash_2` | Water column from a near miss, frame by frame; stands on the water. |  |
| `effect/muzzle_flash_3` | Muzzle flash, frame by frame: put its pivot at the muzzle and turn it with the barrel. |  |
| `effect/splash_3` | Water column from a near miss, frame by frame; stands on the water. |  |
| `effect/splash_4` | Water column from a near miss, last frame. |  |
| `effect/rocket_flame` | Flame behind a missile or jet (animated); it trails toward +Z from its pivot. |  |
| `effect/rotor_disc` | Blurred disc of a turning main rotor; lay it flat and spin it slowly. |  |
| `effect/propeller_disc` | Blurred disc of a turning propeller, facing -Z. |  |
| `effect/wake` | Foam on the water behind a ship; lay pieces in a row. |  |

## Controls

| Path | What it is | Attach points |
| --- | --- | --- |
| `control/cockpit` | Aircraft cockpit: instrument panel on the front, control stick on top. |  |
| `control/tank_controls` | Tank driver: periscope and steering levers on top. |  |
| `control/controls` | Held control stick, replacing the plain stick item. |  |

## Crew skins

Seventeen roles, four faces each. On a mannequin, set the profile to `{texture: "combinedarms:entity/crew/<role>_<1-4>", model: "wide"}`.

| Role | Who |
| --- | --- |
| `sailor` | Sailor (modern) |
| `officer` | Officer |
| `gunner` | Gunner (modern) |
| `deck_yellow` | Flight deck, yellow (directors) |
| `deck_red` | Flight deck, red (weapons) |
| `deck_green` | Flight deck, green (maintenance) |
| `deck_purple` | Flight deck, purple (fuel) |
| `submariner` | Submariner |
| `engineer` | Engineer |
| `pilot` | Pilot (modern) |
| `tanker` | Tank crew (modern) |
| `soldier` | Soldier (modern) |
| `sailor_ww2` | Sailor (WW2) |
| `gunner_ww2` | Gunner (WW2) |
| `pilot_ww2` | Pilot (WW2) |
| `tanker_ww2` | Tank crew (WW2) |
| `soldier_ww2` | Soldier (WW2) |
