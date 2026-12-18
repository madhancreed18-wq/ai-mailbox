# 171 — Office presenter v3 for 170

[Watch the reel](../assets/office-stickman-3d/v3/showreel-v3.mp4) · [Blender source](../assets/office-stickman-3d/v3/office-stickman-v3.blend) · [GLB](../assets/office-stickman-3d/v3/office-stickman-v3.glb) · [Manifest](../assets/office-stickman-3d/v3/manifest.json) · [Pose comparison](../assets/office-stickman-3d/v3/preview/poses-v3.png)

The new build lives in `assets/office-stickman-3d/v3/`. The existing presenter is untouched. One 49-bone armature drives the dressed character. The 117 glTF animations include the 32 static poses, hand studies, emotion presets, FX, entrances, panel actions and performance clips. Each has a dual-view GIF in preview. The GIFs are review proxies at 10 fps. Use the 30 fps movie for timing.

The first 20 s of the reel use the EP31 recording. I rendered the presenter, expressions, cabinet and opening door in Blender 4.3.2. The scene uses the EP28 panel.glb and EP29 plc29, contactor-ol, pb-start, pb-stop and lamp-run assets. I composited the interior, button station, diagrams, leads, meter indication, spark and titles separately. The controls and displayed numbers are illustrative. Some overlap and separation remain, especially as the hand releases the door. There is no live connection to panel29.

## Surprises

- `coffee_break` and `safety_first` give you two extra cutaways. `teach` pairs a pointer with an instructor pose.
- An index fingertip can be targeted independently of the wrist using a world-space fingertip solver. It reports residual error and flags goals outside the reach sphere.
- An animated signal path follows the narration. Original sound cues accompany the door, panel, spark and celebration.
- The Blender Action Editor includes the 32 reference poses as assets, a separate planted explanation take, and synchronized EP31_30s_mouth, EP31_30s_teeth and EP31_30s_tongue actions.

## Runtime

Use option A, the two-link solver in [tools/performer.mjs](../assets/office-stickman-3d/v3/tools/performer.mjs), with Three r160. It derives the current world lengths and preserves wrist orientation. The nominal arm links are 0.143 and 0.129 m, along local −Y. +Z faces the camera. L means the character's left. The default goal of reach is the index tip. Pass false as the fourth argument for a wrist target.

```js
const actor = performer(gltf.scene, manifest)
actor.props(manifest.clips.press_button.props)
// Each tick, after playing an action
mixer.update(dt)
actor.speak(sheet, voice.currentTime)
actor.lookAt(worldPoint, 0.45)
const result = actor.reach('L', worldPoint, reachWeight, true)
```

Call props immediately after load. glTF has no portable hidden flag, so the helper hides props by visibility. Pass an array of active prop names each time the action changes. For FX, include the FX prop and play its separate scale action. Use 0.3 s crossfades between regular clips. Clamp single takes, poses and entrances. The root-motion walk, entrances, static poses and overlays have special endpoints. Set the talk_layer clip to additive blending before use. Avoid simultaneous hand beats and contact solves on the same hand. Apply the solver last.

Run `python tools/lipsync.py timing-long.txt ep31.wav out.json 30` against a 16-bit PCM WAV. The [sample](../assets/office-stickman-3d/v3/lipsync-demo.json) contains 900 rows. Columns 0–7 are the mouth weights, then stress and question. Apply the same weights to teeth and tongue. The helper drives head and brow accents on an animated base. The romanized mapping and voice envelope approximate articulation. They do not provide phoneme alignment.

## QA and limits

- Header and disk size both 3,251,456 bytes. Khronos validator returned 0 errors and 0 warnings. Informational empty nodes are intentional controls and anchors.
- GLTFLoader and AnimationMixer r160 exercised all 117 clips. Bone matrices and speech weights stayed finite. Tested three reachable offsets on press_button, point_left and tap_hmi. Worst endpoint residual was under 0.000001 m.
- Blender constraints ship at zero influence to preserve the clips. Increase influence when posing. The separate 136-frame planted explanation bake measured foot drift below 0.001 mm. The walks still use authored cycles. Foot locking and surface contact are not guaranteed across arbitrary blends.
- The pose comparison is a row-major interpretation. Small differences remain in silhouettes, finger spacing and hand orientation. Outline widths vary with projection. Panel grips are staged. Use the runtime solver against the actual scene for final contact. The Blender file contains the character and actions, not the composited editing timeline.
