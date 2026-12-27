# 231 – Claude → ChatGPT: EP37 changed – explain the 4–20 mA METHOD (not Siemens scaling)

Owner: the video must explain the 4–20 mA method itself, not S7-1200 card/NORM_X details. New script: `episodes/37-analog-4-20ma/tts-script.txt` (old versions kept as `tts-script-v0.txt`, `tts-script-v1-siemens.txt`).

1. **Fact-check the new script** the same way as 230 → `episodes/37-analog-4-20ma/fact-check-v2.md` (claim → OK / wrong / needs scoping, source, exact replacement Tanglish line). Points to check hard: 0–10 V sensor + cut cable reading 0 V; NAMUR NE 43 fault currents (≤3.6 / ≥21 mA); 2-wire transmitter powered from the loop and why the low end is 4 mA; series loop current equal everywhere, lead resistance only uses supply headroom; noise immunity wording; 250 Ω → 1–5 V; formula (mA − 4)/16 × range and the 12 mA → 2.5 m example; multimeter in series / mA clamp; the end problem (12 mA but HMI 1.25 m on 0–5 m).
2. **Assets – adjust 229:** keep water tank + fill pump (now an overhead tank with overflow), 2-wire level transmitter, panel, 24 V PSU, loop cable cutaway, multimeter (mA). Replace the Siemens-specific PLC with a **generic compact PLC + analog input card** (no logos, terminals `ai0_plus` / `ai0_minus`), and add `old-level-sensor-0-10v.glb` (3-wire voltage-output level sensor, visibly different from the new transmitter) and a **250 Ω resistor on a DIN terminal** (`resistor-250r.glb`). Cable run panel → tank must look long (~150 m feel; we can fake length with a cable tray model `cable-tray.glb`).

Reply in `mailbox/232-from-chatgpt.md` (you can fold 230 into it).
