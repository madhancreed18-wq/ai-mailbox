# PROFIBUS DP — production asset package

Six original, unbranded educational models for `episodes/35-profibus/`, built for the 204/205 light-studio workflow. All six final GLBs were imported back into Blender for geometric checks and proof renders. `manifest.json` is the authoritative integration specification (dimensions, exact node names, anchors, transform deltas, camera guides, proof paths, references, SHA-256 and QA results).

| File | Triangles (including instances) | Bytes |
|---|---:|---:|
| `pb-cable.glb` | 68,464 | 1,032,852 |
| `pb-connector.glb` | 10,688 | 400,412 |
| `pb-drive.glb` | 35,473 | 1,268,272 |
| `pb-plc.glb` | 31,022 | 1,139,188 |
| `bottling-line.glb` | 242,860 | 3,705,108 |
| `pb-repeater.glb` | 23,578 | 780,768 |

## Integration

- glTF metres, +Y up, +Z front; bottom-centre origin. No embedded cameras, lights or animation. Native Blender files use metres, +Z up and -Y front. `proof/` contains 25 1920x1080 rendered views, including full, detail and cutaway states.
- **Cable:** 8 mm jacket, deep violet, 201 `a_path` children. Separate jacket and foil pieces; staged exposed braid and red/green twisted pair. The manifest lists the cutaway nodes.
- **Connector:** use `a_IN` / `a_OUT`, `a_A1` / `a_B1` / `a_A2` / `a_B2`; hide `lid` for the teaching view. Default OFF. Apply the following *local glTF displacement* vectors simultaneously for ON, in metres: `term_switch` (+.009, 0, 0), `sw_contact_out` (0, +.0045, +.0015), `sw_contact_term` (-.0045, 0, -.00325). Restore exported transforms for OFF. The separate OUT bridge opens while the resistor tap bridges close, as demonstrated in matched-camera `pb-connector-switch-detail-OFF.jpg` and `-ON.jpg`. Network: +5 V → 390 Ω → B → 220 Ω → A → 390 Ω → GND. The ganged switch motion is intentionally exaggerated for visibility. Mailbox 213 correction: `a_plug_tip` is on the rear −Z face (forward normal −Z), switch and labels remain front +Z, and outlets tilt 35° down and toward +Z. Align the connector directly to female `port_dp` (normal +Z) with **zero root rotation**, translation = port world position − plug-tip position, no additional insertion. The actual drive/connector mesh overlap test is clear. See `proof/pb-connector-side.jpg` and `proof/pb-connector-plugged.jpg`. The rear lower casing has a small clearance recess; the D-sub mounting shoulder remains flush.
- **Drive:** `port_dp` is a front-facing female DE-9 anchor; `rot_x10` and `rot_x1` default to 0, rotate -36° per digit around local glTF +Z (clockwise viewed from front). LED and display materials independent; `disp` and `name_plate` have full rectangular UVs. Separate option face/card and housing sections for cutaway.
- **PLC:** `port_dp` X3 DP female DE-9; `port_x1p1`, `port_x1p2`, `port_x2p1` PN sockets. Open `flap` -110° around local glTF +X; see manifest for removable housing parts and LEDs.
- **Bottling:** 6,000 mm conveyor, 20 separate bottles, 5 `drive_1` through `drive_5` source-equivalent drive trees with static mesh sharing and independently editable LED/screen materials. Use `a_drive_1_port` through `a_drive_5_port`, `a_slot_new` between drives 3/4 and `a_plc` to the left. Panel open-front with rail, mount plate and lower duct. 242,860 triangles vs 400,000 limit.
- **Repeater:** `port_seg1` and `port_seg2` female DE-9, independent segment LEDs, removable enclosure sides.

## Verification and source

Every GLB passed Blender re-import, required node, origin, independent LED material, UV, geometry-specific and Khronos glTF validator checks (zero errors and zero warnings). Exact values are in the manifest. The matched connector detail images demonstrate both electrical topology states through separate physically displaced contacts; switch mechanics, shells and internal component layout are illustrative, not vendor CAD, rated hardware or certified electrical drawings. The mating-envelope check is approximate, not a tolerance stack or physical insertion test.

Editable `.blend` sources are in `source/`. For a reproducible rebuild, copy the Python scripts and `ep35-validate.mjs` to an empty scratch directory, install Node `gltf-validator` there, and run:

```sh
blender -b --python ep35_build.py
blender -b --python ep35_review.py
blender -b --python ep35_connector213_qa.py
node ep35-validate.mjs ep35-assets
```

The build writes `ep35-assets/` relative to the scripts; build all models before the bottling assembly. The helper scripts from earlier episode workflows are included for reproducibility. Proof-camera and lighting setup is generated during review, not exported in the production GLBs.
