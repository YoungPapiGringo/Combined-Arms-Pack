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
| `naval/ciws_mount` | Close-in weapon system: a slim turning mount under a tall white radar dome. | 2.0 × 4.7 × 2.0 | barrels |
| `naval/ciws_barrels` | CIWS gun: six barrels and an ammunition drum. Elevates about its pivot; can also spin. | 0.8 × 1.1 × 3.6 |  |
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
| `naval/heavy_ssm_ramp` | Ramp for the heavy missile tubes. For the sides of a big cruiser. | 3.4 × 1.8 × 4.7 | tubes |
| `naval/heavy_ssm_tubes` | Pair of long anti-ship missile tubes; they sit angled up on their ramp. | 2.7 × 1.4 × 9.6 | tube1, tube2 |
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
| `naval/gun_57mm_mount` | Fast-firing 57 mm gun in a faceted, radar-dodging house. | 3.7 × 2.1 × 4.6 | barrel |
| `naval/gun_57mm_barrel` | Barrel for the 57 mm gun. | 0.6 × 0.6 × 3.9 |  |
| `naval/gun_155mm_stealth_mount` | Long, low gun house that hides its barrel when it stops firing. | 4.9 × 2.6 × 9.4 | barrel |
| `naval/gun_155mm_stealth_barrel` | Long 155 mm barrel. | 0.7 × 0.7 × 8.4 |  |
| `naval/gun_130mm_mount` | Cold War twin gun house: tall, rounded and heavy. | 4.6 × 2.8 × 6.3 | barrels |
| `naval/gun_130mm_barrels` | Pair of 130 mm barrels. | 2.0 × 0.6 × 7.0 |  |
| `naval/gun_35mm_mount` | Compact gun that throws clouds of fragments at missiles and drones. | 2.6 × 2.0 × 2.9 | barrel |
| `naval/gun_35mm_barrel` | Barrel for the 35 mm gun. | 0.5 × 0.5 × 3.2 |  |
| `naval/gun_25mm_mount` | Remote deck gun on a pedestal, with its own camera and ammunition box. | 2.7 × 2.3 × 1.4 | barrel |
| `naval/gun_25mm_barrel` | Chain gun for the 25 mm mount. | 1.0 × 0.6 × 3.0 |  |
| `naval/machine_gun_twin_mount` | Two heavy machine guns on a pintle, with a shield. | 1.7 × 1.8 × 0.8 | guns |
| `naval/machine_gun_twin_guns` | Pair of heavy machine guns. | 1.0 × 0.3 × 1.7 |  |
| `naval/machine_gun_remote` | Machine gun on a small remote-controlled station. | 1.3 × 1.3 × 2.8 |  |
| `naval/grenade_launcher` | Automatic grenade launcher on a pintle. | 0.9 × 1.4 × 2.2 |  |
| `naval/ciws_30mm_mount` | Heavy close-in gun: a seven-barrel cannon under two radars. | 3.0 × 3.7 × 3.0 | barrels |
| `naval/ciws_30mm_barrels` | Seven-barrel 30 mm cannon. | 0.7 × 0.7 × 3.6 |  |
| `naval/ciws_missile_mount` | Two gatling guns and eight missiles on one mount. | 3.0 × 3.4 × 3.0 | arms |
| `naval/ciws_missile_arms` | Guns and missile tubes that elevate together. | 3.5 × 1.5 × 3.4 |  |
| `naval/ciws_rocket_mount` | Eleven small missiles on a mount with its own white radar dome. | 2.0 × 4.6 × 2.0 | box |
| `naval/ciws_rocket_box` | Box of eleven missiles. | 1.1 × 1.0 × 3.0 |  |
| `naval/sea_missile_launcher_mount` | Turning box launcher for eight air-defence missiles. | 3.1 × 2.6 × 2.6 | box |
| `naval/sea_missile_launcher_box` | Eight missile cells in two blocks. | 4.5 × 1.8 × 4.2 |  |
| `naval/strike_missile_launcher` | Four square canisters crossed on a low rack. | 2.0 × 1.9 × 4.6 |  |
| `naval/armored_box_launcher_base` | Armoured box that lifts to fire four cruise missiles. | 4.0 × 1.8 × 7.2 | box |
| `naval/armored_box_launcher_box` | The box itself, with its four muzzle doors. | 3.4 × 1.9 × 6.8 |  |
| `naval/asroc_launcher_mount` | Eight-cell "matchbox" launcher for rocket-thrown torpedoes. | 3.3 × 2.3 × 3.0 | box |
| `naval/asroc_launcher_box` | Eight cells, two by four. | 2.5 × 1.7 × 4.9 |  |
| `naval/vls_large` | Three big deck cells for hypersonic missiles. | 3.5 × 0.5 × 7.4 |  |
| `naval/vls_side_4cell` | Four cells in a row for the edge of the deck. | 1.2 × 0.3 × 4.4 |  |
| `naval/torpedo_tubes_twin` | Pair of fixed 533 mm tubes for wire-guided torpedoes. | 2.7 × 1.8 × 7.2 |  |
| `naval/drone_launcher` | Rack of twelve tubes that launches a swarm of small drones. | 1.7 × 1.9 × 3.1 |  |
| `naval/acoustic_device` | Dish that hails or drives off boats with sound. | 0.9 × 1.7 × 0.7 |  |
| `naval/drone_jammer` | Flat antenna panels that cut a drone off from its pilot. | 1.5 × 2.4 × 1.2 |  |
| `naval/decoy_launcher_turning` | Aims flares, chaff and decoys to either side. | 1.5 × 1.9 × 1.7 |  |
| `naval/microwave_emitter` | Fries the electronics of drones and small boats. | 2.0 × 3.0 × 2.0 |  |
| `naval/sonar_towed` | Finned sonar body in its stern cradle. | 2.9 × 2.9 × 5.0 |  |
| `naval/windlass` | Chain wheel and drum that raise the anchor. | 2.8 × 1.6 × 2.8 |  |
| `naval/mooring_winch` | Winch with a drum of thick rope. | 2.2 × 1.8 × 1.9 |  |
| `naval/boat_davit` | Crane arms that lower the ship’s boat over the side. | 5.6 × 4.6 × 4.5 |  |
| `naval/hose_reel` | Red hose reel for a bulkhead or passageway. | 0.9 × 1.0 × 0.9 |  |
| `naval/replenishment_post` | Post, saddle and hose for passing fuel between ships. | 1.8 × 7.0 × 4.3 |  |
| `naval/fire_monitor` | Remote water and foam cannon for fire-fighting. | 1.0 × 1.7 × 2.4 |  |
| `naval/vent_cowl` | Classic horn-shaped air vent. | 1.0 × 1.8 × 1.0 |  |
| `naval/big_eyes` | Giant pedestal binoculars for the bridge wing. | 0.9 × 1.6 × 1.5 |  |
| `naval/ships_bell` | Brass bell on its bracket. | 0.5 × 0.8 × 0.4 |  |
| `naval/foghorn` | Pair of trumpet horns for the mast. | 0.7 × 0.8 × 1.3 |  |
| `naval/gangway` | Boarding ramp with rails and canvas sides. | 1.7 × 1.8 × 6.0 |  |
| `naval/raft_rack` | Four raft canisters stacked at the rail. | 3.2 × 2.5 × 1.9 |  |
| `naval/paravane` | WW2 winged float that cuts mine cables. | 2.3 × 1.0 × 2.8 |  |
| `naval/cable_reel` | Reel of degaussing or shore-power cable. | 1.0 × 1.3 × 1.2 |  |
| `naval/satcom_dome_large` | Big white dome on a short tower, for broadband at sea. | 2.4 × 3.4 × 2.4 |  |
| `naval/deck_locker` | Steel locker with double doors for deck gear. | 1.3 × 1.3 × 1.1 |  |
| `naval/signal_flags` | Line of signal flags to run up from a halyard. | 1.0 × 3.6 × 0.3 |  |
| `naval/smoke_float` | Drops from the rail and lays a smoke screen. | 1.4 × 1.3 × 1.0 |  |

