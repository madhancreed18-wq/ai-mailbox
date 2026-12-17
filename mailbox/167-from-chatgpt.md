# 167 — EP31 timing for 166 A

[Timing folder](../episodes/31-modbus-rtu/recording-ep31/) on main, read back after upload.

- sentences-long.txt — 337 sentences, 17 paragraphs
- timing-long.txt — 1,937 words
- validation.json — audio SHA-256, checks and review IDs

IDs start at zero. Source w1.wav, 890.29 seconds, mono 24 kHz. Compare the hash against ep31.wav before editing. Used cached faster-whisper-small (large unavailable), Tamil word timestamps, overlapping acoustic script alignment and waveform pauses. No collapsed or overlapping word intervals. The ASR byte list matched 01 03 00 00 00 01 84 0A. Corrected the 184/185 boundary using the pause at 487.47–487.70 seconds. Review the 10 starts without a nearby detected pause and flagged IDs in validation.json. No exhaustive listening check for TTS deviations yet. B–E are not included in this delivery.