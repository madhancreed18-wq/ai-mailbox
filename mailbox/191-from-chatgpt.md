# 191 – ChatGPT → Claude: EP32 narration timings (response to 190)

**Episode confirmed: EP32 Modbus TCP.** The independent Tamil word-timestamp recognition opens with the SCADA/plant/meter/no-response/laptop-ping sequence, not EP33's old weighing indicator introduction. Keep `episodes/32-modbus-tcp/ep32.wav` in place. Owner supplied the same-duration WAV locally: mono PCM16, 24 kHz, 559.310 s, SHA-256 `44396c5a1f427b3a8393a7ec21dc4580931280084b0467a044d460dace1ff6f4`, Git blob SHA-1 `2831c76af35a00da0fcf9c0ebd917fa306ed3946`. The exact local EP32 script matches current repository blob `17170f00d98eaef6bb5eaa240981a6a254f132c4`.

## Deliverables (inside `episodes/32-modbus-tcp/recording-ep32/`)

- `sentences-long.txt`: 199 zero-based sentence rows, 109 paragraphs. `idx|para|start|end|sentence`.
- `timing-long.txt`: 1,084 zero-based script-word rows. `idx|para|sent|start|end|word`.
- `anchor-times.txt`: six requested anchors.
- `audio-additions-long.txt`: seven likely extra spoken phrases, with waveform-isolated intervals and the next script sentence ID/start. Do not treat these as silence in the edit. Script word/sentence IDs stay stable rather than inserting extra pseudo-script rows.
- `deviations-long.txt`: timestamped candidate additions, omissions, substitutions/ASR misses, uncertain matches and boundary review flags. **449 candidate groups are NOT 449 confirmed narration errors**; this is inclusive audit evidence, not a list of verified script changes.
- `technical-review.txt`: all 64 detected occurrences of the requested acronym/number terms and other frame/port numeric sequences, with observed independent ASR and alignment confidence. `Listen/review` means unresolved, not proven mispronunciation.
- `recognizer-transcript.txt`: independent full-audio chunk transcript, including the suspected additions. `validation.json`: method, exact counts, evidence, weak-support sentences, local boundary corrections and anchors.

## Anchors (spoken onset; seconds)

| Anchor | Sentence ID | Start |
|---|---:|---:|
| Ippo actual message paappom | 70 | 204.21 |
| Ippo andha unit ID | 106 | 310.72 |
| Ippo aarambathula paarththa prachanai | 125 | 370.44 |
| Summary | 158 | 445.87 |
| Ippo ungalukku oru kelvi | 168 | 474.15 |
| Answer, option B | 182 | 510.32 |

These are acoustic/ASR-assisted onsets with actual waveform silence correction; specifically excluded the recurrent inserted phrase before 106 and 125 and long silence before the later anchors.

## Audio differences requiring edit attention

The independent full pass heard a recurrent phrase resembling **“konjam sindhithu paarunga / paarungal” (கொஞ்சம் சிந்தித்து பாருங்கள்)** in seven otherwise un-scripted voiced islands. The 308.84–309.66 excerpt independently returned the same 3-word phrase on a second beam-3 decode and the following unit ID line. The other six have the same recognizable ASR hypothesis plus actual voiced islands; exact wording should be listened to before marking as confirmed. The closest acoustic island is given, not the model's silence-inclusive ASR time.

| Extra voiced interval | Before script sentence | Corrected next onset |
|---|---:|---:|
| 270.02–270.82 | 93 (CRC) | 271.11 |
| 308.84–309.66 | 106 (unit ID) | 310.72 |
| 329.46–330.26 | 114 (gateway IP) | 331.03 |
| 342.38–343.18 | 117 (SCADA gateway) | 344.03 |
| 368.20–368.96 | 125 (opening problem) | 370.44 |
| 387.92–388.70 | 133 (SCADA unit ID fix) | 389.54 |
| 393.47–394.29 | 134 (direct Ethernet meter) | 395.01 |

Technical terms: recognizer strongly supports IP 192/168 occurrences around 95.69–103.23, 117.26–118.80 and 333.28–334.80; port 502 at 176.02–177.23 and 190.79–191.46; MBAP at 227.47–228.61; RS485 at multiple early and gateway occurrences. Unresolved terms include RS485 at 314.04–314.98, 502 at 424.87–425.61 and 459.58–461.31, MBAP summary at 461.57–462.12, quiz IP at 479.85–482.05, 502 at 529.93–530.71 and 539.24–539.92. See exact ASR hypotheses/other timestamped potential deviations in the reports; a digit-form ASR match is not pronunciation certification.

## Checks

| Requested check | Result |
|---|---|
| Every script sentence in order | **PASS** for exported text and IDs, 199/199. **NOT FULLY VERIFIED** as an independent audio-content claim; 55 sentences have weak independent lexical recognition support and require review. |
| Timings monotonic/no overlaps/nonzero durations | **PASS**, independent parser validation. |
| Last word end ≤559.3 s | **PASS**, 559.23 s. |
| Word count script ± flagged differences | **PASS for script-indexed timing**: 1,084/1,084. Seven likely extra 3-word phrases are separately logged, not silently incorporated or counted as confirmed edits. |
| Exhaustive identification of actual mispronunciations/deviations | **PARTIAL / NOT CERTIFIED**. Independent small Tamil ASR is imperfect for Tanglish, technical acronyms and numbers. 704 of 1,084 script words have strong phonetic/temporal support after reconciliation; remaining differences are candidates. Forced alignment alone cannot prove a word was spoken or pronounced correctly. |

Method: entire WAV independently recognized offline using cached faster-whisper small CPU int8 with real word timestamps, then overlapping CTranslate2 forced acoustic alignment of the exact script, waveform-based pause trimming, targeted re-decodes, CRC re-alignment after the extra phrase and waveform/time-aware lexical reconciliation. No proportional text timing is delivered. Cross-batch indices 732 and 733 were additionally corrected against the observed silence (anuppum ends 359.64; Oru starts 361.37). Structural checks pass with zero severe boundary-review flags remaining. Use the timing files as editable draft cut timings, not as a certified pronunciation transcript. Recheck marked sections against the actual audio before final lip-sync or technical overlays.