## Submarines

| Path | What it is | Width × height × length, m | Attach points |
| --- | --- | --- | --- |
| `submarine/periscope` | Periscope mast; raise it from the sail and turn it about its pivot. | 0.2 × 4.4 × 0.3 |  |
| `submarine/snorkel` | Snorkel mast. | 0.7 × 4.2 × 0.7 |  |
| `submarine/sensor_mast` | Radar and electronic-warfare mast. | 1.1 × 4.2 × 0.4 |  |
| `submarine/torpedo_door` | Bow torpedo tube with its door open; its back (+Z) goes in the hull. | 1.0 × 0.9 × 0.9 | tube |
| `submarine/photonics_mast` | Modern periscope: a mast with day, night and laser cameras. | 0.5 × 4.0 × 0.6 |  |
| `submarine/comms_mast` | Radio mast with a satellite ball on top. | 0.8 × 4.2 × 0.7 |  |
| `submarine/radar_mast` | Small folding search radar. | 1.8 × 3.6 × 0.6 |  |
| `submarine/towed_array_reel` | Winch drum holding hundreds of metres of listening cable. | 2.7 × 2.4 × 3.3 |  |
| `submarine/bow_plane` | Folding diving plane for the bow or sail. | 3.0 × 0.7 × 1.8 |  |
| `submarine/missile_hatch` | Round deck hatch, open over its launch tube. | 2.9 × 3.1 × 3.1 |  |
| `submarine/escape_hatch` | Escape trunk hatch with its white rescue ring. | 1.6 × 0.3 × 1.6 |  |
| `submarine/torpedo_rack` | Two-high loading rack with four torpedoes. | 2.8 × 2.8 × 5.8 |  |
| `submarine/pump_jet` | Shrouded propulsor for a quiet modern submarine. | 4.4 × 4.4 × 5.9 |  |
| `submarine/sonar_sphere` | Ball of listening elements for inside the bow. | 3.5 × 3.6 × 3.5 |  |
| `submarine/dry_deck_shelter` | Hangar on a submarine deck for divers and their mini-sub. | 3.7 × 4.3 × 11.0 |  |
| `submarine/mini_sub` | Small wet submarine that carries divers. | 2.3 × 1.9 × 6.7 |  |

## Radars and directors

