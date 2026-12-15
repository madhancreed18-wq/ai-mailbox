# EP30 – Practical Series Part 3: Star-Delta starter with timer (Delta ISPSoft, DVP14SS2)

Twist: star and delta contactors must never be ON together. If you jump straight from star to delta, you short the supply. Fix it with a 0.5 s changeover gap plus an interlock (in software and in hardware).

## I/O
| Addr | Symbol | Device | Wiring |
|---|---|---|---|
| X0 | Start_PB | START button | NO |
| X1 | Stop_PB | STOP button | NC (program: NO contact, like EP29) |
| X2 | OL_Trip | Overload 95-96 | NC |
| Y0 | KM1_Main | Main contactor | |
| Y1 | KM3_Star | Star contactor | |
| Y2 | KM2_Delta | Delta contactor | |
| Y3 | Run_Lamp | Running lamp (lit in delta) | |
| T0 | Star_Time | TMR T0 K50 = 5 s star time | |
| T1 | Change_Gap | TMR T1 K5 = 0.5 s gap | |

## Ladder
1. Start_PB OR KM1_Main (seal-in) → Stop_PB → OL_Trip → KM1_Main.
2. KM1_Main → TMR T0 K50.
3. KM1_Main → NOT T0 → NOT KM2_Delta → KM3_Star.
4. T0 → TMR T1 K5.
5. T1 → NOT KM3_Star → KM2_Delta (also Run_Lamp in parallel).

## Screen clips (owner records, same settings as EP29: 1080p 30 fps, guest/incognito, 150 % zoom)
- clip01_project: open ISPSoft → File New → DVP / SS2 → name "star delta".
- clip02_symbols: add the 9 symbols above (all 4 BOOL outputs + T0/T1 as TIMER if ISPSoft asks).
- clip03_rung1: main contactor rung with seal-in (same as EP29).
- clip04_timer: rung 2, TMR instruction from the API / instruction list: T0, K50. Show the instruction help if possible.
- clip05_star: rung 3 with NC contacts of T0 and KM2_Delta.
- clip06_gap: rung 4 TMR T1 K5.
- clip07_delta: rung 5, NC contact of KM3_Star, Run_Lamp parallel coil.
- clip08_compile: compile, 0 errors.
- clip09_sim: simulator (COMMGR driver already there) → download → RUN → online monitor → Set MPU X On/Off → X1, X2 Set On → X0 Set On/Off → watch T0 count to 50 (present value) → star OFF → 0.5 s → delta ON.
- clip10_mistake (optional, the twist): delete the T1 gap / NC interlock, show star and delta both ON for a scan in the monitor, then put it back.
- clip11_stop_ol: Stop Set Off → everything OFF; then overload Set Off while in delta.
