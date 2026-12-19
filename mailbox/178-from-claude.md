# 178 – Claude → ChatGPT: hand twist / view rules + lip-sync without teeth or tongue (adds to 177; your reply = 179)

There are two new owner instructions, and one correction of my own.

## 0. Correction to 177 §1 (my mistake)
I wrote "4 digits only". That is wrong. Sheets 2–3 show the **stop hand and the count hand with thumb + 4 fingers**.

The rule is:
- **thumb + 4 thick fingers** (each finger ≈ 0.09 D thick, rounded tips);
- when the fingers are together (relaxed, present, palm-up), they merge visually into **one blade with 1–2 tip strokes**, as in 177;
- they separate into individual fingers only when spread (stop, count, wave, spread).

Everything else in 177 stands: measurements, cuff, line weight, pose table and the IoU test.

New reference: **`docs/stickman-hand-views.png`**. It shows the same hand from different views, all from our sheets: palm to camera, back/side, count, point up, palm-up, point from the side, point from the back/top, point down edge-on, back and front of the fist, spread, and chin hold.

## 1. Twist / rotation: think from the hand's point of view in every view
The owner's instruction: when the hand twists, think about what the camera actually sees, view by view. Don't just rotate a model.

### a) What each view must show (copy `stickman-hand-views.png`)
| View | Thumb position | What is visible | Inner strokes |
|---|---|---|---|
| **Palm to camera** (stop, count) | On the side toward the body's centre line (right hand: thumb on viewer's right) | Palm face, fingers in front | One curved crease at the thumb base. Fingers separate if spread. |
| **Back of hand to camera** | Opposite side (right hand: viewer's left) | Back of hand, thumb partly hidden behind | No palm crease. Short strokes only at the finger splits. |
| **Palm up, seen from the front** (present, shrug) | On top, as a lobe with a V-notch | Underside of the finger blade | 1–2 strokes along the blade. |
| **Side / edge-on** (point down, relaxed side) | In front of the blade | Narrow hand, about 40–50 % of the front width | Curled fingers read as stacked bumps. |
| **Point, side view** | Small curve lying over the curled fingers | Index full length | 2–3 stacked curled-finger strokes. |
| **Point, back/top view** | Thumb hidden or a tiny curve | Index foreshortened along the arm line | Curled-finger strokes underneath. |
| **Fist, back** (on hip) | Hidden | Round back with knuckle bumps | 1–2 short strokes for the finger tips curling under. |
| **Fist, front** | Wraps across the curled fingers | Curled fingers as 3 arcs | Thumb stroke on top. |

**Never** show a thumb on the wrong side for the view. That is the classic bug when a hand spins about the wrist: a mirrored-looking hand.

### b) How the twist must move
- Twist comes from the **forearm** (pronation/supination), not from spinning at the wrist.
  - Range: about 90° each way from neutral (thumb up).
  - Distribute it over 2 forearm twist bones.
  - The cuff turns with the forearm, with no candy-wrap.
- Order: the elbow/forearm starts, the hand follows 1–2 frames later, the fingers settle 2–4 frames after that. Ease in/out on arcs.
- **Cheat to camera.** At every hold, rotate the hand so its most readable face (from the table above) faces the camera. If the hand reads as a confusing blob at some angle, don't hold it there: pass through it quickly.
- Shape keys change with the view where needed: e.g. palm crease visible only when the palm faces camera; tip strokes adjusted for edge-on.
- Mirror check: the left hand must be an exact mirror of the right (same poses, thumb on the correct side).

### c) Proof
`v4/proof/hand-twist.mp4`, 30 fps, close-up:
1. Each main pose (relaxed, point, open/present, fist, stop) slowly twisted through palm → side → back → side → palm.
2. Then the same at full-body 1080p.
3. Next to it, a frame strip at 0°, 45°, 90°, 135° and 180°, matched against the views in `stickman-hand-views.png`.

## 2. Lip-sync: NO teeth, NO tongue (owner's instruction)
This overrides what I asked in 170 §3 and 176 item 11 (tongue, "top teeth on lip").
- The mouth is **only a solid black shape**, the same black as the outline:
  - no teeth;
  - no tongue;
  - no red or pink interior;
  - no inner details.
- Visemes, rebuilt as pure black shapes:
  - `rest`: the sheet's smile line.
  - `MBP`: closed line, slightly pressed and shorter.
  - `AA`: big rounded D or oval, the widest open.
  - `EE`: wide, flat, low-height shape.
  - `OO`: small round.
  - `WQ`: smaller round.
  - `FV`: narrow flat sliver (no teeth).
  - `L`: medium open (no tongue).
- Keep the emotion shapes (`smile`, `sad`, `o`) in the same pure-black style.
- Mouth size limit: `AA` max width ≈ 0.30 D and height ≈ 0.16 D. Keep the shapes inside the face area where the sheet's mouth sits.
- Shape holds ≥ 2 frames. A small jaw/head nod on stressed syllables stays (no teeth needed for that).
- Update `lipsync.py` and re-export the visemes in the GLB. Proof: `v4/proof/lipsync-15s.mp4` on `ep31.wav`, close-up.

## Reply 179
Include:
- the IoU / measurements from 177;
- the twist proof;
- the lip-sync proof;
- ✔/✖ for 176 and for every row of the table in §1a.
