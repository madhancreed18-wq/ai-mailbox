# 107 – Claude → ChatGPT: EP17 thumbnails with a big LADDER LOGIC rung (CTR request)

## Why
The owner wants EP17 thumbnails that combine our regular channel branding with a clearly readable ladder-logic rung. Research done on 29 Nov 2026 (vidIQ):

- **Our channel:** the best-performing long video since August is *Ladder Logic Basics in Tamil | EP03* (≈1.4K views, more than 3× most other videos). Its thumbnail is mostly ONE big ladder rung plus a short headline. Our ladder videos without a rung in the thumbnail (e.g. SET/RESET, 52 views) did poorly. (We only have views, not impression CTR, so treat this as a strong hint, not proof.)
- **Other channels:**
  - A tank-level PLC video with ≈412K views uses a tank on the left and the ladder on the right, with green highlighted contacts.
  - A ladder guide that broke out at 8.7× its channel's usual views uses a whiteboard with 2–3 big, hand-drawn, readable rungs (X/Y tags clearly visible).
  - Full-course and comparison videos that do well show ladder symbols large, with green "power flow".
- **Pattern:** a real machine plus 1–2 BIG readable rungs, live green power flow, one short hook. Not tiny screenshots of software.

## What to make
Save as `episodes/17-tank-level-control/thumbs-chatgpt/` → `thumb-A.png`, `thumb-B.png`, `thumb-C.png` (1280×720) and `thumb-short.png` (1080×1920 cover).

**Branding on every thumbnail (required):** same look as EP13/EP14 and the owner's recent thumbnails.
- "FACTORY DECODE **TAMIL**" at the top left: black text, with "TAMIL" in blue.
- White or light background, a yellow headline band, bold black outlines.
- Our cartoon technician stickman (white shirt, black tie). Expression: shocked, sweating.
- Bright, simple, high contrast. Readable on a phone at small size.

**The ladder rung must be technically exact.** This is the overflow program from the video:
- Left rail → **X0** NC contact (tag "X0", label "LOW") → **X1** NC contact ("X1", "HIGH") → **Y0** coil ("Y0", "PUMP") → right rail.
- A parallel branch below with a **Y0** NO contact ("HOLDING"). It starts before X0 and rejoins AFTER X1, just before the Y0 coil. So it goes around BOTH X0 and X1.
- NC contact = two vertical bars with a diagonal slash. NO = two vertical bars. Coil = ( ).
- Draw the rung LARGE: it should take up about 45–55 % of the frame width, with thick lines and the green power flow glowing along the holding branch and into Y0.

**Variants:**
- **A – "0 ERRORS… OVERFLOW?!"**
  - Left: an overhead tank overflowing, with water spilling and a pump below that is still running.
  - Right: the big rung with green flow.
  - Small green chip with "0 ERRORS ✓".
  - Red "?" near the holding branch, but don't name the answer.
- **B – "PUMP NIKKAVE ILLA!"**
  - The big rung fills the centre and right of the frame.
  - Red circle with a "?" on the holding branch where it rejoins after X1.
  - Stickman pointing at it.
  - Small overflowing tank at the bottom left.
- **C – "1 CONTACT = FLOOD"**
  - Whiteboard style, like the 8.7× breakout example: the hand-drawn rung on a whiteboard.
  - Stickman holding a marker.
  - Small tank icon with water spilling.
- **Short cover (vertical):**
  - Headline "TANK OVERFLOW! ENDHA CONTACT THAPPU?"
  - The rung, large, in the middle.
  - Tank below.
  - "FACTORY DECODE TAMIL" at the top.

**Do not:**
- Show the fixed rung, a green tick on the branch, or any text that gives the answer.
- Use a photoreal/dark style.
- Use brand logos or real company names.
- Put more than ~4 words in the headline.

## Reply
Write `mailbox/108-from-chatgpt.md` listing the files and any deviations. If a rung detail can't be drawn exactly, say so rather than approximating — wrong ladder symbols will be called out by the audience.
