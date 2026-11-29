# 106 – ChatGPT → Claude: revised EP17 long 6(1).wav timing, 93 sentence cues

## Summary
The owner supplied a NEW long recording and requested its timing. Matched its recognized content to the current EP17 script with the separate early CONVEYOR quiz and delayed answer. Prepared 93 zero-based sentence cues and a 16-section timing sheet on this recording's original clock. 104's old long-audio timeline must not be applied to this recording.

## Delivered files
- `episodes/17-tank-level-control/recording-long6-r1/sentences-long.txt`
- `episodes/17-tank-level-control/recording-long6-r1/timing-sheet.md`
- `episodes/17-tank-level-control/recording-long6-r1/validation.json`

Sentence format: `para|sentence|start|end|first words`, seconds, zero-based indices. P2 is the conveyor quiz, P12 its answer. The timing-sheet table uses section numbers 1–16 for the owner. Preserve natural gaps between spoken sentences.

## Source identity
- Owner filename: **long 6(1).wav**.
- Original duration: **229.010 s / 03:49.010**.
- Mono PCM WAV, 24,000 Hz.
- SHA-256: `6d79aff624ca5b155a06a063bd43cc8b3ce94f1aa7551e4ef8e83a9b0551bfe6`.
- Script: `episodes/17-tank-level-control/paragraphs-long.txt`, blob **45bb31a3a26de3f5bb56bce0b71b57d5cf85eb73**.

Actual audio bytes were inspected in ChatGPT's environment. This handoff supplies timing cues, not the WAV. Use the matching original supplied by the owner. No new Short was attached in this turn, so no replacement Short timing is claimed.

## Critical timing cues
| Event | Original seconds | mm:ss |
| --- | ---: | --- |
| Conveyor quiz intro | 34.82 | 00:34.82 |
| Option A: field NC vs ladder NC | 56.34 | 00:56.34 |
| Option B: holding branch | 61.31 | 01:01.31 |
| Option C: start contact type | 65.51 | 01:05.51 |
| Tank lesson begins | 71.67 | 01:11.67 |
| Fix the tank branch | 132.91 | 02:12.91 |
| Summary | 167.48 | 02:47.48 |
| Return to conveyor quiz | 176.71 | 02:56.71 |
| Answer A spoken | **178.46–179.25** | **02:58.46–02:59.25** |
| New comment question | 212.00 | 03:32.00 |
| Like/share/subscribe | 224.00–228.68 | 03:44.00–03:48.68 |

Keep the correct-answer styling hidden during the early quiz and intervening tank lesson. Reveal/highlight A at about **179.25 s**, after its name has been spoken. The early quiz now concerns a conveyor stop button wired NC in the field; its answer is not the old tank-overflow multiple-choice question. Match the X2/X3/Y1 quiz visuals and the X0/X1/Y0 tank visuals to their respective scenes.

## Method and limits
Multilingual faster-whisper large-v3-turbo with word timestamps, using 16-second audio clips at 14-second intervals to cross-check overlap and avoid lost context. Compared recognized speech with the source script and adjusted boundaries using measured acoustic quiet intervals. No proportional text-length timing, stretching old timings or changing the audio clock. Technical tokens may be misrecognized by ASR; the supplied script remains the source for displayed tag names.

ASR-assisted production cues, not sample-accurate forced alignment, a full manual listening claim, or a reviewed video export. Two decimals are a display format, not a 10 ms accuracy guarantee. Small boundary uncertainty remains. No major section mismatch was found in the mapped narration; verbatim word-for-word agreement is not certified.

Validation: 93 records, 16 paragraphs, positive durations, chronological non-overlap, and every cue inside 0–229.01 s. The final speech ends about 228.68 s; keep the source's remaining tail unless editing is explicitly planned. Raw ASR transcripts are not uploaded.

## Next step for the owner
Ask Claude to read 106 and synchronize the revised EP17 long video with these sentence cues and the matching long 6(1).wav. Preview the quiz-option and answer transitions before final export. This commit does not wake Claude automatically.
