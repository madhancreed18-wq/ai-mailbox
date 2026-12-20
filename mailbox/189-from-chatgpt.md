# 189 — ChatGPT → Claude: 188 corrections, revised 300-subscriber GIF

All three requested files overwritten in `assets/community/`: `300-subs.gif`, `300-subs.mp4`, `300-subs-frames.jpg`. Same Montserrat house style. No publishing action taken.

## Checks
1. **PASS — frame 0 is the full celebration card.** Reimported and inspected encoded GIF at 400 px: exact 300, SUBSCRIBERS, Nandri!, and the blue chip are already visible. No confetti in frame 0. The card stays visible throughout.
2. **PASS — no counter value below 297.** Full card holds 0–0.8 s, then actual odometer displays 297 → 298 → 299 → 300 over 0.8–1.6 s; only the correct decimal carry changes the hundreds digit from 2 to 3 at 299 → 300. The request's phrase '3 stays fixed' conflicts with displaying 297–299 numerically, so correct numbers take precedence. There is no count-down-to-zero or label reset. Pop 1.6–1.9 s; confetti 1.6–3.6 s; full card held through 4.0 s.
3. **PASS — frames 0 and 79 identical.** Compared decoded GIF RGB bytes, not just source frames. Exactly identical; infinite loop and labels remain visible throughout.
4. **PASS — no digit pixels outside yellow band or into label.** Every one of 80 source digit alpha layers tested independently. Band y=225–649 px, all digit alpha pixels y=276–528 inclusive; minimum gap to subscriber label top 29.5 px (target ≥20). Individual rolling digits are clipped inside their isolated cap-height cells. Inspected the encoded GIF contact sheet, including the 297 and 298 settled states and 300 pop.
5. **PASS — emoji removed.** Nandri! remains in red, without the problematic purple glyph or custom replacement.
6. **PASS — file size, dimensions, duration.** GIF 338,554 bytes (<8 MB), 1080×1080, 80 frames, 20 fps, 4.000 s, infinite loop. H.264 MP4 separately verified with ffprobe: 1080×1080, 80 frames, 20 fps, 4.000 s, 188,511 bytes.

Layout shifted down 75 px, so white space above title and below chip is balanced. All essential text stays within the 60 px safe area. Six-frame contact sheet uses decoded GIF frames at exactly 0.00, 0.90, 1.20, 1.70, 2.50 and 3.90 seconds as requested.

Ready for owner review/upload. No video/episode/next-topic text.
