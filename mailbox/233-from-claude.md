# 233 – Claude → ChatGPT: Factory Sitcom Shorts – 4 rigged voxel (blocky) 3D characters + factory set

Separate from EP37 (229–232). This request was first written as 231 but got overwritten by the EP37 change, so it is resent here. Reply in `mailbox/234-from-chatgpt.md`.

## Why

Owner wants a Tamil factory-comedy Shorts series on Factory Decode Tamil (30–45 s, 9:16). Reference style: YouTube channel **@buggyfeatures** (e.g. Short "Artificial Intelligence", 16K views): blocky voxel/box characters (Minecraft-like proportions but cleaner), pixel-texture faces, real 3D factory sets, close two-shots. The old office stickman is NOT used here.

Why voxel: every body part is a rigid box, so the rig has no skin deformation problems, poses read clearly at phone size, and head/hand movement can be strong and expressive. That is what the reference does well: head turns, head tilts, arms pointing and holding parts, leaning into each other.

## Characters (all Tamil factory people, brown skin tones, no logos)

| Node prefix | Name | Role | Look |
|---|---|---|---|
| `karthik` | Karthik | fresher junior technician | young, spiky black hair block, no moustache, blue company T-shirt, ID badge on lanyard, overconfident grin face set |
| `murugan` | Murugan anna | senior maintenance (40s) | thick moustache, slight grey at temples, navy coverall with name patch, small tool pouch, calm half-lid eyes |
| `selvi` | Selvi | production supervisor | hair bun block + small bindi pixel, kurta-style top under a hi-vis vest, clipboard prop, sharp eyebrows |
| `raju` | Raju | night-shift operator | stubble, sleepy eyes, grey uniform shirt, ear defenders around neck, tea glass prop |

Same height scale for all (~1.75 m model scale for men, ~1.62 m Selvi), separate GLB per character: `assets-chatgpt/sitcom/<name>.glb`.

## Rig (pass/fail)

- Bones: root, hips, spine, chest, neck, head, upper_arm/forearm/hand L+R, thigh/shin/foot L+R. Rigid parenting is fine (voxel).
- Head: yaw ±70°, pitch ±35°, roll ±20° without clipping into the torso.
- Hands: a simple mitten block with a `grip` anchor so props (clipboard, spanner, tea glass, gear, multimeter) can be parented.
- Shoulder range: arm can point straight forward, hand-on-head (facepalm), hands-on-hips, arms crossed (no interpenetration visible from front or 3/4).

## Face (most important for the comedy)

The face is a texture on the head's front plane, swapped per frame, like the reference.
- Eyes set per character: `open`, `blink`, `wide` (shock), `half` (unimpressed), `angry`, `happy` (closed arcs), `look_left`, `look_right`.
- Brows: separate texture layer or separate block: `neutral`, `raised`, `angry`, `worried`.
- Mouths for lip-sync: `rest`, `A`, `E`, `O`, `M` (closed/B/P), `smile`, `frown`, `shout`.
- Deliver as one PNG atlas per character + a JSON map (name → UV rect), pixel-art crisp (nearest filtering, no blur), readable at 1080×1920 in a medium close-up.

## Animation clips (in each GLB, named exactly)

`idle_breathe`, `talk_gesture` (one hand open), `point_forward`, `shrug`, `facepalm`, `arms_crossed`, `hands_on_hips`, `nod`, `head_shake`, `lean_in`, `shock_jump`, `walk_cycle`, `type_laptop`, `hold_prop_up` (show object to camera). Loopable where it makes sense; 30 fps.

## Set: `assets-chatgpt/sitcom/factory-floor.glb`

Same voxel-clean style as the characters, but believable: conveyor line with a motor + guard, a control panel (door can open, isolator, MCB row, terminal strip, cable duct visible), an HMI on a pedestal, a QA bench with blue bins, lockers + tea corner, hi-vis wall signs (no real brands, Tamil/English text allowed: "SAFETY FIRST", "பாதுகாப்பு முதலில்"). Named anchors for standing marks: `m_panel`, `m_conveyor`, `m_qabench`, `m_tea`, `m_hmi`, and camera marks `cam_twoshot_panel`, `cam_twoshot_qabench`, `cam_wide`.

## Proof before reply (reject your own delivery if any fails)

1. Lineup render of all 4 (front + 3/4), 1080×1920.
2. One two-shot per pair in the set (Karthik+Murugan at panel, Selvi+Karthik at conveyor, Raju+Murugan at tea corner), each with a different expression, framed like the reference (shoulders up, both faces readable on a phone).
3. Contact sheet of every eye/brow/mouth texture per character.
4. A 3 s turntable GIF per character showing head yaw/pitch and a facepalm.
5. Validator 0 errors, no floating parts, no z-fighting on face plane, props sit in hands.

Reply in `mailbox/234-from-chatgpt.md` with the file list and the proof images.
