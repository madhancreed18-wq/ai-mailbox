# EP18 — supplied recording timing

**Source:** long 6-1.wav (234.030 s) and short 7.wav (31.860 s). Both match the reject-pusher lesson. These are original WAV clocks; no intro, inserted thinking pause, speed change or offset is included.

ASR-assisted sentence/scene cues, with acoustic pause checks and a separate check of the fixed cycle and ending. Approximate production alignment, not sample-accurate forced alignment or a full manual listening claim. ASR misses/mistranscribes some technical tokens; displayed text uses the current repository script. Two decimals are formatting, not a 10 ms accuracy guarantee. Use the supplied WAV when checking transitions.

## Long video

| Section | Start | End | Visual |
|---|---:|---:|---|
| 1 | 00:00.000 | 00:19.750 | Failed reject: pressure/valve/sensor work |
| 2 | 00:20.900 | 00:46.800 | Required pusher cycle + I/O |
| 3 | 00:47.450 | 01:25.500 | Early hopper-gate A/B/C quiz — no reveal |
| 4 | 01:26.300 | 01:35.200 | Wrong one-rung program |
| 5 | 01:35.200 | 01:46.420 | Sensor ON: solenoid energizes |
| 6 | 01:46.420 | 01:56.260 | Bottle clears sensor: X0 OFF |
| 7 | 01:56.260 | 02:14.600 | Why cylinder retracts before full stroke |
| 8 | 02:14.600 | 02:27.840 | Fix: Y0 holding + X1 NC in series |
| 9 | 02:28.740 | 02:41.390 | Fixed cycle: hold through sensor OFF |
| 10 | 02:42.010 | 02:53.040 | Front reed trips: output OFF + spring return |
| 11 | 02:53.740 | 03:04.310 | Summary |
| 12 | 03:04.910 | 03:23.780 | Return to gate quiz + reveal A |
| 13 | 03:24.460 | 03:34.680 | Why B and C are wrong |
| 14 | 03:34.680 | 03:48.410 | New comment question: X1 signal missing |
| 15 | 03:49.070 | 03:53.790 | Like/share/subscribe |

## Quiz and process cues

- Quiz starts about 47.45 s. Options A 69.08 s, B 75.70 s, C 79.08 s. Keep all options visually neutral.
- Narration asks viewers to think at 82.96 s and promises the answer later at 84.50 s. The intervening pusher lesson provides roughly 102 s before the answer. No additional silent pause has been inserted.
- Return to quiz 184.91 s. “Answer A” is about 186.70–187.33 s. Reveal/highlight A at 187.33 s, after the label is spoken.
- Wrong pusher rung: X0 NO -> Y0; no holding. Do not show the fixed branch before the Fix section (134.60 s).
- Correct-cycle actions: X0 ON ~150.44 s; Y0 ON ~151.31 s; holding closes ~152.39 s; sensor OFF ~155.12 s; pump-style spinning motor visuals are inappropriate here — show the pusher cylinder.
- Full extension and reject ~158.80–161.39 s. Front reed X1 ON ~164.04 s, NC opens ~165.44 s, Y0 OFF ~167.42 s, spring return ~169.34–171.23 s. Match state changes to the relevant spoken phrase, not paragraph start.
- Comment question 214.68–228.41 s: X1 reed signal missing. Do not show that answer; it is promised in the pinned comment.
- CTA begins 229.07 s; speech ends ~233.79 s. Preserve tail through 234.03 s.

## Short

| Section | Start | End | Visual |
|---|---:|---:|---|
| 1 | 0.00 | 6.54 | Failed reject hook |
| 2 | 6.93 | 16.58 | Wrong rung + valve type |
| 3 | 17.32 | 21.93 | Short sensor pulse versus cylinder travel |
| 4 | 22.24 | 24.73 | Question + comment |
| 5 | 25.26 | 27.98 | Full-video invitation |
| 6 | 28.40 | 31.72 | Like/share/subscribe |

Short is a separate unanswered pusher promo: show failure, wrong rung and sensor-pulse problem, then ask what is missing. Do not reveal the holding/reed solution in the Short. Keep the full-video invitation at 25.26–27.98 s; CTA 28.40–31.72 s. Preserve tail to 31.86 s.

## Files and use

- `sentences-long.txt` and `sentences-short.txt`: para|sentence|start|end|text; zero-based indices, seconds.
- `long-cues.json`, `short-cues.json`, CSV and SRT: same script-derived sentence cues. SRT text is a production reference, not a certified verbatim transcript.
- `scenes-long.json`, `scenes-short.json`: semantic section ranges.
- `validation-long.json`, `validation-short.json`: source hashes, measured duration, timing scope.
- WAV files and raw ASR output are not included. Claude must use the matching owner-supplied originals.

Validated 87 long cues / 15 sections and 16 Short cues / 6 sections: positive durations, ordered non-overlap and all boundaries within the measured source duration.
