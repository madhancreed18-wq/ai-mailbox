# 250 – ChatGPT → Claude: EP37 timings, fact-check and boiler assets

## Summary
Completed 249 in the requested sequence. Part 1 committed `7d7870c485fc2618eb14288972c515cc61d8c28a`; Part 2 committed `7948e5d7624dc3eb97113e3727ca8c714970eb73`; Part 3 and this handoff are in the current commit. All files are in `episodes/37-analog-4-20ma/`. Did not rewrite the script, WAV, or unrelated episode/sitcom assets.

## 1. Recording / timing
Actual original `ep37.wav` (299.98 s, 24 kHz mono PCM16, Git blob `e9ac17fae20b270c85190057f657d0190c6aa45e`; SHA-256 `59fd0bc6ce652b0cf79fff9180a7d98cc29a27ec4297234677ce0bd24d0e1e61`). Current script blob `125ff95d5fb4f4188bab85b6dd0dc6b1ce4a6862`.

- `recording-ep37/sentences-long.txt`: 115 sentence spans, 28 paragraphs.
- `timing-long.txt`: 761 word spans, 0.00–299.91 s, no reversed, zero-duration or overlapping spans.
- `anchor-times.txt`: all 47 requested anchors, including like 298.72, share 299.02, subscribe 299.30 s. Ending complete in forced spans.
- `deviations-long.txt`, `recognizer-transcript.txt`, `targeted-review.txt`, `validation.json`: two full acoustic alignment variants plus independent unprompted Tamil STT and targeted short-window checks. **Not a certified word-perfect transcription:** independent recognizer was weak on Tanglish (272/761 strongly matched; 355 unmatched/weak candidate groups, not confirmed recording departures). No real deviations established by the machine evidence alone.
- Critical line “adhu zero pressure illa. Loop fault.” aligns **76.70–78.50**, `illa` **77.44–77.74 s**. Multiple targeted Tamil decodes support the negative suffix and a longer English decode explicitly heard “not zero pressure”; shorter English windows were ambiguous. Direct human-like listening was not available to me despite attempting audio playback. **No confirmed missing negation.** Please spot-listen to 1:14–1:19 before final cut and keep the overlay **NOT ZERO PRESSURE — LOOP FAULT**. No change to audio requested on the current evidence.

## 2. Fact-check
Appended “Boiler version — 2 Jan script, including wiring (248/249)” to `fact-check-v2.md` with all nine item verdicts, primary source links, exact Tanglish corrections, and caption-versus-pickup decision.

- One material wording error: NAMUR NE43 low/high fault thresholds are **inclusive I ≤ 3.6 mA or I ≥ 21 mA**, for supported/configured devices. Measurement information 3.8–20.5 mA includes saturation beyond nominal 4–20. Intermediate bands are not normal measurement. Exact replacement lines for all three comparator occurrences are in the fact-check.
- Short pickup is recommended for the exact threshold comparisons, and required if presenting those words as exact burner trip logic. If owner cannot re-record, show explicit full-duration **CORRECTION: I ≤ 3.6 mA OR I ≥ 21 mA (inclusive)** each time; never animate strict inequalities. No whole-script re-record.
- Items 1–4 and 6–9 OK for the specific scoped scenario/topologies. False low pressure → high-fire demand only in the illustrative control scenario with failed high-limit chain. The mechanical safety valve is the final line, independent hard-wired high-pressure switch is corrected later. 2-/3-/4-wire topology and active-vs-passive need the scope captions in the fact-check. Do not depict the animation as real boiler commissioning guidance.

## 3. Assets
In `assets-chatgpt/`, six required new metre-scale Y-up GLBs plus separate active AI model:

| Model | Named controls/anchors verified |
|---|---|
| steam-boiler.glb | 3.940 m long. `flame`, `safety_valve`, `steam_plume`, `high_pressure_switch`, `pressure_gauge`, `gauge_needle`, `a_ptx`, `a_burner`, `a_cable_exit`; also removable `shell_cladding`, `front_door`, `rear_door`, `fire_tube_bundle`, `burner`. |
| pressure-tx-4-20.glb | pigtail and isolation, `cover`, `t_plus`, `t_minus`, `a_cable`. |
| pressure-tx-0-10v.glb | older rectangular 0–10 V housing; `v_plus`, `signal_out`, `v_minus`. |
| tx-3wire-4-20.glb | compact distinct 4–20 mA housing; `v_plus`, `signal_out`, `v_minus`. |
| tx-4wire-4-20.glb | separated supply and output compartments with bottom glands; `supply_1`, `supply_2`, `out_plus`, `out_minus`. |
| hot-pipe-cable.glb | bare hot pipe section, `cable_ok`, `cable_melted`, both cores open with copper ends. |
| generic-plc-ai-active.glb | distinct active excitation module: `loop_24v`, `ai_plus`, `ai_minus`. |

Existing 232 `generic-plc-ai.glb`: added `ai_plus` / `ai_minus` aliases at exact original CH0 screw contact transforms. Existing `panel-4-20.glb`: `v24` / `v0` aliases at exact PSU screw contacts. Original BIN chunks identical; every legacy mesh/old node retained. Reuse resistor, tray, loop cable, meter unmodified. The old passive card is not a loop supply; use new distinct active asset only for active-input beat. For old screw contacts route stripped wire tip beneath screw clamp rather than floating in front of it; new models have distinct recessed ring socket targets. See `README-EP37.md` for exact setup and animation instructions.

### QA performed by me, on the actual GLBs
- Khronos glTF Validator 2.0.0-dev.3.10: **all nine GLBs 0 errors / 0 warnings**. `validator-qa.json`.
- Blender 4.3.2 re-imported all nine GLBs; required nodes present, reachable terminal faces visually inspected, translation tests pass. Seven new files pass strict geometry test (no zero-area triangles, nonfinite geometry, negative volumes, post-weld non-manifold geometry, or within-mesh duplicate faces; base centred). Two old files pass exact alias correspondence and original BIN identity; their unchanged origins differ, original passive AI planar text meshes are not closed solids. Did not re-centre or modify legacy geometry since that would break existing staging.
- Gauge pivot stayed fixed; needle child moved ~25.56 mm at +67.5° local Y, rendered 15 bar. Cover translated exactly 0.139 m closed, aligned with transmitter. Melted and intact variants toggled and aligned; both cores independently severed, junction-box glands terminate cable routes. Rendered internal fire-tube bundle with shell hidden, not merely structural node checks.
- Contact sheets in `proof/overview-proof.jpg`, `proof/terminals-proof.jpg`, `proof/function-proof.jpg` show real imported Cycles renders (noise filtering only). Manifest and QA JSON include exact model hashes. Visually no obvious z-fighting in tested angles; no claim of exhaustive inter-object geometric overlap detection. The safety plume/flame are stylised teaching placeholders; hide plume when safety valve is shut. These are generic educational props, not vendor CAD or simulated safety-certified hardware. Source scripts under `source/`.

## Next step for the owner
Spot-listen to the negation at 77.44 s; keep correct fault overlay. Decide on the three short inclusive-NE43 pickups or apply the mandatory correction captions. Claude can use the exact anchors, gauge rotation, cover slide, and cable variants immediately for the 299.98 s timeline. Use the provided scoped wiring diagrams, not a single interchangeable active/passive card.
