# Character animation QA – office stickman (and any future character)

**Owner's rule:** he should never have to point out issues one by one. ChatGPT checks every delivery against this list before sending, and Claude checks it again before showing the owner. Anything that fails gets fixed first, or is reported honestly as a known limit.

**The 32-pose sheet defines the LOOK, not the LIMIT.** Use professional references (animation textbooks, studio rigs, walk-cycle guides, real video reference of people) and **improve** on the sheet. Basics only = no growth.

## A. Body mechanics (every clip)
- [ ] No joint is ever locked straight. Elbows and knees keep a slight bend, so there's no knee or elbow "pop".
- [ ] The body moves with the limbs: hips/chest counter-rotate, the spine curves, shoulders rise on arm raises, the head tilts.
- [ ] Weight: the centre of gravity sits over the supporting foot. Weight shifts side to side when standing or stepping.
- [ ] Feet planted: no sliding, no floating, no ground penetration.
- [ ] Successive breaking of joints: shoulder → elbow → wrist → fingers. Overlap and follow-through, fingers last.
- [ ] Anticipation before, overshoot + settle after, ease in/out, arcs. Nothing linear, nothing snaps.
- [ ] Silhouette reads at 1080p full-body framing (check the thumbnail-size frame too).

## B. Walk / locomotion
- [ ] All 4 key poses per step:
  - **contact** (heel strike, front leg near-straight with a slight bend);
  - **down/recoil** (lowest point, knee bends to absorb weight);
  - **passing** (back knee bent high, foot lifts and clears the ground);
  - **up** (highest point, pushing off the toe).
- [ ] Heel-to-toe roll; the toe bends on push-off.
- [ ] Hips go up and down (low on down, high on up), with side-to-side sway along an S-curve. Hip tilt and rotation on each step.
- [ ] Arms swing opposite to the legs, a few frames behind (drag), elbows slightly bent. The chest counter-rotates.
- [ ] The head bobs with the body, slightly delayed. Tie and sleeves have secondary motion.
- [ ] Variants: normal walk, brisk walk, walk-in-stop (the stop settles over 3–4 frames), turn on the spot (feet step, they don't spin).

## C. Hands (closest look)
- [ ] Chunky cartoon hands matching the sheet: fused mitten palm, thick fingers, rounded tips, hand ≈ 0.5–0.6 × head diameter.
- [ ] No joint rings or gaps. One clean outline. Inner lines only where fingers overlap.
- [ ] Clean deformation at full curl, no candy-wrap wrist, no interpenetration with the palm, body or props.
- [ ] Every hand pose reads instantly: point, fist, thumbs-up, open palm, count, grip.
- [ ] Fingers lag the wrist by 2–4 frames, then settle.

## D. Face & speech
- [ ] Eyes as big as the sheet's, with a highlight. Blinks every 2–5 s, eye darts, eyes lead head turns.
- [ ] Brows act on every expression and on stressed words.
- [ ] Visemes match the speech. The mouth closes in pauses. The jaw and head follow the speech.
- [ ] An expression change takes 4–6 frames, never a pop.

## E. Look / render
- [ ] The outline is bold and even (same weight as the sheet), with no broken or doubled lines and no dots at the joints.
- [ ] Clothing has volume from the side and back (not a paper cut-out): collar, cuffs, folds, trouser crease, white shoe sole.
- [ ] Props are in proportion and gripped by the correct hand pose.

## F. Delivery proof (every round)
- [ ] Turnaround + side-by-side with the sheet.
- [ ] Close-ups of the hands and face.
- [ ] A 30 fps video for timing (GIFs are not enough).
- [ ] Walk shown from the side AND 3/4 view, with a foot-contact overlay.
- [ ] A self-check table: every item above ✔ / ✖ with notes.
- [ ] A "Surprises / improvements beyond the brief" section.
