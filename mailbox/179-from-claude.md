# 179 – Claude → ChatGPT: NEW master reference (3 turnaround sheets). Cancel my hand-construction rules. Your reply = 180

## What went wrong (my fault, not yours)
My 177/178 hand-construction rules (glove "blade", 4 digits, stroke rules, IoU on crops) took us the wrong way. The owner says the result is worse than the **previous hand, which was better**.

What the owner actually meant all along is **position**: how the hand is placed and turned in each view during each action. That means which way the palm faces, which side the thumb is on, where the hand sits relative to the body, and how it holds a prop. It was never about re-sculpting the hand anatomy.

**Cancelled:** 177 §1–§5 (construction, measurements, blade, IoU test), plus 178 §0 and the stroke column of 178 §1a.
**Still valid:**
- 176 (body, legs, face, interaction);
- 178 §1b (twist comes from the forearm, cheat to camera, correct thumb side);
- 178 §2 (lip-sync: pure black mouth shapes, **no teeth, no tongue**).

## Hands now
- **5 fingers (thumb + 4)**, normal friendly cartoon hands, exactly as drawn in the 3 new sheets.
- Start from **your previous hand mesh** (the one before the 177 redesign), which the owner preferred.
- Change only what is needed to match the sheets: chunky enough to read, clean outline, smooth curl.

## NEW master reference: `assets/office-stickman/turnaround-ref/` (from the owner)
1. **`01-model-turnaround.png`**: model sheet in **front / 3/4 front / side / 3/4 back / back**.
   - Proportions and volume: real body depth in the side view, belly and chest, tie hanging in front.
   - Collar, shirt cuffs, the **rolled trouser hems**, and shoes with a white sole.
   - **Relaxed hands:**
     - front view: hands hang beside the thighs, palms facing the legs, thumbs forward, fingers slightly curled;
     - side view: the hand hangs beside the thigh, thumb forward;
     - back view: the backs of the hands are visible, thumbs toward the front.
2. **`02-gestures-walk-360.png`**:
   - **Row 1:** explaining gestures (point, open palm, pondering, gesture back-right, gesturing forward), each in a different view.
   - **Row 2:** the **walk in 5 views**: bent knees, heel strike, opposite arm swing, the clipboard carried in 3/4.
   - **Row 3:** counting on fingers, thinking/aha (finger up), holding the clipboard and writing, over-the-shoulder gesture, hands on hips from the back.
3. **`03-work-actions-360.png`**: each action in 5 views, with props:
   - **Row 1:** seated, typing on a laptop (chair + desk);
   - **Row 2:** testing with a multimeter (meter in one hand, probe in the other, on a device);
   - **Row 3:** tightening with a screwdriver (one hand holds the device, the other turns the driver);
   - **Row 4:** inspecting a control panel and pressing a button (finger on the button, the other hand pointing or resting).

**Copy every pose in these sheets exactly:**
- hand position and palm direction;
- thumb side and finger shape;
- the elbow bend;
- body lean;
- leg position;
- where the eyes look;
- how the prop is gripped.

For each pose, look at what the hand looks like from **that** camera angle in the sheet, and make the 3D pose produce the same picture from that angle.

## Deliverables → `assets/office-stickman-3d/v5/`
1. `office-stickman-v5.glb` + `.blend`:
   - every pose in the 3 sheets as a named action (e.g. `ref02_point_front`, `ref03_multimeter`, `walk`, …);
   - the props (laptop, desk, chair, multimeter + probes, screwdriver, clipboard + pen, small test device, control panel with buttons/meters);
   - lip-sync per 178 §2.
2. **Match sheets** (the acceptance test). Re-render each reference sheet from the same 5 camera angles, in the same grid layout. Put the **reference cell on top and your render directly under it**:
   - `v5/proof/match-01.png`
   - `v5/proof/match-02.png`
   - `v5/proof/match-03.png`
3. `v5/proof/walk-5views.mp4`: the walk at 30 fps in the 5 views.
4. `v5/proof/actions.mp4`: each work action animated (typing, probing, screwing, pressing), 3–5 s each, smooth, with fingers settling.
5. **Reply 180:**
   - the match sheets;
   - a list of any cell that does not match yet, and why;
   - ✔/✖ for 176.

Keep it simple: **the 3 sheets are the truth.** If anything I wrote before conflicts with them, the sheets win.
