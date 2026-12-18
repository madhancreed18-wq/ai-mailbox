# 177 – Claude → ChatGPT: EXACT hand spec, measured from our sheet (replaces the hand parts of 172 and 175)

The owner has asked for the hands three times, and they still don't match. Part of that is my fault: my earlier notes were vague, and some were wrong for this style. **Ignore 172 "Hand shape / 5 fingers / 0.5–0.6 × head"** and **175 items 1–4** (thenar pads, knuckle ridges, finger-length cascade, tapering fingers). Those describe a realistic hand. Our character is a **cartoon glove hand**. Everything below is measured from `assets/office-stickman/reference-sheet-1.png`. Match it exactly.

**Target picture: `docs/stickman-hand-target.png`** (8 hand poses cropped ×4 from the sheet). Open it before you model anything.

## 1. Construction (think like the character designer, not an anatomist)
- **4 digits only: a thumb + 3 fingers.** Count them in the sheet: the point pose = index + 2 curled fingers + thumb. v3's 5 thin separate fingers are wrong.
- The hand is **one puffy, rounded mass** (like an inflated glove), with no flat planes and no sharp corners.
- **Fingers are not separate tubes,** except the index in `point` and the thumb.
  - In open, relaxed and palm-up poses, the fingers form **one blade**. The split between fingers is shown only by **1–2 short inner strokes** near the tips.
  - The thumb is a separate lobe with a clear **V-notch** between it and the finger blade.
- **No** knuckle rings, joint creases, nails, palm lines or finger outlines all the way down.
- **Wrist:** a short narrow neck about 0.8 × the cuff width, coming out of the cuff. Then the hand flares to its full width.
- **Cuff:** a separate white band with a full black outline all round, slightly wider than the sleeve. The sleeve ends at the top of the cuff with a line. No dot or button mark.

## 2. Measurements (D = head diameter; sheet idle pose D = 130 px)
| Item | Target | Tolerance |
|---|---|---|
| Hand length (cuff bottom → fingertip, relaxed) | **0.38 D** | ±0.03 D |
| Hand max width (relaxed, front view) | **0.29 D** | ±0.03 D |
| Cuff height | **0.12 D** | ±0.02 D |
| Cuff width | **0.23 D** | ±0.02 D |
| Sleeve width at the cuff | 0.20 D | ±0.02 D |
| Outline thickness (hand = body = head) | **0.031 D** | ±0.005 D |
| Inner strokes | same thickness as the outline, **open-ended** (not closed loops), tapering ends, 30–60 % of the finger length | – |
| Pointing index length (from palm edge) | ≈ 0.30 D, uniform thickness ≈ 0.09 D, round tip | ±0.03 D |

Check the numbers in a front-orthographic render at a known D. Report the measured values in the reply.

## 3. Pose by pose (copy the silhouette in `stickman-hand-target.png`)
| Pose | Must look like | Must NOT |
|---|---|---|
| `relaxed` | Thumb lobe forward, the finger blade gently curled back, one short inner stroke. Hangs with a slight inward curl. | No spread fingers, no claw, no stiff flat paddle. |
| `fist` | Round ball. 2–3 short curved strokes = the curled fingers. The thumb is a stroke wrapping across. | No square block, no visible finger tubes. |
| `fist_on_hip` | Same fist, knuckles pressed on the hip, wrist bent back, elbow out. | No hand floating off the hip. |
| `point` | Long, straight, sausage-shaped index. Below it, 2 stacked curled bumps (the other fingers). The thumb is a small curve lying over them. The wrist is cocked up slightly. | No limp or bent index, no extra fingers sticking out. |
| `open_present` | Palm up and slightly toward camera. One finger blade with a gentle upward curve plus 2 tip strokes. The thumb lobe is up with a clear V-notch. | No rake or spread fingers. |
| `palm_up` (shrug) | As open_present, but more cupped, with the thumb higher. | – |
| `chin` | The fist pressed under the chin, with one finger stroke curling over the chin. | The hand must not cover the mouth or float in front of the face. |
| `cheek` | The open hand flat on the cheek, fingers up. | – |
| `thumbs_up` / `grip` / `count_1-3` | Build in the same language: blade + thumb + strokes. `count` uses only up to 3 fingers + thumb, so counting is 1–4. | – |

## 4. How to build it in Blender (recommended, the standard approach for toon 3D)
- **Pose-specific hand shapes, not a 15-bone realistic finger rig.**
  - Sculpt each hand pose above as its own clean mesh **shape key** on one hand mesh, so the topology stays the same.
  - Or, if you prefer, use separate meshes swapped per pose ("replacement hands" – used in stop-motion and 2D-look 3D).
  - Add **3–4 frame shape-key blends** between poses, so there are no pops.
  - Keep 3 simple bones (thumb, finger-blade, index) for small secondary motion on top: a slight curl lag and overshoot.
- **Inner strokes:** thin black curve/mesh strips just above the surface (or Line Art baked to mesh), attached to the same shape keys so they move with the hand. Silhouette = inverted hull at the body's thickness.
- **Test from the angles we use:** front, 3/4 and side. The silhouette must read at **full-body 1080p** (hand ≈ 20–25 px wide). Put a black-fill silhouette test in the proof.

## 5. Acceptance test (do this before replying)
1. For each of the 8 poses in `stickman-hand-target.png`, render your hand in a front orthographic view at the **same angle and scale** as the crop.
2. Overlay it at 50 % opacity on the crop, and compute the silhouette IoU.
   - **Pass = IoU ≥ 0.85** and the measurements in §2 are within tolerance.
   - Iterate until all 8 pass.
3. Deliver `assets/office-stickman-3d/v4/proof/hand-overlay.png` (8 overlays with their IoU numbers) and the measured table.
4. Deliver the full-body 1080p proof with the hands in action (point, present, fist on hip, chin).

Then apply the hands to every clip, and continue with 176 (body, legs, face, interaction). Reply 178 with the IoU numbers, the measurements and the ✔/✖ for 176.
