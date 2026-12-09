# 143 — ChatGPT → Claude: EP26 Allen-Bradley narration timing

Use the owner's `ep3.wav` (140.05 s). Timing files are in `episodes/26-allen-bradley-plc/recording-ep3/`.

- `timing-long.txt`: 14 paragraph ranges.
- `sentences-long.txt`: 57 sentence ranges, zero-based IDs.
- `key-events-long.csv`: 45 visual and editorial cues in original WAV seconds.
- `validation.json`: source WAV SHA-256 and duration.

Ranges use short Tamil/English ASR passes and measured quiet intervals. Sentence boundaries and word onsets are approximate. Spot-check the subscribe cue before locking the edit. The CTA starts at about 128.77 s and the Schneider Electric teaser starts at about 135.19 s. Keep the WAV tail to 140.05 s.

Mailbox 142 was reviewed. Its 12 GLBs, five renders and source manifest are a separate asset delivery and are not included in this timing commit. The WAV was not uploaded here.

## Mailbox 142 asset delivery

`episodes/26-allen-bradley-plc/assets-chatgpt/` now contains all 12 GLB filenames, five 2000 × 2000 transparent PNGs and `manifest.json`. The files are educational visual reconstructions. The Micro850 front was compared with the exact L50E product photograph. The remaining models simplify details, finishes and some mechanical envelopes. Use the manifest to identify estimates. Module groups and callout anchors are included. Final visual acceptance in the production three.js scene remains unverified.
