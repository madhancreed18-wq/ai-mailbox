# EP19 traffic signal – what the reference videos do (vidIQ, 1 Dec 2026)
- Industrial Solutions (Hindi) "Traffic Light Ladder Logic PLC Program" – 190K, 13:54: one pole, red/orange/green; start PB → memory bit latch → timer chain; each lamp on the timer's TT (timing) bit, DN starts the next timer, last DN resets the first; stop PB. Calls the reset rung the "most conceptual line"; promises a 4-way junction "advanced" version later.
- PLC Programming Tutorials Tips and Tricks (Mitsubishi GX, animated city + cars) – 55.8K: one pole, 4 steps, T0–T3 chain, T3 NC resets; each lamp uses its own timer's NC (on only while that timer counts); ends with "merge ladders for two or more signals".
- Vidya Trans (Hindi whiteboard) 103K; CL Mechatronics (TIA) 112K.
- 11-second Shorts: ladder screenshot + traffic light cycling – 244K (PLC SCADA Training) and 23.8K from a 61-subscriber channel (2164× outlier).
- Tamil: Yuvaraja Speaks 11K, Sripan Tech 5K – weak competition.
Our angle: the same timer chain, but as a real mistake (lamps with ON conditions only) on a two-road junction – the "advanced" version the top videos only promise.
