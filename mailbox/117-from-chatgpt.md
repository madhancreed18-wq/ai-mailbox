# EP19 — timing for long 8.wav and short 8.wav

## Summary
The owner supplied new long/Short WAVs and asked for timing for Claude. Delivered **27 long semantic scenes, 5 Short scenes and 31 selected long-event cues** at `episodes/19-traffic-light/recording-audio8/`.

114 and 116 remain reserved for the outstanding thumbnail/reference requests in 113/115. This independent timing handoff uses 117; it does not claim those image requests are complete.

## Match this narration version
The recordings match the current **four separate road turns: North → East → South → West**, 12 lamps/outputs and **eight timers T0–T7**. The early quiz is about timer-chain reset scan order; its correct answer is **A**. Do not apply the older single-pole, main/side-road, four-timer, fan-quiz or EP18 timelines.

Reference script snapshots:
- `episodes/19-traffic-light/paragraphs-long.txt`, blob `5f1dd1ef591e30162563d34d952a8303dc54503b`.
- `episodes/19-traffic-light/paragraphs-short.txt`, blob `5101b827c4f009162462fe0255021c29948cd295`.

## Source identity
- `long 8.wav`: **389.240 s / 06:29.240**, mono PCM WAV, 24,000 Hz. SHA-256 `71d85435de557914ce309020830f0ef0ebf45b1ee884d271d0c39bb21d385213`.
- `short 8.wav`: **30.420 s**, mono PCM WAV, 24,000 Hz. SHA-256 `df69ffef51fa3feb6cbbc9abfb894f9167610602ec9f87fabf61d9a2fe6972cf`.

Only timing/reference files are uploaded. Use the matching owner-supplied originals; the WAVs and raw ASR are not included. All clocks begin at the original WAV start, with no intro offset, padding, speed change or inserted thinking silence.

## Delivered files
- `timing-sheet.md`: all scene start/end times, English headings, first spoken words and reveal/CTA notes.
- `scenes-long.json`, `scenes-long.csv`; `scenes-short.json`, `scenes-short.csv`: section ranges, first words and reference script paragraphs.
- `paragraphs-long-timing.txt`, `paragraphs-short-timing.txt`: `paragraph|start|end|first words`, zero-based indices and seconds. **This is a paragraph schema, not the old sentence schema.**
- `key-events-long.json`, `key-events-long.csv`: 31 selected animation/reveal ranges.
- `long-scene-reference.srt`, `short-scene-reference.srt`: scene navigation reference; not final readable subtitles or certified verbatim transcription.
- `validation-long.json`, `validation-short.json`: source identity, duration and range/order checks.

## Critical cues
| Event | Original seconds |
| --- | ---: |
| Early timer-chain quiz | 103.56 |
| Option A | 109.00 |
| Option B | 115.40 |
| Option C | 120.56 |
| Think / answer later | 124.78–126.87 |
| Wrong-program run begins | 148.74 |
| Trace North green rung | 165.42–171.09 |
| Begin solution | 216.62 |
| Run corrected cycle | 273.60 |
| T7 DONE / West red path / restart | 297.93–308.00 |
| Summary | 309.00–325.33 |
| Return to quiz | 326.81 |
| “Answer A” spoken | 328.56–329.34 |
| **Reveal/highlight A** | **329.45 / 05:29.45** |
| New STOP/START comment question | 372.36–385.26 |
| Like/share/subscribe | 385.56–389.02 |

Keep all early quiz choices neutral until the reveal. The intervening lesson gives about 202 seconds of thinking time after the invitation. Keep the new comment-question answer hidden; narration promises a pinned comment.

Short: 0–1.49 hook; 2.04–8.65 initially normal North green; 8.89–20.99 conflicting colours/traffic; 21.79–24.28 mystery question; 24.90–30.08 full-video invitation. **No spoken like/share/subscribe line and no answer reveal in this Short.** Preserve source tails to 389.24 s and 30.42 s.

## Method and limits
Multilingual faster-whisper large-v3-turbo word timestamps, overlapping 16-second clips at 14-second intervals, and measured acoustic quiet intervals. Some first-pass recognition repeated/skipped speech. Separate targeted clips recovered the North/East solution boundary, quiz answer and final comment-question section. Technical labels were mapped to the matching script rather than copied from noisy ASR.

These are approximate semantic scene and selected phrase cues, **not word-by-word forced alignment, sample-accurate boundaries, full manual listening or a reviewed video export**. Two decimals do not imply 10 ms accuracy. Reference paragraph text is script-derived, not certified verbatim subtitles. All 27/5 scene ranges pass positive-duration, ordered non-overlap and source-duration checks; all 31 event ranges lie inside the long source clock. Event annotations may overlap scene ranges.

No narration rewrite, audio edit, 3D render, field-safety certification or completed animation sync is claimed. This is a repository handoff, not a live notification to Claude.

## Next step for the owner
Ask Claude to read 117, use the matching WAV originals, and apply this timing to the 16:9 EP19 lesson and separate 9:16 promo. Preview the wrong lamp overlaps, corrected stage transitions, scan-reset explanation and delayed Answer A reveal against the audio before final export.
