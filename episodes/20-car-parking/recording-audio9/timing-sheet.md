# EP20 car parking — long 9 / shorts 9 timing

**Original clocks:** long 9.wav **318.910 s / 05:18.910**; shorts 9.wav **36.840 s**. No intro offset, speed change or extra thinking pause.

## Long scenes

| Scene | Start | End | English heading | First words | Last words |
|---|---|---|---|---|---|
| 1 | 00:00.000 | 00:30.700 | Hook: FREE -70 then FREE 30 | Indha mall parking-ai konjam kavaninga. Mothamaa paththu slot. Kaalaila | Indha parking-ai PLC-la naama build panni, solve panni paarppom. |
| 2 | 00:31.390 | 00:48.790 | Entry/exit gates, sensors and display I/O | Mudhalla parking eppadi velai seyyanum-nu paarppom. Oru entry gate, | Y2, red FULL lamp Y3, adhoda free slot number. |
| 3 | 00:49.440 | 00:57.300 | Count and full-capacity rules | Moonu rule. Car ulla pona, count onnu koodanum. Car | ulla irundhaa FULL. Appo entry barrier open aagave koodadhu. |
| 4 | 00:58.080 | 01:09.790 | D0 occupancy; D1 = 10 minus D0 | Count-ai vaikka oru data register, D0. Ulla irukkura car | irundhu D0-ai kazhichu, D1-la podum. D1 dhaan board-la varudhu. |
| 5 | 01:10.340 | 01:26.950 | Barrier SET and falling-edge RESET rungs | Ippo barrier rung. Entry button X0 press pannaa, FULL | press pannaa Y1 SET. X3 falling edge-la Y1 RESET. |
| 6 | 01:27.640 | 01:38.440 | SPACE/FULL comparison | Board lamp rung. D0 paththu-ku samam, illa adhukku mela-na, | Idhukku compare contact. D0 greater than or equal K10. |
| 7 | 01:39.360 | 02:01.400 | Early power-cut A/B/C quiz — answer hidden | Inga oru quiz. Indha parking-la ezhu car ulla irukku. | FULL lamp ON aagum. Yosichi vachukkonga. Answer kadaisila paarppom. |
| 8 | 02:02.070 | 02:14.100 | Wrong count rungs: INC / DEC | Ippo count rung. Entry sensor X1 ON aanaa, INC | plus one, veliya pona minus one. Paakka simple-aa theriyudhu. |
| 9 | 02:14.510 | 02:35.990 | Wrong-program run: repeated increments | Run pannuvom. Board FREE paththu. D0 zero. Mudhal car | pona appuram, D0 enbadhu. FREE minus ezhubadhu. FULL ON. |
| 10 | 02:36.710 | 02:40.000 | Why eighty increments for one car? | Oru car-ku, oru INC dhaane ezhudhinom. Appuram yen enbadhu | oru INC dhaane ezhudhinom. Appuram yen enbadhu thadava koodudhu? |
| 11 | 02:40.700 | 02:58.320 | PLC scan: 10 ms example and eighty INC executions | PLC program-ai mel-la irundhu keezha varaikkum oru thadava padichu | mela point eight second nikkudhu. Enbadhu scan. Enbadhu INC. |
| 12 | 02:59.020 | 03:07.950 | Exit repeats DEC: D0 -20, FREE 30 | Exit-layum adhe kadhai. Car ore second sensor X3 mela. | irundhu minus irubadhu. Paththu minus, minus irubadhu. FREE muppadhu. |
| 13 | 03:08.610 | 03:19.160 | Signed register and syntax explanation | D0 oru sixteen-bit signed register. Minus value-um vaikkum, periya | varudhu. PLC error edhuvum kaattala. Instruction ellaam correct syntax. |
| 14 | 03:19.390 | 03:33.360 | Level versus rising edge | Prachanai INC-um DEC-um velai seyyura vidham. Input ON-aa irukkura | OFF-la irundhu ON aagura andha oru edge. Rising edge. |
| 15 | 03:34.240 | 03:49.180 | Fix with INCP / DECP or LDP | Adhukku INCP. P-na pulse. X1 OFF-la irundhu ON aagura | rising edge contact LDP X1-aa maathalaam. Rendum adhe velai. |
| 16 | 03:49.760 | 04:01.250 | Correct run: one count per car; reach capacity | Thirumba run pannuvom. FREE paththu. Mudhal car sensor mela | car, paththu car. D0 paththu. FREE zero. FULL ON. |
| 17 | 04:01.710 | 04:18.360 | Eleventh car blocked; exit frees one slot | Paththonnaavadhu car vandhu X0 press pannudhu. FULL ON-la irukku. | X0 press pannudhu, barrier open. Parking correct-aa ozhunga odudhu. |
| 18 | 04:18.940 | 04:35.350 | Summary | Summary. Onnu, INC, DEC maadhiri instruction, input ON-aa irukkura | limit thaandiyum pogum. Monitor mode-la D0 value-ai kandippaa paarunga. |
| 19 | 04:36.020 | 04:43.010 | Return to quiz and recorded Answer B | Ippo quiz answer. Ezhu car ulla, current cut, thirumba | thirumba RUN. Answer B. D0 zero aagidum, FREE paththu. |
| 20 | 04:43.760 | 05:04.400 | Recorded FX register explanation / reject A and C | FX PLC-la D0 mudhal D199 varaikkum general data register. | Option C-la FULL varaadhu. D0 zero-na, FULL eppadi varum? |
| 21 | 05:05.130 | 05:11.790 | New retentive-register comment question | Ippo unga turn. Current cut aanaalum, parking count marakkaama | irukka, D0-ku badhila endha register use pannuveenga? Comment-la sollunga. |
| 22 | 05:12.480 | 05:18.610 | Like/share/subscribe | Indha video useful-aa irundhaa like pannunga, share pannunga. Innum | build panni solve panna, Factory Decode Tamil-ai subscribe pannunga. |

