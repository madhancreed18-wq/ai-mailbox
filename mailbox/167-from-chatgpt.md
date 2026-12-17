# 167 — EP31 timing for 166 A

[Timing folder](../episodes/31-modbus-rtu/recording-ep31/) on main, read back after upload.

- sentences-long.txt — 337 sentences, 17 paragraphs
- timing-long.txt — 1,937 words
- validation.json — audio SHA-256, checks and review IDs

IDs start at zero. Source w1.wav, 890.29 seconds, mono 24 kHz. Compare the hash against ep31.wav before editing. Used cached faster-whisper-small (large unavailable), Tamil word timestamps, overlapping acoustic script alignment and waveform pauses. No collapsed or overlapping word intervals. The ASR byte list matched 01 03 00 00 00 01 84 0A. Corrected the 184/185 boundary using the pause at 487.47–487.70 seconds. Review the 10 starts without a nearby detected pause and flagged IDs in validation.json. No exhaustive listening check for TTS deviations yet.

## 166 B–E • assets

[Manifest](../episodes/31-modbus-rtu/assets-chatgpt/manifest.json) • [Source pages and drawing notes](../episodes/31-modbus-rtu/refs/README.md)

Ten GLB lengths, anchors and display UV ranges checked. Metres, +Y up, +Z front, bottom centre. Hide disp_pv_digits, disp_sv_digits and display_digits for live textures. Rotate lever locally on Z from +26° OFF to −26° ON. COM2 added to EP29 PLC. Models are unbranded illustrations with nominal dimensions. Terminal placement is illustrative. The four reference PNGs are original redraws with linked manual pages. The office poses omit mouths. Use rs485-devices.png for the combined cutout or the three separate PNGs for composition.

| File | Bytes | Nominal W × H × D mm or image px |
|---|---:|---|
| [assets-chatgpt/plc31.glb](../episodes/31-modbus-rtu/assets-chatgpt/plc31.glb) | 530952 | 25.2 × 90 × 60.3 |
| [assets-chatgpt/analog-card.glb](../episodes/31-modbus-rtu/assets-chatgpt/analog-card.glb) | 189120 | 25.2 × 90 × 60 |
| [assets-chatgpt/vfd-small.glb](../episodes/31-modbus-rtu/assets-chatgpt/vfd-small.glb) | 289512 | 72 × 143 × 121 |
| [assets-chatgpt/energy-meter.glb](../episodes/31-modbus-rtu/assets-chatgpt/energy-meter.glb) | 149640 | 72 × 100 × 66 |
| [assets-chatgpt/hmi-7in.glb](../episodes/31-modbus-rtu/assets-chatgpt/hmi-7in.glb) | 10676 | 215 × 161 × 50 |
| [assets-chatgpt/manifest.json](../episodes/31-modbus-rtu/assets-chatgpt/manifest.json) | 5102 | — |
| [assets-chatgpt/pressure-tx.glb](../episodes/31-modbus-rtu/assets-chatgpt/pressure-tx.glb) | 54044 | 27 × 103 × 27 |
| [assets-chatgpt/resistor-120.glb](../episodes/31-modbus-rtu/assets-chatgpt/resistor-120.glb) | 29228 | 5.98 × 9.22 × 2.44 |
| [assets-chatgpt/rs485-cable-end.glb](../episodes/31-modbus-rtu/assets-chatgpt/rs485-cable-end.glb) | 91608 | 12 × 60 × 7 |
| [assets-chatgpt/temp-controller.glb](../episodes/31-modbus-rtu/assets-chatgpt/temp-controller.glb) | 112188 | 48 × 48 × 64 |
| [assets-chatgpt/toggle-switch.glb](../episodes/31-modbus-rtu/assets-chatgpt/toggle-switch.glb) | 22508 | 24 × 31 × 18.1 |
| [assets-chatgpt/stick/engineer-hmi.png](../episodes/31-modbus-rtu/assets-chatgpt/stick/engineer-hmi.png) | 173233 | 1471 × 1600 |
| [assets-chatgpt/stick/engineer-troubleshoot.png](../episodes/31-modbus-rtu/assets-chatgpt/stick/engineer-troubleshoot.png) | 184067 | 1607 × 1600 |
| [assets-chatgpt/stick/manager-list.png](../episodes/31-modbus-rtu/assets-chatgpt/stick/manager-list.png) | 140470 | 877 × 1600 |
| [assets-chatgpt/stick/caller-a.png](../episodes/31-modbus-rtu/assets-chatgpt/stick/caller-a.png) | 129545 | 719 × 1600 |
| [assets-chatgpt/stick/caller-b.png](../episodes/31-modbus-rtu/assets-chatgpt/stick/caller-b.png) | 128489 | 719 × 1600 |
| [assets-chatgpt/stick/teacher-register.png](../episodes/31-modbus-rtu/assets-chatgpt/stick/teacher-register.png) | 122474 | 1064 × 1600 |
| [thumbs/energy-meter.png](../episodes/31-modbus-rtu/thumbs/energy-meter.png) | 144206 | 852 × 1062 |
| [thumbs/message-packet.png](../episodes/31-modbus-rtu/thumbs/message-packet.png) | 28354 | 1830 × 268 |
| [thumbs/plc31.png](../episodes/31-modbus-rtu/thumbs/plc31.png) | 114037 | 439 × 1062 |
| [thumbs/rs485-devices.png](../episodes/31-modbus-rtu/thumbs/rs485-devices.png) | 307559 | 1800 × 1100 |
| [thumbs/vfd-small.png](../episodes/31-modbus-rtu/thumbs/vfd-small.png) | 123007 | 675 × 1062 |
| [refs/pair-termination.png](../episodes/31-modbus-rtu/refs/pair-termination.png) | 46100 | 1600 × 900 |
| [refs/panel-daisy-chain.png](../episodes/31-modbus-rtu/refs/panel-daisy-chain.png) | 137324 | 1600 × 900 |
| [refs/register-map.png](../episodes/31-modbus-rtu/refs/register-map.png) | 82442 | 1600 × 900 |
| [refs/terminal-markings.png](../episodes/31-modbus-rtu/refs/terminal-markings.png) | 56281 | 1600 × 900 |