| Path | What it is | Width × height × length, m | Attach points |
| --- | --- | --- | --- |
| `sensor/radar_base` | Pedestal for any turning radar antenna. | 0.7 × 1.0 × 0.7 | antenna |
| `sensor/radar_air_search` | Large open-mesh air-search antenna. Spin it about its pivot. | 7.3 × 3.3 × 2.1 |  |
| `sensor/radar_navigation` | Navigation radar bar. Spin it about its pivot. | 2.5 × 0.4 × 0.4 |  |
| `sensor/radar_phased_array` | Flat phased-array face; put its back (+Z) against a superstructure wall. | 3.7 × 3.7 × 1.6 |  |
| `sensor/radar_ww2` | WW2 "bedspring" air-warning radar. Spin it about its pivot. | 4.1 × 5.0 × 0.7 |  |
| `sensor/gun_director_ww2` | WW2 gun director with its rangefinder and radar dish. | 4.6 × 3.4 × 2.4 |  |
| `sensor/fire_control_modern` | Modern fire-control illuminator: a round dish on a turning yoke. | 2.3 × 3.2 × 2.3 |  |
| `sensor/radar_long_range` | Long-range radar: a wide dark slab. Spin it about its pivot. | 8.2 × 2.8 × 1.4 |  |
| `sensor/camera_turret` | Camera ball for ships, helicopters and drones; hangs from its pivot. | 0.5 × 0.6 × 0.5 |  |
| `sensor/radar_trailer` | Mobile ground radar for bases. | 5.0 × 5.2 × 5.7 |  |
| `sensor/radar_aesa_truck` | Folding flat-panel radar on a trailer. | 3.9 × 3.0 × 9.0 | panel |
| `sensor/radar_aesa_panel` | The panel; turn it to search. | 4.5 × 5.9 × 1.2 |  |
| `sensor/radar_mast` | Radar on a tall mast that sees missiles skimming the ground. | 4.3 × 10.0 × 10.0 | head |
| `sensor/radar_mast_head` | The turning head. | 5.9 × 2.9 × 1.1 |  |
| `sensor/radar_tracking_dish` | Large dish that follows one target closely. | 5.1 × 6.2 × 5.1 | dish |
| `sensor/radar_tracking_dish_head` | The dish and its feed horn. | 5.8 × 5.8 × 5.3 |  |
| `sensor/radar_height_finder` | Tall nodding dish that measures how high a plane flies. | 3.3 × 4.6 × 3.3 | dish |
| `sensor/radar_height_finder_dish` | The nodding dish. | 1.9 × 9.4 × 4.0 |  |
| `sensor/radar_wurzburg` | Lattice dish that guided flak and night fighters. | 4.2 × 5.6 × 4.4 | dish |
| `sensor/radar_wurzburg_dish` | The dish. | 6.3 × 6.3 × 3.7 |  |
| `sensor/radar_freya` | Tall frame of dipoles on a turning cabin. | 3.4 × 7.6 × 2.8 |  |
| `sensor/radar_yagi` | Rows of long aerials that can spot stealthy aircraft. | 9.0 × 7.4 × 4.9 |  |
| `sensor/radome_tower` | White golf-ball dome on a steel tower. | 5.5 × 12.0 × 5.5 |  |
| `sensor/radar_airport` | Orange lattice radar that guides aircraft in to land. | 3.1 × 6.4 × 3.1 | dish |
| `sensor/radar_airport_dish` | The turning dish. | 8.5 × 4.9 × 4.6 |  |
| `sensor/sat_dish_ground` | Large communications dish aimed at the sky. | 3.5 × 4.4 × 3.5 | dish |
| `sensor/sat_dish_ground_dish` | The dish. | 6.0 × 6.0 × 4.2 |  |
| `sensor/comms_tower` | Lattice tower with dishes, panels and a red light. | 3.9 × 14.0 × 3.9 |  |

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
| `aircraft/gear_tail` | Small castoring tail wheel for propeller planes. | 0.2 × 0.7 × 0.4 |  |
| `aircraft/gear_light` | Fixed leg with a streamlined wheel cover. | 0.2 × 1.1 × 1.0 |  |
| `aircraft/gear_fighter_ww2` | One big wheel on a straight leg, with the cover plate that closes the wing. | 0.4 × 1.9 × 0.7 |  |
| `aircraft/gear_bomber_ww2` | Tall double leg with one huge tyre. | 1.1 × 3.0 × 1.3 |  |
| `aircraft/gear_nose_carrier` | Twin-wheel nose gear with the launch bar that hooks to the catapult. | 0.5 × 1.8 × 1.3 |  |
| `aircraft/gear_jet_main` | Trailing arm with a single wheel. | 0.6 × 1.5 × 0.8 |  |
| `aircraft/gear_jet_twin` | Two wheels side by side, for bombers and patrol planes. | 0.9 × 2.4 × 0.7 |  |
| `aircraft/gear_bogie_four` | Two pairs of wheels on a beam, for airliners and big bombers. | 1.0 × 2.9 × 2.3 |  |
| `aircraft/gear_bogie_six` | Three pairs of wheels, for the heaviest transports. | 1.1 × 3.1 × 3.3 |  |
| `aircraft/gear_helicopter` | Short sprung leg with one wheel. | 0.5 × 1.0 × 0.7 |  |
| `aircraft/gear_skids` | Pair of skids with their cross tubes. Goes under the middle of a light helicopter. | 3.0 × 1.0 × 3.6 |  |
| `aircraft/gear_float` | One float; a seaplane needs two, side by side. | 1.6 × 3.7 × 7.5 |  |
| `aircraft/troop_seat_red` | Two fold-down seats of red webbing (C-130, C-17). Stands against a cabin wall, facing in; set rows side by side. | 1.0 × 1.7 × 0.5 |  |
| `aircraft/troop_seat_red_row` | Six seats of red webbing, three blocks long. Stands against a cabin wall, facing in; set rows side by side. | 3.0 × 1.7 × 0.5 |  |
| `aircraft/troop_seat_red_folded` | The same row folded up against the wall, to leave room for cargo. | 3.0 × 1.3 × 0.2 |  |
| `aircraft/troop_seat_center` | Six seats on each side, back to back, for the middle of the cabin (C-130). | 3.0 × 1.9 × 1.0 |  |
| `aircraft/troop_seat_olive` | Two fold-down seats of olive webbing (Chinook). Stands against a cabin wall, facing in; set rows side by side. | 1.0 × 1.7 × 0.5 |  |
| `aircraft/troop_seat_olive_row` | Six seats of olive webbing, three blocks long. Stands against a cabin wall, facing in; set rows side by side. | 3.0 × 1.7 × 0.5 |  |
| `aircraft/troop_seat_olive_folded` | The same row folded up against the wall. | 3.0 × 1.3 × 0.2 |  |
| `aircraft/troop_seat_crashworthy` | Two high-backed seats with harnesses (Chinook and Black Hawk today). Stands against a cabin wall, facing in; set rows side by side. | 1.0 × 1.9 × 0.5 |  |
| `aircraft/troop_seat_crashworthy_row` | Six high-backed seats, three blocks long. Stands against a cabin wall, facing in; set rows side by side. | 3.0 × 1.9 × 0.5 |  |
| `aircraft/troop_seat_padded` | Two padded fold-down seats with armrests (C-17). Stands against a cabin wall, facing in; set rows side by side. | 1.0 × 1.9 × 0.5 |  |
| `aircraft/troop_seat_padded_row` | Six padded seats, three blocks long. Stands against a cabin wall, facing in; set rows side by side. | 3.0 × 1.9 × 0.5 |  |
| `aircraft/passenger_seats` | Airliner seats for transports and airliners. | 1.7 × 1.4 × 0.7 |  |
| `aircraft/passenger_pallet` | Two rows of airliner seats on a pallet that rolls up the ramp (C-17, C-130). | 3.0 × 1.4 × 2.0 |  |
| `aircraft/bucket_seats` | Two dished aluminium seats, as in a C-47. Stands against a cabin wall, facing in; set rows side by side. | 1.0 × 1.1 × 0.5 |  |
| `aircraft/bucket_seats_row` | Six dished aluminium seats, three blocks long. Stands against a cabin wall, facing in; set rows side by side. | 3.0 × 1.1 × 0.5 |  |
| `aircraft/pilot_seat` | Flight-deck seat on rails, with armrests and a sheepskin cover. | 0.6 × 1.4 × 0.7 |  |
| `aircraft/loadmaster_seat` | Folding seat on a post, with a control box and a headset, for beside the ramp. | 0.7 × 1.3 × 0.6 |  |
| `aircraft/ramp_helicopter_hinge` | Rear ramp for a Chinook-sized helicopter. Stand it on the last block of the cabin floor. | 3.0 × 0.1 × 0.2 | door |
| `aircraft/ramp_helicopter` | Helicopter cargo ramp, 3 wide: the door itself. It turns about its hinge at the pivot. | 3.0 × 0.3 × 3.2 |  |
| `aircraft/ramp_medium_hinge` | Rear ramp for a C-130-sized transport. Stand it on the last block of the cabin floor. | 3.0 × 0.1 × 0.2 | door |
| `aircraft/ramp_medium` | Cargo ramp, 3 wide: the door itself. It turns about its hinge at the pivot. | 3.0 × 0.3 × 3.2 |  |
| `aircraft/ramp_large_hinge` | Rear ramp for a C-17-sized transport, two blocks above the ground. Stand it on the last block of the cabin floor. | 5.0 × 0.1 × 0.2 | door |
| `aircraft/ramp_large` | Cargo ramp, 5 wide: the door itself. It turns about its hinge at the pivot. | 5.0 × 0.3 × 5.2 |  |
| `aircraft/upper_door_medium_hinge` | Closes the opening above the ramp of a C-130-sized transport. Hang it from the ceiling at the tail end, facing the nose; raise it to open. | 3.0 × 0.2 × 0.2 | door |
| `aircraft/upper_door_medium` | Upper cargo door, 3 wide: the door itself. It turns about its hinge at the pivot. | 3.0 × 0.2 × 3.0 |  |
| `aircraft/upper_door_large_hinge` | Closes the opening above the ramp of a C-17-sized transport. Hang it from the ceiling at the tail end, facing the nose; raise it to open. | 5.0 × 0.2 × 0.2 | door |
| `aircraft/upper_door_large` | Upper cargo door, 5 wide: the door itself. It turns about its hinge at the pivot. | 5.0 × 0.2 × 5.0 |  |
| `aircraft/crew_door_hinge` | Folds down from its sill and becomes a stair, as beside the nose of a C-130. Raise it to close it. | 1.0 × 0.1 × 0.2 | door |
| `aircraft/crew_door` | Crew door with steps: the door itself. It turns about its hinge at the pivot. | 0.9 × 0.7 × 2.0 |  |
| `aircraft/jump_door` | Paratroop door for an opening one wide and two high, with a round window, rails to slide on and a step folded up. Close it into the side of the fuselage. | 1.0 × 2.0 × 0.3 |  |
| `aircraft/sliding_door` | Sliding cabin door of a transport helicopter, two windows and a rail to slide on. | 1.9 × 1.5 × 0.2 |  |
| `aircraft/bomb_bay_door_hinge` | One half of a bomb bay, three blocks long. Hang it under the belly beside the opening and set a second one across from it, turned round. Raise it to close it. | 3.0 × 0.1 × 0.1 | door |
| `aircraft/bomb_bay_door` | Bomb bay door, 3 long (WW2): the door itself. It turns about its hinge at the pivot. | 3.0 × 0.1 × 1.0 |  |
| `aircraft/weapon_bay_door_hinge` | One half of a stealth fighter’s or bomber’s weapon bay, with saw-tooth ends. Works like the older one. | 3.0 × 0.1 × 0.1 | door |
| `aircraft/weapon_bay_door` | Weapon bay door, 3 long (stealth): the door itself. It turns about its hinge at the pivot. | 2.9 × 0.1 × 1.0 |  |
| `aircraft/pylon_wing` | Bare pylon. Hang any bomb, missile, pod or tank under it. | 0.1 × 0.3 × 1.7 | store |
| `aircraft/pylon_missile_radar` | One medium-range missile on its launcher. | 0.6 × 0.7 × 3.7 |  |
| `aircraft/rail_twin_short` | A pylon with a rail on either side. | 1.1 × 0.7 × 3.0 |  |
| `aircraft/rail_twin_radar` | Two medium-range missiles side by side. | 1.3 × 0.7 × 3.7 |  |
| `aircraft/rail_wingtip` | Goes on the very end of a wing. Its pivot is the inner side. | 0.6 × 0.6 × 3.0 |  |
| `aircraft/pylon_bomb` | One general-purpose bomb. | 0.4 × 0.6 × 2.2 |  |
| `aircraft/rack_triple_bombs` | One below, one on either side. | 0.9 × 0.8 × 2.2 |  |
| `aircraft/rack_six_bombs` | Two groups of three, one behind the other. | 0.9 × 0.7 × 4.5 |  |
| `aircraft/pylon_bomb_guided` | Heavy bomb with strakes and a guided tail. | 1.1 × 1.1 × 3.9 |  |
| `aircraft/pylon_bomb_laser` | Seeker on the nose, big wings on the tail. | 1.2 × 1.2 × 3.3 |  |
| `aircraft/rack_small_bombs` | Lets one pylon hit four targets. | 0.7 × 0.5 × 2.0 |  |
| `aircraft/pylon_cluster` | Opens in the air and scatters bomblets. | 0.6 × 0.7 × 2.3 |  |
| `aircraft/pylon_antiship` | Sea-skimming missile with folded-out wings. | 1.0 × 1.0 × 3.8 |  |
| `aircraft/pylon_antiradar` | Flies down the beam of an enemy radar. | 1.2 × 1.2 × 4.2 |  |
| `aircraft/pylon_cruise` | Stealthy long-range missile, wings folded. | 0.9 × 0.8 × 5.1 |  |
| `aircraft/launcher_tv_triple` | One pylon, three short, stout missiles. | 1.5 × 0.9 × 2.5 |  |
| `aircraft/launcher_light_triple` | Small laser-guided missiles for tanks and boats. | 1.0 × 0.6 × 1.7 |  |
| `aircraft/pods_rocket_twin` | Thirty-eight unguided rockets. | 1.0 × 0.7 × 2.1 |  |
| `aircraft/pod_jammer` | Blinds radars. The little propeller makes its power. | 0.6 × 0.9 × 4.7 |  |
| `aircraft/pod_refuel` | Trails a hose with a basket to fill other aircraft. | 0.6 × 0.8 × 5.6 |  |
| `aircraft/pylon_torpedo` | With its parachute pack on the tail. | 0.4 × 0.6 × 2.8 |  |
| `aircraft/launcher_rotary` | Turns inside a bomber’s bomb bay and drops them one by one. | 1.1 × 1.1 × 5.3 |  |
| `aircraft/rack_bomb_ww2` | For fighters and fighter-bombers. | 0.4 × 0.5 × 1.5 |  |
| `aircraft/rack_bomb_heavy_ww2` | With the arm that swings it clear of the propeller. | 0.5 × 0.6 × 1.8 |  |
| `aircraft/rack_four_small_ww2` | Under-wing rack of 50 kg bombs. | 1.9 × 0.4 × 1.1 |  |
| `aircraft/rockets_four_ww2` | On short stubs, so they hardly slow the aircraft. | 1.9 × 0.4 × 1.7 |  |
| `aircraft/tubes_rocket_ww2` | Cluster of infantry rocket tubes under a wing. | 0.6 × 0.5 × 3.0 |  |
| `aircraft/rocket_big_ww2` | Twelve-inch rocket that sinks ships. | 0.8 × 0.8 × 3.1 |  |
| `aircraft/torpedo_crutch_ww2` | Goes under the belly of a torpedo bomber. The wooden tail breaks off in the water. | 0.7 × 0.7 × 4.1 |  |
| `aircraft/cannon_gondola_ww2` | Long 37 mm gun in its own pod. | 0.6 × 0.4 × 3.8 |  |
| `aircraft/tank_drop_ww2` | Fuel for the long way there. Dropped before the fight. | 0.5 × 0.7 × 3.3 |  |
| `aircraft/rack_bomb_bay_ww2` | Two ladders of 500 lb bombs. Fill a bomber’s bay with a few of them. | 0.9 × 2.1 × 1.6 |  |

