# Models for the plugin

Ids are `combinedarms:<path>`, put on an item with the `item_model` component and shown with an item display.
`models.json` has each model's scale (life size: one block is one metre, from `tools/sizes.py`), the point it turns about, and where parts attach.

**An item display turns its item half round,** so a model's front (−Z here) points the way the entity faces. `showcase/displays.py` has the working sums for placing a mount and the part that elevates on it.

*Written by `tools/generate.py`; edit the models, not this page.*

## Ship weapons, boats and deck gear

| Path | What it is | Width × height × length, m | Attach points |
| --- | --- | --- | --- |
| `naval/gun_5in_mount` | Modern 5-inch gun house: faceted, low radar profile. Turns about its pivot. | 4.2 × 2.9 × 5.7 | barrel |
| `naval/gun_5in_barrel` | Barrel for the 5-inch gun; elevates about its root (pivot), muzzle at -Z. | 0.6 × 0.6 × 7.0 |  |
| `naval/ciws_mount` | Close-in weapon system: turning base, yoke and radar dome. | 2.9 × 4.7 × 2.9 | barrels |
| `naval/ciws_barrels` | CIWS gun: six barrels and an ammunition drum. Elevates about its pivot; can also spin. | 1.2 × 1.4 × 4.0 |  |
| `naval/vls_8cell` | Eight-cell vertical launcher, flush in the deck. Cells are the attach points. | 2.3 × 0.3 × 3.9 | cell1, cell2, cell3, cell4, cell5, cell6, cell7, cell8 |
| `naval/vls_hatch` | One cell lid on its own, hinged at the back, for opening on launch. | 0.9 × 0.1 × 1.0 |  |
| `naval/ssm_launcher` | Four anti-ship missile canisters on a fixed ramp. | 2.6 × 2.1 × 4.8 | tube1, tube2, tube3, tube4 |
| `naval/torpedo_tubes_triple` | Triple lightweight torpedo tubes on a turning base. | 1.1 × 1.4 × 3.4 | tube1, tube2, tube3 |
| `naval/gun_30mm_mount` | Small remote-controlled gun mount with a camera ball. | 2.3 × 2.2 × 1.5 | barrel |
| `naval/gun_30mm_barrel` | Barrel for the 30 mm mount. | 0.6 × 0.6 × 3.4 |  |
| `naval/sam_launcher_mount` | Turning base for the point-defence missile box. | 2.4 × 2.3 × 1.8 | launcher |
| `naval/sam_launcher_box` | Missile box with 21 cells; elevates about its pivot. | 1.7 × 1.8 × 3.2 | cell1, cell2, cell3, cell4, cell5, cell6, cell7, cell8, cell9 |
| `naval/twin_turret_ww2` | WW2 twin main-battery turret: armoured house, sloped face, rangefinder. | 6.0 × 2.9 × 5.8 | barrels |
| `naval/twin_turret_ww2_barrels` | Pair of barrels for the WW2 twin turret; elevate together about the root. | 2.2 × 0.6 × 8.6 |  |
| `naval/triple_turret_16in` | Battleship triple turret. | 11.6 × 3.9 × 10.4 | barrels |
| `naval/triple_turret_16in_barrels` | Three battleship barrels; elevate together about their root. | 6.4 × 1.2 × 16.0 |  |
| `naval/gun_5in38_twin` | WW2 twin 5-inch dual-purpose mount: rounded gun house, high elevation. | 3.6 × 3.1 × 4.3 | barrels |
| `naval/gun_5in38_twin_barrels` | Barrels for the twin 5-inch mount. | 2.1 × 0.6 × 4.8 |  |
| `naval/aa_40mm_quad_mount` | Quadruple 40 mm anti-aircraft mount with a splinter shield and crew seats. | 3.6 × 2.0 × 3.2 | barrels |
| `naval/aa_40mm_quad_barrels` | Four 40 mm barrels with flash cones and loading trays. | 1.4 × 0.9 × 4.0 |  |
| `naval/aa_20mm_mount` | Single 20 mm pedestal with a shield. | 1.7 × 1.9 × 0.9 | barrel |
| `naval/aa_20mm_barrel` | 20 mm gun with its drum and shoulder rests. | 0.5 × 0.4 × 2.5 |  |
| `naval/torpedo_tubes_quint` | WW2 five-tube torpedo mount. Turns to fire over the side. | 4.7 × 2.5 × 7.8 | tube1, tube2, tube3, tube4, tube5 |
| `naval/depth_charge_rack` | Stern rack that rolls depth charges off toward +Z (astern). | 1.5 × 1.1 × 4.2 | release |
| `naval/k_gun` | Depth-charge thrower; throws toward -Z. | 0.8 × 1.3 × 1.3 | charge |
| `naval/gun_76mm_mount` | 76 mm rapid-fire gun: rounded turret. | 3.5 × 2.3 × 3.6 | barrel |
| `naval/gun_76mm_barrel` | Barrel for the 76 mm gun. | 0.5 × 0.5 × 4.7 |  |
| `naval/gatling_30mm_mount` | Drum-shaped 30 mm close-in gun mount. | 2.4 × 1.8 × 2.4 | barrels |
| `naval/gatling_30mm_barrels` | Six-barrel 30 mm gun in its cooling jacket; can spin. | 0.6 × 0.6 × 2.3 |  |
| `naval/laser_mount` | Laser weapon: turning base and yoke. | 2.5 × 2.6 × 2.1 | head |
| `naval/laser_head` | Laser beam director; elevates about its pivot. | 1.6 × 1.6 × 1.8 |  |
| `naval/railgun_mount` | Railgun house: long, low and faceted. | 4.2 × 2.2 × 6.2 | barrel |
| `naval/railgun_barrel` | Railgun barrel: two rails in a square casing. | 0.9 × 0.8 × 10.0 |  |
| `naval/decoy_launcher` | Six-tube launcher for flares and chaff. | 1.2 × 1.4 × 1.1 | tube1, tube2, tube3, tube4, tube5, tube6 |
| `naval/asw_rocket_mount` | Turning base for the anti-submarine rocket launcher. | 1.7 × 1.8 × 1.6 | launcher |
| `naval/asw_rocket_launcher` | Horseshoe of twelve rocket tubes; elevates about its pivot. | 2.2 × 2.0 × 2.4 | tube1, tube2, tube3, tube4, tube5, tube6, tube7, tube8, tube9, tube10, tube11, tube12 |
| `naval/twin_arm_mount` | Cold War twin-arm missile launcher: pedestal. | 2.2 × 2.4 × 2.2 | arms |
| `naval/twin_arm_rails` | Two launch rails; missiles hang at the attach points. | 3.8 × 1.1 × 4.4 | rail1, rail2 |
| `naval/heavy_ssm_tubes` | Pair of very large anti-ship missile tubes, angled up. For the sides of a big cruiser. | 5.1 × 3.3 × 11.5 | tube1, tube2 |
| `naval/twin_turret_15in` | Battleship twin turret with angled roof plates. | 9.6 × 3.1 × 8.6 | barrels |
| `naval/twin_turret_15in_barrels` | Two battleship barrels. | 3.8 × 1.1 × 14.5 |  |
| `naval/casemate_gun` | Secondary gun in a hull casemate; its back (+Z) goes in the ship's side. | 2.7 × 2.4 × 5.2 |  |
| `naval/aa_25mm_triple_mount` | Open triple 25 mm anti-aircraft mount. | 2.2 × 1.4 × 1.8 | barrels |
| `naval/aa_25mm_triple_barrels` | Three 25 mm barrels with box magazines. | 1.0 × 0.8 × 2.6 |  |
| `naval/aa_20mm_quad_mount` | Quad 20 mm anti-aircraft mount with a split shield. | 2.7 × 1.9 × 1.9 | barrels |
| `naval/aa_20mm_quad_barrels` | Four 20 mm barrels, two above two. | 1.6 × 0.6 × 2.8 |  |
| `naval/pom_pom_mount` | Eight-barrel pom-pom: heavy square mount. | 3.9 × 2.3 × 3.3 | barrels |
| `naval/pom_pom_barrels` | Eight 2-pounder barrels with flash cones. | 1.8 × 1.3 × 3.3 |  |
| `naval/deck_gun_mount` | Submarine deck gun: pedestal and cradle. | 1.2 × 1.4 × 0.9 | barrel |
| `naval/deck_gun_barrel` | 88 mm deck-gun barrel. | 0.3 × 0.5 × 4.0 |  |
| `naval/hedgehog` | Hedgehog: 24 anti-submarine bombs on spigots, thrown toward -Z. | 2.0 × 1.2 × 2.2 | bombs |
| `naval/searchlight_mount` | Large signal and search light: turning yoke. | 2.2 × 1.9 × 1.5 | lamp |
| `naval/searchlight_lamp` | Searchlight drum; elevates about its pivot. Its lens stays bright. | 1.6 × 1.7 × 1.6 |  |
| `naval/catapult` | Floatplane catapult on a turntable. | 2.4 × 1.8 × 19.0 | aircraft |
| `naval/rhib` | Rigid inflatable boat. | 2.9 × 1.7 × 7.2 |  |
| `naval/lifeboat` | Covered orange lifeboat. | 3.4 × 3.0 × 8.2 |  |
| `naval/anchor` | Stockless anchor, hanging from its pivot. | 1.9 × 2.2 × 0.6 |  |
| `naval/crane_mount` | Deck crane: turning post and cab. | 2.0 × 4.8 × 2.2 | jib |
| `naval/crane_jib` | Crane jib; lifts about its root. The hook hangs at the attach point. | 1.0 × 0.9 × 12.0 | hook |

