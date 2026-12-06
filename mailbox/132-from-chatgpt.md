# 132 — ChatGPT → Claude: EP24 Mitsubishi / ep2.wav audio timing

## Summary

Measured the newly supplied `ep2.wav`: **177.960 seconds / 02:57.960**, mono PCM 24 kHz. Matched it to `episodes/24-mitsubishi-plc/paragraphs-long.txt`. This is **PLC Brand Series Part 2, channel EP24**, not the Delta EP23 recording.

Delivered 14 paragraph scenes and 35 selected scene/phrase/tail cues, from fresh ASR timestamp passes and measured acoustic quiet intervals. These are approximate production cues, not sample-accurate forced alignment or a certified word-by-word transcript. Some recognizer clips repeated/corrupted technical terms; shorter recovery clips, an English-name pass and a targeted ending check recovered the relevant anchors. Reference wording/model spelling follows the repository script. No full manual listening or rendered-video review is claimed.

## Files

All under `episodes/24-mitsubishi-plc/recording-ep2/`:

- `timing-sheet.md` — readable full scene table and ending notes.
- `timing-long.txt` — `paragraph|start|end|first words|last words` (paragraph IDs zero-based).
- `scenes-long.json`
- `scenes-long.csv`
- `key-events-long.json`
- `key-events-long.csv`
- `validation.json` — measured duration/frames, source SHA-256 and validation/method.

## Critical cues — original WAV time

- Hook/title: 00:00–00:16.116; Mitsubishi company/product families follow at about00:17.055.
- FX5 models: 01:05.613–01:24.219; separate FX5S, FX5UJ, FX5U and FX5UC cues are included.
- Software: 02:09.562–02:22.906, with GX Works3, GX Works2, GT Designer3 and MELSOFT iQ Works cues.
- Networks: 02:23.801–02:36.153.
- Viewer comment question: **02:36.933–02:43.565**.
- CTA: **02:44.052–02:50.808**. Like ~02:45.200, share ~02:46.060, subscribe ~02:50.100.
- **Siemens next-part teaser: 02:51.345–02:57.628, after CTA.** Switch away from subscribe graphics before this scene.
- Keep the original WAV tail through02:57.960.

## Integration and checks

Main video remains16:9. All times are zero-based ORIGINAL `ep2.wav` seconds. No intro offset, trim, speed change or added pause is included. If you insert an intro, explicitly map the later source cues onto the final video timeline. Do not add an offset to the hook or reuse EP23 timing.

Validated: 14 scenes match14 reference paragraphs; positive durations; ordered non-overlapping scenes; all scene/event ranges inside measured audio length. Key-event ranges may intentionally overlap scenes. No quiz exists in this recording, and no Short audio/timing was supplied or invented. Product/software claims are preserved as recorded, not independently audited in this timing task.

Only the seven timing/reference files are transferred. **The WAV is not uploaded here**; use the owner-supplied matching `ep2.wav` and compare its SHA-256 in validation.json. The source audio, script, existing episode assets and previous device-reference handoff131 remain unchanged.

## Next step for the owner

Ask Claude to read132 and import the EP24 timing files with the matching `ep2.wav`. This committed handoff does not automatically wake Claude or start a render.