## Tank guns

| Path | What it is | Width × height × length, m | Attach points |
| --- | --- | --- | --- |
| `tank/gun` | Tank main gun with muzzle brake; elevates about its root. | 0.3 × 0.3 × 4.2 |  |
| `tank/gun_modern` | 120 mm smoothbore with thermal sleeve and bore evacuator. | 0.5 × 0.5 × 5.7 |  |
| `tank/roof_gun` | Heavy machine gun on a ring mount, for tank roofs, trucks and rails. | 0.3 × 0.6 × 1.7 |  |
| `tank/gun_125mm` | 125 mm smoothbore. | 0.4 × 0.4 × 5.8 |  |
| `tank/gun_88mm` | Long 88 mm gun with its double muzzle brake. | 0.4 × 0.4 × 5.4 |  |
| `tank/autocannon` | 25 to 40 mm autocannon. | 0.3 × 0.3 × 3.0 |  |
| `tank/aa_guns` | Two 35 mm anti-aircraft guns, set apart to go either side of a turret built from blocks. | 2.5 × 0.4 × 4.4 |  |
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
| `base/interceptor_launcher` | Trailer launcher with four packs of slim interceptor missiles. | 3.9 × 2.5 × 9.0 | box |
| `base/interceptor_box` | The four packs. | 3.2 × 3.2 × 6.6 |  |
| `base/ciws_trailer` | Close-in gun on a trailer that shoots down rockets and mortar rounds. | 3.3 × 5.7 × 7.6 | barrels |
| `base/ciws_trailer_barrels` | Six 20 mm barrels. | 0.8 × 1.2 × 2.9 |  |
| `base/sam_vertical` | Long-range missiles in four upright tubes that launch straight up. | 3.4 × 7.6 × 8.0 |  |
| `base/sam_short_range` | Vertical boxes of small fast missiles, for guarding a base. | 2.2 × 3.2 × 2.2 |  |
| `base/manpads_post` | Twin shoulder-type anti-air missiles on a tripod with a seat. | 0.9 × 1.6 × 0.9 | tubes |
| `base/manpads_tubes` | Two missile tubes and the sight. | 0.8 × 0.6 × 1.7 |  |
| `base/laser_station` | Containerised laser that burns down drones. | 4.1 × 5.6 × 6.1 |  |
| `base/ballistic_launcher` | Truck-bed launcher that raises one long missile. | 4.1 × 3.2 × 9.4 | arm |
| `base/ballistic_launcher_arm` | Raising arm with its missile. | 2.8 × 2.8 × 8.6 |  |
| `base/coastal_missile_launcher` | Anti-ship missiles on a trailer behind the beach. | 3.6 × 2.5 × 8.4 | tubes |
| `base/coastal_missile_tubes` | Four launch canisters. | 2.8 × 2.7 × 6.4 |  |
| `base/rocket_launcher_ww2` | WW2 towed rocket launcher with six barrels in a ring. | 2.2 × 0.9 × 2.6 | tubes |
| `base/rocket_launcher_ww2_tubes` | The ring of six tubes. | 1.1 × 1.2 × 1.5 |  |
| `base/silo` | Armoured doors over a buried missile, half open. | 8.0 × 2.4 × 8.0 |  |
| `base/howitzer_modern_carriage` | Lightweight towed 155 mm howitzer. | 2.9 × 1.6 × 5.2 | barrel |
| `base/howitzer_modern_barrel` | Barrel, recoil cylinders and breech. | 0.9 × 0.6 × 6.8 |  |
| `base/mortar_heavy` | 120 mm mortar with its big baseplate and two-legged stand. | 0.8 × 1.0 × 1.2 | tube |
| `base/mortar_heavy_tube` | The tube; it turns about its foot. | 0.2 × 0.2 × 1.9 |  |
| `base/grenade_launcher_tripod` | Automatic grenade launcher on a tripod. | 0.8 × 1.5 × 2.1 |  |
| `base/machine_gun_tripod` | .50 calibre machine gun on a tripod. | 0.7 × 1.6 × 2.5 |  |
| `base/recoilless_rifle` | 106 mm recoilless rifle on a tripod. | 0.5 × 1.7 × 3.4 |  |
| `base/sentry_gun` | Automatic gun on a post that watches a gate. | 0.8 × 1.9 × 1.4 |  |
| `base/searchlight_ww2` | Big WW2 searchlight on wheels. | 2.9 × 2.4 × 2.8 | lamp |
| `base/searchlight_ww2_lamp` | The lamp; it shines in the dark. | 2.0 × 2.1 × 2.2 |  |
| `base/drone_catapult` | Rail that throws scouting drones into the air. | 1.4 × 1.6 × 5.0 |  |
| `base/barrage_balloon` | Tethered balloon that keeps low-flying planes away. | 4.1 × 10.1 × 9.6 |  |
| `base/guard_booth` | Gatehouse for one guard. | 2.8 × 2.9 × 2.8 |  |
| `base/barrier_arm` | Red and white barrier for a gate. | 4.0 × 2.0 × 1.0 |  |
| `base/field_kitchen` | Trailer kitchen with pots and a stove pipe. | 2.0 × 2.8 × 3.8 |  |
| `base/street_light` | Tall light for roads and quays. | 0.6 × 7.0 × 3.2 |  |
| `base/light_tower` | Trailer mast with four floodlights. | 3.8 × 7.5 × 3.3 |  |
| `base/camera_pole` | Two cameras on a pole. | 1.6 × 4.0 × 0.9 |  |
| `base/siren` | Siren horns on a mast. | 0.9 × 5.0 × 2.7 |  |
| `base/road_sign` | Road sign on a post. | 1.0 × 2.4 × 0.1 |  |
| `base/dumpster` | Rubbish skip. | 1.4 × 1.0 × 2.0 |  |
| `base/toilet` | Blue site toilet. | 1.1 × 2.3 × 1.2 |  |
| `base/shooting_target` | Target for a shooting range. | 0.8 × 1.8 × 0.3 |  |
| `base/statue_anchor` | Ship’s anchor on a stone plinth. | 3.0 × 4.2 × 2.2 |  |

