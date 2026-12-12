# EP29 – screen recording shot list (owner records ISPSoft)

Record each clip separately at 1920×1080, mouse slow, zoom 100–125 %. No voice needed (TTS narration is added later). Name the files clip01.mp4 … clip09.mp4.

| Clip | Narration paragraph | What to record |
|---|---|---|
| 01 | P5 "ISPSoft open pannunga…" | Open ISPSoft → New project → PLC type DVP14SS2 → Ladder → project name "motor start stop" |
| 02 | P6 symbol table | Fill symbols: X0 START_PB, X1 STOP_PB, X2 OL_TRIP, Y0 MOTOR_RUN, Y1 RUN_LAMP |
| 03 | P7 first rung | Place X0 NO, X1 NO, X2 NO in series, Y0 coil (slowly, one at a time) |
| 04 | P8 seal-in | Add Y0 NO contact parallel to X0 |
| 05 | P9 second rung | Y0 NO → Y1 coil |
| 06 | P10 compile | Compile → message window "0 error" |
| 07 | P11 simulator | Simulator ON → download → online monitor → set X1 ON, X2 ON → pulse X0 → Y0/Y1 stay ON → set X1 OFF → Y0 OFF |
| 08 | P12 overload test | Motor running → X2 OFF → Y0 OFF → X2 ON → stays OFF until X0 pulse |
| 09 | P13 real PLC (optional) | COMMGR settings screen + download dialog. If you have the panel/PLC, a phone video of START → LEDs → contactor click → motor runs |

Paragraphs 1–4, 14–15 use the EP28 3D panel (I make those).