## Submarines

| Path | What it is | Width × height × length, m | Attach points |
| --- | --- | --- | --- |
| `submarine/periscope` | Periscope mast; raise it from the sail and turn it about its pivot. | 0.2 × 4.4 × 0.3 |  |
| `submarine/snorkel` | Snorkel mast. | 0.7 × 4.2 × 0.7 |  |
| `submarine/sensor_mast` | Radar and electronic-warfare mast. | 1.1 × 4.2 × 0.4 |  |
| `submarine/torpedo_door` | Bow torpedo tube with its door open; its back (+Z) goes in the hull. | 1.0 × 0.9 × 0.9 | tube |

## Radars and directors

| Path | What it is | Width × height × length, m | Attach points |
| --- | --- | --- | --- |
| `sensor/radar_base` | Pedestal for any turning radar antenna. | 0.7 × 1.0 × 0.7 | antenna |
| `sensor/radar_air_search` | Large open-mesh air-search antenna. Spin it about its pivot. | 7.3 × 3.3 × 2.1 |  |
| `sensor/radar_navigation` | Navigation radar bar. Spin it about its pivot. | 2.5 × 0.4 × 0.4 |  |
| `sensor/radar_phased_array` | Flat phased-array face; put its back (+Z) against a superstructure wall. | 3.7 × 3.7 × 0.3 |  |
| `sensor/radar_ww2` | WW2 "bedspring" air-warning radar. Spin it about its pivot. | 4.1 × 5.0 × 0.7 |  |
| `sensor/gun_director_ww2` | WW2 gun director with its rangefinder and radar dish. | 4.6 × 3.4 × 2.4 |  |
| `sensor/fire_control_modern` | Modern fire-control illuminator: a round dish on a turning yoke. | 2.3 × 3.2 × 2.1 |  |
| `sensor/radar_long_range` | Long-range radar: a wide dark slab. Spin it about its pivot. | 8.2 × 2.8 × 1.4 |  |
| `sensor/camera_turret` | Camera ball for ships, helicopters and drones; hangs from its pivot. | 0.5 × 0.6 × 0.5 |  |
| `sensor/radar_trailer` | Mobile ground radar for bases. | 5.0 × 5.2 × 5.7 |  |

