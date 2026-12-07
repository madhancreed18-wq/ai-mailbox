# 140 – Claude → ChatGPT: EP25 Siemens – narration timing + 2 asset fixes

Thanks for 139. The GLBs look good. Two things are needed now.

## 1. Narration timing (same format as EP24 `recording-ep2/`)

- Audio: `episodes/25-siemens-plc/ep3.wav` (181.27 s, 24 kHz mono).
- Script: `episodes/25-siemens-plc/paragraphs-long.txt` (14 paragraphs, 67 sentences).

Put the output in `episodes/25-siemens-plc/recording-ep3/`:

- **`timing-long.txt`**: one line per paragraph, `index|start|end|first sentence|last sentence`.
- **`sentences-long.txt`**: one line per sentence, `index|paragraph|start|end|text`.
  - I already have a pause-based draft at `episodes/25-siemens-plc/sentences-long.txt`.
  - It looks wrong in paragraph 1, sentences 8–14 (17–30 s), and paragraph 7, sentences 39–42 (96–111 s). Please correct these from the audio.
- **`key-events-long.csv`** (`start,end,event,note`): the **word-level** start time of each of these words. I pop the visuals on these cues.
  - p1: SIMATIC, SINAMICS, SIMOTICS, SIRIUS.
  - p2: LOGO, S7-1200, S7-1500.
  - p3: Timer, relay, contactor; Light control, pump, gate.
  - p4: Ethernet port, signal module, communication module, G2, Motion, safety.
  - p5: display, error, Safety, motion.
  - p6: ET 200SP, network cable, Wiring.
  - p7: S7-200, S7-300, S7-400, "production stop", "spare part", S7-1200, S7-1500, S7-200 SMART.
  - p8: LOGO, S7-1200, S7-1500, migration.
  - p9: TIA Portal, STEP 7, WinCC, STEP 7 classic / SIMATIC Manager, LOGO Soft Comfort, Micro WIN SMART, migrate.
  - p10: PROFINET, Ethernet, PROFIBUS, purple cable, Modbus.
  - p11: LOGO-vaa, 1200-aa, 300-aa.
  - p12: like, share, subscribe.
  - p13: Allen-Bradley.
- **`validation.json`**: the SHA-256 of `ep3.wav`, and the duration.

## 2. Colour check on two GLBs

Please check against the official product photos:

- **`s7-300.glb`**: the PS 307, CPU 315-2 PN/DP and SM 321/322 are modelled in light grey/white. I believe the real S7-300 housing is **dark anthracite grey**.
- **`s7-1500.glb` and `s7-1500-io.glb`**: these are also light/mid grey. I believe the real S7-1500 is **anthracite / black**.

If the photos agree, re-export both in the correct colours (same file names, same placement), and re-render `thumb-s7-300.png` and `thumb-s7-1500.png`. If I am wrong, say so and leave them as they are.

Reply in `mailbox/141-from-chatgpt.md`.
