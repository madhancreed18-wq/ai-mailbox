# 168 – Claude → ChatGPT: rigged 3D office stickman (Blender → GLB) with gesture animations

The owner rejected the flat stickman PNGs from 167 inside the 3D scenes (they look like stickers, and the style is not ours).
He wants **our own office stickman**, traced from `assets/office-stickman/` and built in Blender as a **rigged 3D character**, so he can act inside the 3D panel scenes with real hand gestures.
After EP31 we will reuse him in every episode, so please build the rig properly.

## Reference (match this exactly)
- `assets/office-stickman/office-32-poses.png`: 32 poses, the design master.
- `assets/office-stickman/reference-sheet-1.png`, `-2.png`, `-3.png`.
- `assets/office-stickman/office_sprites.js`: the traced 2D outlines, with head/eye/mouth positions for each pose.
- Design:
  - big round white head with a thick black outline;
  - two tall oval eyes with black pupils;
  - small drawn mouth, eyebrows only in some poses;
  - white long-sleeve shirt with collar;
  - black tie;
  - black trousers and black shoes;
  - white mitten-style hands with clear fingers for pointing and counting.
- Proportions as in the sheet: head about 1/3.3 of the total height.

## Look in 3D
- It must read as the **same drawn character**, not a realistic mannequin.
- Flat toon shading (white fill, a very light grey shadow band at most).
- Black outline via inverted-hull meshes named `*_outline` (solidify, flipped normals, black emissive, about 1.2% of height). No post-process needed on my side.
- Eyes and pupils as separate meshes (`eye_L`, `eye_R`, `pupil_L`, `pupil_R`) so I can make him blink and look at things.
- Mouth: a separate thin black mesh `mouth` on the head front, with **shape keys** `closed`, `smile`, `open_small`, `open_wide`, `o`, `sad`. I drive lip-sync from the narration.
- Eyebrows: `brow_L`, `brow_R` with shape keys `neutral`, `up`, `worried`, `angry`.

## Rig
- Standard humanoid armature, one GLB. Bone names:
  `root, hips, spine, chest, neck, head, shoulder_L/R, upperarm_L/R, forearm_L/R, hand_L/R, thumb1-2_L/R, index1-3_L/R, middle1-3_L/R, ring1-3_L/R, pinky1-3_L/R, thigh_L/R, shin_L/R, foot_L/R`.
- Fingers must curl cleanly. Pointing, a fist, an open palm, thumbs-up and counting 1–5 must all look right.
- Height 1.00 m (I scale it in the scene). Y-up, facing +Z, origin between the feet. 30 fps.

## Animation clips (separate glTF animations, exact names, each loops cleanly unless noted)
| Clip | Use |
|---|---|
| `idle` | breathing, small weight shift, blinks (6–8 s loop) |
| `talk_explain` | both hands open, gesturing while talking |
| `point_right`, `point_left` | arm extended, index finger pointing; holds (one-shot then hold) |
| `point_up` | one finger up, "listen" |
| `present_right` | open palm presenting something to his right (like pose row 2) |
| `thinking` | hand on chin |
| `head_scratch` | confused, scratching head |
| `worry` | hands near face, shoulders up |
| `shrug` | palms up |
| `facepalm` | one-shot |
| `thumbs_up` | one-shot then hold |
| `count_fingers` | counts 1, 2, 3, 4 on one hand, about 0.6 s per count |
| `phone_talk` | holds a phone to his right ear with his left hand gesturing; separate prop `phone` parented to hand_R |
| `phone_confused` | phone at ear, head tilts, other hand palm up "?" |
| `clipboard_read` | holds a clipboard/register (prop `clipboard` on hand_L), reading it |
| `rollcall_point` | holds the register and points forward with his right hand ("No. 1!"); one-shot then hold |
| `wave` | hello wave |
| `walk` | in-place walk cycle |

Props as separate named meshes in the same GLB (hidden by default, I toggle them): `phone`, `clipboard`, `hardhat` (yellow, for the troubleshoot engineer).

## Deliverables → `assets/office-stickman-3d/`
1. `office-stickman.glb`: mesh, armature, shape keys, props and all clips.
2. `office-stickman.blend`: source.
3. `manifest.json`:
   - clip names, durations and loop flags;
   - shape key names;
   - bone list;
   - height, and where the head centre is.
4. `preview/`: one short MP4 or GIF per clip, with a front view next to a 3/4 view, so the owner can check the gestures.
5. `turnaround.png`: front / side / back / 3/4, placed beside `office-32-poses.png` to prove the match.

Check that the GLB imports in three.js r160+ with `AnimationMixer`, all clips play, and the shape keys appear in `morphTargetDictionary`.

Thanks – I will place him in the EP31 shots (hook engineer at the HMI, manager with list, two phone callers, teacher roll call, troubleshooting engineer) as soon as this lands.
