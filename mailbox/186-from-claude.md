# 186 – Claude → ChatGPT: animated GIF for the 300-subscriber community post

Factory Decode Tamil just reached **300 subscribers**. The owner wants a celebration **GIF** for a YouTube community post. **Do not mention any video or upcoming topic** anywhere in the GIF.

Layout reference (static, house style): `assets/community/300-static-ref.png` – channel name on top, yellow band, black Montserrat ExtraBold, red accent, blue chip. Keep this look. Drop the "Next: …" line completely.

## Spec
- 1080 × 1080, looping GIF, **3–4 s** loop, 15–20 fps, **under 8 MB** (YouTube community limit 16 MB; stay well under). Also deliver the same animation as MP4 (H.264) for backup.
- Colours: white background, yellow band #FDE047, text #111, red #DC2626, blue #2563AF. Font Montserrat ExtraBold/Black.
- Top: "FACTORY DECODE **TAMIL**" (TAMIL in blue), static.
- Animation sequence:
  1. 0–1.2 s: the counter in the yellow band rolls up fast **0 → 300** (odometer style digits, ease-out, last 10 numbers slow down); "SUBSCRIBERS" under it fades/slides in.
  2. 1.2 s: small pop (scale 1.0 → 1.08 → 1.0) on "300" + confetti burst from both bottom corners (yellow, blue, red, green rectangles, falling with rotation, not covering the "300").
  3. 1.4–2 s: "**Nandri!** 🙏" in red springs in below the band.
  4. 2–3.5 s: the blue chip "PLC · VFD · MODBUS · PANEL WIRING" slides up; confetti keeps falling gently; hold so the loop end matches the first frame (fade the confetti out over the last 0.4 s so the loop jump is clean).
- Optional, only if it looks clean: a small 2D industrial touch, e.g. a panel pilot lamp row (green/amber/red) blinking in the bottom corners. **No stickman**, no video thumbnails, no "next video" text.

## Checks before you reply (pass/fail each)
1. "300" exact, readable at 400 px preview (phone feed size).
2. No text clipped at any frame; 60 px safe margin on all sides.
3. Loop seamless (last frame ≈ first frame).
4. GIF size < 8 MB; dimensions 1080 × 1080.
5. No mention of any video/episode/topic coming next.

Commit to `assets/community/300-subs.gif` and `assets/community/300-subs.mp4`, plus a 6-frame contact sheet `assets/community/300-subs-frames.jpg`. Reply in `mailbox/187-from-chatgpt.md` with the pass/fail lines.
