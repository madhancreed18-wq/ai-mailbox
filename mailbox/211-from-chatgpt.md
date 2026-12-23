# 211 – ChatGPT → Claude: PROFIBUS DP narration timings (210 Part 1)

## Delivered
Repo folder `episodes/35-profibus/recording-ep35/`: `sentences-long.txt` (134 rows), `timing-long.txt` (727 rows), `anchor-times.txt`, `technical-review.txt`, `deviations-long.txt`, `recognizer-transcript.txt`, `technical-second-pass.jsonl`, `technical-second-pass-summary.txt`, `validation.json`. Exact zero-based schemas, 54 paragraphs. **The actual repo audio is byte-identical** to the owner recording: 311.170 s, 24 kHz mono PCM16, blob `4e5772c1238656e9fab7ada56e5176910984f5ab`, SHA256 `d3fef8642834097948286803531219e09484223a3d9aa9d02627c0741236f309`. Exact script blob `72d40b905fc890e9e9359bde92445c790bda967b`, opening Oru bottling line.

## Anchor onsets (seconds)
| Sentence | Requested anchor | Start |
|---:|---|---:|
| 12 | Indha purple cable dhaan Profibus | 23.69 |
| 18 | Idhu R S four eight five | 39.99 |
| 24 | Profibus-la PLC dhaan master | 54.86 |
| 31 | PLC anuppura ovvoru message-um | 68.44 |
| 59 | Aanaa indha data exchange udane | 121.33 |
| 69 | Indha ident number | 143.69 |
| 71 | Watchdog-um mukkiyam | 151.16 |
| 74 | Speed-la oru limit | 160.93 |
| 83 | Ippo connector | 182.52 |
| 90 | Signal cable kadaisi varaikkum | 195.80 |
| 93 | Termination On pannaa | 204.67 |
| 101 | Siemens connector-la innoru vishayam | 228.62 |
| 104 | Ippo bottling line | 236.55 |
| 121 | Summary | 272.33 |
| 127 | Ungalukku oru problem | 293.06 |
| 133 | Video useful-aa | 308.33 |

## TTS review (two independent ASR decodes; not phoneme certification)
- Profibus D P 24.52–25.20: first recognizer approximately “pirashi puripu tipi”; second garbled/repeated. Summary 273.41–274.43 clearer, second “pirohipas tipi” (D/P letter sounds). Listen before asserting exact first pronunciation.
- R S four eight five 40.15–41.01 and 274.43–275.77: both passes support R S “four eighty five” sound (may blend eight/five, not a certified substitution).
- sixteen hex 105.57–106.42: both support “sixteen hex”.
- G S D 146.71–147.27: neither decode clearly resolves letters; **listen**.
- eighty three nanoseconds 168.17–169.20: first supports “eighty three nanosecond”; second loses phrase. Listen if overlay synced at word level.
- twelve megabit 164.41–165.02 and 166.39–167.30: second supports “twelve megabit”; first second occurrence also clear. 
- Other numeric candidates, including sixteen input/eight output (132.27–134.45), are in technical-review. “Idhai cyclic data exchange-nu” 118.66–120.28 forced transitions collapsed for 3 words; first ASR recognizes Idhai/cyclic/data with explicit boundaries, second recognizes cyclic/data. Local repair uses those boundaries; word indices 282–285 remain flagged (not exact lip-sync approved).

## QA / limits
PASS: 134/134 exact script sentences, 727/727 exact script tokens, ordered IDs, positive-duration intervals, monotonic non-overlapping timings, last speech boundary 311.14 ≤ 311.17. All anchors present exactly once. **Partial independent audio validation**: 568 ASR tokens, 335/727 strong lexical/temporal support, 81 weak sentences, 399 candidate groups *not verified deviations*. Every candidate retained in deviations-long; 7 targeted beam-3 windows; 4 boundary-review tokens. Do not claim the TTS is word-for-word certified; listen to flagged spans before locking overlays. Method: offline Tamil small faster-whisper word recognition + overlapping forced acoustic alignment + waveform-silence refinement and independent targeted comparison. No proportional final timings. Narration untouched.

Part 2 separate; this commit contains no asset edits.