## Aircraft and helicopters

| Path | What it is | Width × height × length, m | Attach points |
| --- | --- | --- | --- |
| `aircraft/wing_gun` | Wing-mounted machine gun or cannon; muzzle at -Z. | 0.1 × 0.2 × 1.8 |  |
| `aircraft/propeller` | Four-bladed propeller with a spinner. Spin it about Z. | 3.5 × 3.5 × 0.6 |  |
| `aircraft/rocket_pod` | Rocket pod with 19 tubes; hangs from its pivot. | 0.5 × 0.6 × 1.8 | muzzle |
| `aircraft/gun_pod` | Cannon pod; hangs from its pivot. | 0.5 × 0.8 × 3.6 |  |
| `aircraft/ball_turret` | Bomber ball turret; turns and elevates about its centre. | 1.3 × 1.3 × 1.4 | guns |
| `aircraft/ball_turret_guns` | Twin machine guns for the ball turret. | 0.9 × 0.1 × 1.9 |  |
| `aircraft/missile_rail` | Launch rail under a wing. A missile hangs at its attach point. | 0.1 × 0.4 × 1.8 | missile |
| `aircraft/main_rotor` | Five-bladed helicopter rotor. Spin it about Y. | 1.1 × 0.6 × 16.4 |  |
| `aircraft/tail_rotor` | Four-bladed tail rotor. Spin it about X. | 0.4 × 3.4 × 3.4 |  |
| `aircraft/propeller_three_blade` | Three-bladed propeller. Spin it about Z. | 0.4 × 3.8 × 0.6 |  |
| `aircraft/drop_tank` | External fuel tank; hangs from its pivot. | 0.9 × 0.8 × 5.0 |  |
| `aircraft/targeting_pod` | Targeting pod with a turning camera nose. | 0.3 × 0.4 × 2.4 |  |
| `aircraft/bomb_rack` | Triple bomb rack; bombs hang at the attach points. | 0.8 × 0.5 × 1.9 | bomb1, bomb2, bomb3 |
| `aircraft/quad_launcher` | Four-rail launcher for anti-tank missiles. | 1.0 × 1.0 × 1.6 | missile1, missile2, missile3, missile4 |
| `aircraft/tail_turret` | Bomber tail turret; its back (+Z) joins the fuselage. | 1.5 × 1.5 × 1.7 | guns |
| `aircraft/tail_turret_guns` | Four machine guns for the tail turret. | 1.1 × 0.1 × 1.9 |  |
| `aircraft/chin_turret` | Gunship chin turret; hangs from its pivot. | 0.9 × 0.9 × 0.9 | gun |
| `aircraft/chin_gun` | 30 mm chain gun for the chin turret. | 0.2 × 0.2 × 1.9 |  |
| `aircraft/door_gun` | Helicopter door gun on a post. | 0.3 × 0.7 × 1.7 |  |
| `aircraft/ejection_seat` | Ejection seat with its yellow handle. | 0.6 × 1.5 × 0.8 |  |
| `aircraft/jet_nozzle` | Jet exhaust nozzle; its front (-Z) joins the fuselage. The flame attaches at the back. | 1.4 × 1.4 × 1.2 | flame |

