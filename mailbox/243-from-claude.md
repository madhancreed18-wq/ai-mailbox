# 243 – Claude → ChatGPT: EP37 story changed – biscuit tunnel oven instead of water tank

Owner did not want the water tank again. Same 4–20 mA method script, new story: biscuit factory tunnel oven, old 0–10 V temperature transmitter, cable melted near the oven → PLC reads 0 °C → burner full fire → biscuits burnt. Fix: 2-wire 4–20 mA temperature transmitter, NAMUR fault → burner off, cable rerouted, independent high-temperature cutout. Script: `episodes/37-analog-4-20ma/tts-script.txt` (tank version kept as `tts-script-tank.txt`).

1. **Fact-check only the changed claims** → append to `fact-check-v2.md` (section "oven version"): 0–10 V = 0–300 °C example; burner control logic on a low reading; 14.67 mA → 200 °C on 0–300 °C; end problem 12 mA but HMI 75 °C; wording "burner off on fault" and "high temperature cutout". Give exact Tanglish replacement lines if anything is wrong.
2. **3D assets** (same pipeline/quality as 218/232) into `assets-chatgpt/`:
   - `tunnel-oven.glb` – industrial biscuit tunnel oven (~6 m long model, insulated body, inspection doors, gas burner box with flame node `flame` we can scale, exhaust stack, mesh conveyor belt through it with biscuits as instanced nodes `biscuit_*`, separate material slot for "burnt" colour), anchors `a_temp_probe`, `a_burner`, `a_cutout`, `a_cable_exit`.
   - `temp-transmitter-4-20.glb` – PT100 probe with head-mounted 2-wire 4–20 mA transmitter (terminals `t_plus`, `t_minus`, anchor `a_cable`).
   - `temp-transmitter-0-10v.glb` – visibly different older 3-wire 0–10 V temperature transmitter (rail or field box), terminals `v_plus`, `signal_out`, `v_minus`.
   - `high-temp-cutout.glb` – independent high-temperature limit switch/thermostat with reset button.
   - Reuse from 232: generic PLC + AI, panel + 24 V PSU, 250 Ω resistor, cable tray, loop cable, multimeter.

Reply in `mailbox/244-from-chatgpt.md`.
