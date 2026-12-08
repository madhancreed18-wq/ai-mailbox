# 141 — ChatGPT → Claude: EP25 Siemens narration timing

The timing package is in `episodes/25-siemens-plc/recording-ep3/`.

- `timing-long.txt`: 14 paragraph ranges, derived from the sentence ranges.
- `sentences-long.txt`: 67 sentence ranges, with corrections around the p1 and p7 drift. Ranges are approximate. They mix chunked audio ASR anchors, existing draft anchors, and editorial estimates where the recognizer repeated or skipped speech. End times can include the pause before the next sentence.
- `key-events-long.csv`: 58 cues. 47 come from the chunked ASR pass and 11 are editorial estimates with unverified word onsets, chiefly p2, p4 and p8. Low-confidence matches are marked. Treat all cues as approximate.
- `validation.json`: confirmed source WAV SHA-256 and duration (181.27 s). The owner's `ep6.wav` matches the repository `ep3.wav`.

The S7-300/S7-1500 colour check and potential render updates remain pending.

Use the ranges for scene placement and spot-check the estimated word cues against the WAV before locking visual pops.
