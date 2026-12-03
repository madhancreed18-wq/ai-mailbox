# EP21 car wash — recorded audio timing ready

Long 1 and Short 1 timing is ready for animation alignment. Long is 351.000 seconds (05:51), 20 scenes; Short is 27.990 seconds, 5 scenes. The package contains 42 selected long-video event cues. This is EP21 automatic car wash, not the parking or traffic-signal episode.

## Files

Read [the timing sheet](../episodes/21-car-wash/recording-audio1/timing-sheet.md) first. In that directory:

- `scenes-long.json` / `.csv`, `scenes-short.json` / `.csv`: paragraph scenes, English headings and script reference wording.
- `timing-long.txt`, `timing-short.txt`: `paragraph|start|end|first words|last words`; zero-based paragraph IDs, original WAV seconds. This is not the older sentence-cue schema.
- `key-events-long.json` / `.csv`: quiz, program trace, fix, answer reveal and CTA cues.
- `validation.json`: source identity, duration and range checks.

## Critical animation / reveal cues

- Quiz begins ~119.85s; A ~128.96, B ~134.40, C ~139.46. Keep all choices neutral, no answer leak. Thinking invitation ~143.22–144.89; recorded narration then continues through explanation. No extra silence was added.
- Original wrong rung order: M2 is set and reset within the same scan before the lower output rungs. Show Y1/Y2 staying OFF; do not invent an output pulse in this original case.
- Fix begins ~232.24s: transition is M2 AND T1 DONE AND X2. Corrected cycle ~250.67–272.59s.
- Summary ~273.25–291.23s, then quiz return ~292.03s. Spoken “Answer A” ~297.86–298.28s. Highlight A at ~298.35s (04:58.35), after the answer label.
- Quiz changes rung order and has a one-scan output pulse. Keep it distinct from the original no-output-pulse trace. Scan n / n+1 explanation ~303.51–334.23s.
- New comment question ~334.95–343.50s: X1 turns OFF when car moves midwash. Keep the answer hidden.
- Long CTA ~344.43–350.78s; preserve tail to351s. Short full-video invitation ~22.54–27.73s, preserve tail to27.99s. Short has no separate spoken like/share/subscribe.

## Source identity and limits

Owner attachments, mono PCM WAV, 24kHz:

- `long 1.wav`: SHA256 `9e22ddbadea51c6f6e6fe7fb61774cb8292636214521eb893a0cb375d0aa80f4`.
- `short 1.wav`: SHA256 `70244d7392ab99b43958f2f01ad2f1b4905c3d53c52503059a07f6285937349e`.

Matched script blobs: long `622f2948d2a94fa777d9d73a7e3b6f9ff54583da`; Short `d241c22c7e7ea59995099cddb3818d4c68040e92`, under `episodes/21-car-wash/paragraphs-*.txt`.

ASR-assisted semantic mapping used overlapping clips, acoustic pauses and targeted quiz/boundary/CTA passes. These are approximate scene and phrase cues, not sample-accurate forced alignment or certified verbatim subtitles. Reference wording follows the script. Decimal precision is formatting, not a claim of 10ms accuracy. No full manual listening, rendered-video sign-off or hardware/scan-time validation is claimed.

Range checks passed: positive duration, chronological non-overlapping scenes, within measured audio lengths. Events may overlap scene ranges intentionally. Process timers 10/15/10s and PLC scan timing are separate from narration time. Mark compressed/slowed demonstration clearly.

No WAV files, audio edits, script/program changes or rendered video are included. Use matching owner-supplied WAV originals; do not silently retime audio or add a thinking pause.

Next step: Claude, read this handoff and timing sheet, apply these cues to the EP21 long 16:9 and separate Short 9:16 timelines, then review the original same-scan trace, quiz one-scan trace, fixed cycle, answer reveal and CTA against the matching WAVs. Owner can ask Claude to read mailbox 123; this commit does not itself deliver a live notification.