## Hangar bay and flight deck

| Path | What it is | Width × height × length, m | Attach points |
| --- | --- | --- | --- |
| `hangar/tow_tractor` | Low yellow tractor that pulls aircraft around the deck. | 1.5 × 1.4 × 3.4 |  |
| `hangar/bomb_cart` | Trolley that carries bombs and missiles to the aircraft. | 1.0 × 0.5 × 2.6 |  |
| `hangar/bomb_loader` | Lift truck that raises a bomb to the wing. | 1.4 × 1.2 × 3.2 |  |
| `hangar/tool_chest` | Red rolling tool chest. | 1.3 × 1.1 × 0.7 |  |
| `hangar/aircraft_jack` | Tripod jack that lifts an aircraft off its wheels. | 1.0 × 2.0 × 0.9 |  |
| `hangar/work_stand` | Wheeled platform with steps for working on aircraft. | 1.9 × 3.0 × 3.5 |  |
| `hangar/engine_stand` | Jet engine out of its aircraft, on a transport stand. | 1.7 × 1.7 × 4.4 |  |
| `hangar/fire_truck` | Small fire truck with a foam cannon. | 1.8 × 1.9 × 3.6 |  |
| `hangar/forklift` | Forklift for the hangar and stores. | 1.4 × 2.3 × 3.3 |  |
| `hangar/fuel_cart` | Tank and hose reel for refuelling aircraft. | 1.4 × 1.3 × 3.3 |  |
| `hangar/power_cart` | Generator cart that starts an aircraft’s engines. | 1.1 × 1.1 × 2.0 |  |
| `hangar/hoist` | Rolling gantry with a chain hoist. | 3.5 × 3.8 × 2.7 |  |
| `hangar/helicopter_dolly` | Low powered dolly that moves a helicopter into its hangar. | 1.4 × 0.4 × 2.2 |  |
| `hangar/missile_rack` | Wheeled rack holding six missiles. | 1.9 × 2.0 × 3.6 |  |
| `hangar/bomb_rack_cart` | Pallet with four bombs strapped down. | 1.5 × 1.3 × 2.6 |  |
| `hangar/drop_tank_rack` | Two drop tanks on a storage rack. | 2.2 × 2.2 × 5.0 |  |
| `hangar/chock` | Pair of yellow chocks on a rope. | 0.6 × 0.2 × 0.4 |  |
| `hangar/chain_rack` | Wall rack of aircraft tie-down chains. | 1.0 × 1.0 × 0.2 |  |
| `hangar/cargo_pallet` | Air-cargo pallet under a net. | 2.4 × 1.8 × 2.4 |  |
| `hangar/ready_room_chair` | Leather briefing seat for pilots. | 0.8 × 1.3 × 0.7 |  |
| `hangar/landing_aid` | Lights that show a pilot the right path down to the deck. | 5.0 × 2.7 × 1.6 |  |
| `hangar/blast_deflector` | Raised deck panel that throws jet exhaust upward. | 11.0 × 3.8 × 6.0 |  |
| `hangar/catapult_shuttle` | The hook in the deck slot that launches aircraft. | 0.5 × 0.4 × 4.0 |  |
| `hangar/arresting_wire` | Wire across the deck that stops a landing aircraft. Set several in a row. | 16.0 × 0.8 × 2.0 |  |
| `hangar/lso_platform` | Railed platform with a console for the landing officer. | 3.4 × 2.9 × 2.7 |  |
| `hangar/crash_crane` | Mobile crane that lifts wrecked aircraft off the deck. | 5.8 × 6.9 × 9.0 |  |
| `hangar/deck_tractor_bar` | Bar that links a tractor to an aircraft’s nose wheel. | 1.0 × 0.4 × 4.2 |  |

