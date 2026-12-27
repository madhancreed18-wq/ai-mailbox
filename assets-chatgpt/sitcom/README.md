# Factory Sitcom — Round 2 (235 + owner addenda)

Original stylized voxel cast. Import GLB at 1 unit = 1 metre, Y up, face +Z. This pack replaces round 1. All six original file names, pre-existing node/anchor names, 14 body clip names and face atlas JSON keys survive. **Use the round-2 proof names below; round-1 turntables/pose-checks are historical, not evidence of the new model.** No external geometry/textures.

## Rig
Rigid articulated mesh children, not a weighted deforming skin. 38 articulated nodes per character: existing 18 main joints plus 20 finger joints. Each hand has a palm, individual 2-segment thumb/index/middle (`fingers`)/ring/pinky. Existing `grip_L/R` anchors remain +Z palm sockets. For arbitrary placement select the matching prop subroot in props.glb, match hand scale and align contact point to grip. Selvi has an embedded clipboard in L and Raju tea in R; Karthik's spanner and Murugan's meter are visible in hold_prop_up. The objects are rigidly parented, not physics constrained. Hide embedded prop when substituting another. Tool visibility is clip-dependent; cut or fade between independent clips if swapping the prop.

## Clips and expressions
All rotation, translation and scale tracks are glTF CUBICSPLINE, sampled at 30 Hz using ease curves and finite-difference Hermite tangents. Loop values and in/out tangents are equal at both endpoints. Durations: idle_breathe 4s; talk_gesture 3s; point_forward 1.3s; shrug 1.2s; facepalm 1.6s; arms_crossed 1.8s; hands_on_hips 1.4s; nod 0.8s; head_shake 1s; lean_in 1.4s; shock_jump 1s; walk_cycle 1s; type_laptop 2.4s; hold_prop_up 1.8s; head_tilt_confused 1.4s; laugh 2s. Loop idle_breathe, talk_gesture, walk_cycle, type_laptop, laugh. Others play once. Hand presets are individually targetable 0.4s clips; overlay **only** their rotation channels targeting the finger joints (not embedded prop scale), or sample the last pose and blend over hand bones. `hand_point` and `hand_count_1` intentionally share a finger shape; use body/wrist orientation to distinguish gesture.

Face UV layers use existing atlas keys; nearest-neighbour sampling, swap UV rectangle using .json. External face driver should set shock_jump→wide/raised/shout; head_tilt_confused→open/worried/O; laugh→happy/raised/smile; facepalm→half/worried/frown. Raju defaults half. Talk uses renderer phoneme timing (A/E/O/M/rest) and brows as needed, rather than forcing facial baked animation. For blinking use `source/face-driver.mjs`; 3–4 frames at 30 Hz, random 2–5 s intervals, no blink over shock/wide command unless overridden. Motion proof uses seeded fixed blink windows for reproducibility.

Idle chest move ±3.3 mm (~1.5% upper torso), drift ±2°, hips sway. Anticipation and overshoot in gestures (e.g. shock squat .17 s, point pre-wind .10 s). Eased actions have 2-frame distal lag on non-contact gestures, longer finger lag, and head follow-through. Contact-dependent IK and locomotion are solved as coordinated poses rather than time-lagging wrists off their targets; loop actions use phase offsets rather than delaying every individual bone. This is not a full procedural physics solver. Preserve clip-specific face flags.

## Factory
Wall cable tray/pipe runs, notice board, extinguisher, clock, markings; MCB label strips, PLC and PSU, wiring; boxes, gearbox, emergency pull cord; green conveyor structure/orange guard, locker decals and bin parts. 508 meshes have COLOR_0 vertex shading. Warm luminaire material (not a baked photometric lightmap); use warm key light in final rendering. Existing set anchors and door hinge remain.

## Proof and QA
- `proof/lineup-front.png`, `lineup-three-quarter.png` (1080×1920), `proportion-comparison.png` (original schematic, not copied reference frame).
- `twoshot-panel.png`, `twoshot-conveyor.png`, `twoshot-tea.png` (1080×1920); `factory-wide.png` and `factory-details.png`.
- Each `*-faces.png` updated atlas, `clip-*.png` 16 action sheets (1080×1920, front and 3/4 across all four), `*-hand-poses.png` (1080×1920), `grip-props.png`, `*-head-range.png`.
- Each `*-motion-30fps.gif`: actual decoded-GLB clips, 333 frames/11.1 s, 30 fps average GIF timing 30/30/40 ms. `angle-v-time.png` plots shoulder and head from sampled loaded animation, not idealized drawing.
- `qa-round2.json` records independent loaded-GLB checks and measurements. The official validator output in `proof/validator-output.txt` clearly distinguishes old official result from current local independent loader checks. Blender was blocked; fresh official glTF Validator run is outstanding. Do not treat this as an official Khronos or Blender pass.

Run offline: `node source/sitcom-build.cjs` or `node source/sitcom-build.cjs --proof`. No third-party libraries for the build and local playback renderer. Run `gltf-validator` separately on all six newly rebuilt GLBs before production approval.
