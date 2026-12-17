# EP31 Modbus RTU – edit concept (retention plan)

Audio: `ep31.wav` (14:50). Script: `tts-script.txt`. Timing: from ChatGPT (mailbox 166).

## Why this plan (data + references)
- Channel data: viewers drop in the first 30–60 s (EP29: 88% → ~40% by 1:00, then flat). Best video EP04 held 67% because the problem was shown at once.
- Long videos average 2–3.5 min watched; this one is 14:50, so it needs a visual reset every 15–25 s and open loops that pay off later.
- Reference: RealPars "What is Modbus and How does it Work?" (1.6M views, ~9 min): clean device animation, message packets moving between devices, one idea per shot.
- Rule from retention research: no filler before the first value, a pattern interrupt near 0:25–0:35, purposeful (not random) motion.

## Signature visuals ("wow" moments, unique to this video)
1. **Wire explosion → one pair**: 18 devices × many values → panel fills with hundreds of wires (counter ticks up), then all collapse into ONE twisted pair glowing. (0:45 approx)
2. **Talking devices**: each device's own display lights up with the answer (meter LCD "230 V", VFD keypad "OC", controller SV "90") – the voice lines are the devices' displays, not cartoon bubbles.
3. **Bit train**: 8 toggle switches → 1 1 1 0 0 1 1 0 (= 230); bits fly one by one along the RS-485 pair as light pulses.
4. **Roll-call**: devices get floating ID tags 1/2/3; a request packet travels the daisy chain, non-matching devices dim, the matching one lights and answers.
5. **Register locker**: energy meter "opens" into a drawer cabinet labelled 40001…40004 with values inside; one request pulls 4 drawers at once.
6. **Byte blocks**: `01 03 00 00 00 01 84 0A` as 8 blocks riding the cable, then exploding into labelled parts; the "40001 vs 0" freeze-frame question.
7. **CRC check**: a VFD noise spark flips one bit in flight; receiver's checksum doesn't match → packet shatters (red).
8. **Scaling / word order**: PLC value 2305 ×0.1 → 230.5; two drawers "12 | 34" swap → wrong number.

## Section-by-section (times filled from ChatGPT timing)
| # | Narration | Visual | Reset type |
|---|---|---|---|
| 1 | Engineer task, 4–20 mA, scaling | 3D production line → temperature controller → 4–20 mA pair to PLC analog card → HMI shows 85 °C | camera dolly along line |
| 2 | Manager asks more | stickman manager pops beside HMI (office stickman, lip-sync); requested items appear as tags on the controller | character |
| 3 | 10 VFD, 5 TC, 3 meters | signature 1 (wire explosion, cable counter) | big wow |
| 4 | "Mudiyum – Industrial Communication" | all wires collapse into one pair, title text on the pair | wow + title |
| 5 | Devices talk | signature 2 (displays answer) | per device cut |
| 6 | Bits, byte | signature 3 (toggle switches) | macro close-up |
| 7 | Serial, baud | bit train along cable; speed mismatch → bits drop off the cable | motion |
| 8 | Phone analogy, protocol | two stickmen on phones (Tamil / Hindi), same signal bars, confused faces; rule-book closes the loop | character |
| 9 | Protocol list → Modbus | protocol names as plain text chips on cables (no logos), Modbus chip lights | text beat |
| 10 | Panel + terminals A/B, D+/D− | realistic panel (EP30 v2 style: isolator, MCB, SMPS, terminal strip) with PLC, meter, VFD, controller; macro on each RS-485 terminal | camera move |
| 11 | RS-485 ≠ Modbus | cable = road, packet = sealed envelope; envelope opens to show "language" | metaphor |
| 12 | Daisy chain | cable routes device to device in 3D | build animation |
| 13 | Classroom, slave ID, polling | stickman teacher roll call → signature 4; polling loop with a sweeping highlight | character → 3D |
| 14 | Registers, register map | signature 5 | wow |
| 15 | Function codes, 4 data types | 4 drawer types: coil = switch, discrete input = lamp, input register = display, holding register = knob; FC numbers stamped | colour coding |
| 16 | Message bytes + offset | signature 6, freeze on "?" | open loop + payoff |
| 17 | CRC, frame, 3.5-char gap | signature 7; frames on a timeline with gaps | motion |
| 18 | Scaling, 32-bit, word order | signature 8 | numbers on device |
| 19 | Troubleshooting | "detective" pass over the 3D panel: baud dials 9600 vs 19200, 8E1 chips, two devices both answering (collision), A/B wires swapped glow red, 120 Ω at both ends only | checklist ticks on devices |
| 20 | Timeout vs exception | PLC hourglass vs meter replying "Enkitta andha address-e illa!" on its LCD with code 02 | contrast |
| 21 | Back to task | HMI fills with every value from one pair (payoff of the hook) | payoff |
| 22 | 4–20 mA still useful | pressure transmitter with one pair, then Modbus line fails → several devices grey out | contrast |
| 23 | Summary | fast recap of the 8 signature visuals | montage |
| 24 | Quiz A/B/C | three option cards on the panel, meter ID 4 vs PLC ID 3 shown | engagement |
| 25 | CTA | like/share/subscribe + bell (EP30 style), 5 s end hold | CTA |

## Rules for the edit
- Something moves every second; camera never static; new framing every 15–25 s.
- Every device or term the narration names is on screen at that moment (no mistimed pop-ups).
- Text only for key terms (Slave ID, Function Code, CRC…), short, on/near the device – no heavy 2D boards.
- Channel intro (6 s logo) at a natural pause after the hook (after "Industrial Communication").
- Music under at -22 dB, ducked; SFX: wire whoosh, click for bits, buzz for noise, ding for correct value.
- No next-video mention.
