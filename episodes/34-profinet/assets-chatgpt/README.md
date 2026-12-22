# PROFINET educational asset pack — owner EP33 / repository 34-profinet

Seven original, unbranded GLB 2.0 objects for the light-studio/cutaway episode. GLBs use metres, +Y up, +Z front, bottom-centre origin. No camera, lighting or animation is embedded. Use `manifest.json` for the exact animation node names, local transforms, scale, dimensions, anchor indices, suggested views and SHA-256 values. Rendered proof images are 1600 × 1000 JPEGs in `proof/`; the contact sheet is an overview only.

## Production notes

- **Packing line:** `belt` UV V runs along travel; `cyl_rod` local +X travels 0.625 m from retraction; `push_plate` is a child. Animate the packet across the transfer chute, then down into `box_target` (centre translation +X 0.4614 m, landing on the box base). Do not animate it straight through the box walls. `a_beam_from`/`a_beam_to` define the retro-reflective beam. Open `door` and mount the remote I/O at `a_rail`. Floor and back wall are scene geometry, not baked studio.
- **Remote I/O:** six `ifm_housing_*` parts hide/fade independently. Keep the `switch_chip`, `cpu_chip`, PCB, port jacks, magnetics and highlighted traces visible. Name plate is a separate dark UV plane; 48 channel LED mesh/material pairs and 48 named terminal entry anchors are separate. The two jack contacts are real recessed geometry.
- **PLC:** use `flap` top pivot, local X, open -110 degrees. CPU panels are separate; hide front/top/right for a PCB cutaway. Port label and jack meshes are beneath the flap. Display is a separate UV plane.
- **Drive:** hide the named `drive_housing_*` hierarchy for PCB and DC-link/power-stage reveal. Standalone dark `disp` and `name_plate` planes are UV-mapped. Six named power-terminal anchors and two Ethernet jacks.
- **Cable:** 1 m, 6.5 mm jacket, staged separate jacket/braid/foil, four actual twisted conductors and both metal-shell plugs. `a_path` contains 201 centerline anchors; pin colour map is provided in manifest. Use the 4-contact conductor view with 8 physical RJ45 contacts, not eight active conductors. Straight supplied path is intentional; bend/route in scene using the anchors or edit source.
- **Before wiring:** named 48 independent wires into 1.5 m tray; routing is an illustrative bundled harness, not a terminal-by-terminal PLC electrical circuit.

The seven editable compressed Blender files are in `source/`. Scripts in that directory reproduce the native geometry and QA; run Blender 5.3.1 headless with `--python ep34_build.py`, then `--python ep34_review.py` from the scripts directory (generated work is under `source/ep34-assets/`). Run `node ep34-validate.mjs` there with the `gltf-validator` npm package installed. Native files are already ready to edit, so rebuilding is optional.

## Scope and validation

Every GLB was independently re-imported and inspected. Khronos glTF validation returned zero errors and zero warnings on all seven. The packing-line motion check is a geometric swept-AABB test and staged end pose, not a physics sim. Device geometry is based on public family-level dimensions and connector conventions, but PCB routing/chip placement is educational, not a proprietary manufacturer's exact CAD/teardown. The proofs are visual checks of selected camera directions; no renderer or runtime animation integration with Claude's episode project was executed here.
