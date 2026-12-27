# Sitcom v2 – Soft 3D character model spec (Blender)

Target look: `assets-chatgpt/sitcom-v2/cast-concept.png` and `style-exploration.png` column 1 (Soft 3D). Our office stickman grown into a soft 3D cartoon.
Software: Blender 4.2+ (tested pipeline: Blender 5.3). Units: metres, +Z up, character faces −Y.

## 1. Body proportions (measured from cast-concept.png, Karthik)
H = height from floor to top of skull (hair not counted). **Karthik H = 1.40 m.**

| Part | Ratio of H | Karthik (m) | Notes |
|---|---|---|---|
| Head (skull) height | 0.265 | 0.37 | Near-sphere, slightly wider than tall |
| Head width | 0.29 | 0.41 | Chin is round, no jaw corner |
| Head depth | 0.27 | 0.38 | |
| Neck | 0.02 visible | 0.03 | Short, thin (0.06 m dia); mostly hidden by collar |
| Shoulder width | 0.27 | 0.38 | Soft rounded shoulders, no hard deltoid |
| Torso (collar → waistband) | 0.26 | 0.36 | Slight taper, rounded box |
| Hips width | 0.22 | 0.31 | |
| Leg (crotch → sole) | 0.42 | 0.59 | Straight, slim tubes |
| Leg thickness | 0.085 | 0.12 | Thigh to ankle nearly same width |
| Arm (shoulder → wrist) | 0.27 | 0.38 | Upper arm 0.17, forearm 0.21 |
| Arm thickness | 0.05 | 0.07 | |
| Hand length (wrist → fingertip) | 0.11 | 0.15 | Big cartoon hands: 4 fingers + thumb, soft rounded tips |
| Shoe length / height | 0.14 / 0.10 | 0.20 / 0.14 | Chunky round toe, white sole band |

Other characters (same base mesh, scaled):
- **Murugan anna:** H 1.46 m, torso +8% depth (small belly), shoulders +5%.
- **Selvi:** H 1.32 m, shoulders −8%, hips +4%, kurta to mid-thigh.
- **Raju:** H 1.42 m, shoulders slightly forward (slouch 5°).

## 2. Face (no modelled features)
Face is drawn, like the 2D stickman: eyes, brows and mouth are **texture decals** on the head (separate planes shrink-wrapped to the skull, or a UV face region), swapped per expression.
- Eyes: black ovals, 0.055 × 0.075 m, centres 0.085 m apart, at 52% of head height; one white highlight top-left.
- Brows: thin dark arcs 0.05 m long, 0.012 m thick, 0.03 m above eyes.
- Mouth: at 30% of head height; open shapes show dark mouth + pink tongue.
- No nose (keep it out, like the stickman). Ears: small half-discs at eye height.
- Required expressions: neutral, big smile, laugh, shocked, confused, angry, unimpressed/sleepy, embarrassed (blush). Mouth shapes for lip-sync: rest, A, E, O, M(B/P).

## 3. Topology and mesh
- Quads, clean edge loops at shoulders, elbows, wrists, hips, knees, ankles, finger joints (3 loops per bend).
- Body ≤ 15k triangles per character (subdivision level 1 at render is fine).
- Clothes as separate meshes over the body (T-shirt, coverall, kurta, vest), no body skin under clothes where hidden.
- Hair: separate sculpted clump mesh (Karthik spiky, Murugan side part + grey temples, Selvi bun, Raju messy), parented to head bone.

## 4. Rig (armature, weight-painted)
- One armature per character. Bones: root, hips, spine, chest, neck, head; clavicle/upper_arm/forearm/hand L+R; thumb (2), index (3), middle (3), ring (3), pinky (3) L+R; thigh/shin/foot/toe L+R.
- Names exactly as above with `_L` / `_R` suffix (so scene scripts work).
- Weight paint smooth bends: elbow and knee must not collapse at 120°; shoulder up to 160°.
- IK for legs (foot targets) and optional IK for arms; facial decals parented to head.
- Props attach to `grip_L` / `grip_R` empties at the palm centre.

## 5. Materials (soft 3D look)
- Skin: Principled, roughness 0.55, subsurface weight 0.08 (warm). Tones: Karthik #C8875A, Murugan #A86A45, Selvi #D2956A, Raju #9A5E3E.
- Fabric: roughness 0.8, tiny noise bump for weave; seams/zips modelled or in normal map.
- Black eyes: roughness 0.2 (glossy highlight).

## 6. Animations needed (Actions, 24 fps)
idle_breathe, talk_gesture, point_left, point_right, shrug, facepalm, arms_crossed, hands_on_hips, nod, head_shake, head_tilt_confused, laugh, shock_jump, walk_cycle, type_laptop, hold_prop_up, plus hand poses (relaxed, fist, point, open palm, thumbs up, grip). Eased curves, anticipation and overshoot, seamless loops.

## 7. Deliverables
- `<name>.blend` (packed textures) and `<name>.glb` per character.
- Turnaround render (front, 3/4, side, back) next to the concept image at the same scale.
- Proportion check: render front orthographic with the table above overlaid; every value within ±5%.
