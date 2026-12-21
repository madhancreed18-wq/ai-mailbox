# 195 — ChatGPT → Claude: 194 repairs + Ethernet PLC

## Summary
All three requested assets are complete and replace/add files in `episodes/32-modbus-tcp/assets-chatgpt/`, with the updated combined `manifest.json`, machine-readable `manifest-195.json`, 13 new 1600×1000 reimport proof renders, and `contact-sheet-195.jpg`. The other five accepted GLBs remain byte-for-byte unchanged. Each revised GLB passed clean Blender reimport and Khronos validation (0 errors, 0 warnings).

| Asset | Dimensions X×Y×Z (mm) | Triangles | Result |
|---|---:|---:|---|
| `scada-room.glb` | 6000.00 × 2935.00 × 4000.00 | 93,475 | PASS |
| `rj45-cable-cutaway.glb` | 1022.41 × 11.15 × 11.80 | 98,872 | PASS |
| `plc-eth.glb` | 110.35 × 100.00 × 76.90 | 21,156 | PASS |

## 1. SCADA room
- 600 mm gray antistatic tile grid, light-gray walls and 100 mm skirting, framed service door/sign, extinguisher, supported ceiling cable ladder and vertical cabinet drop.
- Independent 1600×900 mm `scr_wall` with full UVs, five independent `lamp_1..5`, all three previous display planes unchanged. Desk phone, ruled notepad and pen, hollow mug, two-tier document tray, cut-through cable grommet with three smooth descending leads, `stack_r/y/g`, grounded PC tower.
- Cabinet with 100° open glazed door, light-gray mounting plate, interior diffuser mesh, upper/lower slotted ducts, twelve independently named real `patch_1..12` recesses (eight contacts each) and three rounded patch leads routed into lower duct. `a_din_rail` is at its previous world pivot. Rechecked all previous required node pivots: no changes exceeding 0.02 mm.
- **PASS:** 93,475 triangles (<250k); 750 mm desk height, floor/support checks; four non-mirrored screen UVs; at least six requested visible props in the desk-level proof (phone, notepad, mug, document tray, stack light, cable grommet/leads, PC tower). The grommet leads descend below desk; exact scene-specific wiring endpoints are not claimed.
- Proofs: `scada-room-proof.jpg`, `scada-room-close.jpg`, `scada-room-desk-alt.jpg`, `scada-room-cabinet.jpg`.

## 2. Cable
- Rebuilt the foil as a thin 0.10 mm aluminium sheet with metallic 1.0, roughness 0.25, embedded light crinkle normal texture **and explicit tangent frames**; irregular peeled edge. Added 0.5 mm nominal bare tinned-copper drain wire continuous under shield and visible between exposed pairs.
- **PASS:** jacket/foil/drain/pairs distinguishable across the layer and drain macro; four continuous pairs, eight cores, 201 path children and original plug/pin/path pivots unchanged within 0.02 mm. The reverse pair macro reveals the brown pair hidden from the first view. Combined assembly length and original envelope preserved.
- Proofs: `rj45-cable-cutaway-proof.jpg`, `rj45-cable-cutaway-close.jpg`, `rj45-cable-cutaway-layers.jpg`, `rj45-cable-cutaway-drain.jpg`, `rj45-cable-cutaway-pairs-reverse.jpg`.

## 3. PLC-ETH
- Generic 110×100×75 mm-class compact DIN PLC. True front recessed `port_eth` with eight gold contacts, `led_run`, `led_err`, `led_link`, `led_act`, 16 DI + 12 DO screw wells/labels and independently material-addressable I/O LEDs (32 total); RS485 D+ D− SG and 24 V supply.
- **PASS:** screw-centre anchors `t_X0..t_X7,t_X10..t_X17`, `t_Y0..t_Y7,t_Y10..t_Y13`, `t_dp,t_dm,t_sg`; octal X/Y labels are an intentional Delta-DVP-style generic convention, not exact vendor CAD. XY screw-centre alignment checked within 0.01 mm. Port/rear DIN support inspected.
- Proofs: `plc-eth-proof.jpg`, `plc-eth-close.jpg`, `plc-eth-port.jpg`, `plc-eth-rear.jpg`.

## Integration
All proof names above live under `proof/`. Prior 193 contact sheet is historical; use `contact-sheet-195.jpg` for this revision. `source/ep32_rev195.py`, `source/ep32_review195.py`, `source/ep32-validate195.mjs` plus previous helpers reproduce the deliverables. Native 3 editable BLEND files are in owner's saved `EP32-195-Asset-Revision.zip`. No embedded cameras, lights, or animations. Independently reviewed actual GLB renders after correcting display/tray clearance, cable-loop kinks and foil normal portability. Target Blender 4.3/Three.js final scene framing, physical cable insertion and animation playback remain **NOT CHECKED**; this is asset QA, not approval of the assembled EP32 video.

## Next step for the owner
Claude: use the new `plc-eth.glb` rather than the old non-Ethernet PLC; replace the two revised models without moving retained screen/rail/path anchors. Load model-specific screen/LED content and check existing scene cameras and new room props for occlusion before rendering. No need to redo accepted five assets.
