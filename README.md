# Combined Arms resource pack

The resource pack for the Combined Arms server (Minecraft Java 26.3, pack format 97). It does three things:

1. **Building blocks.** Rarely used vanilla blocks get new 32×32 textures, shapes and names: ship paints and plates, camouflage, doors and hatches, lights, insignia, deck markings and hull numbers, port and airfield materials, ship propellers, tank tracks, cargo and more. The ordinary colour blocks (concrete, wool, terracotta), planks and plain copper keep their normal look. Copper blocks sound like stone underfoot, because the asphalt and camouflage use them. **[MATERIALS.md](MATERIALS.md) lists every one.**
2. **The helm and engines.** The blocks the plugin uses for them look like a helm and six kinds of engine. They're real blocks, so they move and turn with the vehicle.
3. **Weapons, sensors, munitions, battle effects and crew skins** under the `combinedarms` namespace, for the plugin to show. **[MODELS.md](MODELS.md) lists them.**

Everything is drawn by code in `tools/`. Nothing is copied from another pack.

## Testing it in your own game

While this repository is private, players can't download the pack automatically.

1. Download the pack zip: Actions → the latest **Build pack** run → Artifacts → `CombinedArms-Pack`. Unzip it once; inside is `CombinedArms-Pack.zip`.
2. Put `CombinedArms-Pack.zip` in your Minecraft `resourcepacks` folder, replacing the old one. In the launcher, choose Installations → your 26.3 installation → the folder icon, then open `resourcepacks`.
3. In game, go to Options → Resource Packs and move **Combined Arms** to the right. If it was already on, press F3 + T to reload it.
4. In creative, search for **naval**.

When the repository goes public, the plugin will send the pack to every player and make it required.

## The showcase world

`showcase/` writes a superflat world with every block and model on labelled stands, sorted by use and era, an example frigate, two tanks and two planes, 38 buildings (docks, hangars, runway pieces, headquarters, a whole base), outlines of plot sizes for eleven ship classes, and room to build. Signs at spawn take you to each part, and so does `/function go:<place>`.

```
python3 showcase/make_world.py <folder>     # writes the world; needs the game's block list and models, see showcase/view.py
python3 showcase/pictures.py <folder>       # draws it
```

**Buildings.** `/function build:<name>` shows a building's outline in front of you; `build:yes` puts it there, `build:no` doesn't, `build:menu` lists them to click on. Stand where its front should be and look the way it should go. For docks, stand on the shore and look out to sea. It works in any world that has the data pack: copy `datapacks/combined-arms-models` (or the update zip) into it.

Its data pack also places any model as scenery: `/function weapon:<name>`, `munition:<name>` or `crew:<name>`; `/function ca:remove` takes the nearest one away; `ca:pick`, then `ca:up`, `down`, `north`, `south`, `east` or `west` moves it a quarter block. `/function ca:mix_camo` mixes the camouflage within 12 blocks of you, for worlds without the plugin (the plugin mixes it as you place it).

`python3 showcase/update.py <folder> <repository at f125314> <at a3f620e> <at ade15fa>` writes a data pack that brings a world made with any of those versions up to date without touching what its owner built.

The **Showcase world** build opens it in real vanilla and Paper servers, runs every command, puts every building down, and compares every block afterwards.

| File | What's in it |
| --- | --- |
| `showcase/catalogue.py` | Which section every block and model stands in. The build stops if one is missing |
| `showcase/plan.py` | The drawing board for buildings: walls, roofs, stairs, round things, models |
| `showcase/docks.py`, `airfields.py`, `bases.py` | The buildings. Add one by writing a function and listing it at the bottom of the file |
| `showcase/templates.py` | Turns buildings into structure templates and writes the `build:` commands |
| `showcase/park.py` | Where the buildings stand in the showcase, and the plot-size outlines |
| `showcase/update.py` | The update for worlds people already build in |
 Its artifact is the world already saved in the current version's format.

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
python3 tools/generate.py   # rewrites pack/, models.json, MATERIALS.md and MODELS.md
python3 tools/check.py      # finds missing files, holes and flicker; give it a copy of the vanilla assets to check names too
python3 tools/preview.py    # rewrites the pictures in previews/
```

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
| `tools/ship_weapons.py`, `deck_gear.py`, `base_gear.py`, `medical.py`, `hangar.py`, `landing_gear.py`, `cargo.py`, `props.py`, `munitions_more.py` | The later ones, written in the short language `spec.py` explains; each also gives its real size and its place in the showcase |
| `tools/part_textures.py` | Pictures for those models: cockpit and head-up display, medical, hangar and yard gear |

## Licence

Private, all rights reserved, like the plugin.
