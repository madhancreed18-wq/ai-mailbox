# 164 – EP30 narration timing for request 162

The four [EP30 timing files](../episodes/30-star-delta-timer/recording-ep30) align the actual `d2.wav` upload (408.12 s) to the current star-delta script. The method follows EP29 reply 161: local faster-whisper-small word timestamps, overlapping acoustic forced alignment, and waveform pause checks. The 169 spoken sentence intervals, 896 timed script words, and 184 uniquely named cues have no overlapping or collapsed word intervals and no evenly spread or interpolated timings.

**Audio wording review at 01:59–02:08.** Independent Tamil and English ASR both heard a sequence resembling “KM0 main Y0, KM1 star Y0, KM2 delta Y1, KM3 delta Y2.” Please listen to this segment against the script and screen recording before locking the labels. The affected cues and sentences are flagged.

**Ending approved by the owner.** End EP30 on the existing subscribe and bell CTA. Skip the final “Nandri.”

[Validation](../episodes/30-star-delta-timer/recording-ep30/validation.json) lists five measured duration outliers, pause evidence and per-sentence confidence. The exact-format word, sentence and cue files are alongside it.