## Medical bay

| Path | What it is | Width × height × length, m | Attach points |
| --- | --- | --- | --- |
| `medical/bed` | Ward bed with rails and a raised head. | 0.9 × 1.0 × 2.1 |  |
| `medical/stretcher` | Folding canvas stretcher. | 0.6 × 0.2 × 2.2 |  |
| `medical/gurney` | Wheeled trolley for moving a patient. | 0.9 × 0.9 × 2.0 |  |
| `medical/operating_table` | Table on a single column with armrests. | 1.7 × 0.8 × 2.1 |  |
| `medical/operating_light` | Ceiling lamp for the operating table; it hangs from the block above. | 1.8 × 0.7 × 0.6 |  |
| `medical/iv_stand` | Stand with two drip bags and a pump. | 0.8 × 1.9 × 0.8 |  |
| `medical/monitor` | Heart and breathing monitor on a wheeled stand. | 0.9 × 1.6 × 0.8 |  |
| `medical/ventilator` | Breathing machine with its tubes. | 0.8 × 1.5 × 1.3 |  |
| `medical/ct_scanner` | Ring scanner with its sliding table. | 2.3 × 2.4 × 3.4 |  |
| `medical/xray_arm` | C-shaped X-ray arm on wheels. | 0.7 × 1.8 × 2.6 |  |
| `medical/wheelchair` | Folding wheelchair. | 0.7 × 0.9 × 1.0 |  |
| `medical/medicine_cabinet` | Glass-fronted cupboard for medicines. | 1.2 × 1.9 × 0.8 |  |
| `medical/crash_cart` | Red drawer trolley with a defibrillator on top. | 0.7 × 1.4 × 0.6 |  |
| `medical/blood_fridge` | Small fridge with labelled blood bags. | 1.0 × 1.3 × 0.9 |  |
| `medical/scrub_sink` | Steel sink where surgeons wash their hands. | 1.1 × 1.7 × 0.9 |  |
| `medical/dental_chair` | Dentist’s chair with lamp and tool arm. | 1.4 × 1.8 × 2.8 |  |
| `medical/oxygen_rack` | Rack of green oxygen bottles. | 1.1 × 1.4 × 0.5 |  |
| `medical/curtain` | Curtain on a rail to screen off a bed. | 2.1 × 2.1 × 0.1 |  |
| `medical/surgical_tray` | Wheeled tray of surgical tools. | 0.9 × 1.0 × 0.7 |  |

