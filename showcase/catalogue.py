"""What stands where in the showcase. Every block and model is in exactly one section; the build stops if one is missing.

A column of sections runs north from the road. The first section listed is the one nearest the road.
"""

# ---------------------------------------------------------------- blocks, by vanilla name
SHIP_BLOCKS = [
    ('Paints and primers', 'polished_tuff end_stone_bricks polished_blackstone_bricks polished_cinnabar mud_bricks nether_bricks resin_bricks red_nether_bricks sulfur_bricks polished_sulfur crimson_planks '
     'polished_diorite cobbled_deepslate polished_andesite oxidized_cut_copper nether_wart_block warped_wart_block resin_block coal_block'),
    ('Camouflage: mix the main and mix blocks at random', 'camo'),
    ('Hull plating, armor and aircraft skins', 'purpur_block polished_deepslate chiseled_tuff dead_tube_coral_block netherite_block raw_iron_block raw_copper_block cracked_deepslate_bricks chiseled_red_sandstone acacia_wood '
     'cracked_polished_blackstone_bricks cracked_nether_bricks chiseled_resin_bricks dead_brain_coral_block dead_horn_coral_block stripped_mangrove_log resin_clump'),
    ('Decks and floors', 'tuff_bricks polished_blackstone mangrove_planks cinnabar_bricks bamboo_mosaic smooth_sandstone cut_sandstone cracked_stone_bricks dead_fire_coral_block copper_grate waxed_oxidized_copper_grate honeycomb_block'),
    ('Modern ship systems', 'chiseled_sandstone stripped_pale_oak_wood pale_oak_wood stripped_pale_oak_log stripped_jungle_wood stripped_acacia_wood stripped_acacia_log stripped_jungle_log stripped_poplar_log chiseled_tuff_bricks waxed_exposed_copper_grate'),
    ('Windows and glass', 'brown_stained_glass orange_stained_glass cyan_stained_glass light_gray_stained_glass magenta_stained_glass purple_stained_glass pink_stained_glass light_blue_stained_glass white_stained_glass gray_stained_glass black_stained_glass tinted_glass '
     'chiseled_polished_blackstone'),
    ('Doors and hatches', 'iron_door crimson_door pale_oak_door warped_door waxed_exposed_copper_door poplar_door waxed_copper_door waxed_weathered_copper_door waxed_oxidized_copper_door jungle_door acacia_door iron_trapdoor crimson_trapdoor warped_trapdoor '
     'pale_oak_trapdoor poplar_trapdoor waxed_copper_trapdoor waxed_exposed_copper_trapdoor waxed_weathered_copper_trapdoor waxed_oxidized_copper_trapdoor acacia_trapdoor jungle_trapdoor'),
    ('Helm and engines', 'lodestone blast_furnace smoker dropper beacon crafter dispenser'),
    ('Inside a ship', 'warped_planks quartz_bricks jungle_wood stripped_poplar_wood poplar_wood target loom raw_gold_block shroomlight jukebox cartography_table chiseled_nether_bricks dried_kelp_block purpur_pillar bone_block chiseled_cinnabar chiseled_quartz_block '
     'lectern brewing_stand gray_bed lapis_block copper_chest'),
    ('Gauges, valves and alarms', 'pale_oak_button acacia_button jungle_button bamboo_button crimson_button warped_button tripwire_hook'),
    ('Lights', 'sea_lantern ochre_froglight pearlescent_froglight verdant_froglight copper_bulb waxed_exposed_copper_bulb waxed_weathered_copper_bulb waxed_oxidized_copper_bulb copper_lantern waxed_exposed_copper_lantern waxed_weathered_copper_lantern '
     'waxed_oxidized_copper_lantern jack_o_lantern end_rod grindstone redstone_lamp'),
    ('Deck fittings', 'lightning_rod heavy_core soul_campfire stonecutter glow_lichen daylight_detector flower_pot mangrove_button note_block'),
    ('Rails, ropes and flags', 'copper_bars waxed_weathered_copper_bars copper_chain waxed_exposed_copper_chain waxed_weathered_copper_chain waxed_oxidized_copper_chain sculk_vein waxed_exposed_lightning_rod waxed_weathered_lightning_rod waxed_oxidized_lightning_rod'),
    ('Propellers, rudders, wheels and landing gear', 'amethyst_cluster large_amethyst_bud small_amethyst_bud medium_amethyst_bud birch_button cherry_button poplar_button dark_oak_button spruce_button beehive bee_nest'),
    ('Insignia and deck markings', 'white_glazed_terracotta gray_glazed_terracotta red_glazed_terracotta light_blue_glazed_terracotta blue_glazed_terracotta black_glazed_terracotta pink_glazed_terracotta purple_glazed_terracotta light_gray_glazed_terracotta '
     'orange_glazed_terracotta cyan_glazed_terracotta yellow_glazed_terracotta green_glazed_terracotta lime_glazed_terracotta magenta_glazed_terracotta brown_glazed_terracotta'),
]
BASE_BLOCKS = [
    ('Walls and roofs for bases', 'polished_granite smooth_quartz pale_oak_planks jungle_planks prismarine_bricks dark_prismarine poplar_planks acacia_planks stripped_oak_wood oak_wood mossy_stone_bricks stripped_dark_oak_wood'),
    ('Ground, runways and floors', 'waxed_exposed_chiseled_copper chiseled_stone_bricks packed_mud smooth_basalt emerald_block cherry_planks bamboo_block stripped_bamboo_block'),
    ('Fences, barriers and gates', 'jungle_fence poplar_fence pale_oak_fence acacia_fence waxed_exposed_copper_bars waxed_oxidized_copper_bars cobweb acacia_fence_gate jungle_fence_gate poplar_fence_gate pale_oak_fence_gate chiseled_sulfur orange_candle'),
    ('Base machinery and workshop', 'birch_wood stripped_birch_wood dark_oak_wood smithing_table stripped_cherry_log waxed_weathered_copper_grate'),
    ('Cargo and containers', 'waxed_copper_block waxed_exposed_copper waxed_weathered_copper waxed_oxidized_copper waxed_chiseled_copper stripped_spruce_wood hay_block fletching_table barrel waxed_oxidized_chiseled_copper'),
    ('Small stores', 'yellow_candle green_candle lime_candle red_candle white_candle green_bed'),
    ('Shipping boxes', ' '.join(c + '_shulker_box' for c in ('white', 'light_gray', 'gray', 'black', 'brown', 'red', 'orange', 'yellow', 'lime', 'green', 'cyan', 'light_blue', 'blue', 'purple', 'magenta', 'pink'))),
    ('Matching gates, plates and buttons', 'crimson_fence_gate mangrove_fence_gate warped_fence_gate cherry_fence_gate crimson_pressure_plate mangrove_pressure_plate warped_pressure_plate cherry_pressure_plate pale_oak_pressure_plate poplar_pressure_plate '
     'acacia_pressure_plate jungle_pressure_plate polished_blackstone_pressure_plate polished_blackstone_button'),
]

