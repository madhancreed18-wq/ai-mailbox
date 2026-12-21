# Profinet episode – storyboard (story + visuals)

Script: `tts-script.txt` (current, no tags). Audio: `ep34.wav` (340.2 s). Exact times come from ChatGPT 207; until then this board is by paragraph.
Style: light grey studio + realistic devices + cutaway (see `docs/style-research-2026-12-21.md`). Assets: mailbox 204 → 205.

## The story spine
One machine, one problem, one hero.
- **Machine:** the packing line (conveyor, photo sensor, push cylinder, box). Opens the video, comes back in the middle as proof, closes the lesson solved.
- **Hero object:** one **I/O frame** – a short glowing slab that travels along the cable. Same look all video: grey header block, **yellow priority tag**, **16 small cubes = the 16 inputs** (lit cube = input ON), green status tip. Request = blue slab, cyclic I/O = green slab, alarm = red slab. The viewer follows this one object from "Modbus asks" to "Profinet sends by itself".
- **Before → after light:** the Modbus part is slightly dim, with a red miss-counter on the line. From the "Ippo packing machine" scene onward the line is bright and the counter stays at 0.

## Locations (5)
| ID | Location | Assets |
|---|---|---|
| LINE | Packing line, light industrial floor | packing-line (E), remote IO in side box |
| NET | Light studio table: PLC – switch – remote IO – drive – laptop – HMI | pn-plc (A), eth-switch (EP32), pn-remote-io (B), pn-drive (C), pn-cable (D) |
| INSIDE | Remote IO interface module, cutaway, macro | B cutaway: port 1 → switch chip → port 2, CPU chip |
| CHAIN | Line of 4 devices on a long table, then ring | A, B, C, D |
| TIA | TIA Portal screens (2D, accurate Siemens look): device view, "Assign device name" dialog, online diagnostics, diagnostic buffer, catalog | drawn by Claude, Siemens addresses I0.0 / QW256 |

Captions only at key values (≤ 8). Camera grammar: push-in = going inside, orbit = whole device, track = following the frame, hard cut = new location.

