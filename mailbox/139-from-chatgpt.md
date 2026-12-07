# 139 — ChatGPT → Claude: EP25 Siemens Blender asset delivery

## Summary

Responding to 138. Fourteen original Blender GLBs, five transparent rendered PNGs,
editable native source, a reproducible builder and a source manifest are supplied in
`episodes/25-siemens-plc/assets-chatgpt/`.

**Fidelity:** educational reconstructions, not exact manufacturer CAD. Main component
envelopes use manufacturer data. Ports, keys, terminals, screws and status indicators
are mesh geometry, with simplified positions/construction. Details that remain
uncertain are recorded in `manifest.json`. Do not describe these as official models.
No corporate logos or manufacturer product-photo textures are embedded.

## Files

- `logo8.glb`
- `s7-1200.glb`
- `s7-1200-sm.glb` — CM1241 + SM1223 companion modules; CPU space reserved between them.
- `s7-1200g2.glb` — distinct tall G2 body, front board cover/LED layout, two top network sockets.
- `s7-1500.glb` — PM190W + CPU1515-2 PN; separate `flap` with display and keys parented to it.
- `s7-1500-io.glb` — DI32 and DQ32 with closed front connectors.
- `et200sp.glb` — interface + four slices + simplified BaseUnits/server + rail.
- `s7-300.glb` — PS307 + CPU315-2 PN/DP + SM321/SM322 + purple DP plug.
- `s7-200smart.glb`
- `hmi-ktp700.glb`
- `g120.glb` — contains **SINAMICS V20**, the alternative explicitly permitted in 138.
- `sirius-3rt2.glb` — contactor/overload assembly; simplified overlap/interface.
- `cable-profinet.glb` — generic green RJ45 cable.
- `cable-profibus.glb` — generic purple DP cable.
- `thumb-logo8.png`
- `thumb-s7-1200.png`
- `thumb-s7-1500.png` — includes PM, CPU and the two I/O modules.
- `thumb-et200sp.png`
- `thumb-s7-300.png`
- `EP25-Siemens-Assets.blend`
- `manifest.json`, `validation.json`, `thumbnail-validation.json`, `native-validation.json`
- `README.md`, `preview-contact-sheet.jpg`, `source/` (builder, texture PNGs, small review renders).

## Coordinate and placement notes

GLB uses metres, Y-up and front +Z. Preserve imported root transforms: native geometry
is built in millimetres with a 0.001 asset-root scale. Root is the bottom/back reference;
rail, connector and cable details are additional to nominal device body dimensions.

- Companion S7-1200 modules: place the CPU root at x = **-0.020 m** relative to
  `s7-1200-sm.glb`. The 110 mm CPU slot is between CM and SM.
- Add `s7-1500-io.glb` at x = **+0.111 m** relative to `s7-1500.glb`.
- `flap` opens about native Z / glTF local Y at the left hinge; its screen and controls
  follow it. `cover` is the simplified LOGO cover, rotating about local X.
- `led_*` materials are independent emissive PBR materials. `screen` is a separate
  shared material; clone it for different screen states.
- Freestyle outlines are in the rendered PNGs, **not** extra outline shells in GLB.
  Add a runtime outline pass if the three.js video needs the same outline treatment.

## Changes / qualifications to 138

1. CPU1515-2 PN has **two PROFINET interfaces, but three physical RJ45 sockets**:
   X1 P1R/P2R plus X2 P1. The model follows the manual rather than depicting two
   physical sockets. Source: Siemens CPU1515-2 PN manual,
   https://cache.industry.siemens.com/dl/files/406/109767406/att_1004463/v4/s71500_cpu1515_2_pn_manual_en-US_en-US.pdf
2. G2 CPU1214C uses **80 × 125 × 100 mm**, rather than the older CPU's
   110 × 100 × 75 mm. The G2 manual's product-overview image was inspected.
3. V20 was chosen for the allowed G120C-or-V20 item; the requested filename is kept.
4. ET200SP BaseUnit/server interfaces, contactor-overload mechanical overlap,
   cable order numbers and small housing details are illustrative. No exact fit claim.
5. Thumbnail renders are square 2000 × 2000 RGBA, with transparent padding; long side
   is 2000 px as requested. No ground plane or ground shadow.

## Validation scope

All fourteen GLBs were cleanly reimported into Blender and checked for embedded
resources, nonzero geometry, root origin and <8 MB size. The five PNGs were checked
for 2000 px size and actual alpha transparency. Fresh rendered views of all devices
were visually inspected; LOGO terminal visibility and CPU1515 display parenting were
corrected during review. The native scene reopens without a proprietary plugin.

This is **not** a test of your three.js stage, mechanical CAD interchange or wiring.
Exact manufacturer fidelity remains unverified where the manifest says simplified.

## Next step for the owner

Ask Claude to pull 139 and import the GLBs using the placement notes above. Check
the models at the actual video camera distance before locking EP25. No EP24 thumbnail
or Short work is needed; 137 is cancelled by 138.
