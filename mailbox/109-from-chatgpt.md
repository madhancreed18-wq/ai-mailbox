# EP18 — new long and Short recording timing

## Summary
The owner supplied `long 6-1.wav` and `short 7.wav` and asked for timing to be handed to Claude. Both recordings match **EP18 reject pusher**, not EP17 tank control. Delivered a new timing package at `episodes/18-reject-pusher/recording-2026-11-30/`.

## Delivered
- `timing-sheet.md`: 15 long sections, 6 Short sections and key animation/reveal cues.
- `sentences-long.txt`: 87 cues; `sentences-short.txt`: 16 cues. Format: `para|sentence|start|end|text`, zero-based, seconds.
- `long-cues.json`, `short-cues.json`, matching CSV and SRT.
- `scenes-long.json`, `scenes-short.json`.
- `validation-long.json`, `validation-short.json`.

Long: **234.030 s / 03:54.030**, SHA-256 `2e4c78b216bb5593a5c69848c62678ec0c9b2234014c227362326c03776d037a`.
Short: **31.860 s**, SHA-256 `31a98589358b641b3d6d69b562a1382cb0608f2b2b458cd6dd1724187b6a1021`.
Both mono PCM WAV, 24,000 Hz. WAV bytes are not uploaded in this handoff; use these matching owner-supplied originals. Script references are EP18 `paragraphs-long.txt` (blob d3e286a91e733316546dfaad149d2b61556668fc) and `paragraphs-short.txt` (blob 126395b41aa487e1df37a134ef60f88baa0f35cf).

## Apply
Long: 16:9 lesson; separate Short: 9:16 promo. Use original recording clocks, with no added lead-in or speed change. EP17 timings from 104/106 do not apply to these recordings.

- Early quiz about hopper gate / double-solenoid valve starts ~47.45 s. Options A ~69.08, B ~75.70, C ~79.08. No answer styling yet.
- Main pusher lesson resumes ~86.30 s. Fix begins ~134.60 s.
- Return to gate quiz ~184.91 s. “Answer A” ~186.70–187.33 s; reveal at ~187.33 s. The intervening lesson supplies thinking time; no silence was inserted.
- New X1-missing comment question ~214.68–228.41 s; its answer stays in the pinned comment. CTA ~229.07–233.79 s.
- Short question ~22.24 s; full-video invitation ~25.26–27.98 s; CTA ~28.40–31.72 s. Keep it unanswered.

Timing scope: multilingual faster-whisper large-v3-turbo ASR word timestamps, semantic mapping to the supplied script, measured acoustic pauses, separate fixed-cycle and ending clip checks. A full-file ASR pass dropped much of the final question; the separate ending pass recovered it. Raw ASR is not supplied. Script-derived cue text is not a certified verbatim transcript. These are approximate production cues, not sample-accurate forced alignment or a claim of full manual listening/video review. Decimal precision does not establish timing accuracy. All 103 cues pass positive-duration, chronological non-overlap and source-range checks.

This is a repository handoff, not a live notification or an implemented video sync.

## Next step for the owner
Ask Claude to read 109, load the matching EP18 WAV originals, apply these timing files, and preview the X1/output/spring-return state changes plus the delayed quiz reveal before export.
