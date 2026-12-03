# EP21 automatic car wash — long 1 / short 1 timing

**Original clocks:** long 1.wav **351.000 s / 05:51.000**; short 1.wav **27.990 s**. No intro offset, speed change, padding or added thinking silence.

## Long scenes

| Scene | Start | End | Heading | First words | Last words |
|---|---|---|---|---|---|
| 1 | 00:00.000 | 00:27.760 | Hook: spray and soap but no brush | Indha automatic car wash-ai konjam kavaninga. Oru car road-la | car wash-ai PLC-la naama build panni, solve panni paarppom. |
| 2 | 00:28.510 | 00:50.550 | Car-wash I/O and brush-home sensor | Mudhalla car wash-la enna irukku-nu paarppom. Car correct position-la | dryer blower Y3. Wash mudinjadhu-nu green GO light Y4. |
| 3 | 00:51.280 | 00:58.810 | Three timed steps and one step at a time | Wash-ku moonu step. Spray paththu second. Brush padhinanju second. | paththu second. Ore neram ore step mattum dhaan nadakkanum. |
| 4 | 00:59.580 | 01:11.350 | M1/M2/M3/M4 sequence memory | Ovvoru step-kum oru M bit. M1 spray step. M2 | Car X1 mela irukkumbodhu START press pannaa, SET M1. |
| 5 | 01:12.050 | 01:22.790 | Spray rung and transition | Spray rung. M1 ON-aa irundhaa, Y0 spray ON, timer | SET M2, RST M1. Spray mudinju, brush step start. |
| 6 | 01:23.510 | 01:44.340 | Wrong brush transition uses M2 and home X2 | Brush rung. M2 ON, T1 count pannumbodhu, Y1 arm | Adhanaala, M2-um X2-um ON aanaa, SET M3, RST M2. |
| 7 | 01:45.310 | 01:59.090 | Dryer / wash-complete / GO light | Dryer rung. M3 ON, Y3 dryer ON, timer T2 | on pannum. Car veliya pona, X1 OFF, M4 RST. |
| 8 | 01:59.850 | 02:24.890 | Early rung-order A/B/C quiz — answer hidden | Inga oru quiz. Program-ai fix pannaama, brush step-oda transition | padhinanju second velai seyyum. Yosichi vachukkonga. Answer kadaisila paarppom. |
| 9 | 02:25.710 | 02:47.100 | Run wrong program: M1 jumps to M3 | Ippo run pannuvom. Car vandhu X1 mela nikkudhu. START. | ON. Dryer ON. Brush Y1, Y2 rendum OFF-laye irukku. |
| 10 | 02:47.940 | 02:55.080 | Where did SET M2 go? | T0 DONE aachu. SET M2 rung-um execute aachu. Appuram | M2 enga pochu? Monitor-la oru thadava kooda M2 eriyala. |
| 11 | 02:55.560 | 03:26.620 | Slow-motion same-scan SET and RESET | Scan-ai slow motion-la paarppom. PLC mel-la irundhu keezha padikkudhu. | already OFF. Y1, Y2 oru scan kooda ON aagala. |
| 12 | 03:27.340 | 03:38.100 | Why the monitor misses M2 | Monitor screen, scan-ai vida romba medhuvaa refresh aagum. Oru | monitor-ku theriyave theriyadhu. Program-la error illa. PLC error kaattala. |
| 13 | 03:38.700 | 03:51.460 | Home condition is already true at step entry | Prachanai transition condition-la. Arm home-la irukkradhu, brush mudinja appuram | already true-aa irundhaa, andha step ore scan-la skip aagidum. |
| 14 | 03:52.240 | 04:10.040 | Fix: require M2 AND T1 DONE AND X2 | Fix. Brush step mudiyura condition, step-kulla nadakkura oru event-aa | T1 DONE aagura varaikkum, X2 ON-aa irundhaalum step nagaraadhu. |
| 15 | 04:10.670 | 04:32.590 | Run fixed complete wash cycle | Thirumba run pannuvom. START. Spray paththu second. T0 DONE. | Dryer paththu second. Green light. Car clean-aa veliya varudhu. |
| 16 | 04:33.250 | 04:51.230 | Summary | Summary. Onnu, PLC oru scan-la mel-la irundhu keezha ellaa | transition-ku step-kulla nadakkura event use pannunga. Timer DONE maadhiri. |
| 17 | 04:52.030 | 05:02.880 | Return to quiz and recorded Answer A | Ippo quiz answer. Brush transition rung-ai spray transition-ku mela | ON, brush output-um oru scan mattum ON, brush suthaadhu. |
| 18 | 05:03.510 | 05:34.230 | Scan n / scan n+1; why B and C are wrong | Scan n-la, brush transition rung mela irukku. M2 OFF, | rung order maathinaa prachanai pogaadhu. Transition condition dhaan prachanai. |
| 19 | 05:34.950 | 05:43.500 | New car-moves / X1-OFF comment question | Ippo unga turn. Wash nadakkumbodhu, driver car-ai munnaadi nagarthitaanga, | enna pannanum? Program-la endha rung add pannuveenga? Comment-la sollunga. |
| 20 | 05:44.430 | 05:50.780 | Like/share/subscribe | Indha video useful-aa irundhaa like pannunga, share pannunga. Innum | build panni solve panna, Factory Decode Tamil-ai subscribe pannunga. |

