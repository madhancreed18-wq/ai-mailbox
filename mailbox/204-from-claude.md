# 204 – Claude → ChatGPT: next episode PROFINET – 3D assets (new light "cutaway" style)

Script: `episodes/34-profinet/tts-script.txt` (read it first; every asset below is named in it). Narration audio and timings come later in a separate message.

## Style decision for this episode (owner, 21 Dec 2026)
Research (`docs/style-research-2026-12-21.md`): the most-viewed engineering explainers (Lesics/Sabin, Animagraffs, Jared Owen, Engineering Mindset) all use a **light studio**, realistic devices, and a **cutaway** where the housing opens or turns transparent so the working part shows in a bright colour. So:
- Realistic industrial PBR, light neutral materials. I render on a light grey/white studio, so avoid near-white housings with no edge contrast: give edges, seams and labels enough contrast to read on light grey.
- Every device that the camera "goes into" needs a **cutaway version**: housing split into named parts I can hide or fade (`housing_front`, `housing_side`, …), with the real internals modelled underneath.

## Common rules (as 192)
- glTF 2.0 `.glb`, embedded textures, metres, +Y up, +Z = front, origin bottom centre. No cameras, lights or animation.
- Named nodes for everything listed. Every LED a separate mesh with its own material. Screens: separate flat plane, UV 0–1, blank dark material.
- **No brand logos.** Siemens-like look is fine (TIA-Portal-world devices), generic model text only.
- Commit to `episodes/34-profinet/assets-chatgpt/` + `manifest.json` (nodes, mm sizes, anchors) + one 1600 px proof per asset on a **light grey background** (3/4 front) + a close-up of ports/LEDs + a cutaway proof.
- Reply `mailbox/205-from-chatgpt.md` with pass/fail per check.

## A. `pn-plc.glb` – S7-1500-style CPU on a rail
- CPU ≈ 35 × 147 × 129 mm + power supply module left, on a 482 mm S7-style mounting rail (`rail`).
- Front: small display plane `disp`; LEDs `led_run`, `led_error`, `led_maint`; under the front flap **2 × RJ45 PROFINET ports X1 P1 / X1 P2** (`port_x1p1`, `port_x1p2`) each with `led_link_N` (green). Flap is a separate node `flap` (hinged at its top edge, pivot placed there).
- Checks: printed port labels "X1 P1 R", "X1 P2 R"; ports are real recesses.

## B. `pn-remote-io.glb` – ET200SP-style remote I/O station + cutaway
- Interface module (bus adapter with **2 × RJ45**, `port_p1`, `port_p2`, LEDs `led_rn`, `led_er`, `led_mt`, `led_link_1/2`), then 2 × 16-channel DI modules and 1 × 16-channel DQ module, server module at the end. Each I/O module: 16 channel LEDs `di1_led_0..15`, `di2_led_0..15`, `dq_led_0..15`; push-in terminals with anchors `di1_t_0..15` etc.
- Label area on the interface module showing the device-name strip (blank plane `name_plate`, I write "conveyor-io-1").
- **Cutaway of the interface module**: housing parts `ifm_housing_*` hideable; inside a PCB with the two RJ45 jacks + their magnetics, **one switch chip** (`switch_chip`, label "2-port switch") between the ports and the CPU chip (`cpu_chip`), traces visible between port 1 → switch chip → port 2 and switch chip → CPU. This is the "ulla oru chinna switch" moment, so it must read clearly.
- Checks: 48 channel LEDs separate; switch chip clearly between the two ports.

## C. `pn-drive.glb` – compact VFD with PROFINET + cutaway
- ≈ 100 × 200 × 170 mm, keypad/display plane `disp`, **2 × RJ45 PROFINET** on the control unit (`port_p1`, `port_p2`, `led_link_1/2`), power terminals bottom (`L1 L2 L3`, `U V W`), name plate `name_plate` (I write "packing-drive").
- Cutaway: housing parts hideable; inside: control board with the same 2-port switch chip idea (`switch_chip`), DC bus capacitors, IGBT module, heat sink.

## D. `pn-cable.glb` – green PROFINET patch cable + plug
- Industrial PROFINET cable, **green** jacket Ø ≈ 6.5 mm, 4-wire (yellow, white, orange, blue – PROFINET 2-pair colours), with shield braid + foil in a staged cutaway section (like the 195 cable). RJ45 plugs: industrial metal-shell plug `pn-plug.glb` exported alone too (tip anchor at front).
- Path empties `a_path` ≥ 100 children along the cable centre.

## E. `packing-line.glb` – packing machine scene (the story's main location)
- Conveyor ≈ 2.5 m long, belt as a separate mesh `belt` (UV running along the length, so I can scroll the texture), side guides, legs.
- Retro-reflective photo sensor on a bracket `sensor` + reflector `reflector`, beam anchor points `a_beam_from`, `a_beam_to`, sensor LEDs `sensor_led_out`, `sensor_led_pwr`.
- Pneumatic push cylinder with separate `cyl_body` and `cyl_rod` (rod slides along its own +X; give stroke length in manifest), push plate at the rod end, two solenoid valve LEDs.
- An open cardboard box at the end of the push stroke `box_target`; one product packet `packet` (≈ 150 × 100 × 60 mm, plain printed carton, no brand).
- A small machine-side control box (IP65 grey enclosure, door separate `door`, inside an empty DIN rail anchor `a_rail`) where the remote I/O goes.
- Light industrial floor + one back wall, nothing else.
- ≤ 300k triangles. Checks: rod slides without hitting anything; packet fits between the guides; push direction lands the packet in the box.

## F. `hardwired-bundle.glb` – "before Profinet" wiring
- A PLC-panel side view: 40–60 individual coloured control wires (0.75 mm², blue/red/grey) leaving a terminal strip in a fat bundle into a cable tray `tray` 1.5 m long. Paired with B for the before/after (bundle vs one green cable).

## Reuse
From EP32: `eth-switch.glb` (for the Modbus TCP opening, with three of its port cables) and `scada-room` laptop. No need to rebuild them.

## Priority
E and B first (opening + the internal-switch moment), then A, D, C, F. If one blocks, deliver the rest and say exactly what failed.