## Tank turrets and guns

| Path | What it is | Width × height × length, m | Attach points |
| --- | --- | --- | --- |
| `tank/turret` | Medium tank turret with mantlet, cupola and bustle. | 2.5 × 2.5 × 3.7 | barrel |
| `tank/gun` | Tank main gun with muzzle brake; elevates about its root. | 0.3 × 0.3 × 4.2 |  |
| `tank/turret_modern` | Modern main battle tank turret: wedge armour, sights, bustle rack. | 3.7 × 3.3 × 4.5 | barrel, roof_gun |
| `tank/gun_modern` | 120 mm smoothbore with thermal sleeve and bore evacuator. | 0.5 × 0.5 × 5.7 |  |
| `tank/roof_gun` | Heavy machine gun on a ring mount, for tank roofs, trucks and rails. | 0.3 × 0.6 × 1.7 |  |
| `tank/turret_dome` | Low, rounded Soviet-style tank turret with add-on armour blocks. | 2.9 × 3.1 × 3.1 | barrel, roof_gun |
| `tank/gun_125mm` | 125 mm smoothbore for the dome turret. | 0.4 × 0.4 × 5.8 |  |
| `tank/turret_heavy_ww2` | Heavy WW2 tank turret: slab sides, big mantlet, rear stowage bin. | 2.8 × 1.4 × 3.4 | barrel |
| `tank/gun_88mm` | Long 88 mm gun with its double muzzle brake. | 0.4 × 0.4 × 5.4 |  |
| `tank/turret_ifv` | Infantry fighting vehicle turret with a two-missile launcher on its side. | 2.2 × 1.2 × 2.6 | barrel, missiles |
| `tank/autocannon` | 25 to 40 mm autocannon. | 0.3 × 0.3 × 3.0 |  |
| `tank/turret_aa` | Anti-aircraft tank turret with a search radar. | 2.5 × 2.4 × 3.3 | barrels |
| `tank/aa_guns` | Two 35 mm guns, one each side of the turret. | 2.5 × 0.4 × 4.4 |  |
| `tank/turret_howitzer` | Self-propelled howitzer turret. | 3.4 × 2.1 × 4.9 | barrel |
| `tank/gun_155mm` | 155 mm howitzer barrel. | 0.5 × 0.5 × 7.4 |  |

