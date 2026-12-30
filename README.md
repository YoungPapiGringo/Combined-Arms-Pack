# Combined Arms resource pack

The resource pack for the Combined Arms server (Minecraft Java 26.3, pack format 97). It does three things:

1. **Naval building materials.** Rarely used vanilla blocks get new 32×32 textures and names: ship paints, deck and hull plates, doors, hatches, consoles, lights, insignia, deck markings and hull numbers. Some become ship fittings with a new shape, such as guard rails, antennas, life rafts and a funnel cap that smokes. The ordinary colour blocks (concrete, wool, terracotta) and wood keep their normal look. **[MATERIALS.md](MATERIALS.md) lists every one.**
2. **The helm and engines.** The blocks the plugin uses for them look like a helm and six kinds of engine. They're real blocks, so they move and turn with the vehicle.
3. **Weapons, sensors and munitions.** Models under the `combinedarms` namespace for the plugin to show with display entities.

Everything is drawn by code in `tools/`. Nothing is copied from another pack.

## Testing it in your own game

While this repository is private, players can't download the pack automatically.

1. Download the pack zip: Actions → the latest **Build pack** run → Artifacts → `CombinedArms-Pack`. Unzip it once; inside is `CombinedArms-Pack.zip`.
2. Put `CombinedArms-Pack.zip` in your Minecraft `resourcepacks` folder, replacing the old one. In the launcher, choose Installations → your 26.3 installation → the folder icon, then open `resourcepacks`.
3. In game, go to Options → Resource Packs and move **Combined Arms** to the right. If it was already on, press F3 + T to reload it.
4. In creative, search for **naval**.

When the repository goes public, the plugin will send the pack to every player and make it required.

## Models for the plugin

Ids are `combinedarms:<path>`, put on items with the `item_model` component. `models.json` gives each model's suggested scale, the point it turns about, and where parts attach.

| Group | Models |
| --- | --- |
| Modern naval | `naval/gun_5in_mount` + `_barrel`, `naval/ciws_mount` + `naval/ciws_barrels`, `naval/gun_30mm_mount` + `_barrel`, `naval/sam_launcher_mount` + `naval/sam_launcher_box`, `naval/vls_8cell`, `naval/vls_hatch`, `naval/ssm_launcher`, `naval/torpedo_tubes_triple` |
| WW2 naval | `naval/triple_turret_16in` + `_barrels`, `naval/twin_turret_ww2` + `_barrels`, `naval/gun_5in38_twin` + `_barrels`, `naval/aa_40mm_quad_mount` + `_barrels`, `naval/aa_20mm_mount` + `_barrel`, `naval/torpedo_tubes_quint`, `naval/depth_charge_rack`, `naval/k_gun` |
| Sensors | `sensor/radar_base` with `sensor/radar_air_search`, `sensor/radar_navigation` or `sensor/radar_ww2`; `sensor/radar_phased_array`, `sensor/fire_control_modern`, `sensor/gun_director_ww2` |
| Aircraft | `aircraft/propeller`, `aircraft/wing_gun`, `aircraft/rocket_pod`, `aircraft/gun_pod`, `aircraft/ball_turret` + `_guns`, `aircraft/missile_rail` |
| Tanks | `tank/turret_modern` + `tank/gun_modern`, `tank/turret` + `tank/gun`, `tank/roof_gun` |
| Base defence | `base/flak_mount` + `base/flak_barrel`, `base/howitzer_carriage` + `base/howitzer_barrel`, `base/sam_battery_mount` + `base/sam_battery_launcher`, `base/bunker_gun` |
| Munitions | `munition/` + `shell`, `shell_heavy`, `tracer`, `rocket`, `torpedo`, `missile`, `cruise_missile`, `sam`, `aam`, `bomb`, `glide_bomb`, `depth_charge`, `naval_mine`, `flare` |
| Controls | `control/controls`, shown on a stick whose custom model data is `combinedarms:controls` |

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
python3 tools/generate.py   # rewrites pack/, models.json and MATERIALS.md
python3 tools/check.py      # finds missing files, holes and flicker; give it a copy of the vanilla assets to check names too
python3 tools/preview.py    # rewrites the pictures in previews/
```

| File | What's in it |
| --- | --- |
| `tools/generate.py` | The lists: which block becomes what, and every name |
| `tools/textures.py`, `tools/ship_textures.py` | The drawings |
| `tools/blocks.py` | New shapes for vanilla blocks: helm, engines, fittings, markings, hull numbers |
| `tools/models.py`, `tools/weapons.py` | Weapons, sensors, munitions and vehicle parts |

## Licence

Private, all rights reserved, like the plugin.