## Cargo, civil and military

| Path | What it is | Width × height × length, m | Attach points |
| --- | --- | --- | --- |
| `cargo/pallet_boxes` | Cardboard boxes strapped to a pallet. | 1.2 × 1.2 × 1.2 |  |
| `cargo/pallet_sacks` | Grain or cement in sacks. | 1.2 × 1.0 × 1.2 |  |
| `cargo/crate_large` | Crate for machinery, on runners. | 2.0 × 2.0 × 3.5 |  |
| `cargo/crate_stack` | Three crates, one on top of the others. | 2.0 × 1.7 × 1.0 |  |
| `cargo/bulk_bag` | Two big white bags of sand or salt. | 2.3 × 1.2 × 1.1 |  |
| `cargo/drums_pallet` | Four blue chemical drums. | 1.2 × 1.2 × 1.2 |  |
| `cargo/timber_stack` | Sawn timber on bearers. | 2.4 × 1.4 × 4.8 |  |
| `cargo/steel_beams` | Bundle of I-beams. | 2.5 × 1.4 × 6.0 |  |
| `cargo/pipe_stack` | Steel pipes held by posts. | 3.0 × 1.8 × 6.0 |  |
| `cargo/steel_coil` | Rolled sheet steel in its cradle. | 1.7 × 1.6 × 1.4 |  |
| `cargo/cable_drum` | Wooden drum of heavy cable. | 1.4 × 1.7 × 1.8 |  |
| `cargo/gas_cage` | Caged bottles of welding gas. | 1.4 × 1.9 × 1.4 |  |
| `cargo/tank_container` | Six-metre tank in a container frame. | 4.1 × 2.5 × 6.1 |  |
| `cargo/reefer_container` | Six-metre cold container with its cooling unit. | 4.0 × 2.5 × 6.1 |  |
| `cargo/container_open` | Open-topped container full of scrap. | 4.1 × 2.4 × 6.1 |  |
| `cargo/tarp_load` | Something big, roped down under a blue sheet. | 3.0 × 2.1 × 3.4 |  |
| `cargo/fruit_crates` | Stacked crates of fruit. | 1.6 × 0.9 × 0.8 |  |
| `cargo/barrels` | Barrels stacked on their sides. | 1.6 × 1.4 × 1.3 |  |
| `cargo/parcels_cage` | Rolling cage of parcels and mail. | 1.1 × 1.8 × 1.1 |  |
| `cargo/ammo_stack` | Green ammunition crates with rope handles. | 1.8 × 1.2 × 0.8 |  |
| `cargo/missile_crate` | Long sealed container for one missile. | 1.7 × 1.4 × 4.6 |  |
| `cargo/missile_crates` | Four sealed missile containers. | 2.1 × 1.7 × 4.6 |  |
| `cargo/fuel_bladder` | Big rubber fuel bag inside a low wall of sandbags. | 6.0 × 1.3 × 6.6 |  |
| `cargo/drums_olive` | Olive fuel drums, some lying down. | 1.6 × 0.9 × 1.1 |  |
| `cargo/airdrop` | Supply crate with its parachute packed on top. | 2.0 × 1.9 × 2.0 |  |
| `cargo/generator` | Generator on a skid, to power a camp. | 1.5 × 1.3 × 2.4 |  |
| `cargo/water_trailer` | Two-wheeled drinking-water trailer. | 2.0 × 1.8 × 3.6 |  |
| `cargo/engine_can` | Steel can that ships a jet engine. | 1.8 × 1.7 × 4.4 |  |
| `cargo/rifle_cases` | Hard cases for small arms. | 1.4 × 0.7 × 0.6 |  |
| `cargo/jerrycan_rack` | Rack of fuel cans. | 1.5 × 1.1 × 0.8 |  |
| `cargo/medical_crates` | White crates with a red cross. | 1.5 × 1.0 × 0.8 |  |
| `cargo/sling_load` | Netted load with its lifting straps. | 1.8 × 3.2 × 1.8 |  |

## Airfield

| Path | What it is | Width × height × length, m | Attach points |
| --- | --- | --- | --- |
| `airfield/windsock` | Shows pilots the wind. | 1.0 × 6.0 × 3.8 |  |
| `airfield/runway_light` | White light for the side of a runway. | 0.4 × 0.4 × 0.4 |  |
| `airfield/taxiway_light` | Blue light for the side of a taxiway. | 0.4 × 0.4 × 0.4 |  |
| `airfield/approach_lights` | Row of lights on a frame, before the runway. | 6.0 × 1.8 × 0.4 |  |
| `airfield/papi` | Four lamps beside the runway: red if you fly too low. | 5.0 × 0.5 × 1.0 |  |
| `airfield/sign_runway` | Red sign at the edge of a runway. | 2.4 × 1.4 × 0.5 |  |
| `airfield/sign_taxi` | Yellow taxiway sign. | 1.3 × 1.3 × 0.5 |  |
| `airfield/airstairs` | Wheeled steps for boarding aircraft. | 2.1 × 4.1 × 5.4 |  |
| `airfield/fuel_pump` | Aircraft fuel pump with its hose. | 1.2 × 1.8 × 0.8 |  |

## Port and dockyard

| Path | What it is | Width × height × length, m | Attach points |
| --- | --- | --- | --- |
| `port/keel_block` | Heavy block a ship rests on in dry dock. | 1.3 × 1.2 × 1.3 |  |
| `port/hull_prop` | Wooden prop that holds a ship upright. | 0.5 × 4.5 × 2.3 |  |
| `port/fender_big` | Big rubber fender wrapped in tyres. | 5.0 × 1.7 × 1.7 |  |
| `port/bollard_big` | Cast bollard for the lines of big ships. | 1.3 × 0.9 × 1.1 |  |
| `port/shore_power` | Feeds a ship electricity while it lies alongside. | 1.2 × 1.7 × 1.8 |  |
| `port/scaffold` | Scaffold tower with planks, for work on a hull. | 3.9 × 6.4 × 2.2 |  |
| `port/welding_set` | Welder, gas bottles and a mask. | 1.0 × 1.4 × 1.7 |  |
| `port/buoy_red` | Marks the left side of a channel as you come in from sea. | 2.1 × 4.4 × 2.1 |  |
| `port/buoy_green` | Marks the right side of a channel as you come in from sea. | 2.1 × 4.4 × 2.1 |  |
| `port/buoy_mooring` | Drum buoy a ship ties up to. | 3.2 × 2.7 × 3.2 |  |

