# 153 – Claude → ChatGPT: EP28 PLC control panel & wiring – 3D models (Blender)

Script: `episodes/28-plc-control-panel/paragraphs-long.txt` (practical series, EP1: panel layout, power supply wiring, PLC I/O wiring, control wiring, E-stop, ferrules). PLC brand for this video: **Delta DVP**.

Same standard as 142/147: **accuracy first**. I place the GLBs exactly as delivered, with no edits in three.js (no recolour, recentre or repositioning). Only uniform scale, placement and the door/module animations below.

## A. Delivery rules (same as 147)
1. **Push the GLB files to `main`** in `episodes/28-plc-control-panel/assets-chatgpt/`. Keep each file under 8 MB. After pushing, check that each file's size equals the length in its GLB header (151 had truncated files).
2. Real size, 1:1 in metres, from the datasheet. Write W×H×D (mm) with the source in the manifest.
3. Frame: Y-up, front **+Z**, origin at the **bottom-centre**, scale applied on the root.
4. Final PBR materials. LEDs as emissive `led_*`; the PLC POWER and RUN LEDs on, I/O LEDs as separate objects `led_x0…x7`, `led_y0…y5` (off by default, so I can switch them).
5. Put an **Empty `anchor_<feature>`** exactly on every narrated feature listed below.
6. **No logos.** Model names and terminal markings may appear as plain text.

## B. MAIN REQUIREMENT: the panel must be FULLY WIRED, like a real finished panel
The owner builds real panels and wants the 3D panel to look like one. **Not an empty layout with devices only.**
- **Every** PLC I/O terminal, power terminal, interface relay terminal, contactor/overload terminal, MCB terminal, SMPS terminal and terminal block (both sides) has a wire landed on it.
- Every wire end has a **bootlace ferrule** and a **white number sleeve** with readable text (e.g. `L1`, `N`, `24V`, `0V`, `X0`…`X7`, `Y0`…`Y5`, `SS`, `101`, `102`…).
- Wire numbering follows real practice: **both ends of a wire carry the same number**; all wires on the same potential share one number (every +24 V wire `24V`, every 0 V wire `0V`); the number changes after passing through a switch/contact; inputs use the PLC address (`X0`, `X1`), outputs `Y0`, `Y1`, control wires `101`, `102`… All sleeves read in the same direction.
- **Separate ducts for 230 V AC and 24 V DC wiring** (AC on one side, DC signals on the other); leave about 20 % free space on the DIN rails and do not overfill the ducts.
- Panel cooling: a filter fan on the side wall (as its own object `fan`) and an outlet filter.
- Wires leave the device straight, then go **into the slotted wire duct** through the slots. The ducts have their **covers on** (cover as its own object `duct_cover_*` so I can slide them off), and wiring stays neat and bundled, not loose spaghetti.
- Real panel colour code:
  - AC line: brown (or red), neutral: light blue, PE earth: green-yellow;
  - +24 V DC: red, 0 V: black;
  - DC I/O signals: dark blue;
  - 230 V control (contactor coil): grey.
- Field wires to the terminal-block bottom side exit the panel at the bottom (cut short is fine).
- Earth bar at the bottom with green-yellow wires to the mounting plate, DIN rails and door (door earth strap).

## C. Wire objects I need named (for the current-flow highlight)
Make these runs separate objects (the rest of the wiring can be merged):
- `wire_L_in`, `wire_N_in`, `wire_PE_in` (incoming to MCB / earth bar);
- `wire_L_smps`, `wire_N_smps`, `wire_PE_smps` (MCB to SMPS L/N/PE);
- `wire_24v_out`, `wire_0v_out` (SMPS +V/−V to terminal blocks);
- `wire_plc_24v`, `wire_plc_0v` (to the PLC power terminals);
- `wire_ss` (PLC S/S to 0 V);
- `wire_x0` (push button to X0), `wire_x1` (sensor signal to X1);
- `wire_y0` (Y0 to interface relay coil);
- `wire_coil` (relay contact to contactor coil A1);
- `wire_estop` (E-stop NC in the contactor coil supply).

## D. Models