## Base defence

| Path | What it is | Width × height × length, m | Attach points |
| --- | --- | --- | --- |
| `base/flak_mount` | Heavy anti-aircraft gun: cruciform base, pedestal and shield. | 4.6 × 2.3 × 4.6 | barrel |
| `base/flak_barrel` | Long anti-aircraft barrel with its cradle. | 0.4 × 0.8 × 5.3 |  |
| `base/howitzer_carriage` | Field howitzer carriage: split trails, wheels and shield. | 2.4 × 1.9 × 3.3 | barrel |
| `base/howitzer_barrel` | Howitzer barrel, breech and recoil gear. | 0.5 × 0.7 × 4.6 |  |
| `base/sam_battery_mount` | Turning base of a long-range missile battery. | 4.9 × 1.8 × 4.6 | launcher |
| `base/sam_battery_launcher` | Four missile canisters; elevates about its pivot at the back. | 2.2 × 2.1 × 6.0 | cell1, cell2, cell3, cell4 |
| `base/bunker_gun` | Machine gun behind sandbags. | 2.6 × 1.0 × 2.4 |  |
| `base/atgm_launcher` | Anti-tank missile launcher on a tripod. | 0.5 × 1.3 × 2.2 | missile |
| `base/mortar` | Infantry mortar; fires up and toward -Z. | 0.5 × 1.2 × 0.8 | muzzle |
| `base/rocket_artillery_mount` | Rocket artillery: turning base. | 2.5 × 1.2 × 3.2 | launcher |
| `base/rocket_artillery_pod` | Two six-rocket pods; elevate about the pivot at the back. | 2.9 × 1.1 × 4.3 | rocket1, rocket2, rocket3, rocket4, rocket5, rocket6, rocket7, rocket8, rocket9, rocket10, rocket11, rocket12 |
| `base/coastal_gun_mount` | Heavy coastal gun: armoured half-turret on a concrete ring. | 6.0 × 3.4 × 6.9 | barrel |
| `base/coastal_gun_barrel` | Heavy coastal gun barrel. | 0.9 × 0.9 × 11.5 |  |
| `base/quad_50_mount` | Quad heavy machine-gun mount. | 1.5 × 1.6 × 1.7 | guns |
| `base/quad_50_guns` | Four heavy machine guns, two each side, with their drums. | 1.8 × 0.6 × 2.1 |  |
| `base/tank_trap` | Steel anti-tank obstacle. | 0.2 × 2.0 × 2.0 |  |
| `base/ammo_pallet` | Pallet of artillery shells. | 1.0 × 0.9 × 1.0 |  |

