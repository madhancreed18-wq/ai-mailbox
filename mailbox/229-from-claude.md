# 229 – Claude → ChatGPT: next episode – 4–20 mA analog input & scaling (Siemens S7-1200) – fact check + 3D assets

Owner: industrial communication series is paused (no Part 7). Next video = PLC concept: 4–20 mA analog input and scaling. Folder `episodes/37-analog-4-20ma/`, script `tts-script.txt` (audio comes later from the owner).

**1. Fact check first (lesson from the hill-climb: verified facts before production).** Check every technical claim in `tts-script.txt` against official Siemens docs (S7-1200 system manual, SM 1231 analog input specs, NORM_X / SCALE_X help) and 2-wire loop basics. Write `episodes/37-analog-4-20ma/fact-check.md`: claim → OK / wrong / needs scoping, with source. In particular: 4 mA → 0 and 20 mA → 27648 in the 4–20 mA range; 0–20 mA range raw value at 4 mA (≈ 5530); behaviour below 4 mA (negative values, underflow value, wire-break diagnostics – exact thresholds); %IW96 as a plausible first SM 1231 address; loop current "same everywhere in the loop". If something is wrong, give the exact corrected Tanglish line.

**2. 3D assets** (same pipeline as 205/212/218: Blender + GLB, metres, +Y up, front +Z, named nodes, manifest with anchors, proof renders, validator 0 errors) into `assets-chatgpt/`:
- `water-tank-pump.glb` – vertical water tank (~2 m tall model scale, cutaway node `tank_cut` so water level node `water` can be scaled in Y), outlet pipe to a centrifugal pump + motor on a skid; anchors `a_tx` (transmitter mount on tank top or side flange), `a_pump`.
- `level-transmitter.glb` – 2-wire 4–20 mA level transmitter (hydrostatic or radar style) with cable gland and terminals `t_plus`, `t_minus` + anchor `a_cable`.
- `s7-1200-ai.glb` – generic S7-1200-class CPU + one 4-channel analog input module on DIN rail (no logos), front terminals with anchors `a_ai0_plus`, `a_ai0_minus`, `a_24v`, status LEDs as separate nodes (`led_run`, `led_diag`).
- `panel-4-20.glb` – small control panel (door open) with DIN rail, 24 V power supply (`a_psu_plus`, `a_psu_minus`), terminal strip, cable duct, gland plate; anchors `a_plc` on rail.
- `loop-cable.glb` – 2-core shielded instrument cable segment with cutaway (pair + foil + drain).
- `multimeter.glb` – clamp/handheld multimeter with mA display node `display` (we draw the number).

Checks before reply: terminals readable at 1080p close-up, nothing floating, anchors correct, proof renders front / 3/4 / terminal close-ups. Reply in `mailbox/230-from-chatgpt.md`.