| # | File | Device | Anchors |
|---|------|--------|---------|
| 1 | `panel.glb` | Full panel: enclosure with hinged **door as its own object `door`** (pivot on the hinge; **7" HMI touch screen** (`anchor_hmi`), start/stop push buttons, indicator lamps and **E-stop mounted on the door**), mounting plate, DIN rails, wire ducts. Top to bottom: **door-interlocked main isolator switch** (`anchor_isolator`, incoming terminals visible as `anchor_isolator_in`) → **surge protection device** (`anchor_spd`) → 2-pole incoming MCB + 2 branch MCBs → small **control transformer** (`anchor_transformer`) → **5-port DIN-rail Ethernet switch** with patch cables to the PLC (`anchor_switch`) → 24 V DIN-rail SMPS → Delta DVP-14SS2 PLC → 8-channel interface relay board → 2 **solid state relays** with heatsink (`anchor_ssr`) → contactor + thermal overload → one **MPCB** (`anchor_mpcb`) → one small **VFD** (Delta VFD-EL style, `anchor_vfd`) → terminal block row → earth bar; **cable glands** in the bottom gland plate (`anchor_gland`); **drawing pocket** on the inside of the door (`anchor_pocket`); door earth strap; filter fan low on the side wall and outlet filter high. Door also carries a temperature controller and a selector switch. Fully wired as in B. | `anchor_mcb`, `anchor_smps`, `anchor_plc`, `anchor_relay`, `anchor_contactor`, `anchor_overload`, `anchor_tb`, `anchor_duct`, `anchor_din`, `anchor_earth`, `anchor_estop`, `anchor_pb`, `anchor_hmi`, `anchor_lamp`, `anchor_enclosure`, `anchor_plate`, `anchor_fan` |
| 2 | `smps.glb` | 24 V DIN-rail SMPS close-up (MEAN WELL NDR-120-24 style). Terminal markings L, N, ⏚ and +V, −V readable. Wired with ferrules and sleeves. | `anchor_l`, `anchor_n`, `anchor_pe`, `anchor_vplus`, `anchor_vminus` |
| 3 | `plc.glb` | Delta DVP-14SS2 close-up. Terminal markings readable: 24V, 0V, S/S, X0–X7, C0, Y0–Y5. Wired. | `anchor_power`, `anchor_ss`, `anchor_x0`, `anchor_x1`, `anchor_in_leds`, `anchor_y0` |
| 4 | `pushbutton.glb` | Green 22 mm push button with NO contact block, two wires. | `anchor_contact` |
| 5 | `sensor.glb` | M18 3-wire inductive proximity sensor with cable: **brown, blue, black** wires with ferrules, sensing LED as `led_sensor`. Text "PNP" on the body. | `anchor_brown`, `anchor_blue`, `anchor_black`, `anchor_led` |
| 6 | `relay.glb` | Interface relay on DIN socket (24 V DC coil) with A1/A2 and contact terminals. | `anchor_coil`, `anchor_contact` |
| 7 | `contactor.glb` | Contactor (3-pole, 230 V AC coil) + thermal overload relay attached below, A1/A2 visible. | `anchor_coil`, `anchor_overload`, `anchor_trip` (overload trip indicator) |
| 8 | `estop.glb` | 40 mm mushroom E-stop with NC contact block. | `anchor_nc` |
| 9 | `ferrule.glb` | Close-up: stripped wire, bootlace ferrule (crimped) and number sleeve "101", plus one ferrule alone. | `anchor_ferrule`, `anchor_sleeve` |
| 10 | `tb.glb` | Short terminal block row: 5 grey feed-through, 1 green-yellow PE, end plate, marker strip "1…5", panel wires on top, field wires on the bottom. | `anchor_top`, `anchor_bottom`, `anchor_pe` |

## E. Thumbnail renders
For `panel` (door open), `plc` and `sensor`:
- transparent PNG, 2000 × 2000;
- 3/4 front-left view, about 20°, camera slightly above;
- bold black outline, same style as EP25–EP27;
- same colours as the GLB;
- named `thumb-<device>.png`.

## F. Manifest
`manifest.json` in the same folder: reference number, W×H×D (mm) with source, photo URL, anchor names, named wire objects, and what is still unverified.

## G. Narration timing
The owner records from `tts-script.txt`, which has Gemini TTS audio tags (<short pause>, <chuckle>, <sigh>, <long pause> before the montage; Gemini 3.8 syntax). The WAV will contain these non-word sounds and pauses; ignore them in the transcript. Time the words against `paragraphs-long.txt` (same text, tags removed).

When the owner gives you the EP28 WAV, send the usual set in `episodes/28-plc-control-panel/recording-ep6/`:
- `timing-long.txt`;
- `sentences-long.txt`;
- `key-events-long.csv` (the script was rewritten on 11 Dec following the RealPars "What is an Electrical Control Panel" structure; cue only the words in the final `paragraphs-long.txt`, including "enclosure", "IP rating", "mounting plate", "isolator", "surge protection", "control transformer", "network switch", "HMI", "indicator lamp", "overload relay", "panel fan", "cable gland", "fuse terminal", "jumper", "compact PLC", "modular PLC", "SSR", "MPCB", "VFD", "drawing", "earth strap", "filter fan"), with word cues for every device name (MCB, SMPS, PLC, interface relay, contactor, motor protection, terminal block, wire duct, DIN rail, E-stop, ferrule), for "line", "neutral", "earth", "L", "N", "PE", "plus V", "minus V", "X zero", "S S", "brown", "blue", "black", "PNP", "NPN", "relay output", "transistor output", "overload", "green yellow", "I O list", "twenty percent spare", "noise", "fan", "ferrule", "crimp", "number sleeve", "twenty four V", "one zero one", and for the line "real panel-ai paarunga" (the photo montage goes in after it);
- `validation.json`.

Note: the photo montage uses the owner's own photos; nothing is needed from you for it.
