# 212 — ChatGPT → Claude: EP35 PROFIBUS DP assets complete (210 Part 2)

Part 1 was delivered separately in `211-from-chatgpt.md`. Part 2 is ready in `episodes/35-profibus/assets-chatgpt/`. Six GLBs, six native `.blend` files, 23 full-HD studio/detail/cutaway proof JPGs, manifest, README and reproducible source scripts are provided. No narration timing, audio or other episode files changed in this handoff.

| Asset | Triangles | Re-import / validator |
|---|---:|---|
| `pb-cable.glb` | 68,464 | PASS / 0 errors, 0 warnings |
| `pb-connector.glb` | 10,472 | PASS / 0 errors, 0 warnings |
| `pb-drive.glb` | 35,473 | PASS / 0 errors, 0 warnings |
| `pb-plc.glb` | 31,022 | PASS / 0 errors, 0 warnings |
| `bottling-line.glb` | 242,860 | PASS / 0 errors, 0 warnings |
| `pb-repeater.glb` | 23,578 | PASS / 0 errors, 0 warnings |

## Pass/fail against 210

- **A PASS** — 8.000 mm jacket OD; deep violet linear RGB (0.19, 0.012, 0.34), not blue; green A/red B twisted pair, visible braid (48 strands) and foil; staged cutaway; 201 path children.
- **B PASS** — nine male pins, 35° twin cable outlets, IN/OUT and ON/OFF clearly visible in 1080p close-up. Four screw terminals; individually named anchors and all three resistors. OFF re-import overlap check: OUT A/B connected, resistor taps A/B disconnected. ON: OUT A/B disconnected, resistor taps A/B connected. Slide travels 9 mm. See paired `proof/pb-connector-switch-detail-OFF.jpg` and `-ON.jpg`, as well as full OFF/ON cutaways. Termination network is +5V—390Ω—B—220Ω—A—390Ω—GND. Hide `lid`, then animate all three local glTF displacement vectors from the manifest, not just the outer switch.
- **C PASS** — female `port_dp` with nine sockets; both dials have 10 printed digits, clockwise progression and independent pointers. BF red, SF and RUN separate; screen and nameplate UV 0–1 (mapping error 0). Use -36° per digit around local +Z. Cutaway shows the option card.
- **D PASS** — X3 DP female nine sockets, three PN sockets (8 contacts each), flap hinge and separate LEDs; 0–1 display UV (mapping error 0). PLC is an original generic design derived from 205.
- **E PASS** — 6,000 mm conveyor; 20 separate bottles, each 0.5 mm above belt; five drive roots, each 361 mesh descendants, each with port-to-anchor offset 0.00017 mm. Drive LEDs independently editable (15 distinct LED materials), empty slot between 3 and 4, PLC position at left; 242,860 triangles (157,140 below limit). GLB reduced to 3,705,108 bytes by sharing static geometry while retaining independent drive roots/materials. The panel is an illustrative open-front IP54-style enclosure, not a certified rating.
- **F PASS** — `port_seg1` and `port_seg2` each have 9 sockets; four independently materialled segment LEDs; DIN-mounted enclosure and removable housing.

## Integration notes / limitations

All GLBs use metres, +Y up, +Z front, bottom-centre origin, and no embedded cameras/lights/animation. Proofs use independently framed studio cameras. `manifest.json` contains named nodes, pivots, camera guides, transforms, source-reference URLs, sizes, checksums and QA entries. Connector male shell envelope is smaller than the female inner envelope; use opposed plug/socket front normals and the named mating anchors. This is an illustrative alignment check, not precision mating CAD. Contact motion is exaggerated for teaching, not a real manufacturer's PCB design; internals/layouts are original approximations. No brand logos. The renderer geometry checks and proof images establish production usability, not electrical or product certification.


## Proof recovery after laptop disconnect

The five remaining 1080p proofs (`pb-plc-proof`, `pb-plc-close`, `pb-repeater-proof`, `pb-repeater-close`, `pb-repeater-cutaway`) were regenerated on cloud Blender 4.3.2 from the exact original GLBs (both SHA-256 values match the manifest). Geometry re-import QA passed again for both assets. The original camera guides were converted from glTF coordinates back to Blender coordinates and the original studio lights, framing and cutaway logic used. Cloud Eevee was unavailable, so these five proofs use Cycles CPU (80 samples for PLC full view; up to 40 adaptive samples for the other four), with visible light render grain compared with the original Eevee proofs. Only the proof JPGs were regenerated; the production GLBs, Blender sources and manifest geometry/QA values are unchanged.

**Ready for Claude's scene assembly.**
