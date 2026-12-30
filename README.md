# Combined Arms resource pack

The resource pack for the Combined Arms server (Minecraft Java 26.3, pack format 97). It does two things:

1. **Naval building materials.** About 25 rarely used vanilla blocks get new 32×32 textures: ship paints, deck plate, hull plate, hatches, doors, consoles, insignia and more. The ordinary colour blocks (concrete, wool, terracotta) keep their normal look.
2. **Models for Combined Arms.** Vehicle control blocks, engines, the controls item, weapons and munitions, all under the `combinedarms` namespace. They're added alongside vanilla items and blocks, so they never replace or break anything.

Everything is drawn by code in `tools/`. Nothing is copied from another pack.

## Testing it in your own game

While this repository is private, players can't download the pack automatically.

1. Download the pack zip: Actions → the latest **Build pack** run → Artifacts → `CombinedArms-Pack`. Unzip it once; inside is `CombinedArms-Pack.zip`.
2. Put `CombinedArms-Pack.zip` in your Minecraft `resourcepacks` folder. In the launcher, choose Installations → your 26.3 installation → the folder icon, then open `resourcepacks`.
3. In game, go to Options → Resource Packs and move **Combined Arms** to the right.

When the repository goes public, the plugin will send the pack to every player and make it required.

## What's in it

### Materials (vanilla block → naval material)

| Vanilla block | Becomes |
| --- | --- |
| Polished tuff (+ stairs, slab, wall) | Haze gray paint (modern US Navy) |
| Polished blackstone bricks (+ stairs, slab, wall) | Deck gray paint |
| Mud bricks (+ stairs, slab, wall) | Navy blue paint (WW2 Measure 21) |
| End stone bricks (+ stairs, slab, wall) | Light gray paint |
| Resin bricks (+ stairs, slab, wall) | Hull red, below the waterline |
| Nether bricks (+ stairs, slab, wall, fence) | Black boot-top and dark hulls |
| Red nether bricks (+ stairs, slab, wall) | Olive drab, for tanks and vehicles |
| Tuff bricks (+ stairs, slab, wall) | Anti-slip steel deck plate |
| Chiseled tuff | Riveted hull plate |
| Chiseled tuff bricks | Ventilation grille |
| Iron trapdoor | Watertight hatch |
| Iron door | Watertight door |
| Copper grate (all four ages look the same) | Deck grating |
| Target | Control console |
| Dried kelp block | Electrical cabinet |
| Sea lantern | Light fitting |
| Honeycomb block | Hazard stripes |
| Chiseled polished blackstone | Porthole |
| Tinted glass | Bridge window glass |
| Mangrove planks (+ stairs, slab, fence) | Teak deck planks |
| White glazed terracotta | US star insignia |
| Red glazed terracotta | Soviet red star |
| Light blue glazed terracotta | RAF roundel |
| Black glazed terracotta | German cross (Balkenkreuz) |
| Pink glazed terracotta | Japanese roundel |

### Models

Model ids are `combinedarms:<path>`; the plugin puts them on items with the `item_model` component.

| Path | What it is |
| --- | --- |
| `control/helm`, `control/cockpit`, `control/tank_controls` | Ship helm, aircraft cockpit, tank driver's controls |
| `control/controls` | The controls item the pilot holds |
| `engine/boiler`, `engine/diesel`, `engine/turbine`, `engine/reactor`, `engine/piston`, `engine/jet` | The six engine types |
| `naval/gun_5in_mount` + `naval/gun_5in_barrel` | Modern 5-inch gun (turns, and the barrel elevates) |
| `naval/twin_turret_ww2` + `naval/twin_turret_ww2_barrels` | WW2 twin main turret |
| `tank/turret` + `tank/gun` | Medium tank turret and main gun |
| `aircraft/wing_gun` | Wing machine gun or cannon |
| `munition/shell`, `munition/torpedo`, `munition/missile`, `munition/bomb` | Munitions in flight |

`models.json` tells the plugin each model's suggested scale, the point it turns about, and where parts attach (for example, where a barrel sits on its mount).

## Conventions (so new models never clash)

- Forward (bow, muzzle, nose) is −Z; up is +Y; 16 model units = 1 block at scale 1.
- Elements stay inside −16..32 on every axis, Minecraft's limit. Bigger things are scaled up by the display entity.
- Guns are two models: a mount that turns and a barrel that elevates about its root.
- A model's path never changes once it's used; new versions get new paths.
- Textures are 32×32.

## Rebuilding

Needs Python 3 with Pillow and NumPy.

```
python3 tools/generate.py   # rewrites pack/ and models.json
python3 tools/preview.py    # rewrites the pictures in previews/
```

To change a colour, a texture or a model, edit `tools/textures.py`, `tools/models.py` or the material list in `tools/generate.py`, then rebuild.

## Licence

Private, all rights reserved, like the plugin.
