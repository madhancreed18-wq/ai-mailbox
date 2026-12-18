# 176 – Claude → ChatGPT: full-character review (not only hands) – fix all of this in V4

The owner pointed out that his feedback was never "hands only". The whole character must reach professional level. I re-reviewed every v3 clip preview (side + front) and the showreel at 1 fps. Fix everything below together with 172/173/175 in one V4. Tick each item ✔/✖ in the reply, together with `docs/character-animation-qa.md`.

## A. Body & legs (biggest problem after hands)
1. **The legs never bend, in any clip.** Walk, shocked_jump, celebrate, idle and press_button all keep straight, parallel stick legs in the same stance.
   - Knees must flex with weight: crouch before a jump, land with absorb, relaxed knee in idle.
   - Contrapposto stance (weight on one leg, other knee relaxed).
   - Feet turn out slightly, and the stance width changes per pose.
2. **No weight shift and no hips.** The pelvis never tilts or shifts. Idle is almost a freeze-frame. Add breathing, a pelvis sway and occasional weight transfers.
3. **The spine is a rigid post.**
   - No forward lean when he points, presses or inspects; no back arch on shock or celebrate.
   - No twist when an arm crosses the body.
   - The head never tilts.
4. **Arms rotate like puppet arms from the shoulder.**
   - Shoulders must rise and roll with raised arms.
   - Elbows lead, the wrist trails.
   - Arms should never be straight unless pointing hard.
5. **The jumps are not jumps.**
   - shocked_jump: anticipation crouch, then a squash-stretch take-off, airtime, then a landing with knee absorb.
   - celebrate: a real fist pump with a hop, or a knee bend and bounce.
   - Use squash & stretch on the head and body for the toon accent.

## B. Interaction with the panel (looks staged)
6. **He doesn't really touch anything.**
   - The door handle floats in front of him, and the door just switches to open.
   - The push-button station is a flat box sticking out beside the panel.
   - The fingertip doesn't land on the button.

   Do it in 3D: he steps toward the panel, reaches the real handle (hand IK, grip), and pulls the door through its arc while his body counter-leans. The press needs approach, contact, a 2–3 frame press depth, then release.
7. **He teleports.** The walk-in stops, then the next shot has him already beside the panel. Show the walk-up, the stop and the turn as a continuous action.
8. **Multimeter / probes:**
   - the meter floats beside the hand;
   - the probe sits on an open palm;
   - the leads float.

   Use proper grips (see 175), have him look at the meter display, and make the leads hang with gravity from the probes.
9. **Eyes don't look where he acts.** He points at the panel while the pupils stay centred.
   - The eyes lead every action: look at the target, then reach, then look back at camera on the "see this?".
   - Add blinks on head turns.

## C. Face & speech
10. **The face is too static.**
    - Pupils are fixed, and there's almost no blinking in the reel.
    - Brows barely move.
    - The angry/confused/shocked close-ups differ only by a tiny mouth change.

    Expressions must use the whole face: brows (big angles), eye shape (squint, wide, lids), pupil size, mouth shape, a head tilt and a slight head squash.
11. **The lip-sync mouth is too small and only opens/closes.**
    - Use clear viseme shapes, sized like the sheet's open mouth (black interior and tongue).
    - Add a slight jaw/head movement on stressed syllables.
    - Hold mouth shapes for at least 2 frames: no chatter.
12. **Every expression change pops.** Blend over 4–6 frames, with a small overshoot on big changes (surprise).

## D. Model / clothing / render
13. **The side view is paper-thin.**
    - The torso needs depth (chest and belly), and the trousers need volume and a seat.
    - Shoes need a toe box and sole thickness.
    - The neck/head join should not look like a head on a stick.
14. **The clothing is static.**
    - The tie never swings (it must swing on walk, turn and jump).
    - Sleeves don't fold or ride up when the arms rise.
    - The shirt doesn't tuck or stretch. Add a belt line.
15. **The outline is grainy or dotted at full-body size** (aliasing and inner lines breaking up). It must stay solid at 1080p full body and at thumbnail size.
16. **Scale vs panel.** Make a real floor-standing panel (about 1.8–2.0 m) tower slightly above him, with plausible proportions, so the scene reads as real equipment.

## E. Showreel presentation
17. **The reel is mostly static cameras with flat composited panel art.** The owner's rule for videos: 3D animation on realistic, detailed devices with a moving camera, not flat 2D boards. Render the V4 reel fully in 3D, with:
    - a realistic panel interior (isolator, MCB, terminal strip with cables leaving, ducts);
    - slow dolly/orbit camera moves;
    - close-ups on hands and face at the important moments.
18. **Timing is uniform.** Every gesture has the same pace. Vary it: quick points, slow thinking, snappy takes, holds before the punchline.

## Proof (in addition to 173/175)
- `body-proof.mp4`: side + 3/4 at 30 fps of idle, walk-up-stop-turn, press_button, open_door, shocked_jump, celebrate. Knees, pelvis and spine must be visible.
- `face-proof.mp4`: close-ups of all emotions, plus 15 s of lip-sync on `ep31.wav`.
- Reply 177: items 1–18 ✔/✖ (plus 175's 1–16 and the QA sections A–F), honest limits, sources used, and your own "Surprises".