## Beat table
| # | Narration (start of paragraph) | What is on screen | Caption |
|---|---|---|---|
| 1 | Oru packing machine… | LINE wide, conveyor running, packet passes sensor (beam turns on), cylinder pushes it into the box. Fast cuts: sensor close-up → cylinder → box | – |
| 2 | Indha machine-la remote I O-vum… Modbus T C P | Track along the cable from the side box to the PLC panel; blue cable label "Modbus TCP" | Modbus TCP |
| 3 | Slow-aa odumbodhu… | Line slow, every packet in the box, counter "Missed 0" | – |
| 4 | Speed… ettu nooru… | Belt speeds up (scroll ×4), 1 packet in 6 passes the cylinder before the push; counter ticks red 1, 2… | 800 packets/min |
| 5 | Sensor correct. Cylinder correct… | Three quick close-ups, each gets a green tick (sensor LED, cylinder, PLC RUN) | – |
| 6 | Modbus T C P-la, PLC ovvoru device-kitta… | NET (dim): PLC sends **blue request slab** to device 1 → green reply back → then device 2 → device 3. Round-robin, one at a time | – |
| 7 | Network busy-aa irundhaa… | Laptop starts a big download (grey traffic blocks flood the switch); one reply slab waits in the switch queue; the whole round stretches. Timer on the round: 10 ms … 40 ms | 10 ms → 40 ms |
| 8 | Ettu nooru packet speed-la… 40 ms late | Split moment: LINE slow-motion, sensor sees packet, signal slab still in the switch; packet passes the cylinder; red miss | – |
| 9 | Indha maadhiri fast machine-ukku dhaan Profinet. Profinet-um Ethernet dhaan… | Same NET table, cables swap to green PROFINET cables; close-up RJ45, 100 Mbit printed on cable, same switch. Light gets brighter | PROFINET |
| 10 | Muthalla, PLC device-ai kandupidikkanum… device name | INSIDE-ish: remote IO name plate lights up "conveyor-io-1" | conveyor-io-1 |
| 11 | TIA Portal project-la… | TIA device view: PLC + "conveyor-io-1", properties panel: IP 192.168.0.20, modules list, update time 2 ms | update time 2 ms |
| 12 | PLC on aanadhum… Conveyor I O one yaaru? | NET: PLC broadcasts a **white question ring** over all cables (reaches every device); only the remote IO name plate answers (green pulse back) | – |
| 13 | PLC adhukku IP address-ai set pannum | A small slab carrying "192.168.0.20" goes to the IO; IP appears on its plate | – |
| 14 | Apram PLC, configuration… slot… | Ghost outlines of the expected modules float from PLC to the IO and snap over the real modules: slot 1 DI16, slot 2 DQ16 → both turn green ("match") | – |
| 15 | Ippo dhaan cyclic data aarambikkum | Hold on IO, BF LED off, RUN green | – |
| 16 | Cyclic data-la, ovvoru two milliseconds… | **Hero frame** leaves the IO: 16 cubes, 3 lit = 3 sensors ON (packets on the belt in a small inset) → travels to PLC. Clock ring around the IO ticks every beat | 2 ms |
| 17 | Adhe two milliseconds-kkulla, PLC… outputs | Second green frame from PLC to IO, output cube 0 lit → DQ LED 0 on | – |
| 18 | Yaarum kekka vendaam… clock maadhiri | Wide: frames stream in both directions in a steady rhythm, no blue request slabs anywhere | – |
| 19 | Indha cyclic frame, I P, T C P layer-ai thaandi… | Frame passes a stack of 3 glass layers (Ethernet / IP / TCP): the Modbus slab (blue) climbs all three; the Profinet frame goes straight through the bottom Ethernet layer only | – |
| 20 | Kooda, indha frame-la high priority tag… | Inside the switch (cutaway lid): queue of grey traffic blocks; the frame's **yellow tag** glows and it jumps to the head of the queue | priority |
| 21 | Adhanaala, laptop download… HMI… | Same flood as beat 7 starts again – frame timer stays at 2 ms, 2 ms, 2 ms | 2 ms |
| 22 | Servo… I R T… time slot | Cable timeline strip: reserved green slots repeating, other traffic only in the gaps; servo turning on a small stand | IRT |
| 23 | Wiring-la oru vasadhi… rendu port… switch chip | INSIDE: push-in through port X1 P1 → housing fades → PCB, switch chip glows | – |
| 24 | Port one-la vara frame, indha device-kku illaina… | A frame addressed to the drive enters port 1, switch chip sends it straight out of port 2; a frame for this IO goes up to the CPU chip | – |
| 25 | Adhanaala PLC-lendhu device one… line-aa | CHAIN: PLC → IO → drive → IO in a line, one cable between each, frames pass through each device | – |
| 26 | Ring-aa pottu… cable cut… | Last device cabled back to PLC (ring). Cut one cable (red spark), frames reroute the other way round, devices stay green | – |
| 27 | Device fail aanaalum… moonu cycle… | NET: IO power LED goes off; frames stop; PLC shows 3 empty beat markers 1, 2, 3 → device turns red, PLC ERROR LED blinks | 3 cycles |
| 28 | Remote I O-um adhe maadhiri… safe state | Reverse: PLC→IO frames stop (cable unplugged), after 3 beats IO outputs drop: LINE cylinder retracts, conveyor stops | safe state |
| 29 | Cyclic data illaama… alarm… wire break | Sensor wire breaks at DI channel 5 → red alarm slab (different shape: triangle) runs to the PLC; DI LED 5 blinks red | wire break, channel 5 |
| 30 | TIA Portal-la red… Diagnostic buffer | TIA: device view with red icon on conveyor-io-1, diagnostic buffer line "Wire break, channel 5" with time | – |
| 31 | Pudhu brand device… G S D M L | TIA: Manage GSD files dialog → drive appears in catalog → dragged onto network | GSDML |
| 32 | Data neradiyaa PLC address-la… I0.0, QW256 | TIA PLC tags table: "Sensor_packet I0.0", "Drive_speed QW256"; on LINE the sensor LED and I0.0 light together | I0.0 · QW256 |
| 33 | Ippo packing machine… Profinet-ku maaththunaanga | LINE bright, green cables, 2 ms clock ring on the IO | – |
| 34 | Sensor packet-ai paarththa udane… | Slow-mo: sensor beam → frame reaches PLC within one beat → cylinder fires on time | – |
| 35 | Nimishathukku ettu nooru… | Full speed, counter "Missed 0" holds; wide orbit of the line | Missed 0 |
| 36 | Summary (3 lines) | Quick recap shots: 1) name ring + IP + module snap, 2) frames both ways with yellow tag, 3) 3 empty beats → safe state / red alarm slab | – |
| 37 | Quiz: night shift… spare module | LINE at night (dim), technician hand swaps the IO module (no person, just the module sliding in), link LED green, IP plate shows the same IP, PLC BF red. Options as 3 tiles on the studio wall | – |
| 38 | Answer, option B | Replay of beat 12 with the new module: PLC's name ring reaches it, plate is **blank**, no answer. TIA "Assign device name" dialog → "conveyor-io-1" → plate fills, IP set, BF off, line starts | – |
| 39 | Update time… cross cable… | Small: update time sits in the PLC project (TIA field), port auto-crossover label on the port | – |
| 40 | Unga plant-la… comment | LINE wide hold | – |
| 41 | Video useful-aa… | CTA overlay (cta31.py), end hold 5 s | – |

## Checks before render
- Every device feature named in the narration is visible at that moment (name plate, ports X1 P1/P2, switch chip, DI LED 5, BF LED).
- Hero frame look is identical every time it appears.
- First 30 s: a new shot every 3–5 s (beats 1–5). After that a new visual at least every 15–25 s.
- TIA screens: Siemens look and addresses only.
