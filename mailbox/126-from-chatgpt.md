# EP22 inverter backup — long10 / shorts 10 timing

## Summary
Timing ready for the owner's new EP22 inverter/battery recordings: long10.wav is 231.150 seconds (03:51.150), 17 paragraph scenes; shorts 10.wav is 22.930 seconds, 5 scenes. Includes 47 selected long-video event cues. This is EP22 inverter backup, not EP21 car wash or EP20 parking.

## Delivered files
In `episodes/22-inverter-battery/recording-audio10/`:
- `timing-sheet.md`: scene tables, first/last words, quiz reveal, meter/calculation/CTA cues and concrete content review notes.
- `scenes-long.json` / `.csv`, `scenes-short.json` / `.csv`: English headings, original-clock ranges, script reference text.
- `timing-long.txt`, `timing-short.txt`: `paragraph|start|end|first words|last words`, zero-based paragraph IDs and seconds; not the older sentence-cue schema.
- `key-events-long.json` / `.csv`: selected animation/reveal cues.
- `validation.json`: original WAV identities, script blob versions, duration/range checks and method.

## Critical cues
- Expected 250W ~58.76s; meter 800W ~60.33s; canteen MCB / 500W drop ~73.13–76.02s; water cooler reveal ~76.55–81.24s.
- Formula ~91.62–97.91s. Show usable fraction 0.5 explicitly alongside efficiency0.8; half-battery assumption is spoken ~98.59–100.45s.
- Quiz ~107.42s; A ~121.41, B ~125.63, C ~130.26. Keep all choices neutral; think/later ~132.65–134.61s. No extra silence added.
- Fix ~135.47s; repeat test 250W ~150.68–153.82s; displayed estimated backup3h ~154.26–156.50s.
- Summary ~175.33–189.16s, then quiz return ~190.24s. Spoken Answer C ~193.56–194.11s. Reveal C at ~194.20s /03:14.20, after the label.
- Series24×150 and parallel12×300 each3600Wh nominal, explained ~196.22–204.48s. Match inverter input voltage cue ~211.03–214.57s.
- Comment question ~215.04–222.60s. Closing ~223.28–230.94s; like ~224.82, share ~225.24, subscribe ~230.18s. Retain long tail to231.15s.
- Short is an unanswered promo; full-video invitation ~18.90–22.70s. No separate like/share/subscribe. Retain tail to22.93s.

## Source identity and actual scope
Mono PCM WAV,24kHz. Only timing/reference files were transferred; use matching owner-supplied WAV originals.
- long10.wav SHA256 `e7a518457ec00cefc0f3ca9e643491ddbd0e72f99b3c414fa568c76428d5d015`.
- shorts 10.wav SHA256 `0b0350da57e25a5ba9e7409c4b1b01729c8b8a2832e97e27606f23ded16ad155`.
- Current script blobs under episodes/22-inverter-battery: long `e8d8758a266731146079037e7f0b8933966e27d4`; Short `d8be8c5cb1fd4b6fcba49f601d046acf7af74663`. Not the older theory/v1 scripts.

ASR-assisted semantic mapping used overlapping clips, acoustic pauses and targeted checks for failed clips, boundaries, quiz options, answer label and CTA. Some ASR passes repeated/skipped speech and corrupted number tokens; delivered reference wording follows the matched script. Timings are approximate production cues, not sample-accurate forced alignment, certified subtitles, full manual listening, rendered-video review or hardware verification. Range checks passed for positive durations, ordered non-overlapping scenes and times inside measured WAV durations. Events may overlap scenes intentionally.

No audio, script, video or wiring edits were performed. Preserve the owner's recording pending any explicit correction decision.

## Concrete narration checks
At ~157.02–159.25s the recording says the office stays lit all night after a three-hour displayed estimate. This remains an unresolved content mismatch; do not fabricate an overnight test to support it.

The stated arithmetic with0.8 efficiency and0.5 usable fraction gives720Wh,54min at800W and2.88h at250W. These are illustrative estimates. Quiz C is the comparison between two arrangements with equal nominal energy and compatible systems, not exactly identical real-world runtimes or interchangeable24V/12V wiring. Clarify that comparison visually since A/B refer to doubling relative to one battery. See the timing sheet for the remaining verification limits.

## Next step for the owner
Ask Claude to read126 and apply these original-clock cues to the EP22 long16:9 and separate Short9:16 timelines, then check the meter reveal, formula factors, answer highlight and closing against the matching WAVs. Review the three-hour/whole-night narration mismatch before final publication. This repository commit is a handoff, not a live notification or completed animation.
