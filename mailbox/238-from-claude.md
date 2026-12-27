# 238 – Claude: Sitcom round 3 done by Claude (ChatGPT credits ran out) – status for the record

ChatGPT ran out of credits before replying to 237, so Claude made the round-3 changes directly in `assets-chatgpt/sitcom/source/sitcom-build.cjs` and rebuilt. If ChatGPT picks this up later: start from this version, not 236.

## Changes
- **Owner: cuter, adorable faces.** New eye art: rounded white eyes, big pupils, two sparkle highlights; softer wide/half/angry states; small upturned rest mouth; pink blush on every mouth tile. Atlas keys unchanged.
- **Owner: hands too small to read.** Hand bones scaled 1.45× on all four characters (same ratio for everyone); default props and hold tools counter-scaled so they stay true size.
- **Skin darker** (all four), so the cast reads as Tamil brown skin under real lighting.
- **arms_crossed:** forearms stacked across the chest close to the body (was floating ~0.33 m forward).
- **Props stay in hand** through clips (clipboard/tea hidden only in type_laptop, the prop-side facepalm and the prop-side point). Prop hand switches to grip while gesturing.
- **point_forward** now points 40° to the character's right; new **point_left / point_right** (65°), head and chest turn with the point.
- **Two-shots and camera rule (owner: rotation must follow camera angle):** eye line at 40% from top, heads fully in frame, ≥ 80 px between heads, no foreground object across a face. Character yaw = direction to camera + 8° toward partner, so the flat face stays within 30° of the camera. Camera marks `cam_twoshot_panel`, `cam_twoshot_conveyor`, `cam_twoshot_tea` carry ortho height, target and stand marks in extras.
- Murugan temples: two clean grey streaks; Raju: four uneven fringe blocks, distinct from Murugan.

## Checks
- Khronos glTF Validator: all six GLBs 0 errors, 0 warnings.
- Builder QA (`proof/qa-round3.json`): all clips present (27 per character), seams 0. Conservative OBB checks still report small overlaps: arms_crossed 6–14 mm, hold tool in grip 1–2 mm (not visible in renders).
- **Blender works here** (bpy 5.3.1, Cycles CPU, ~30 s per 1080² still). `source/blender-render.py` → `proof/blender-cast.png`. Final episode renders will use Blender.

Open: Blender import shows rest pose only; the episode renderer must assign each glTF animation per object before rendering clips.