# ---------------------------------------------------------------- models, by the name on their label. "table" lays small things on plinths.
SHIPS = [
    ('Modern ship guns', '5-inch gun; 57 mm gun; 76 mm gun; Twin 130 mm gun; 155 mm stealth gun; Railgun; 30 mm gun; 25 mm deck gun; Twin .50 machine guns; Remote machine gun; Grenade machine gun'),
    ('Modern ship close-in defence', 'CIWS; 30 mm close-in gun; 30 mm gatling; 35 mm anti-air gun; Gun-and-missile close-in system; Missile close-in system; Laser; Microwave weapon; Drone jammer; Acoustic hailer; Decoy launcher; Turning decoy launcher'),
    ('Modern ship missile launchers', 'Vertical launcher (8 cells); Deck-edge vertical launcher; Large vertical launcher; Eight-cell missile launcher; Point-defence missiles; Twin-arm launcher; Anti-ship missile launcher; Strike missile launcher; '
     'Armored missile box; Heavy missile tubes; Drone launcher'),
    ('Modern torpedo tubes and anti-submarine weapons', 'Triple torpedo tubes; Heavy torpedo tubes; Anti-submarine rockets; Anti-submarine rocket box; Variable-depth sonar'),
    ('Modern ship missiles, torpedoes and mines', 'table', 'sam; Medium air-defence missile; Two-stage interceptor; missile; Naval strike missile; Supersonic anti-ship missile; missile heavy; missile hypersonic; cruise missile; Submarine-launched missile; '
     'torpedo; torpedo light; Rocket-thrown torpedo; Supercavitating torpedo; asw rocket; sonobuoy; naval mine; Drone boat'),
    ('WW2 ship guns', '16-inch triple turret; 15-inch twin turret; Twin turret; Twin 5-inch/38; Casemate gun; Submarine deck gun'),
    ('WW2 ship anti-aircraft guns', 'Quad 40 mm; Eight-barrel pom-pom; Quad 20 mm; Triple 25 mm; 20 mm cannon'),
    ('WW2 torpedoes, depth charges and catapults', 'Quintuple torpedo tubes; Hedgehog; Depth-charge rack; Depth-charge thrower; Paravane; Aircraft catapult'),
    ('WW2 ship ammunition', 'table', 'shell heavy; shell; hedgehog round; depth charge'),
]
AIRCRAFT = [
    ('Modern aircraft weapons', 'Gun pod; Rocket pod; Missile rail; Quad launcher; Chin turret; Door gun; Targeting pod; Camera turret'),
    ('Modern weapons that hang under a wing', 'wing:raw_iron_block', 'Empty wing pylon; Wingtip missile rail; Radar missile on a pylon; Two short-range missiles on a twin rail; Two radar missiles on a twin rack; 500 lb bomb on a pylon; Three 500 lb bombs on a triple rack; '
     'Six 500 lb bombs on a long rack; 500 lb laser-guided bomb on a pylon; 2,000 lb satellite-guided bomb on a pylon; Four small winged bombs on a smart rack; Cluster bomb on a pylon; Anti-ship missile on a pylon; Anti-radar missile on a pylon; '
     'Cruise missile on a heavy pylon; Three TV-guided missiles on a launcher; Three light missiles on a launcher; Two rocket pods on one pylon; Light torpedo on a helicopter pylon; Rotary launcher with eight missiles; Jamming pod on a pylon; Refuelling pod on a pylon'),
    ('Modern air-launched missiles, rockets and drones', 'table', 'aam; Radar air-to-air missile; Ramjet air-to-air missile; Heavy air-to-air missile; Anti-radar missile; TV-guided missile; Laser-guided light missile; Stealth cruise missile; '
     'Folding-fin rocket; drone attack; drone recon; Quadcopter drone; flare'),
    ('Modern aircraft bombs', 'table', 'Laser-guided bomb; Satellite-guided bomb; Small winged bomb; glide bomb; bomb cluster; High-drag bomb; Bunker-buster bomb; Fire bomb; Giant air-burst bomb'),
    ('WW2 aircraft guns and racks', 'Wing gun; Ball turret; Tail turret; Bomb rack'),
    ('WW2 weapons that hang under a wing', 'wing:red_nether_bricks', '500 lb bomb on a wing rack (WW2); 1,000 lb bomb on a belly rack (WW2); Four small bombs in a row (WW2); Bomb-bay rack with eight bombs (WW2); Four 5-inch rockets under a wing (WW2); Three rocket tubes (WW2); '
     'Big aircraft rocket (WW2); Aircraft torpedo on its crutch (WW2); Tank-busting cannon under a wing (WW2); Drop tank on a wing rack (WW2)'),
    ('WW2 aircraft bombs, rockets and torpedoes', 'table', 'bomb small; bomb; bomb heavy; Radio-guided bomb (WW2); Aerial depth bomb; rocket; Heavy aircraft rocket (WW2); torpedo aerial; Flying bomb (WW2); tracer'),
    ('Rotors, propellers and aircraft parts', 'Helicopter rotor; Tail rotor; Propeller, 4 blades; Propeller, 3 blades; Jet nozzle; Drop tank; Ejection seat'),
    ('Seats for transport aircraft', 'Troop seats, red webbing; Row of six troop seats, red webbing; Six troop seats folded away, red; Center row of twelve troop seats, red; Troop seats, olive webbing; Row of six troop seats, olive webbing; '
     'Six troop seats folded away, olive; Crash-proof troop seats; Row of six crash-proof troop seats; Padded wall seats; Row of six padded wall seats; Three passenger seats; Ten passenger seats on a cargo pallet; Bucket seats (WW2); '
     'Row of six bucket seats (WW2); Transport pilot’s seat; Loadmaster’s seat'),
    ('Cargo ramps, bay doors and side doors', 'raised', 'Helicopter cargo ramp, 3 wide; Cargo ramp, 3 wide; Cargo ramp, 5 wide; Upper cargo door, 3 wide; Upper cargo door, 5 wide; Crew door with steps; Paratroop door; Helicopter sliding door; '
     'Bomb bay door, 3 long (WW2); Weapon bay door, 3 long (stealth)'),
    ('Landing gear, small to large', 'Tail wheel; Light aircraft wheel; Helicopter wheel; Helicopter skids; WW2 fighter gear; WW2 bomber gear; Carrier nose gear; Jet fighter main gear; Large jet main gear; Four-wheel bogie; Six-wheel bogie; Seaplane float'),
    ('Hangar bay', 'Tow tractor; Bomb cart; Weapons loader; Missile rack; Bomb pallet; Fuel tank rack; Tool chest; Aircraft jack; Work stand; Engine stand; Engine hoist; Fuel cart; Power cart; Deck fire truck; Forklift; Helicopter dolly; Wheel chocks; Tie-down rack; '
     'Cargo pallet; Ready-room chair'),
    ('Flight deck', 'Optical landing aid; Jet blast deflector; Catapult shuttle; Arresting wire; Landing officer’s platform; Crash crane; Tow bar'),
]
GROUND = [
    ('Modern tank weapons', '120 mm tank gun; 125 mm tank gun; 155 mm tank howitzer; Tank autocannon; Twin 35 mm tank guns; Roof machine gun'),
    ('Modern tank and artillery ammunition', 'table', 'tank sabot; tank shell; atgm; artillery rocket; mortar round; land mine; Smoke canister; Shoulder-fired missile; Ballistic missile'),
    ('WW2 tank weapons', '75 mm tank gun; 88 mm tank gun'),
    ('Modern base air defence', 'Missile battery; Interceptor battery; Vertical missile battery; Short-range missile box; Shoulder missile post; Land close-in gun; Laser defence station'),
    ('Modern base guns and launchers', 'Modern howitzer; Rocket artillery; Heavy mortar; Anti-tank missile; Grenade launcher post; Heavy machine gun post; Sentry gun; Coastal missile launcher; Ballistic missile launcher; Missile silo; Drone catapult'),
    ('WW2 base weapons', 'Anti-aircraft gun; Quad machine guns; Coastal gun; Howitzer; Six-tube rocket launcher; Recoilless rifle; Mortar; Machine-gun nest; Anti-air searchlight; Barrage balloon; Tank trap; Shell pallet'),
    ('Modern base radars', 'Ground radar; Air-defence radar; Missile tracking dish; Height-finding radar; Low-flyer radar; Airfield radar; Long-wave radar; Radome tower; Satellite ground station; Communications tower'),
    ('WW2 base radars', 'WW2 giant dish radar; WW2 early-warning radar'),
]
GEAR = [
    ('Modern ship radars', 'Air-search radar; Long-range radar; Navigation radar; Phased-array panel; Fire-control radar; Large satellite dome'),
    ('WW2 ship radars and directors', 'WW2 radar; WW2 gun director; Searchlight'),
    ('Submarine gear', 'Periscope; Camera mast; Snorkel; Sensor mast; Communications mast; Submarine radar mast; Bow plane; Torpedo door; Torpedo room rack; Escape hatch; Ballistic missile hatch; Bow sonar sphere; Towed sonar reel; Pump-jet; Dry-deck shelter; Diver delivery mini-sub'),
    ('Deck gear', 'Anchor; Anchor windlass; Mooring winch; Cable reel; Deck crane; Boat davit; Gangway; Refuelling-at-sea post; Water cannon; Fire hose reel; Life raft rack; Inflatable boat; Lifeboat; Cowl vent; Deck locker; Smoke float; Lookout binoculars; Ship’s bell; Foghorn; '
     'Signal flag hoist'),
    ('Medical bay', 'Hospital bed; Stretcher; Gurney; Wheelchair; Ward curtain; Drip stand; Patient monitor; Ventilator; Operating table; Operating light; Instrument tray; Scrub sink; Emergency trolley; CT scanner; X-ray arm; Medicine cabinet; Blood fridge; Oxygen rack; Dentist chair'),
    ('Controls you hold', 'table', 'Ship controls; Cockpit controls; Tank controls; Launcher hatch'),
    ('Battle effects (one picture per moment)', 'effects'),
    ('Crew (every role has four faces)', 'crew'),
]
BASES = [
    ('Base', 'Guard booth; Barrier arm; Security camera; Speed sign; Street light; Light tower; Air-raid siren; Field kitchen; Portable toilet; Skip; Range target; Anchor monument'),
    ('Airfield', 'Runway edge light; Taxiway light; Glide-path lights; Approach light bar; Runway sign; Taxiway sign; Windsock; Fuel pump; Boarding steps'),
    ('Office and headquarters', 'Operations desk; Office chair; Map table; Office desk; Filing cabinets; Briefing stand; Bench; Vending machine'),
    ('Military cargo', 'Ammunition crates; Weapon cases; Missile container; Stack of missile containers; Engine container; Fuel drums; Jerry-can rack; Fuel bladder; Field generator; Water trailer; Medical supplies; Air-drop crate; Helicopter sling load'),
    ('Civilian cargo', 'Pallet of boxes; Pallet of sacks; Pallet of drums; Parcel cage; Market crates; Wooden barrels; Stack of crates; Large wooden crate; Bulk bags; Timber stack; Steel beams; Pipe stack; Steel coil; Cable drum; Gas bottle cage; Load under a tarp; Tank container; '
     'Refrigerated container; Open container'),
    ('Port and dockyard', 'Quay bollard; Floating fender; Shore power box; Keel block; Dock shore; Scaffolding; Welding set; Channel buoy (red); Channel buoy (green); Mooring buoy'),
]