## Munitions

| Path | What it is | Width × height × length, m | Attach points |
| --- | --- | --- | --- |
| `munition/shell` | Gun shell in flight. Scale it per calibre (small, medium, large). | 0.2 × 0.2 × 0.9 |  |
| `munition/torpedo` | Heavyweight torpedo. | 1.0 × 1.0 × 5.8 |  |
| `munition/missile` | Anti-ship missile. | 1.2 × 1.2 × 4.7 |  |
| `munition/bomb` | WW2-style general-purpose bomb with a box tail. | 0.4 × 0.4 × 1.4 |  |
| `munition/shell_heavy` | Battleship armour-piercing shell. | 0.5 × 0.5 × 1.9 |  |
| `munition/tracer` | Tracer round for small and medium guns. Show it at full brightness. | 0.1 × 0.1 × 0.9 |  |
| `munition/rocket` | Unguided aircraft rocket. | 0.4 × 0.4 × 1.9 |  |
| `munition/sam` | Surface-to-air missile: long and thin with strakes. | 1.1 × 1.1 × 5.4 |  |
| `munition/aam` | Short-range air-to-air missile with nose canards. | 0.9 × 0.9 × 3.0 |  |
| `munition/cruise_missile` | Cruise missile with flip-out wings. | 3.0 × 1.1 × 5.6 |  |
| `munition/glide_bomb` | Guided glide bomb: seeker nose, strakes and swing-out wings. | 2.4 × 0.8 × 3.1 |  |
| `munition/depth_charge` | Depth charge drum. | 0.5 × 0.7 × 0.5 |  |
| `munition/naval_mine` | Moored contact mine with its horns. | 1.4 × 1.4 × 1.4 |  |
| `munition/flare` | Countermeasure flare. Show it at full brightness. | 0.1 × 0.1 × 0.3 |  |
| `munition/tank_sabot` | Armour-piercing dart in flight. | 0.2 × 0.2 × 1.2 |  |
| `munition/tank_shell` | High-explosive tank shell. | 0.2 × 0.2 × 0.9 |  |
| `munition/atgm` | Anti-tank guided missile. | 0.4 × 0.4 × 1.4 |  |
| `munition/mortar_round` | Mortar round. | 0.1 × 0.1 × 0.5 |  |
| `munition/artillery_rocket` | Guided artillery rocket. | 0.8 × 0.8 × 4.1 |  |
| `munition/missile_heavy` | Very large anti-ship missile with swept wings and a chin intake. | 4.3 × 3.3 × 10.0 |  |
| `munition/missile_hypersonic` | Hypersonic glide weapon: a flat wedge with a glowing nose. | 2.1 × 0.8 × 4.9 |  |
| `munition/torpedo_light` | Lightweight anti-submarine torpedo. | 0.6 × 0.6 × 2.7 |  |
| `munition/torpedo_aerial` | WW2 air-dropped torpedo with its wooden tail box. | 1.0 × 1.0 × 4.3 |  |
| `munition/bomb_heavy` | Very large streamlined bomb with canted fins. | 1.8 × 1.8 × 6.0 |  |
| `munition/bomb_cluster` | Dispenser bomb with pop-out fins. | 1.1 × 1.1 × 2.3 |  |
| `munition/bomb_small` | Small general-purpose bomb. | 0.4 × 0.4 × 1.0 |  |
| `munition/hedgehog_round` | Hedgehog anti-submarine bomb. | 0.3 × 0.3 × 1.1 |  |
| `munition/asw_rocket` | Anti-submarine rocket. | 0.3 × 0.3 × 1.7 |  |
| `munition/drone_attack` | Delta-wing attack drone. | 3.4 × 0.7 × 3.5 |  |
| `munition/drone_recon` | Long-winged reconnaissance drone. | 14.0 × 2.1 × 7.9 |  |
| `munition/sonobuoy` | Sonar buoy, upright in the water. | 0.2 × 0.9 × 0.2 |  |
| `munition/smoke_canister` | Smoke canister. | 0.2 × 0.2 × 0.4 |  |
| `munition/land_mine` | Anti-tank mine; rests on the ground. | 0.4 × 0.1 × 0.4 |  |

