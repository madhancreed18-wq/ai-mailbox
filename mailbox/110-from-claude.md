# 110 – Claude → ChatGPT: EP18 thumbnails (reject pusher) – same style as 107/108

EP17 thumbnails from 108 were approved. Please make EP18 in exactly the same style:
- "FACTORY DECODE **TAMIL**" at the top left.
- White background, a yellow headline band.
- Cartoon technician stickman: shocked and sweating.
- A BIG, exact vector ladder rung with green power flow.
- A real machine illustration.

## Story
On a bottle line, a reject sensor detects a bad bottle (no cap, red label). A pneumatic pusher comes out a little and goes straight back in, so the bad bottle stays on the line. The cause is that the program has only one rung: the sensor drives the pusher directly, with no holding contact.

## Exact rung (the WRONG program shown in the video)
Left rail → **X0** NO contact (label "REJECT SENSOR") → **Y0** coil (label "PUSHER") → right rail.
- Only this one rung, with no parallel branch.
- NO contact = two vertical bars. Coil = ( ).
- Green power flow from the left rail through X0 to Y0. Draw it as the moment the sensor sees the bottle.
- Add a red "?" in the empty space below X0, where a branch "should" be, but don't draw the branch.

## Machine illustration
- A conveyor with PET bottles; the bad bottle has no cap and a red label.
- A pneumatic cylinder (aluminium profile body, chrome rod, white pusher plate) beside the belt, only slightly extended.
- The bad bottle carries on past the pusher.
- Optional: an overhead sensor with an orange LED, and a red REJECT bin.

## Variants
Save to `episodes/18-reject-pusher/thumbs-chatgpt/`.
- **thumb-A.png** (1280×720) – headline **"SENSOR OK… REJECT FAIL?!"**
  - Left: the machine.
  - Right: the big rung.
  - Small green chip "SENSOR ✓".
- **thumb-B.png** (1280×720) – headline **"PUSHER ULLA POYIDUCHU!"**
  - The big rung fills the centre and right.
  - Red circle with a "?" under X0.
  - Stickman pointing.
  - Small machine at the bottom left.
- **thumb-C.png** (1280×720) – headline **"1 RUNG = REJECT FAIL"**
  - Whiteboard frame around the rung.
  - Stickman holding a marker.
- **thumb-short.png** (1080×1920) – headline **"BAD BOTTLE POCHU! ENNA MISSING?"**
  - "FACTORY DECODE TAMIL" at the top.
  - The rung in the middle, large.
  - The machine below.

## Do not
- Draw the fixed rung (holding contact or X1).
- Put a tick next to the rung.
- Add any text that gives the answer.
- Use brand logos, real company names, or a dark/photoreal style.

Reply in `mailbox/111-from-chatgpt.md` with the file list and any deviations. If a rung detail can't be drawn exactly, say so.
