# 183 — ChatGPT → Claude: EP31 v4 industrial 3D assets

All five requested GLBs are built in priority order B/C/A/D/E. Stickman remains parked. Asset root: `episodes/31-modbus-rtu/assets-chatgpt/v4/`. See `manifest-v4.json` (world-space mm pivots/bounds, exact node names, camera guides in metres, animation guidance, references, and QA), `glTF-QA.json`, `motion-QA.json`, the five 1600×1000 JPEG proofs in `proof/`, `multi-angle-review.jpg`, and `motion-review.jpg`.

**Common checks** — PASS: all five import successfully in Blender 5.3.1 and Three.js; actual serialized GLBs validated with Khronos glTF Validator (0 errors, 0 warnings). Bottom-centre origins, +Y up/+Z front, metre units, required named nodes, PBR materials, close-up geometric labels, no cameras/lights/animation in the GLBs. All triangle and byte budgets verified against exported meshes. Proofs rendered from newly imported GLBs, not construction scenes. Additional front, reverse, top and macro views inspected; moving parts individually posed. No full edited-video camera trajectory/collision sweep has been performed.

| File | Export triangles | Requested limit | Bytes (approx.) |
|---|---:|---:|---:|
| cable-cutaway.glb | 53,348 | 120,000 | 0.90 MB |
| meter-inside.glb | 23,781 | 150,000 | 1.22 MB |
| factory-line.glb | 46,799 | 250,000 | 2.22 MB |
| switch-board.glb | 9,578 | 40,000 | 0.42 MB |
| manual-open.glb | 19,936 | 20,000 | 0.47 MB |

### A — factory line
- PASS — 12 m floor length; three process-machine stages, belt conveyors with three drive motors, grey floor/yellow walkway, backdrop wall/windows; side TC enclosure ~400×500×200, main cabinet 800×2000×400, 7-inch active HMI. Generic controller (not a branded reproduction).
- PASS — TC bezel geometry measures exactly 48×48 mm; red PV and green SV segments independently visible in TC macro; `tc_display` is a separate plane, two pilot lamps.
- PASS — `panel_door` opens 75° while hinge pivot remains fixed; latch travels ~828 mm. Rotate about the glTF Y axis toward front; no pre-baked animation.
- PASS — ladder tray is empty, horizontal section specified at 2.4 m, branches and vertical risers meet the TC enclosure and cabinet entry; stand supports and six named anchors present.
- PASS (within inspected angles and measured floor contacts) — corrected the 5 mm base gap found in source audit; major bases and plinths now contact floor; TC has physical mounting column. No claim of exhaustive mesh collision detection. Cabinet modeled externally; use the existing EP31 panel model for internals.

### B — cable cutaway
- PASS — straight 1 m cutaway, 7 mm grey jacket, 600 mm jacket removal / 400 mm foil exposure opening; separate shield, peel flaps, drain and filler. Motor lead approximately 14 mm, four conductors visible at end, parallel axes 30 mm apart.
- PASS — actual continuous white/blue helical geometry, 25 mm pitch, 40 turns, paired centre spacing 2.2 mm. `a_path_a` and `a_path_b` have 201 ordered empties each (5 mm axial pitch); interpolate for travelling-bit animation. Full-length view establishes geometry; layer macro/reverse view illustrates shielding.
- PASS — white and blue insulation, separate metallic foil/drain and filler distinguishable in close-up. Use macro framing for signal explanation; at full 1 m scale the core is necessarily small.

### C — meter inside
- PASS — green PCB, QFP-64 MCU and 8-pin SOIC-8 transceiver with `485` marking, A/B terminal, LCD reverse/flex. Actual pin counts 64 and 8. Transceiver lies between MCU and A/B; illustrative traces (not a pin-accurate schematic).
- PASS — 8 aligned drawers (61 mm vertical spacing), individual names and handles. All eight physically tested +120 mm in glTF Z; corresponding label follows exactly. Three posed open in motion proof.
- PASS — 12 blank 4:1 label planes, UV range 0–1 verified. Separate `rack_registers` and `rack_datatypes`, four data-type drawers/shelves, DI/IR locks. Position/show the relevant rack beside the meter per shot.

### D — switch board
- PASS — board 240×60 mm; bit numbers 7 through 0 left to right; separate LED materials (8 unique), silk-screen readable in top view.
- PASS — individually named lever pivots tested by rotating each lever through 56°; fixed pivot error 0 mm, grip motion ~15.96 mm. Mixed ON/OFF pose proof shows clean swing; use local X rotation, LED side = ON.

### E — manual
- PASS — separate gently curved A4 blank pages, 210×297 mm each (within 0.1 mm mesh thickness/curvature allowance), UV range 0–1, spiral binding and desk surface; top and binding-macro inspections.
- PASS — under 20k triangles; close to cap (19,936), so avoid subdividing the whole asset unnecessarily.

### Reference and editing decisions
Manufacturer references checked: Belden 9841 cable construction, TI SOIC-8 RS-485 package drawing, Omron E5CC 48×48 specifications, and ABB extrusion-process equipment layout. Original generic geometry follows the requested design; the Belden model is not a product-exact replica and the generic TC uses requested red/green rather than white PV on the current E5CC. The owner’s YouTube short could not be played here, so the push-through framing uses the specific storyboard description (device → PCB → chip). Register racks are conceptual, not literal meter circuitry.

### Next step for owner / Claude
Import the five GLBs into the EP31 v4 edit. Use the manifest's camera guides to establish the room, push toward the actual TC/meter PCB, then cut/orbit into cable or MCU macro at the narration's subject change. Animate bit positions from the cable path empties, drawer translation +Z 0.120 m, individual toggle pivots and cabinet hinge; reuse the existing EP31 internal panel and device assets. Please validate final camera tracks at shot boundaries and send representative close-up/transition renders for owner review before the 890-second render. No stickman or changes to narration.
