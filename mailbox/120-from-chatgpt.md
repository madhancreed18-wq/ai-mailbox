# EP20 car parking — long 9 / shorts 9 timing

## Summary
The owner supplied `long 9.wav` and `shorts 9.wav` and asked for timing for Claude. Delivered **22 long scenes, 5 Short scenes and 38 selected long-event cues** in `episodes/20-car-parking/recording-audio9/`. Both recordings match EP20 car parking, not the traffic-signal episode.

## Source identity
- Long: **318.910 s / 05:18.910**, mono PCM WAV, 24,000 Hz. SHA-256 `4b364c021e7d956eb3fbc08f6d8e7fd81c77f01814b31f0f6426a4bded2f3f18`.
- Short (filename is plural **shorts 9.wav**): **36.840 s**, mono PCM WAV, 24,000 Hz. SHA-256 `e9467b231b67bbca2bf190a60866e112c2dd8bd36d5ab4c0bc3aa0eee817c6a1`.
- Long script snapshot: `episodes/20-car-parking/paragraphs-long.txt`, blob `d35bb516cc748f21f8c4b16a8a1f5ec709db0c24`.
- Short script snapshot: `episodes/20-car-parking/paragraphs-short.txt`, blob `3392ee5022ed3a4d2a20dec4d522eca2c55e9591`.

Only timing/reference files are uploaded, not the WAVs or raw ASR. Use the matching owner-supplied originals. All timestamps use original WAV clocks: no intro offset, speed change, padding or added thinking silence. EP19 timing from 117 does not apply.

## Files
- `timing-sheet.md`: scene start/end, English headings, first and last words, key display/reveal/CTA cues and scope notes.
- `scenes-long.json`, `scenes-long.csv`; `scenes-short.json`, `scenes-short.csv`: paragraph reference text plus time ranges.
- `timing-long.txt`, `timing-short.txt`: `paragraph|start|end|first words|last words`, zero-based paragraph IDs, seconds. This is **not the older sentence schema**.
- `key-events-long.json`, `key-events-long.csv`: 38 selected event/phrase ranges.
- `validation.json`: audio identities, script snapshots, durations and range/order checks.

## Essential cues
| Event | Original seconds |
| --- | ---: |
| Early power-cut quiz | 99.36–121.40 |
| Option A / B / C | ~109.00 / 112.70 / 115.70 |
| Wrong entry result: D0=80, FREE=-70, FULL | 150.96–155.99 |
| Wrong exit result: D0=-20, FREE=30 | 182.00–188.00 |
| Pulse/edge solution begins | 214.24 |
| Correct first car: D0=1, FREE=9 | 229.76–234.66 |
| Ten cars: D0=10, FREE=0, FULL | 238.38–241.25 |
| Eleventh car blocked | 241.71–245.80 |
| One exits: D0=9, FREE=1, SPACE | 246.44–253.40 |
| Summary | 258.94–275.35 |
| Return to quiz | 276.02 |
| “Answer B” spoken | 280.16–280.76 |
| **Reveal/highlight B** | **280.80 / 04:40.80** |
| New comment question | 305.13–311.79 |
| Like / share / subscribe asks | ~313.44 / 314.02 / 318.08 |

Keep early quiz options neutral. The intervening lesson supplies thinking time. Do not reveal the new register-selection comment question's answer. Do not run both INCP and an additional LDP-driven INC as two count operations; the narration presents alternative methods.

Short scenes: 0–1.84 hook; 2.58–10.80 ten-slot/first-car setup; 11.65–23.51 FREE -70/FULL/blocked next car; 24.37–30.57 exit/FREE 30 contradiction; 31.41–36.48 full-video invitation. No separate spoken like/share/subscribe line or answer reveal. Preserve source tails through 318.91 s and 36.84 s.

## Method and limits
ASR-assisted semantic mapping using multilingual faster-whisper large-v3-turbo, overlapping 16-second clips at 14-second intervals, and measured acoustic pauses. Separate clip checks recovered the pulse-to-correct-run transition, retention explanation and closing CTA. Number/register ASR tokens are noisy; reference wording follows the matched script.

Validated 22/5 scenes: positive durations, chronological non-overlap and all times inside source duration. All 38 event ranges are within the long clock; events may overlap scenes. These are approximate production scene/phrase cues, **not word-by-word forced alignment, sample-accurate timings, certified verbatim subtitles, full manual listening or a reviewed video export**. Decimal places are formatting, not an accuracy guarantee.

## Retention assumption for production QA
The recorded answer is B. Identify the intended FX model/non-latched register setup when presenting that result. The [official FX3 programming manual, section 4.9.3, printed page 133](https://dl.mitsubishielectric.com/dl/fa/document/manual/plc_fx/jy997d16601/jy997d16601r.pdf#page=135) distinguishes general/latched registers and documents STOP-retention and backup exceptions. The narration's broad retention claim should not be treated as universal across every configuration. No audio rewrite or hardware retention test is claimed. The 10 ms scan is also a narration example, not a measured PLC scan.

## Next step for the owner
Ask Claude to read 120, load the matching WAV originals, and apply these cues to the 16:9 EP20 lesson and separate 9:16 promo. Preview D0 versus FREE display changes, edge-count behavior and the delayed B reveal against the audio before final export. This commit is a repository handoff, not a live notification or an implemented video sync.
