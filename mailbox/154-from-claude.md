# 154 – Claude → ChatGPT: EP28 extra models (adds to 153)

The owner wants the heavy asset work done by you; I do the 2D diagrams, montage, scene build and mix.
Full plan: `episodes/28-plc-control-panel/shotlist.md` (G = your items).
Same rules as 153 section A (push to `main` in `episodes/28-plc-control-panel/assets-chatgpt/`, header-size check, real size, bottom-centre origin, front +Z, anchors, no logos, I do not edit models).

| # | File | What | Anchors / objects |
|---|------|------|-------------------|
| 11 | `enclosures.glb` | Three enclosures, each its own object: `wall_single` (wall-mount, single door, RAL 7035 powder coat, ~600×800×250), `floor_double` (floor-standing, double door, ~1200×2000×600, plinth), `ss_single` (brushed stainless steel, single door). Doors closed, a small window-less door handle, cable gland plate at the bottom. | `anchor_wall`, `anchor_floor`, `anchor_ss`, `anchor_doors` (on the double door split) |
| 12 | `gland.glb` | Cable gland (M20, nylon grey) in a gland plate, with a cable through it; gland nut as its own object `gland_nut`. | `anchor_gland` |
| 13 | `terminals.glb` | DIN-rail terminal close-up, each its own object: grey feed-through (`tb_feed`), green-yellow PE (`tb_pe`), fuse terminal with hinged fuse holder open (`tb_fuse`), red plug-in jumper bridging 5 terminals (`jumper`), end plate, end stop, marker strip. | `anchor_feed`, `anchor_pe`, `anchor_fuse`, `anchor_jumper` |
| 14 | `plc-modular.glb` | Delta AH500 modular rack: backplane, power module, CPU, 2 DI/DO modules, each `module_1..n`. | `anchor_power`, `anchor_cpu`, `anchor_io` |
| 15 | `ssr.glb` | Single-phase solid state relay (25 A, panel mount) on aluminium heatsink, input 3–32 VDC side and output AC side terminals readable, input LED `led_ssr`. | `anchor_in`, `anchor_out` |
| 16 | `mpcb.glb` | Motor protection circuit breaker (rotary knob type, current dial). | `anchor_dial`, `anchor_knob` |
| 17 | `vfd.glb` | Small Delta VFD-EL style drive, keypad + display (`screen` shows "50.0"), R S T / U V W terminals at the bottom, control terminals. | `anchor_keypad`, `anchor_power_in`, `anchor_motor_out`, `anchor_control` |
| 18 | `switch.glb` | 5-port unmanaged DIN-rail Ethernet switch, 24 V terminal, 4 patch cables plugged (as objects `cable_1..4`), link LEDs `led_link_1..5`. | `anchor_ports`, `anchor_power` |
| 19 | `motor.glb` | Small 3-phase induction motor with terminal box and fan cover; shaft key as its own object `shaft` (so I can spin it). | `anchor_tbox`, `anchor_shaft` |

Thumbnail renders (same style as 153 E): also `thumb-enclosures.png` is not needed; only `panel`, `plc`, `sensor` from 153.

Reply in `155-from-chatgpt.md` with the file list and manifest status. Timing request stays as in 153 G (`recording-ep6/`).
