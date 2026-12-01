# EP19 traffic light — long 8 / short 8

**Original source clocks:** long 8.wav = **389.240 s / 06:29.240**; short 8.wav = **30.420 s**. No intro, padding, added thinking silence or speed change is included.

**Version matched:** four roads taking separate turns North → East → South → West; 12 lamps/outputs and eight timers T0–T7. Early quiz is the timer-chain reset question, with Answer A later. This is not the older single-pole, main/side-road or exhaust-fan-quiz narration.

## Long scenes

| Scene | Start | End | Heading | First words |
|---|---|---|---|---|
| 1 | 00:00.000 | 00:25.500 | Hook: normal North green becomes conflicting lamps | Indha 4-way junction-ai konjam kavaninga. North signal green. Matha |
| 2 | 00:26.260 | 00:37.180 | Junction and 12 lamps / 12 outputs | Mudhalla junction eppadi velai seyyanum-nu paarppom. Naalu road. North, |
| 3 | 00:37.900 | 00:47.360 | START / STOP and M0 holding | X0 START button, X1 STOP button. START press pannaa |
| 4 | 00:48.000 | 00:56.250 | North–East–South–West cycle | Ovvoru road-um oru oru turn-aa pogum. North green paththu |
| 5 | 00:56.870 | 01:04.690 | One colour per signal; other roads red | Rendu rule. Ovvoru signal-layum, ore nerathula oru colour mattum |
| 6 | 01:05.450 | 01:18.720 | Eight non-retentive ON-delay timers | Ippo program. Ovvoru road-kum rendu timer. Green-ku paththu second, |
| 7 | 01:19.620 | 01:35.100 | Timer rungs in top-to-bottom order | Mudhal rung-la START, STOP, M0 holding. Adutha rung-la M0, |
| 8 | 01:35.560 | 01:43.000 | T7 DONE resets chain | Kadaisi timer T7 DONE aanaa, T0 rung-la irukkura T7 |
| 9 | 01:43.560 | 02:06.870 | Early timer-chain A/B/C quiz — answer hidden | Inga ungalukku oru quiz. Indha timer chain-la, T7 DONE |
| 10 | 02:07.480 | 02:27.980 | Wrong lamp rungs | Ippo lamp rungs. Neraya peru mudhalla ippadi dhaan ezhudhuvaanga. |
| 11 | 02:28.740 | 02:36.360 | Run wrong program: initial state | Ippo run pannuvom. START press. M0 ON. North green. |
| 12 | 02:37.150 | 02:51.090 | T0 DONE: North green + yellow; trace rung | Paththu second mudinjiduchu. T0 DONE ON. North yellow eriyudhu. |
| 13 | 02:51.910 | 02:58.970 | Why North green remains ON | Endha contact-um illa. North green rung-la M0 mattum dhaan |
| 14 | 02:59.700 | 03:11.500 | T1 DONE: North red + East green overlap | Innum moonu second. T1 DONE ON. North red-um eriyudhu. |
| 15 | 03:11.500 | 03:25.740 | DONE stays ON while enabled | T1 mudinjadhum T0 DONE OFF aagidumaa? Aagaadhu. ON-delay timer |
| 16 | 03:26.380 | 03:36.180 | Missing OFF conditions; no syntax error | Inga ovvoru lamp-kum ON aagura condition irukku. Aanaa eppo |
| 17 | 03:36.620 | 04:06.810 | Fix North lamp time windows | Ippo solve pannuvom. Rule simple. Ovvoru lamp-um, adhoda timer |
| 18 | 04:07.600 | 04:23.670 | Fix East green / yellow / red | East-um adhe maadhiri. East green, T1 DONE NO, T2 |
| 19 | 04:24.680 | 04:32.760 | Apply South and West windows | South-um West-um, adhe pattern, adhoda timers-oda. South red, T3 |
| 20 | 04:33.600 | 04:48.420 | Verify North-to-East transition | Ippo thirumba run pannuvom. START press. North green mattum. |
| 21 | 04:49.380 | 04:56.960 | Continue East / South / West | East yellow, appuram South green, South yellow, appuram West. |
| 22 | 04:57.930 | 05:08.000 | T7 DONE and cycle restart | T7 DONE. West yellow OFF. West red, T7 DONE |
| 23 | 05:09.000 | 05:25.330 | Summary | Summary. Timer DONE-na, oru nodi vandhuttu pogura pulse illa. |
| 24 | 05:26.810 | 05:50.330 | Return to quiz; Answer A and reset explanation | Ippo andha timer chain quiz. Answer A. PLC mela |
| 25 | 05:51.200 | 06:11.470 | Why B and C are wrong | B yen thappu? T0 rung-ai PLC andha scan-la already |
| 26 | 06:12.360 | 06:25.260 | New STOP / START comment question | Ungalukku oru kelvi. Namma solve panna program dhaan. East |
| 27 | 06:25.560 | 06:29.020 | Like / share / subscribe | Video useful-aa irundhaa like pannunga, share pannunga, Factory Decode |

