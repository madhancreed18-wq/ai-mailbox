# Updated 21 Dec 2026 after the style research: from the Profinet episode on, LIGHT studio (not dark navy) + realistic cutaway devices (Lesics/Animagraffs style) + real panel/hardware where it helps. Sections below that say dark navy are replaced by this.

# 3D explainer style lock – Factory Decode Tamil (from EP31/EP32, Dec 2026)

Owner feedback (21 Dec 2026): "vara vara style maarittae varudhu" – the look, captions, intro, music and end change every video. Explaining quality must also go up.
From EP33 onward every 3D long video uses **these fixed values**. Change one only when the owner asks; then update this file the same day.
`OWNER-RULES.md` still wins where the two disagree.

## 1. Look (locked)
| Item | Value |
|---|---|
| Renderer | `episodes/31-modbus-rtu/src/r31scene.js` – no per-episode copies of the base look |
| Background | light grey studio (#e9edf2 → white floor fade), soft shadows; devices realistic, cutaway parts in bright colour |
| Real places | max 2 per video (control room, panel, field). Same light rig: ACES, exposure 1.12, env 0.75, soft shadows |
| Devices | ChatGPT GLBs only, original materials. Never recoloured per episode |
| Cables | Ethernet = real jacket colours (blue/green/grey patch). RS-485 = white/blue twisted pair. Profinet = green |

## 2. Colour roles (same meaning in every episode)
| Meaning | Colour |
|---|---|
| Request / outgoing | blue `#3b82f6` |
| Reply / OK | green `#22c55e` |
| Error / fault / timeout | red `#ef4444` |
| Attention / the value to remember | yellow `#facc15` |
| Address / ID fields | teal `#0d9488` |

Frame-byte colours are fixed per field across all protocol videos:
slave/unit ID teal · function code orange · address blue · count/data purple · CRC/LRC red · MBAP transaction/protocol/length = grey shades.
(EP32 drew the function code green and the unit ID blue – that was a drift; from now on, the table above.)
Every colour-coded state also gets a text label; colour alone never carries meaning.

## 3. Captions (locked)
- Only at key points: an exact value, a term being defined, the answer. Max ~8 per video, never full narration.
- One style (r31scene `drawLabel`): dark navy rounded pill `rgba(15,23,42,.92)`, border in the colour role of the moment (default yellow), white bold Arial, bottom-centre, English, 2.5 s minimum.
- Exact values (IP, address, bytes) stay on screen 2–3 s, camera still.

## 4. Camera grammar (locked)
- Cuts at sentence ends only; every 3–5 s in the first 30 s, then a new visual every 15–25 s.
- One move type per job: **push-in** = going inside a device, **orbit** = showing a whole device, **track** = following the data, **hard cut** = new location.
- No camera move while an exact value is being read.

## 5. Sound, intro, end (locked)
- Narration on top, never dipped. SFX: whoosh on location cuts, tick on packet send, pop on CTA. Same SFX files every video.
- Music: Pixabay track from `assets/brand/music`, −20 dB, ducked (tools/musicmix.py), loudnorm −14 LUFS.
- Channel intro (6 s): **proposal for owner** – fixed slot right after the opening problem question (≈0:20–0:40), so it is in the same place every video. Until approved, keep the owner rule "where it fits".
- End: comment question → one CTA line with the like/share/subscribe overlay (cta31.py) → 5 s end-screen hold. Same overlay every video.

## 6. Explaining quality – what we take from the best explainers
Sources studied: Branch Education, Jared Owen, Animagraffs (cutaway / take-apart style), RealPars (industrial topics), technical-animation guides (open-design.ai, b2w.tv).

1. **Follow one object end to end.** One frame / one packet / one signal is the "hero". It keeps the same look and name while its state changes (sent → converted → answered / timeout). Don't swap it for a new icon.
2. **Take the device apart on camera.** Cutaway or x-ray into the device where the narration goes inside (port → internal switch → CPU). Branch Education rule: disassemble, explain each piece, put it back together.
3. **Beat table before rendering.** For every narration line: what is visible, exact label/value, what the viewer must remember. No line without a visible event.
4. **Show one real failure.** The opening problem is shown as it really looks (red LED, timeout, "NO RESPONSE"), then the same shot again at the end, fixed (before/after light: the fault scene slightly dark, the solved scene bright).
5. **Keep context on screen.** When a new state appears, earlier results stay visible so viewers don't think they disappeared.
6. **Sparse scenes.** Only the devices the sentence needs; the rest dims or leaves frame.
7. **Don't fake timing.** Packets move slow enough to read; if a real time is shown (2 ms), it is a label, not the speed of the animation.

## 7. QA gate (before the owner sees it)
Open, middle and end frames are checked together against this file: background, colour roles, caption style, SFX, intro slot, CTA. Any difference = fix before delivery.
