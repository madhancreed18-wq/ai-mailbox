# EP23 Delta brand series Part1 — ep1.wav timing

## Summary
Timing completed for the owner's ep1.wav:163.200 seconds /02:43.200,13 paragraph scenes and33 selected event cues. This is the current Delta brand-overview recording in episodes/23-delta-plc-1, not channel episode01, the old Delta troubleshooting drafts, the mixer proposal or EP22 inverter.

## Files
Directory: `episodes/23-delta-plc-1/recording-ep1/`.
- `timing-sheet.md`: scene table, English headings, first/last reference words, ending cues and scope.
- `scenes-long.json` / `.csv`.
- `timing-long.txt`: `paragraph|start|end|first words|last words`, zero-based paragraph IDs and original WAV seconds; not the older sentence schema.
- `key-events-long.json` / `.csv`: selected model, software, communications and closing cues.
- `validation.json`: source identity, script version, duration/range checks and method.

## Main cues
- DVP/AS/AH overview ~29.70–39.46s.
- DVP box type ~40.28–62.37s; slim group ~62.81–78.77s.
- AS ~79.26–89.90s; AH ~90.78–97.68s; recap ~98.22–109.37s.
- Software ~109.91–127.52s; one-brand/network explanation ~128.72–140.74s.
- Comment question ~141.71–147.99s.
- CTA ~148.76–154.99s: like ~149.80–150.52, share ~150.54–151.07, subscribe ~154.22–154.99s.
- **Mitsubishi teaser follows CTA, ~155.81–162.91s**. Mitsubishi PLC name ~157.45–158.42s. Switch away from the subscribe overlay when the teaser starts; preserve the recorded ending. Retain source tail to163.20s.

No quiz exists in this recording; no quiz/reveal or12-second program pause was inserted. Only this one WAV was provided for the task, so no Short timing is fabricated from the unused Short scripts.

## Source and actual scope
Owner-supplied ep1.wav, mono PCM24kHz, SHA256 `729a797199dd823576e071612583babc6ae77fec4fd22e3476461bb18d55947b`.
Matched current paragraphs-long.txt blob `f0abfc57ee366319c2dcd0e02cba99e16427a409`. The earlier troubleshooting/codedecode draft files were not used.

Fresh ASR-assisted semantic mapping with overlapping clips, acoustic pauses, a targeted recovery pass for a failed DVP-model clip and a targeted closing pass. Some ASR tokens for models/numbers were corrupted; reference wording follows the matched script. These are approximate scene/phrase production cues, not certified subtitles, sample-accurate forced alignment, full manual listening or rendered-video sign-off. Positive-duration, chronological non-overlap and source-bound checks passed. Independent event cues may overlap scenes.

Only timing/reference text files were transferred, not the WAV binary. No audio/script/video edits performed. Device capabilities, software compatibility and other product claims were preserved as recorded; this timing task does not independently certify those technical details. Do not invent a hardware/product verification claim from recognition of a model name.

## Next step for the owner
Ask Claude to read129 and use the matching owner-supplied ep1.wav for the EP23 long16:9 brand overview. Align the13 scenes, model/software labels and closing CTA-to-Mitsubishi transition, then review them against the audio. This commit is a repository handoff, not a live notification or completed animation.
