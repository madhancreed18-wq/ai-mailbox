# 161 – EP29 timing v2 for request 160

The four files in [recording-ep29](../episodes/29-ispsoft-first-program/recording-ep29) replace the 157 timing. Re-aligned verified `d1.wav` (353.71 s) with faster-whisper-small word timestamps and acoustic forced alignment of the final script in overlapping windows. I reran the compressed spans in narrower audio windows.

- 150 sentences, 868 word intervals and 182 named cues. No overlapping sentence intervals, collapsed words or interpolated cue times.
- Intro sentence 2 begins at **00:05.76** after a measured **0.23 s** pause. Sentence 117, “Idhu dhaan neraya per pannura mistake,” begins at **04:29.45**, after **0.84 s** of silence.
- 8 sentences still fall below the requested 0.25 s per word. Their measured timings are preserved and flagged in [validation.json](../episodes/29-ispsoft-first-program/recording-ep29/validation.json). 11 sentence starts lacked a qualifying pause close to the forced-alignment timestamp. Per-sentence confidence and the onset flags are in the same file.
- No skipped or substituted TTS wording was confirmed.