## Quiz and display cues

- Quiz scenario 99.36–109.00 s; choices A ~109.00, B ~112.70, C ~115.70. Keep all three neutral.
- Think/answer-later invitation 119.50–121.40 s. The intervening lesson supplies thinking time; no silence was added.
- Return to quiz 276.02 s. “Answer B” 280.16–280.76 s; **reveal/highlight B at 280.80 s / 04:40.80**.
- Wrong entry result D0=80, FREE=-70, FULL at 150.96–155.99 s. Wrong exit result D0=-20, FREE=30 at 182.00–188.00 s.
- Correct first-car result D0=1, FREE=9 at 229.76–234.66 s. Capacity D0=10, FREE=0, FULL at 238.38–241.25 s. After exit D0=9, FREE=1, SPACE at 246.44–253.40 s.
- New comment question 305.13–311.79 s; no spoken answer. CTA 312.48–318.61 s. Like ~313.44–313.98, share ~314.02–314.52, subscribe ~318.08–318.60 s. Retain source tail through 318.91 s.

## Short scenes

| Scene | Start | End | Heading | First words | Last words |
|---|---:|---:|---|---|---|
| 1 | 0.00 | 1.84 | Parking mystery hook | Indha mall parking-ai konjam kavaninga. | Indha mall parking-ai konjam kavaninga. |
| 2 | 2.58 | 10.80 | Ten slots; first car enters | Mothamaa paththu slot. Kaalaila board-la FREE paththu. Mudhal car | Mudhal car ticket button press panni, medhuvaa ulla varudhu. |
| 3 | 11.65 | 23.51 | FREE -70 / FULL / second car blocked despite nine empty slots | Thideernu board maarudhu. FREE minus ezhubadhu. Red FULL lamp | barrier open aagave illa. Ulla ombadhu slot kaali-aa irukku. |
| 4 | 24.37 | 30.57 | First car exits; FREE 30 contradiction | Mudhal car veliya pona appuram, board-la FREE muppadhu. Paththu | appuram, board-la FREE muppadhu. Paththu slot parking-la, muppadhu free-aa? |
| 5 | 31.41 | 36.48 | Full-video invitation | Indha car parking-ai, PLC-la eppadi solve panna porom-nu, keezha | solve panna porom-nu, keezha link-la irukkura full video-la paarunga. |

Short is an unanswered parking mystery/promo. It contains the full-video invitation at 31.41–36.48 s and no separate spoken like/share/subscribe line. Retain tail through 36.84 s.

## Scope and use

Validated 22 long scenes, 5 Short scenes and 38 selected long-event ranges. Scene lists have positive duration, chronological non-overlap and all times inside their measured WAV durations. Event annotations can overlap scenes.

Semantic scenes and selected phrases were mapped with multilingual faster-whisper large-v3-turbo word timestamps, overlapping clips and measured acoustic quiet intervals. Targeted checks recovered the pulse-to-correct-run boundary retention explanation and closing CTA. No proportional text-length timing or stretched old timeline.

These are approximate production cues, not word-by-word forced alignment, sample-accurate timings, a full manual listening claim or video sign-off. Number/register tokens are sometimes misrecognized by ASR; first/last words and reference text come from the matching script. They are not certified verbatim subtitles. Two decimals do not establish 10 ms accuracy.

`timing-*.txt` schema: `paragraph|start|end|first words|last words`, zero-based paragraph IDs and seconds. It is not the older sentence schema. JSON/CSV include paragraph reference text and English headings.

Only timing/reference files are transferred. Claude must use the matching owner-supplied WAV originals. No audio/video edit has been performed. The 10 ms scan used in the narration is an illustrative assumption, not measured hardware performance.

## Retention assumption for production QA

The recorded quiz says B. Keep that timing, but identify the exact FX model and intended non-latched/default-register setup before treating the claim as universal. Mitsubishi’s FX3 programming manual section 4.9.3 distinguishes general and latched data registers, notes clearing of general data on RUN-to-STOP/power interruption, and documents a STOP-retention exception using M8033 plus model-specific backup arrangements. This timing handoff does not certify the retention configuration or select a replacement register.

[Mitsubishi FX3 programming manual, section 4.9.3, printed page 133](https://dl.mitsubishielectric.com/dl/fa/document/manual/plc_fx/jy997d16601/jy997d16601r.pdf#page=135)
