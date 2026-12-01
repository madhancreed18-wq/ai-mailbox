# EP19 – 4-way junction: visual plan (for the build)

## Look
- **3D isometric junction** (orthographic camera, ~35° down, 45° yaw), clean and realistic, not toy-like. Indian roads: **left-hand traffic**, zebra crossings, white stop lines, kerbs, footpaths, a small median on each arm.
- **4 signal poles**, one per approach, on the left kerb just before the stop line. Each has a 3-lamp head (red/yellow/green) with visors. Lit lamps glow and cast a soft colour on the road; unlit lamps are dark glass.
- **Vehicles** built from references (mailbox 115): hatchback, sedan, SUV, auto-rickshaw, motorcycle with rider, scooter, bus. They queue at the stop line on red, move off on green, and on yellow the ones close to the line clear while the rest slow down. Wheels rotate; vehicles brake and pull away smoothly.
- **PLC cabinet** at one corner (door open) with an FX PLC:
  - X0 START and X1 STOP inputs.
  - 12 output LEDs, labelled in octal: Y0–Y7, Y10–Y13.
  - The LEDs mirror the lamps.
- **Stage bar** at the top: N → E → S → W, with a fill showing time left in the current stage.

## Program on screen
- **Split screen:** ladder on the left, isometric junction on the right. The ladder is live:
  - power flow shown in green;
  - each timer box shows a current-value bar filling to its preset, and a DONE contact that lights up;
  - lamp rungs light their coil when power reaches it.
- **Timer chain:** 8 rungs, T0…T7. The bar shows the "relay race" handing over from one timer to the next. T7 NC on the T0 rung flashes when the chain resets.
- **Lamp rungs:**
  - First, the wrong set: North green, North yellow and North red rungs, then East.
  - South and West rungs are shown compact in a "same pattern" tile.
  - The fix:
    - The new NC contact animates in: the contact draws, then the power flow redraws.
    - On the East red rung, the T1 NC branch and the T3 DONE parallel branch draw one after the other.
- **Trace moment:** the ladder freezes with a pulsing outline on the North green rung, and "Which contact opens?" is shown. No highlighting of the answer until the narration gives it.

## Scene list (paragraph → visual)
1. **Hook.**
   - Full-screen isometric junction, real time.
   - North green, cars flow, the other three signals red.
   - At 10 s North yellow also lights (green still on), then red joins.
   - East shows red and green together. Vehicles from N and E enter and brake hard: near miss, no crash.
   - Ends on "build and solve it in the PLC". Cut to the PLC cabinet.
2. **Junction layout.**
   - Camera orbits a little: N/E/S/W labels pop up.
   - Each signal's 3 lamps get their output tags; a counter runs up to 12.
3. **START/STOP.** Close-up of the cabinet push buttons, then the M0 holding rung.
4. **Turns.** Stage bar N → E → S → W, with a mini preview of each green.
5. **Two rules.**
   - Card 1: one colour per signal.
   - Card 2: one road moves, the other three are red.
6. **Timers.** Eight timer chips (T0/T1 North … T6/T7 West) placed beside each signal.
7. **Timer chain.** Ladder rungs draw in, with the relay-race baton passing along.
8. **Reset.** T7 DONE, the T7 NC opens, and all the bars drop to zero.
9. **Quiz** (scan order).
   - A PLC scan strip (rungs top to bottom) with a scan cursor.
   - Options A/B/C as cards. A and B use the same text, with only the differing words underlined, so they read as near-identical.
   - "Think!" and "Answer at the end".
10. **Wrong lamp rungs.** The rungs draw in. Junction idle, all red.
11. **Run.** START: North green, the others red, cars move.
12. **10 s.** North green and yellow together. Ladder freezes on the North green rung with "Which contact opens?".
13. **Reveal.** Only M0 on the rung; M0 stays ON, so green stays ON.
14. **13 s.** North shows all three colours, East shows red and green. Wide shot of the chaos.
15. **DONE stays ON.** T0 DONE stays lit while T1 counts, with a "DONE ≠ pulse" card.
16. **Root cause.** Every lamp has an ON condition but no OFF condition. "No syntax error" card.
17. **Fix North.** NC contacts animate in. Rule card: "Lamp ON only while its timer counts".
18. **Fix East.** The two red paths draw in parallel.
19. **South/West.** Compact "same pattern" tile.
20. **Re-run.**
    - Real time, fast-forward with a ×4 badge through E/S/W.
    - Clean flow of vehicles, one colour per signal.
21. **Wrap.** T7 DONE, West red via T7, chain resets, North green. "Junction solved" card.
22. **Summary.** 3 cards plus the presenter.
23. **Quiz answer.** Scan strip animation: cursor passes T0 (already done), T7 resets lower down, the next scan T0 sees it, and all 8 drop in one scan. A ✓, B ✗, C ✗ cards.
24. **Comment question.** East green, then STOP, then START. Junction frozen on East green with a "?" card.
25. **CTA.**

## Short (≈28 s)
- Hook only, full-screen isometric junction, same chaos sequence.
- Signals visibly correct for 10 s, then they go wrong.
- Ends on "PLC-la eppadi solve panna porom – link".
- No ladder, no answer, no like/share line.
