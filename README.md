# Combined Arms resource pack

The resource pack for the Combined Arms server (Minecraft Java 26.3, pack format 97). It does four things:

1. **Building blocks.** Rarely used vanilla blocks get new 32×32 textures, shapes and names: ship paints and plates, camouflage, doors and hatches, lights, insignia, deck markings and hull numbers, port and airfield materials, ship propellers, tank tracks, cargo and more. The ordinary colour blocks (concrete, wool, terracotta), planks and plain copper keep their normal look. Copper blocks sound like stone underfoot, because the asphalt and camouflage use them. **[MATERIALS.md](MATERIALS.md) lists every one.**
2. **The helm and engines.** The blocks the plugin uses for them look like a helm and six kinds of engine. They're real blocks, so they move and turn with the vehicle.
3. **Weapons, sensors, munitions, battle effects and crew skins** under the `combinedarms` namespace, for the plugin to show. **[MODELS.md](MODELS.md) lists them.**

Everything is drawn by code in `tools/`. Nothing is copied from another pack.
4. **Sounds** for every engine type and every kind of weapon, explosions, tracks, a horn and a hull that breaks up. All of them are made by a program, [tools/sounds.py](tools/sounds.py); none is a recording.

## How players get it

By themselves: the Combined Arms plugin sends the newest version to everyone who joins the server. Each push to `main` builds the pack, and if anything in it changed, the **Build pack** run puts out a new [release](https://github.com/YoungPapiGringo/Combined-Arms-Pack/releases) with `CombinedArms-Pack.zip` and a small `pack.json` that says where it is. The plugin looks at that file every ten minutes (`resource-pack` in its config.yml), and `/ca pack` loads the newest version right away.

To use it without the server, download `CombinedArms-Pack.zip` from the [latest release](https://github.com/YoungPapiGringo/Combined-Arms-Pack/releases/latest), put it in your Minecraft `resourcepacks` folder and turn it on under Options → Resource Packs. In creative, search for **naval**.

## The showcase world

`showcase/` writes a superflat world with every block and model on labelled stands, sorted by use and era, 207 buildings with a street for each kind (dry docks, American, Russian and older hangars, tank garages, bases, headquarters, memorials and defense contractors) plus an airfield and a harbour, outlines of plot sizes for eleven ship classes, and room to build. Signs at spawn take you to each part, and so does `/function go:<place>`.

```
python3 showcase/make_world.py <folder>     # writes the world; needs the game's block list and models, see showcase/view.py
python3 showcase/pictures.py <folder>       # draws it
```

**Buildings.** They're ideas to look at, change or copy. The clear floor of every dock, hangar and tank garage follows the plot sizes in `showcase/classes.py`, so change a size there and the building follows. Ground level is sea level: dry docks are holes in the ground, a blue line shows where the water would stand, and each board says how much of a hull may lie below it. `showcase/references.py` names the real place each one is after, what it measures and where to read about it; the signs in the world say the same.

The easy way to place models is the plugin's model kit (`/ca models`): a menu with every model and a live preview. Without the plugin, the world's data pack places any model as scenery: `/function weapon:<name>`, `munition:<name>` or `crew:<name>`. Wing-mounted weapons hang from the first block over your head, so stand under the wing; `/function ca:remove` takes the nearest one away; `ca:pick`, then `ca:up`, `down`, `north`, `south`, `east` or `west` moves it a quarter block. `/function ca:mix_camo` mixes the camouflage within 12 blocks of you, for worlds without the plugin (the plugin mixes it as you place it).

`python3 showcase/update.py <folder> <repository at 13e8e8e> <at 69c4589> <at 2ae824e>` writes a data pack that brings a world made with any of those versions up to date without touching what its owner built.

The **Showcase world** build opens it in real vanilla and Paper servers, runs every command, updates a copy of each of those older versions, and compares every block afterwards. Its artifacts are the world and the update that passed.

| File | What's in it |
| --- | --- |
| `showcase/catalogue.py` | Which section every block and model stands in. The build stops if one is missing |
| `showcase/plan.py` | The drawing board for buildings: walls, roofs, stairs, round things, models |
| `showcase/classes.py` | Plot sizes of every ship and aircraft class, of the hangars and of the tank halls |
| `showcase/halls.py` | The shell of a hangar, garage or dock hall under any of a dozen roofs, its doors, and the offices beside it |
| `showcase/rooms.py` | Corridors, rooms and furniture inside an office block |
| `showcase/yard.py` | Parts that docks and halls share: chambers, gates, staging, trusses, the big cranes, hills, tunnels |
| `showcase/drydocks.py`, `shipyard.py`, `waterfront.py`, `hangars.py`, `hangars_more.py`, `tank_halls.py`, `docks.py`, `airfields.py`, `strongholds.py`, `bases.py`, `american_hangars.py`, `russian_hangars.py`, `tank_garages.py`, `headquarters.py`, `shipyards_more.py` | The buildings. Add one by writing a function, listing it at the bottom of the file and giving it a place on a street in `park.py` |
| `showcase/references.py` | The real place behind each design |
| `showcase/templates.py` | Turns buildings into structure templates for the update |
| `showcase/park.py` | The streets and which building stands where, the harbour, and the plot-size outlines |
| `showcase/update.py` | The update for worlds people already build in |

The build's world is already saved in the current version's format.

## Conventions (so new models never clash)

- Forward (bow, muzzle, nose) is −Z; up is +Y; 16 model units = 1 block at scale 1.
- Elements stay inside −16..32 on every axis, Minecraft's limit. Bigger things are scaled up by the display entity.
- Guns are two models: a mount that turns and a second part that elevates about its root.
- A model for a vanilla block that fills its space must fill it too, or players would see through the world.
- A model's path never changes once it's used; new versions get new paths.
- Item models use textures from `textures/item`, block models from `textures/block`: Minecraft keeps them in separate atlases.

## Rebuilding

Needs Python 3 with Pillow and NumPy.

```
python3 tools/generate.py   # rewrites pack/, models.json, model-catalogue.json, MATERIALS.md and MODELS.md
python3 tools/check.py      # finds missing files, holes and flicker; give it a copy of the vanilla assets to check names too
python3 tools/preview.py    # rewrites the pictures in previews/
```

**New models in the menu.** A model turns up in the plugin's menu once it is in `ASSEMBLIES` (tools/preview.py) and in a section of `showcase/catalogue.py`. Run the generator, then copy `model-catalogue.json` to `models/src/main/resources/` in the Combined-Arms repository.

| File | What's in it |
| --- | --- |
| `tools/generate.py` | The lists: which block becomes what, and every name |
| `tools/textures.py`, `ship_textures.py`, `field_textures.py` | The drawings: basics, ship surfaces, and camouflage, ports, bases and effects |
| `tools/skins.py` | Crew skins, shipping boxes and lockers |
| `tools/blocks.py`, `engine_blocks.py`, `parts_blocks.py`, `waxed.py` | New shapes for vanilla blocks: helm and fittings; engines; vehicle parts and cargo; waxed copper |
| `tools/camouflage.py`, `plating.py`, `ship_blocks.py`, `base_blocks.py`, `extra_blocks.py` | Camouflage in matching pieces; windows and more surfaces; blocks for modern ships; blocks for modern bases; which vanilla blocks carry them |
| `tools/sizes.py` | The real size of every weapon, vehicle part and munition, in metres |
| `tools/models.py`, `kit.py` | The model builder and shared pieces |
| `tools/naval.py`, `sensors.py`, `aircraft.py`, `land.py`, `munitions.py`, `effects.py`, `controls.py` | The first item models, by subject |
| `tools/ship_weapons.py`, `deck_gear.py`, `base_gear.py`, `medical.py`, `hangar.py`, `landing_gear.py`, `transport.py`, `wing_weapons.py`, `cargo.py`, `props.py`, `munitions_more.py` | The later ones, written in the short language `spec.py` explains; each also gives its real size and its place in the showcase |
| `tools/part_textures.py` | Pictures for those models: cockpit and head-up display, medical, hangar and yard gear |

After a change to `tools/sounds.py`, run `python3 tools/sounds.py` (needs NumPy, SciPy and FFmpeg) and copy `pack/assets/combinedarms/sounds.json`
to `core/src/main/resources/pack-sounds.json` in the plugin. `tools/generate.py` leaves the sounds as they are.

## License

All rights reserved; see [LICENSE](LICENSE). Anyone can read this repository, but nobody may reuse what is in it.