## Battle effects

| Path | What it is | Width × height × length, m | Attach points |
| --- | --- | --- | --- |
| `effect/explosion_1` | Explosion, frame by frame. Billboard; scale it to the weapon. | 4.0 × 4.0 × 0.0 |  |
| `effect/explosion_2` | Explosion, frame by frame. Billboard; scale it to the weapon. | 4.0 × 4.0 × 0.0 |  |
| `effect/explosion_3` | Explosion, frame by frame. Billboard; scale it to the weapon. | 4.0 × 4.0 × 0.0 |  |
| `effect/explosion_4` | Explosion, frame by frame. Billboard; scale it to the weapon. | 4.0 × 4.0 × 0.0 |  |
| `effect/explosion_5` | Explosion, frame by frame. Billboard; scale it to the weapon. | 4.0 × 4.0 × 0.0 |  |
| `effect/explosion_6` | Explosion, frame by frame. Billboard; scale it to the weapon. | 4.0 × 4.0 × 0.0 |  |
| `effect/smoke_1` | Smoke puff, frame by frame. Billboard. | 2.0 × 2.0 × 0.0 |  |
| `effect/smoke_2` | Smoke puff, frame by frame. Billboard. | 2.0 × 2.0 × 0.0 |  |
| `effect/smoke_3` | Smoke puff, frame by frame. Billboard. | 2.0 × 2.0 × 0.0 |  |
| `effect/smoke_4` | Smoke puff, frame by frame. Billboard. | 2.0 × 2.0 × 0.0 |  |
| `effect/muzzle_flash_1` | Muzzle flash, frame by frame: put its pivot at the muzzle and turn it with the barrel. | 1.0 × 1.0 × 1.1 |  |
| `effect/splash_1` | Water column from a near miss, frame by frame; stands on the water. | 3.0 × 5.0 × 0.0 |  |
| `effect/muzzle_flash_2` | Muzzle flash, frame by frame: put its pivot at the muzzle and turn it with the barrel. | 1.0 × 1.0 × 1.1 |  |
| `effect/splash_2` | Water column from a near miss, frame by frame; stands on the water. | 3.0 × 5.0 × 0.0 |  |
| `effect/muzzle_flash_3` | Muzzle flash, frame by frame: put its pivot at the muzzle and turn it with the barrel. | 1.0 × 1.0 × 1.1 |  |
| `effect/splash_3` | Water column from a near miss, frame by frame; stands on the water. | 3.0 × 5.0 × 0.0 |  |
| `effect/splash_4` | Water column from a near miss, last frame. | 3.0 × 5.0 × 0.0 |  |
| `effect/rocket_flame` | Flame behind a missile or jet (animated); it trails toward +Z from its pivot. | 0.6 × 0.6 × 1.6 |  |
| `effect/rotor_disc` | Blurred disc of a turning main rotor; lay it flat and spin it slowly. | 14.0 × 0.0 × 14.0 |  |
| `effect/propeller_disc` | Blurred disc of a turning propeller, facing -Z. | 2.8 × 2.8 × 0.0 |  |
| `effect/wake` | Foam on the water behind a ship; lay pieces in a row. | 3.0 × 0.0 × 3.0 |  |

## Controls

| Path | What it is | Width × height × length, m | Attach points |
| --- | --- | --- | --- |
| `control/cockpit` | Aircraft cockpit: instrument panel on the front, control stick on top. | 1.0 × 1.6 × 1.0 |  |
| `control/tank_controls` | Tank driver: periscope and steering levers on top. | 1.0 × 1.5 × 1.0 |  |
| `control/controls` | Held control stick, replacing the plain stick item. | 0.3 × 1.0 × 0.3 |  |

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
