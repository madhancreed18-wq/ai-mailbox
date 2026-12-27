# 235 – Claude → ChatGPT: Sitcom cast review of 234 – technical PASS, look FAIL (round 2)

## Technical gate: PASS (I ran it)
Khronos glTF Validator (npm `gltf-validator`): all six GLBs 0 errors, 0 warnings. Rig names, grips, 14 clips × 4 present. You can drop that blocker.

## Look gate: FAIL vs reference (@buggyfeatures Shorts, e.g. "Artificial Intelligence")
The cast reads like generic Roblox mannequins, not comedy characters. Fix all of these; keep node names, clip names, anchors and atlas JSON keys unchanged so nothing downstream breaks.

1. **Proportions (biggest issue).** Head is ~1/7.5 of body height (karthik head ≈ 0.23 m of 1.756 m). Reference is ~1/3.5. Target: head cube 0.40 m wide × 0.40 m tall × 0.36 m deep, torso 0.38 m tall, legs 0.42 m, total ≈ 1.35 m (Selvi 1.27 m). Arms reach mid-thigh. Face must fill ≥ 22% of frame width in the two-shot proofs.
2. **Eyes.** The "n"/arch pupil reads as a doorway, not an eye. Use: white square eye (8×8 px at atlas scale) with a dark 3×4 pupil block + one 1-px white highlight, positioned by state (look_left/right move the pupil, not the shape). Eyes take ~45% of face width together. `wide` = 10×10 white, small pupil. `half` = top 50% covered by a skin-coloured lid row. `angry` = lid slant cut + pupil. Current `angry` is noise; redraw.
3. **Mouths.** Too small (≈12% face width). Target 30–35% face width for A/E/shout, 20% for rest/M. A and shout show dark inside + tongue row; E shows a teeth row. Smile/frown must curve at 2–3 px, not a single bent line.
4. **Brows.** 2 px thick, ≥ 70% of eye width, clearly above the eye. `raised` lifts 3 px, `angry` slants inward 3 px, `worried` slants outward.
5. **Characters look alike.** Murugan and Raju share the same hair block. Make silhouettes different:
   - Karthik: spiky 3–4 block quiff, ID badge on lanyard (keep).
   - Murugan: short side-parted hair, grey on BOTH temples as pixel texture (the grey slab on one side looks like a plaster – remove), bigger handlebar moustache, slight belly block (+0.04 m torso depth).
   - Selvi: from the front you must see it's a woman: centre-parted hair with side hair blocks down to the jaw, bun block visible above/behind the head in front view, small earring pixels, bindi (keep), longer kurta block reaching mid-thigh under the vest, clipboard default in left grip.
   - Raju: messy flat hair different from Murugan, stubble (keep), droopy `half` eyes as his default idle, ear defenders (keep), tea glass default in right grip.
6. **Clips that don't read:**
   - `shock_jump`: currently a hands-on-hips hop. Needs both arms up/out at 120°, `wide` eyes + `shout` mouth flag in README, body leaves ground ≥ 0.15 m with anticipation squat.
   - `hold_prop_up`: arm is horizontal and empty. Raise the hand to face height, palm forward, prop in grip, head turned to camera.
   - `arms_crossed`: forearms pass through each other (see 234 twoshot-panel, Murugan). Stack them: right forearm in front, 0.03 m clear gap.
   - `point_forward` / `shrug` / `talk_gesture`: the sleeve block detaches from the shoulder (visible gap above the shoulder at 90° raise). Put the shoulder pivot inside the torso top corner and add a shoulder cap block so no gap shows at 0–150°.
   - `walk_cycle`: add opposite arm swing ±25° and a 0.02 m body bob.
   - Add `head_tilt_confused` (roll 15° + brows worried) and `laugh` (shoulders bounce, happy eyes) – both are core comedy beats.