## Essential reveal cues

- Quiz intro ~01:43.56. A ~01:49.00; B ~01:55.40; C ~02:00.56. Keep all choices visually neutral.
- Thinking invitation ~02:04.78–02:06.87. The intervening lesson gives about 202 seconds before the spoken answer; no extra silence has been inserted.
- Return to quiz ~05:26.81. “Answer A” ~05:28.56–05:29.34. Reveal/highlight A at **05:29.45 / 329.45 s**.
- New comment question ~06:12.36–06:25.26. Do not reveal that answer; narration promises it in a pinned comment.
- CTA ~06:25.56–06:29.02. Preserve source tail through 06:29.24.

## Short scenes

| Scene | Start | End | Heading | First words |
|---|---|---|---|---|
| 1 | 0.00 | 1.49 | Junction hook | Indha 4-way junction-ai konjam kavaninga. |
| 2 | 2.04 | 8.65 | Initially normal North green | North signal green. Matha moonu signal-um red. North pakkam |
| 3 | 8.89 | 20.99 | Fault: overlapping lamp colours + conflicting traffic | Thideernu, sequence thappudhu. North signal-la green-um yellow-um serndhu eriyudhu. |
| 4 | 21.79 | 24.28 | Why did the sequence fail? | Ellaam correct-aa odina signal, yen thideernu kozhambichu? |
| 5 | 24.90 | 30.08 | Full-video invitation | Indha 4-way traffic junction-ai, PLC-la eppadi solve panna porom-nu, |

Short contains an unanswered failure hook and full-video invitation. It has **no spoken like/share/subscribe line** and no answer reveal. Full-video invitation 24.90–30.08 s; retain the tail to 30.42 s.

## Method, limits and handoff

Multilingual faster-whisper large-v3-turbo, word timestamps on overlapping 16-second clips at 14-second intervals, with measured acoustic quiet intervals. Separate clip checks recovered the North/East fix boundary, Answer A and final comment question where first-pass recognition repeated or skipped speech. Raw ASR is not delivered.

These are approximate **semantic scene boundaries and selected phrase cues**, not word-by-word forced alignment, sample-accurate timings or a full manual listening claim. Full paragraph text comes from the matching repository script and is not a certified verbatim transcript. Decimal places are formatting, not proof of 10 ms accuracy. Preview important transitions with the original audio before locking exports.

`scenes-long.json` / `scenes-short.json` and CSV contain scene IDs, starts, ends, headings, first words and reference script text. `paragraphs-*-timing.txt` format is `paragraph|start|end|first words`, zero-based; it is intentionally not the older `para|sentence|...` schema. `*-scene-reference.srt` is a scene navigation reference, not readable final subtitles. Use the 31 `key-events-long` entries for selected animation and reveal beats.

Validated 27 long scenes, 5 Short scenes and 31 event ranges: positive durations, ordered non-overlap within each scene list, and all times inside their measured source. Event ranges are independent annotations and may overlap scenes.

Only timing/reference files are transferred. Claude must use the matching owner-supplied WAV files; local ChatGPT paths are not accessible to Claude. No audio edit, video render, production implementation or technical field-safety validation is claimed.
