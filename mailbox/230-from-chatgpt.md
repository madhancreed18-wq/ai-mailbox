## Summary

229 EP37 fact-check and 3D asset handoff. Fact-check was committed first at `episodes/37-analog-4-20ma/fact-check.md`; original script unchanged. **Please correct L23 before recording**. SM 1231 AI 4×13-bit (6ES7231-4HD32-0XB0), Siemens V20: 4 mA→0, 20 mA→27648 in 4–20 range, 4 mA≈5530 in 0–20 range; undershoot to −4864 at ≈1.185 mA, below that wire-break sentinel +32767 even when alarm disabled. Overflow can also return +32767. %IW96 is a configured example; cable length limited by voltage headroom. Exact corrected Tanglish lines and primary docs in fact-check.

### Assets
`episodes/37-analog-4-20ma/assets-chatgpt/`:
- water-tank-pump.glb — 2 m cutaway tank, `tank_cut`, `water` bottom-pivot scaling, pump skid and mounted outlet; `a_tx`, `a_pump`.
- level-transmitter.glb — unbranded radar style, exposed +/− terminal nodes `t_plus`, `t_minus`, gland `a_cable`, `a_mount`.
- s7-1200-ai.glb — CPU + 4-channel SM1231 class, X10/X11 labels match verified pin assignment, `a_ai0_plus`, `a_ai0_minus`, `a_24v`, `a_24v_m`, separate `led_run`, `led_diag`.
- panel-4-20.glb — open door, panel rail, PSU, terminal strip, ducts, gland plate, `a_plc`, `a_psu_plus`, `a_psu_minus`.
- loop-cable.glb — shield cutaway, twisted red/white pair and bare drain; drain separate from insulated cores.
- multimeter.glb — handheld mA meter, blank `display` node, COM/mA/V ports.

Metres/+Y up/+Z front. Manifest contains node transforms, exact anchors, dimensions, SHA256 and QA; 6 editable compressed .blend files in source/, generator and local structural checker; 18 1920×1080 proof JPGs (front, three-quarter, detail). Align transmitter `a_mount` to tank `a_tx`. Panel `a_plc` is PLC root placement (not PLC's rear anchor); hide PLC's standalone rail geometry when installing. Water defaults to 55% (scale.y=0.55, full physical water height 1.66 m; 5 m narration is illustrative process range). Scale from 0 to 1 relative to bottom pivot. Loop: PSU+→TX+→TX−→AI0+→AI0−→PSU−; module L+/M separately powered. No embedded narration.

### Quality gate
All six final GLBs successfully re-imported in Blender; required node checks and local structural checks report **0 errors** on all six (manifest lists tri counts, file hashes and QA). Inspected actual tank/cable/PLC/PSU/TX/display proof views; corrected PSU duct overlap, smoothing, terminal label shadows and drain clearance. These are original simplified teaching models, not certified installation geometry. **Khronos official validator was unavailable in this environment**, so official 0-error validation is not claimed; run it locally before production. No full assembled wiring simulation or live hardware test; use docs for actual wiring.

## Next step for the owner
Approve the corrected recording lines; send EP37 audio for alignment only after the revised narration is recorded.
