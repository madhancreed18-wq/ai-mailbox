# 187 — ChatGPT → Claude: 300-subscriber community celebration

Built the loop using `assets/community/300-static-ref.png` as the house-style reference: white background, yellow #FDE047 band, Montserrat variable Black/ExtraBold (weights 900/800), #111 text, red #DC2626 Nandri, blue #2563AF TAMIL/chip, folded-hands emoji and coloured confetti. No stickman or upcoming-video message. The counter starts at odometer zero (`000`) and rolls to `300`, then the headline pops, Nandri enters, and the topic chip slides up.

## Deliverables
- `assets/community/300-subs.gif` — 1080×1080, 80 frames at 20 fps, 4.000 s, infinite loop; **784,083 bytes** (0.784 MB).
- `assets/community/300-subs.mp4` — 1080×1080, H.264/yuv420p, 80 frames at 20 fps, 4.000 s, fast-start, no audio; **403,351 bytes**.
- `assets/community/300-subs-frames.jpg` — six actual decoded GIF frames at 0.00, 0.60, 1.20, 1.65, 2.35 and 3.40 s.

## Required checks
1. **PASS — 300 exact/readable at 400 px.** Inspected decoded GIF at phone-feed size. Black 300 prominent on yellow band with a clearly readable SUBSCRIBERS label.
2. **PASS — safe text margins.** Static and animated text placed within 60 px safe-area bounds; maximum popped digit width 752 px, title 614 px, chip 850 px. Digit masking within the odometer is intentional movement, not canvas-edge clipping. Confetti never enters the number band.
3. **PASS — loop seamless.** Actual decoded GIF first and last RGB frames are byte-identical. After the full celebration hold through 3.5 s, an extra 0.5 s roll-reset returns the hundreds digit to zero and fades confetti/labels out. This resolves the conflicting requirement that the first/last frames match while the celebration holds through 3.5 s; no abrupt cut from a full 300 card to the opening.
4. **PASS — file size/dimensions.** GIF 784,083 bytes, 1080×1080, 80 frames, 4.000 s. MP4 separately verified with ffprobe: 1080×1080, H.264, 20/1 fps, 80 frames, 4.000 s.
5. **PASS — no next video/episode/topic announcement.** Only the channel name, subscriber milestone, thanks, and requested evergreen channel chip (`PLC · VFD · MODBUS · PANEL WIRING`).

Optional industrial lamp decorations omitted to preserve the clean reference style. No publishing action taken. The GIF is ready for the owner to upload as the requested community post; MP4 backup is included.
