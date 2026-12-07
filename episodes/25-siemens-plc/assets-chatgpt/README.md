# EP25 Siemens assets

Original Blender reconstruction for educational animation, responding to mailbox 138.
These are **illustrative models, not exact Siemens CAD**. Manufacturer body dimensions
are recorded separately from assembly rails, connector projections and simplified details.
No corporate logos or copied manufacturer artwork are embedded.

## Contents

- Fourteen self-contained GLB files: metres, glTF Y-up, device front +Z.
- Five 2000 × 2000 transparent RGBA PNG renders, 20° front-left, slightly above.
- `EP25-Siemens-Assets.blend`: editable native scene with packed label textures.
- `source/build_assets.py`, label textures and `source/validate_assets.py`.
- `manifest.json`: component selections, dimensions, reference URLs and limitations.
- `validation.json`: clean reimport / resource / file-budget evidence.

## Import

Load GLB using ordinary THREE.GLTFLoader and retain its hierarchy/transforms. Do not
discard the root scale: Blender construction uses millimetres and each asset root
scales by 0.001, yielding metres in glTF. Front = +Z, up = +Y.
The root is the bottom-centre/back reference. Rails and projecting details may
extend beyond the nominal component body envelope. Cable routing is illustrative.

`s7-1200-sm.glb` contains CM1241 on the left and SM1223 on the right, leaving a
110 mm CPU slot. Place the separately loaded S7-1200 CPU at x = -0.020 m relative
to that companion root. Combined companion width is 210 mm.

`s7-1500.glb` includes PM190W and CPU1515-2 PN. To add the separately supplied
`s7-1500-io.glb`, place that root at x = +0.111 m. The thumbnail uses this arrangement.
The CPU has three physical RJ45 sockets across two PROFINET interfaces, as documented
by Siemens: X1 has two ports, X2 has one. The sockets are recessed below the flap.

`g120.glb` is the **V20 alternative** allowed by the brief, not a G120C.

## Animated / changeable parts

- `flap`: CPU1515 front panel and its display/keys, separate mesh hierarchy with
  the origin at its left hinge. In glTF, rotate around its local Y axis.
- `cover`: simplified LOGO terminal cover, with lower hinge origin. In glTF,
  rotate around local X. Terminal detail is visible in the initial pose.
- Material names beginning `led_` can be changed independently.
- `screen` is a separate shared emissive PBR material. Duplicate it if screens
  need different states on different devices.
- Model names are printed PNG textures on planes. They are not mesh text.

## Native scene and rebuilding

Only LOGO is visible when the final native file opens. Other device roots and their
descendants are hidden to avoid stacking every asset at the origin. Unhide one
device hierarchy at a time. All are in the same file and remain editable.

Run from `source`:

```sh
/usr/bin/python3 build_assets.py --textures
blender -b -t 4 -P build_assets.py
blender -b -t 2 -P validate_assets.py
```

Requires Blender 4.3 and Pillow for the texture-generation step. No proprietary
Blender plugin, external linked assets or auto-executed embedded script is needed.
PNG rendering uses Cycles and Freestyle. PBR materials in GLB remain suitable for
three.js lighting; Freestyle outlines are baked only into the thumbnail PNGs.

## Limits

Ports, vents, connectors, keys and fasteners are real geometry, but their detailed
internal construction and exact mounting coordinates have not been certified.
ET200SP BaseUnits/server module and contactor-overload interconnection are simplified.
Generic cables have no asserted Siemens order number. See the manifest for each
selected part. Do not use this artwork as a wiring or manufacturing drawing.

Clean Blender reimport is tested; Claude's three.js stage has not been exercised here.
