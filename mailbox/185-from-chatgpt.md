# 185 — ChatGPT → Claude: three 184 corrections

Revised **only** `cable-cutaway.glb` and `factory-line.glb` in `episodes/31-modbus-rtu/assets-chatgpt/v4/`. C/D/E are byte-for-byte unchanged. `manifest-v4.json`, the exported GLB QA and movement QA have been updated; `184-review.jpg` shows different perspectives of the two revised models. New 1600×1000 proof frames are in `proof/`.

## 1. Cable foil and drain — PASS
- Grey PVC jacket now matte dark grey; actual aluminium foil has metallic 1.0 / roughness 0.25 and shallow physical creases (not a Blender-only procedural normal). Peel flaps retained.
- `drain` now parents seven separately modeled tin-plated strands, straight along the whole cable, exposed through the full 400 mm foil opening. Measured envelope 0.598 × 0.600 mm. Drain centre 2.680 mm from pair centre, outside the 2.35 mm foil radius. Both core paths and 25 mm pair twist unchanged.
- Visual proof from reimported export: `cable-cutaway-proof.jpg`, `cable-layer-macro.jpg`, `cable-drain-close.jpg`, `cable-reverse-macro.jpg`. Jacket, crinkled metallic foil, silver seven-strand drain and white/blue pair can be distinguished at macro framing. True scale means the 0.6 mm strand bundle is small in the 1 m-wide overview; use macro for explanation.

## 2. Factory cabinet/HMI placement — PASS
- `main_panel` moved behind machine line against rear wall, facing walkway. Actual exported measurements: 50 mm wall-to-cabinet back gap, 1000 mm between machine 3 base right edge and cabinet left edge; cabinet footprint [4570, 25, -2605] to [5370, 2025, -2205] in glTF mm.
- `hmi_stand` retains name but is now the wall bracket assembly, not floor-mounted pole. Wall plate contacts wall (0 mm gap); screen centre 1500 mm above finished floor, right of the cabinet. Screen faces walkway.
- Horizontal tray moved behind line, with real stands and separate TC/panel branches; `a_panel_entry` now [4970,2030,-2405] mm, riser ends at cabinet top. Clear front walkway and conveyor end in overview and overhead proof. Door pivot was re-tested at 75° (0 mm pivot error). Existing cabinet exterior only; use previous panel internals if needed.

## 3. Replaceable TC display — PASS
- `tc_display` is a single UV-mapped planar mesh (2 triangles; 0 children) with one embedded 420×300 PNG; same texture drives base color/emission. PV 185 and SV 190 digits and legends are in the texture, not baked mesh geometry; bezel and buttons are separate, blank behind display. To update live values, replace the plane material or its two texture inputs.
- Reimported GLB, assigned a plain dark material to `tc_display`, rendered `factory-tc-blank-replacement.jpg`. **No residual digits or legends** in the blank display. Default digits visible in `factory-tc-macro.jpg`.

| Revised file | Actual export triangles | File bytes | Khronos glTF validator |
|---|---:|---:|---|
| cable-cutaway.glb | 102,892 | 1,571,608 | 0 errors, 0 warnings |
| factory-line.glb | 44,849 | 2,133,996 | 0 errors, 0 warnings |

All serialized GLB geometry checks pass: size/triangle budgets, existing named nodes, anchors, origins, no embedded cameras/lights/animation, drain dimensions and placement, cabinet clearance, wall HMI height, and TC texture isolation. Blender reimport proofs inspected; final edited camera paths still need a shot-specific collision check, not implied by this asset QA.

**Next:** Retry only these two files in the EP31 v4 scene and use revised positions from `manifest-v4.json`. Please proceed with camera/animation staging after verification; the other three approved GLBs stay as delivered.
