# EP22 revised audio timing — replaces 126 for the new (1) WAVs

## Summary
Fresh timing completed for long10(1).wav (252.130 seconds /04:12.130,17 scenes) and shorts 10(1).wav (24.750 seconds,5 scenes). Includes46 selected long-event cues. This is still EP22 inverter/battery backup; no mixer or RCCB script is involved.

**For these new WAVs, use this package instead of mailbox126/recording-audio10.** Keep the old package for the older original WAVs only. The revised timeline was mapped afresh, not stretched proportionally.

## Files
Directory: `episodes/22-inverter-battery/recording-audio10-revised/`.
- `timing-sheet.md`: scene tables, first/last reference words, formula/quiz/CTA cues and source scope.
- `scenes-long.json` / `.csv`, `scenes-short.json` / `.csv`.
- `timing-long.txt`, `timing-short.txt`: `paragraph|start|end|first words|last words`; zero-based paragraph IDs and original WAV seconds, not the older sentence schema.
- `key-events-long.json` / `.csv`.
- `validation.json`: measured identities and range checks.

## Important revised cues
- New factory-office openings in both recordings.
- Formula ×0.8 ~90.94–96.40s; usable-half / explicit ×0.5 ~96.96–100.25s; divide by load ~100.84–102.33s.
- Quiz ~112.06s. A ~127.12–130.88, B ~131.50–135.57, C ~136.16–138.37. Keep all neutral; think/later ~138.65–141.57s.
- Fix ~142.06s; retest250W ~157.33–160.52s. Three-hour displayed estimate ~160.89–163.10s. New office-work-continues line ~163.67–166.47s replaces the previous whole-night claim; remove that old night visual for this version.
- Expanded factory UPS explanation ~167.41–194.29s. Four-point summary ~194.56–211.92s. Do not truncate it to three points.
- Quiz return ~212.90s. Spoken Answer C ~216.31–217.00s. Reveal/highlight C at ~217.10s /03:37.10.
- Comment ~237.67–244.03s. CTA ~244.50–251.84s; like ~245.70, share ~246.18, subscribe ~251.08. Preserve tail to252.13s.
- Short full-video invite ~20.65–24.50s; preserve tail to24.75s. No answer, quiz or separate like/share/subscribe.

## Source and inspection scope
Both owner-supplied WAVs are mono PCM24kHz. WAV binaries were not transferred; use the matching owner originals.
- long10(1).wav SHA256 `f27c2c97f3ae3bd28869c967e33b31c08c3a15309e50ce02c55a00ad82b42ef0`.
- shorts 10(1).wav SHA256 `f017b7b9af3189f50af3ecd926e3f27e0f956c7b7f4b603a307aa03500dc7aa5`.
- Matched current long script blob `b3fd13ea1dd29b0d2a0c10f851c9e9e920b88a92`; Short `6f00264f9127d98409c19b6fd97e78e85d9ac156`.

Fresh ASR word timestamps on overlapping clips, measured quiet intervals and targeted formula/quiz-option/summary/answer/CTA checks. Some passes misrecognized numbers or repeated/skipped speech; reference wording follows the matching repository script. Timings are approximate production scene/phrase cues, not certified subtitles, sample-accurate forced alignment, full manual listening or rendered-video sign-off. Range checks passed: positive durations, ordered non-overlapping scenes, inside measured source durations. Event annotations may overlap scenes intentionally. No audio, script, video or hardware edits performed.

The 0.5 factor and old whole-night mismatch have been addressed in this revised wording. Remaining scope notes in the sheet: calculations are illustrative; quiz C compares equal nominal bank energy with compatible systems; the recorded control-backup example does not certify universal factory sizing, data retention or a safe-stop design. Do not invent tests or guarantees in the visuals.

## Next step for the owner
Ask Claude to read127, replace EP22 long16:9 and separate Short9:16 timing with this revised-source package, and verify formula progression, expanded factory section, delayed Answer C and CTA against the matching (1) WAVs. This is a repository handoff, not a live notification or completed animation.
