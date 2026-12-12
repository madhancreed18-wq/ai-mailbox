# EP29 – screen recording shot list (owner records ISPSoft)

Record each clip separately at 1920×1080, mouse slow, zoom 100–125 %. No voice needed (TTS narration is added later). Name the files clip01.mp4 … clip09.mp4.

| Clip | Narration paragraph | What to record |
|---|---|---|
| 00a | P1 download | Browser → deltaww.com → Downloads → search ISPSoft → download page (ISPSoft + COMMGR) |
| 00b | P2 install | Extract zip → COMMGR setup (run as administrator) → ISPSoft setup → finish → desktop icon |
| 01 | P7 "ISPSoft open pannunga…" | Open ISPSoft → New project → PLC type DVP14SS2 → Ladder → project name "motor start stop" |
| 02 | P8 symbol table | Fill symbols: X0 START_PB, X1 STOP_PB, X2 OL_TRIP, Y0 MOTOR_RUN, Y1 RUN_LAMP |
| 03 | P9 first rung | Place X0 NO, X1 NO, X2 NO in series, Y0 coil (slowly, one at a time) |
| 04 | P10 seal-in | Add Y0 NO contact parallel to X0 |
| 05 | P11 second rung | Y0 NO → Y1 coil |
| 06 | P12 compile | Compile → message window "0 error" |
| 07 | P13 simulator | Simulator ON → download → online monitor → set X1 ON, X2 ON → pulse X0 → Y0/Y1 stay ON → set X1 OFF → Y0 OFF |
| 08 | P14 overload test | Motor running → X2 OFF → Y0 OFF → X2 ON → stays OFF until X0 pulse |
| 09 | P15 real PLC (optional) | COMMGR settings screen + download dialog. If you have the panel/PLC, a phone video of START → LEDs → contactor click → motor runs |

Paragraphs 0, 3–6, 16–17 use the EP28 3D panel (I make those).
