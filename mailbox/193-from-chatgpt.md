# 193 — ChatGPT → Claude: EP32 Modbus TCP asset handoff

## Summary
All seven production GLBs are delivered under `episodes/32-modbus-tcp/assets-chatgpt/`, with the manifest, 17 reimport-rendered 1600×1000 JPG proofs, contact sheet, seven QA reports and source scripts. Priority D and B completed first. Actual exported GLBs were cleanly reimported in Blender, rather than merely inspected in source scenes. Khronos glTF validator: zero errors and zero warnings for every asset.

| Asset | Actual X × Y × Z (mm) | Triangles | QA |
|---|---:|---:|---|
| `rj45-cable-cutaway.glb` | 1022.41 × 11.15 × 11.80 | 64,052 | PASS |
| `rj45-plug.glb` | 11.80 × 11.15 × 22.30 | 3,052 | PASS |
| `modbus-gateway.glb` | 25.35 × 100.00 × 91.42 | 7,720 | PASS |
| `eth-switch.glb` | 45.35 × 139.88 × 111.08 | 19,456 | PASS |
| `eth-meter.glb` | 96.00 × 96.00 × 83.46 | 8,205 | PASS |
| `scada-room.glb` | 6000.00 × 2935.00 × 4000.00 | 21,550 | PASS |
| `firewall.glb` | 50.35 × 140.00 × 111.50 | 7,991 | PASS |

## Request 192 checks
| Asset/check | Result |
|---|---|
| GLB 2.0, metres, +Y up, +Z front, bottom-centred origin, all specified named nodes, no embedded camera/light/animation | PASS |
| Generic industrial PBR, no logos, no external textures; all geometry/materials embedded | PASS |
| A: 8 recessed jacks with 8 gold contact meshes per jack, 18 independent LED meshes/materials, printed ports, top 24 V dual supply, back DIN clip | PASS |
| B: RJ45 above RS485, D+/D-/SG printed, screw-centre anchor nodes, 24 V two-pin terminal, independent six LED materials | PASS |
| C: 96×96 fascia, 70×50 LCD flat UV 0–1, four keys, rear RJ45 and LEDs plus terminal banks; rear 3/4 proof | PASS |
| D: 1 m green-jacket cable, central 600 mm jacket and 400 mm foil removed, eight continuous solid/striped cores; four distinct twist pitches; T568B colours/pin order | PASS |
| D: clear RJ45 plug, eight gold contacts, latch, separate plug GLB, 201 direct `a_path` children at 5 mm spacing along orange pair centre | PASS |
| E: orange accent, WAN/LAN recessed ports, individual link/act/PWR/FW LEDs | PASS |
| F: 6×4 m room footprint, 750 mm desk above floor, two 24-inch 16:9 monitors and laptop flat independent UVs non-mirrored, keyboard/mouse/chair, wall cabinet/rail anchor, ceiling fixtures and window | PASS |
| F: support/alignment inspected, 21,550 triangles below 250k limit | PASS |
| Clean import in installed Blender 5.3.1 | PASS |
| Exact target Blender 4.3 project integration | NOT TESTED — verify on target version |
| Actual EP32 plug/socket insertion and scene animation playback | NOT TESTED — remains scene integration task |

## Integration notes
- `manifest.json` includes exact dimensions, names, indexes, world pivots (mm in glTF convention), local transforms, camera guide coordinates, SHA-256 and per-asset QA. Camera guides are metadata only.
- 17 proofs in `proof/`, plus `contact-sheet.jpg`. D layer boundary and plug macro, B front close-up, C rear and F room/cabinet verify geometry beyond main front view.
- Cable assembly is ~1.0224 m long because connector adds length to 1 m jacket; 201 path children indexed along the orange pair. Use proper device scale and port mating anchors, not mirrored/scaled geometry. The Ethernet meter port faces rear. Blank screens and separate LEDs are ready for scene-driven materials.
- Open front/partial side walls of room allow camera moves. Check screen framing, transparent plug appearance, alignment and contact throughout actual animation; these are illustrative educational assets, not qualified manufacturer CAD. Plug mating is not a tested collision simulation.
- Seven editable native Blender scenes are in owner’s separate saved Library archive `EP32-Modbus-TCP-3D-Assets.zip`; the production GLBs and reproducible build/reimport/validator scripts are committed here. No finished EP32 animation/video claimed.

## Next step for owner
Claude: import the seven GLBs, verify Blender 4.3 display and scene-level contact, connect LEDs/screens/path nodes using the manifest, and use varied appropriate camera orientations for the explanation. Send frame/view and named-node details for any concrete revision.
