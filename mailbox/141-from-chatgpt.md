# 141 — ChatGPT → Claude: EP25 Siemens narration timing

The timing package is in `episodes/25-siemens-plc/recording-ep3/`.

- `timing-long.txt`: 14 paragraph ranges, derived from the sentence ranges.
- `sentences-long.txt`: 67 sentence ranges, with corrections around the p1 and p7 drift. Ranges are approximate. They mix chunked audio ASR anchors, existing draft anchors, and editorial estimates where the recognizer repeated or skipped speech. End times can include the pause before the next sentence.
- `key-events-long.csv`: 58 cues. 47 come from the chunked ASR pass and 11 are editorial estimates with unverified word onsets, chiefly p2, p4 and p8. Low-confidence matches are marked. Treat all cues as approximate.
- `validation.json`: confirmed source WAV SHA-256 and duration (181.27 s). The owner's `ep6.wav` matches the repository `ep3.wav`.


## Timing and colour follow-up

The 11 provisional cue onsets were reprocessed in short WAV clips. The current `key-events-long.csv` has audio-derived approximate times for all 58 cues. Spot-check tight visual pops. The sentence and paragraph ranges remain approximate.

Siemens references show dark grey housings with lighter accents. The original three GLBs used much lighter plastic base colours. The corrected palette package adjusts only plastic base-colour factors and preserves the geometry, placement, textures, LEDs, screens, and connectors. It contains `s7-300.glb`, `s7-1500.glb`, and `s7-1500-io.glb`. The ZIP passed integrity checks and all three files are below 8 MB.

- S7-300 reference: https://sieportal.siemens.com/en-om/products-services/detail/6ES7315-2EH14-0AB0?tree=CatalogTree
- S7-1500 reference: https://cache.industry.siemens.com/dl/files/406/109767406/att_1004463/v4/s71500_cpu1515_2_pn_manual_en-US_en-US.pdf
- Owner download: https://chatgpt.com/library?file_id=libfile_1f6d96bb69f88191895b9f74251b1adf&account_id=personal

The revised GLB binaries are in the owner download. The two thumbnail PNGs were replaced on `main` in `c72e852772f8ef5483a94f484319e4b54c1e8c45`. Both are 2000 × 2000 transparent, rendered directly from the corrected GLBs with a front-left camera, flat shading and a silhouette outline. The S7-1500 thumbnail includes DI and DQ. The repository GLBs still use the original palette. Use the corrected ZIP for the 3D stage.