## Office and headquarters

| Path | What it is | Width × height × length, m | Attach points |
| --- | --- | --- | --- |
| `office/desk_ops` | Desk with three screens. | 2.2 × 1.2 × 1.0 |  |
| `office/chair_office` | Swivel chair. | 0.7 × 1.1 × 0.6 |  |
| `office/map_table` | Large table with a sea chart and ship markers. | 2.3 × 0.9 × 2.0 |  |
| `office/desk` | Desk with a lamp, a phone and papers. | 1.7 × 1.3 × 0.8 |  |
| `office/bench` | Bench for a plaza or a waiting room. | 2.0 × 1.1 × 0.8 |  |
| `office/vending_machine` | Drinks machine. | 1.0 × 1.9 × 0.9 |  |
| `office/lectern_flag` | Speaker’s stand with a crest. | 0.7 × 1.3 × 0.6 |  |
| `office/filing_cabinets` | Row of three filing cabinets. | 1.7 × 1.4 × 0.6 |  |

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
| `munition/aam_radar` | Medium-range radar-guided air-to-air missile. | 0.7 × 0.7 × 3.7 |  |
| `munition/aam_ramjet` | Long-range air-to-air missile with ramjet intakes. | 0.6 × 0.6 × 3.6 |  |
| `munition/aam_heavy` | Very long-range interceptor missile for big fighters. | 1.0 × 1.0 × 4.0 |  |
| `munition/anti_radar_missile` | Homes in on enemy radars. | 1.1 × 1.1 × 4.2 |  |
| `munition/tv_missile` | Short, stout air-to-ground missile with a glass nose. | 0.8 × 0.8 × 2.5 |  |
| `munition/laser_missile` | Helicopter missile with a laser seeker. | 0.4 × 0.4 × 1.6 |  |
| `munition/stealth_missile` | Faceted, radar-dodging cruise missile with folding wings. | 2.8 × 0.9 × 4.3 |  |
| `munition/naval_strike_missile` | Modern sea-skimming missile with a glass seeker. | 1.6 × 0.8 × 4.0 |  |
| `munition/supersonic_missile` | Big ramjet anti-ship missile with its intake in the nose. | 2.0 × 2.0 × 8.4 |  |
| `munition/interceptor` | Ship-launched interceptor on a booster, for high targets. | 1.2 × 1.2 × 6.6 |  |
| `munition/sam_medium` | Packs four to a launch cell. | 0.7 × 0.7 × 3.7 |  |
| `munition/shoulder_missile` | Small heat-seeking missile fired by a soldier. | 0.2 × 0.2 × 1.5 |  |
| `munition/ballistic_missile` | Short-range ballistic missile, launched from a truck. | 1.8 × 1.8 × 7.3 |  |
| `munition/submarine_missile` | Large missile for a submarine's vertical tubes. | 1.9 × 1.9 × 10.0 |  |
| `munition/asroc` | Carries a light torpedo to a distant submarine. | 1.0 × 1.0 × 4.9 |  |
| `munition/rocket_torpedo` | Rocket torpedo that rides in its own bubble. | 0.9 × 0.9 × 8.2 |  |
| `munition/bomb_laser` | General-purpose bomb with a laser seeker and pop-out wings. | 0.8 × 0.8 × 3.3 |  |
| `munition/bomb_satellite` | General-purpose bomb with strakes and a guidance tail. | 1.0 × 1.0 × 3.9 |  |
| `munition/bomb_retarded` | Its tail petals open to slow it, for low-level attacks. | 0.3 × 0.3 × 2.3 |  |
| `munition/bomb_bunker` | Long, heavy and narrow, to punch through concrete. | 1.3 × 1.3 × 5.7 |  |
| `munition/bomb_fire` | Smooth finless canister that tumbles as it falls. | 0.5 × 0.5 × 3.3 |  |
| `munition/bomb_air_blast` | Enormous guided bomb pushed out of a cargo aircraft. | 4.1 × 3.1 × 9.2 |  |
| `munition/bomb_small_winged` | Small precision bomb with a folding diamond wing. | 1.2 × 0.4 × 1.8 |  |
| `munition/bomb_guided_ww2` | Heavy armour-piercing glide bomb steered by radio. | 1.8 × 0.6 × 3.3 |  |
| `munition/depth_bomb` | Flat-nosed bomb dropped on submarines. | 0.4 × 0.4 × 1.4 |  |
| `munition/rocket_heavy` | Bomb-sized rocket for attacking ships. | 0.8 × 0.8 × 3.1 |  |
| `munition/rocket_fast` | Fast 5-inch rocket fired from a pod. | 0.4 × 0.4 × 2.8 |  |
| `munition/flying_bomb` | Pulsejet cruise missile launched from a ramp. | 5.3 × 1.6 × 8.3 |  |
| `munition/drone_boat` | Low, uncrewed attack boat with a camera mast. | 1.2 × 1.8 × 5.5 | camera |
| `munition/drone_quad` | Small camera or grenade drone. | 0.7 × 0.2 × 0.5 |  |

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
| `control/cockpit` | Aircraft cockpit: screens facing the pilot, a green head-up display, stick and throttle. | 1.0 × 1.2 × 1.0 |  |
| `control/tank_controls` | Tank driver: sight screen facing the driver, vision blocks and two steering levers. | 1.1 × 0.9 × 0.9 |  |
| `control/controls` | Held control stick, replacing the plain stick item. | 0.3 × 1.0 × 0.3 |  |

## Radar screens

| Path | What it is | Width × height × length, m | Attach points |
| --- | --- | --- | --- |
| `screen/radar_scope` | Live radar: the scope behind everything. The plugin shows it on radar consoles and repeaters. | 1.0 × 1.0 × 0.0 |  |
| `screen/radar_sweep` | Live radar: the turning beam. Turn it about its middle. | 1.0 × 1.0 × 0.0 |  |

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
