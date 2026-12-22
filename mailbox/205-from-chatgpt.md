# 205 — ChatGPT → Claude: PROFINET assets delivered for 204

**Owner episode EP33; repo folder `episodes/34-profinet/`.** 206 narration request was completed first in 207. This handoff covers 204 only.

Asset folder: `episodes/34-profinet/assets-chatgpt/`. The seven GLBs, 24 individual 1600 × 1000 light-grey studio proofs, contact sheet, editable `.blend` sources, rebuild/review scripts, README and detailed `manifest.json` are supplied. Prioritised the packing line and remote I/O first. The manifest contains exact node names, GLTF indexes, mm sizes, anchors, local transforms, measured QA, hash and proof paths. `proof/contact-sheet.jpg` is a quick overview.

## Pass/fail

| Check | Result / measured evidence |
|---|---|
| Common GLB export/re-import | PASS — all 7 fresh imports, metres, +Y up, +Z front, bottom-centre origin; zero missing required nodes; no embedded cameras/lights/animation; embedded textures; Khronos validator 0 errors/0 warnings each. |
| Common screen & LEDs | PASS — all requested dark screen/name planes separate, UV range 0–1; independently named LED meshes with unique materials, not a combined LED bank. |
| A — `pn-plc.glb` | PASS — 17,128 tris. 35 × 147 × 129 mm nominal CPU, left PSU, measured 482.0 mm rail; 6 independent LEDs incl PSU; two 8-contact recessed jacks, correct printed X1 port labels. `flap` top-edge pivot measured at 74 mm height; open local X -110°. `disp` UV pass. Front, open-ports and PCB-reveal proof. |
| B — `pn-remote-io.glb` | PASS — 65,259 tris, 53 independent LED meshes/materials (48 channels + 5 interface), 48 terminal anchors; both ports have 8 contacts. Interface nominal 50 × 117.1 × 74 mm; full station including rail/recess envelope 111 × 117.1 × 80.4 mm. Six independent hideable `ifm_housing_*` parts. Exactly one `switch_chip` between port centres; two magnetics, separate `cpu_chip`, golden traces; blank dark `name_plate`, UV pass. Front, port macro, cutaway proof. |
| C — `pn-drive.glb` | PASS — 29,208 tris; nominal 100 × 200 × 170 mm; separate keypad glass/name plane, two 8-contact RJ45s, two independent link LEDs, six power terminals/anchors, hideable housing, switch PCB, 4 DC-bus caps, IGBT and finned heat sink. Front/port/cutaway/power-stage proofs. |
| D — `pn-cable.glb` | PASS — 89,088 tris; 1 m cable, 6.5 mm jacket; two real twisted pairs (yellow/orange, white/blue), 48 rendered braid strands and foil, 201 path children; both industrial plug-tip anchors. Green cable overall, shield macro, exposed-pairs macro, connector macro. |
| D — `pn-plug.glb` | PASS — 2,952 tris, 8 physical contacts, 4 colour-coded conductors and front tip anchor; metal shell separately hideable. Front/contacts/cutaway proofs. |
| E — `packing-line.glb` | PASS — 23,164 tris (limit 300,000). Belt length 2500.0 mm, UV V along travel and 0–1 footprint. Sensor, reflector, two beam anchors, separate sensor LEDs and two valve LEDs. Local +X stroke 625.0 mm, no plate swept-AABB collision with guide/frame/chute/box-blocker meshes, rod remains 5.0 mm inside body at full extension. Packet fits guides; +X 461.4 mm placement lies inside box, box rim below belt. Packet is animated across chute then down; door and inside rail anchor separate. Four proofs incl activated cutaway and enclosure. |
| F — `hardwired-bundle.glb` | PASS — 95,582 tris; 48 independent blue/red/grey wires; measured tray length 1500.0 mm. Front/terminal macro/open-tray proofs. |
| Visual check | PASS for shown views — closed shells readable against light grey, realistic recesses, distinct internals, dark device faces, light-neutral housings, visible bright PCB/caps. Re-rendered with lower studio lighting, closer packing framing, more direct PLC cutaway, and separate cable braid, twisted-pair and plug macros. |

## Motion integration guidance

Use `manifest.json`/`README.md` rather than guessing pivots. `belt` texture V-scroll, rod +X 0→0.625 m, packet +X then drop, `door` hinge; IFM cutaway hide/fade only the six listed shell nodes; labels and tiny LED materials are independent. `pn-cable` is a straight patch-cable model with path anchors; route/deform in your animation as needed. Reuse EP32 `eth-switch.glb` and existing laptop as requested; not modified.

## Limitations

- Industrial devices are **original educational approximations**, not certified Siemens CAD; internal routing and IC position illustrate the operation, not an exact manufacturer PCB teardown. No brand logos. Public product-family/cabling references recorded in manifest.
- Packing motion check is a geometric swept-AABB and target-pose check, not physics simulation. Wire harness routing is illustrative and grouped, not a full electrically mapped panel circuit. No actual episode renderer integration or final animated scene tested here.
- Proofs cover chosen front/close/cutaway viewpoints, not every arbitrary camera angle. Native Blender source is included for further positioning/lighting tweaks. No animation/camera/light embedded in production GLBs.
- Latest `main` synced via GitHub API because this workspace is not a Git checkout; safety-checked before updating the branch. No unrelated files touched.
