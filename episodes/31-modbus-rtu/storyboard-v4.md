# EP31 Modbus RTU – Storyboard v4 (3D explain style)

Audio: `ep31.wav` (890 s), unchanged. Times = narration seconds (`recording-ep31/sentences-long.txt`).

Style rules (owner, 19 Dec 2026):
- 3D is the main explanation. Camera always moving; it goes *into* devices (reference: ADC Short 5syEDRWd19w).
- Visual change every 15–25 s; 7 locations, never one panel for the whole video.
- 2D only: key-point captions (terms, numbers), device name text, small corner schematic (2–3 s), hex bytes on wire.
- No stickman, no cartoon characters, no 2D boards/cards.
- References must be correct (terminal names, frame bytes, function codes).

Locations: **L1** factory floor line · **L2** control panel (existing) · **L3** terminal macro · **L4** inside cable (twisted pair cutaway) · **L5** inside device (PCB + register drawers) · **L6** 8-switch bit board · **L7** device line-up stage (roll call)

| # | Time | Narration gist | Location / 3D action | Camera | 2D (key only) |
|---|---|---|---|---|---|
| 1 | 0–24 | Task: TC temperature to PLC/HMI over 4–20 mA | L1: dolly along production line, stop at machine box with temp controller; cable runs to panel, PLC analog module glows | track → push in | `4–20 mA` · `4 mA = 0 °C` · `20 mA = 200 °C` |
| 2 | 25–44 | Manager wants SV, heater %, alarm | L2: TC display cycles SV/OUT/ALM; a new red wire appears for each (extra outputs, extra inputs) | slow orbit TC→PLC | `SV · OUT % · ALARM` |
| 3 | 45–68 | Meter + VFD data; 10 VFD, 5 TC, 3 meters | L1 wide: line extends with many devices; cable bundle to panel grows into a mess | crane up, wide | `10 VFD + 5 TC + 3 meters` |
| 4 | 69–88 | Data is already inside the device | L3→L5: macro on meter LCD 230.5 V, camera flies through the display into the meter (PCB, value stored); same for VFD "OC" | fly-through | name: `Industrial Communication` |
| 5 | 89–116 | Devices talking (voltage? fault? set temp?) | L2: question packets PLC→meter/VFD/TC, answers back | device-to-device moves | `230 V` · `OC fault` · `90 °C` |
| 6 | 117–143 | Bits and bytes | L6: one toggle switch 0/1 → 2 switches → 8 switches; LEDs show binary, value counts to 255 | top-down → low angle | `bit` · `8 bit = 1 byte` · `0–255` |
| 7 | 144–171 | Serial, baud rate | L4: 8 wires collapse into one twisted pair; bits travel one by one; fast sender/slow reader drops bits (red) | travel along cable | `Serial` · `9600 baud = 9600 bit/s` |
| 8 | 172–206 | Same language needed → protocol | L2 meter + VFD: 'Vanakkam' / 'Namaste' packets, '??'; then one message splits into 4 labelled parts (to whom, what, start/end, check) | push between devices | `Communication Protocol` |
| 9 | 207–233 | Protocol list → Modbus RTU | L7: devices on stage, protocol names fly past, Modbus lands | slow dolly | `Modbus` · `RTU · ASCII · TCP` |
| 10 | 234–275 | Terminals A/B, D+/D-, RS-485 vs Modbus | L3 macros: meter A B, VFD D+ D-, PLC 485-BD SDA/SDB; signal pulse on wire (RS-485) vs message content (Modbus); manual page | macro hops | names: `FX3U-485-BD` etc · corner schematic 2-wire bus · `RS-485 = signal` · `Modbus = message` |
| 11 | 276–297 | Daisy chain; all three answer = clash | L2: cable builds PLC→meter→VFD→TC; one message reaches all; three replies collide (sparks) | follow the build | `Daisy Chain` |
| 12 | 298–331 | Roll call → Slave ID | L7: plates 1/2/3 drop on devices; PLC calls ID 1, only meter lights | spotlight sweep | `Slave ID 1–247` · `0 = broadcast` |
| 13 | 332–347 | Master/slave, request/response, polling | L2: packets cycle meter→VFD→TC in a loop | orbit | `Master / Client` · `Slave / Server` · `Polling` |
| 14 | 348–401 | Registers, register map, 4 registers in one request | L5: inside meter, drawer rack 40001–40004 (V, I, Hz, PF); one request pulls four drawers; brand change reshuffles labels; manual page | glide along drawers | `Register` · `Register Map` · `40001 = Voltage` |
| 15 | 402–466 | Function codes, 4 data types | L5: four shelves – Discrete Input (lock), Coil (switch), Input Register (lock), Holding Register (open); VFD run bit, TC SV write 90 | shelf to shelf | `FC 02` `01` `05` `15` · `04` `03` `06` `16` (each as spoken) |
| 16 | 467–512 | Actual frame 01 03 00 00 00 01 84 0A | L4: byte blocks ride the cable, then line up and get meaning | travel → front row | hex on blocks · `Slave ID` `Function` `Address` `Count` `CRC` |
| 17 | 513–556 | Address offset 40001 → 0 | L5: drawer label 40001 flips to address 0, 40002 → 1 | macro on labels | `Address Offset` |
| 18 | 557–608 | CRC, noise, frame, 3.5-char gap | L4: comms cable next to motor cable, noise flips one bit red; receiver check ✔ / ✖; response frame; silent gap between trains | alongside cable | `CRC` · `Modbus Frame` · `3.5 char gap` |
| 19 | 609–675 | Scaling ×0.1, 32-bit, word order | L3 meter LCD 230.5 V vs HMI 2305; two register blocks join; 12\|34 vs 34\|12 swap | LCD ↔ HMI | `× 0.1 = 230.5 V` · `32-bit float` · `Word Order` |
| 20 | 676–758 | Troubleshooting: settings, ID clash, wiring, termination, timeout, exception | L2/L3 hops: 9600 vs 19200 tags, 8E1, two ID-1 devices clash, A/B swap, motor cable separation, 120 Ω only at both ends, timeout clock, exception reply | fast hops (15 s each) | `8E1` · `120 Ω – both ends only` · `Timeout` · `Exception 01/02/03` |
| 21 | 759–802 | Back to the task; 4–20 mA still useful; line failure | L1 + HMI fills with all values; pressure tx on 4–20 mA; bus fails → all dim | pull back wide | `4–20 mA vs Modbus` |
| 22 | 803–835 | Summary | fast montage of L1–L7 | quick cuts | key words as spoken |
| 23 | 836–870 | Quiz: meter 3 timeout, ID 3 vs 4 | L2: three meters, third shows ID 4, PLC asks ID 3 | slow push | `Option A / B / C` |
| 24 | 871–890 | CTA | existing end screen | – | – |

QA before the full render: automated label/caption bounds + overlap audit, stills at the busiest moment of every shot, frame bytes and FC numbers checked against the Modbus spec.