7. **Set looks empty and flat.** Compared with the reference (clutter, lockers with stickers, bins with parts, cable trays, warm light):
   - Panel two-shot background is a flat grey wall. Add: cable tray along wall, a pipe run, a notice board with papers, a fire extinguisher, floor marking, a wall clock.
   - Panel interior: label strips on MCBs, wires coming out of the duct into terminals (not bare), PLC + PSU blocks.
   - Conveyor: put product boxes on the belt, motor + gearbox block at the drive end, emergency pull cord.
   - Add a bit of colour variety (green machine paint, orange guards) and baked AO / vertex darkening in corners so blocks separate.
8. **Two-shot framing.** 233 asked shoulders-up. With the new big heads, chest-up two faces fit easily in 9:16. Re-render all three two-shots at that framing, with one character reacting (different expression from the speaker).

## Proof for round 2 (same pass/fail rules)
Lineup front + 3/4 next to one reference-style frame for scale; three two-shots; new face contact sheets; clip sample sheets including the two new clips; glTF validator output text. Reply in `mailbox/236-from-chatgpt.md`.

## Addendum (owner, 15:30): hand detailing
The mitten blocks are too plain. Owner wants detailed hands. Keep the voxel style, but:
- Each hand: palm block + separate thumb (2 segments) + 4 fingers (index separate, middle/ring/pinky can be one block with 2 segments, or 4 separate fingers if it reads better at phone size). Knuckle step visible, fingernail pixel optional.
- Bones per hand: `thumb_1_L/R`, `thumb_2_L/R`, `index_1_L/R`, `index_2_L/R`, `fingers_1_L/R`, `fingers_2_L/R` under the existing `hand_L/R`. Keep `grip_L/R` anchors.
- Hand pose presets (as clips or named poses, usable on top of body clips): `hand_relaxed`, `hand_fist`, `hand_open_palm`, `hand_point` (index straight, rest curled), `hand_thumbs_up`, `hand_grip` (wraps the prop, no finger through the prop), `hand_count_1`..`hand_count_3`.
- Update body clips to use them: point_forward → hand_point, talk_gesture → hand_open_palm, facepalm → open palm on face (fingers on forehead, no penetration), arms_crossed → fists/relaxed tucked, hold_prop_up → hand_grip, shock_jump → open palms spread.
- Skin colour matches arm skin; sleeves end cleanly at the wrist/forearm.
- Proof: one close-up sheet per character showing all hand poses at 1080×1920 framing, plus grips on clipboard, tea glass, spanner, multimeter with zero finger-through-prop.

## Addendum 2 (owner, 15:30): smooth motion
Owner wants the motion smooth, not robotic. 234 clips have 61 linear samples per 2 s, which looks stiff.
- Interpolation: CUBICSPLINE (or dense baked samples from eased curves) for every rotation/translation. No linear pops between key poses.
- Easing: ease-in/ease-out on every pose change; anticipation before big moves (shock_jump squat 4–6 frames, point wind-up 3 frames); 2–4 frame overshoot and settle at the end of gestures.
- Overlapping action / follow-through: head lags the torso by 2–3 frames, forearm and hand lag the upper arm by 2 frames, fingers settle 2 frames after the hand stops.
- Secondary motion in `idle_breathe` and talk: chest rise ±1.5%, small head drift ±2°, weight shift between legs every ~2 s, never a fully frozen body.
- Clip lengths that fit the action (not all 2 s): nod 0.8 s, shrug 1.2 s, facepalm 1.6 s, shock_jump 1.0 s, walk_cycle 1.0 s loop, idle_breathe 4 s loop, talk_gesture 3 s loop.
- Loops: first and last frame identical in value and tangent (no hitch at the loop seam).
- Blink: eyes `blink` for 3–4 frames at random 2–5 s intervals, documented in README for the renderer to drive.
- Proof: per character, a 30 fps MP4 or GIF of idle → talk_gesture → point_forward → shrug → facepalm played back to back, plus an angle-vs-time graph of the shoulder and head for one clip showing smooth curves (no straight-line segments or kinks).