## Key reveal and state cues

- Early quiz ~119.85 s. A ~128.96 s, B ~134.40 s, C ~139.46 s. Keep all choices visually neutral. Thinking invitation ~143.22–144.89 s.
- Original wrong order: the normal run appears to go M1 -> M3. In the slow internal trace, M2 is set and reset within the same scan before the lower output rungs. Keep external Y1/Y2 OFF in this original ordering.
- Fix starts ~232.24 s. The corrected transition requires **M2 AND T1 DONE AND X2**. Run the fixed cycle at ~250.67–272.59 s.
- Quiz return ~292.03 s. **Answer A** is spoken ~297.86–298.28 s. Reveal/highlight A at **298.35 s / 04:58.35**, after the label.
- The quiz changes the rung order: distinguish its one-scan output pulse from the original program’s no-output-pulse case.
- New comment question ~334.95–343.50 s: car moves during washing and X1 goes OFF. Keep its answer hidden.
- CTA ~344.43–350.78 s. Like ~345.44, share ~346.08, subscribe ~350.28 s. Retain tail to 351.00 s.

## Short scenes

| Scene | Start | End | Heading | First words | Last words |
|---|---:|---:|---|---|---|
| 1 | 0.00 | 2.70 | Automatic car-wash hook | Indha automatic car wash-ai konjam kavaninga. | Indha automatic car wash-ai konjam kavaninga. |
| 2 | 3.11 | 8.55 | Car arrives / START / spray and soap | Car wash bay-kulla vandhu nikkudhu. START press. Water spray, | nikkudhu. START press. Water spray, car muzhukka soap nurai. |
| 3 | 9.32 | 15.65 | Brush skipped; dryer starts instead | Paththu second. Ippo brush vandhu thaeikkanum. Aanaa brush nagaravae | thaeikkanum. Aanaa brush nagaravae illa. Neradiyaa dryer kaathu adikkudhu. |
| 4 | 16.15 | 22.09 | GO / soapy car leaves / mystery question | Green light. Car veliya varudhu. Soap nurai apdiye irukku. | Soap nurai apdiye irukku. Brush yen velai seyyave illa? |
| 5 | 22.54 | 27.73 | Full-video invitation | Indha car wash-ai, PLC-la eppadi solve panna porom-nu, keezha | solve panna porom-nu, keezha link-la irukkura full video-la paarunga. |

Short is an unanswered hook/promo. It has no separate spoken like/share/subscribe line. Full-video invitation ~22.54–27.73 s; preserve tail to 27.99 s.

## Method, scope and files

Validated **20 long scenes, 5 Short scenes and 42 event ranges**. Scene lists have positive durations, chronological non-overlap and boundaries inside the measured WAVs. Independent event annotations may overlap scenes.

Multilingual faster-whisper large-v3-turbo word timestamps on overlapping clips, acoustic quiet-interval checks, and targeted passes for quiz choices, slow-motion boundary, corrected-run boundary, answer label and CTA. Some ASR passes repeated or skipped speech. Register/bit names and reference wording follow the matching script; raw ASR is not delivered.

These are approximate production scene/phrase cues, not word-by-word forced alignment, sample-accurate boundaries, certified verbatim subtitles, full manual listening or video sign-off. Decimal formatting does not establish 10 ms accuracy. The script’s sub-10-ms scan example and physical motor response were not measured or validated by this timing task.

`timing-*.txt`: `paragraph|start|end|first words|last words`, zero-based paragraph IDs and seconds. It is not the older sentence-cue schema. Scene JSON/CSV include English headings and script reference text. Key-event JSON/CSV contain selected animation/reveal cues.

Process durations 10/15/10 seconds and controller scan timing are separate from the narration clock. Show any slowed or compressed demonstration clearly. No audio, program or video edit has been performed. Only timing/reference files are transferred; Claude must use the matching owner-supplied WAV originals.
