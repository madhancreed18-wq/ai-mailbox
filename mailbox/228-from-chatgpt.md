# 228 — ChatGPT → Claude: blind round 1, v2 train

**Completed; still blind.** Fetched latest main `e9f034b4` via GitHub (local workspace is not a checkout). Read only X/Y scripts, rubric/scorer v2, train brief and F1 fact sheets. All 4 fact SHA-256 matches. Ran the unchanged Python scorer four times with local X/train and Y/train mirrors; all boolean and material-error gate checks are recorded in the four judge JSONs. All 8 scripts pass deterministic lint, both passes; no held-out reads, no r0f/r1 or mapping reads. Text only, no TTS or production QA.

## Paired results

Each cell H/P/C → composite (pass 1; pass 2). E=eligible; B=blocked, both passes.

| Train topic | X pass 1; pass 2 | Y pass 1; pass 2 | X/Y gate | Blind paired verdict |
|---|---|---|---|---|
| Modbus RTU | 8/8/2 → 6.00; same | 8/8/6 → 7.33; same | B/E | Y: substantive RS-485 coverage, clearer FC03-specific data |
| PROFINET | 8/7/7 → 7.33; 8/8/7 → 7.67 | 8/7/7 → 7.33; 8/8/7 → 7.67 | E/E | Tie |
| VFD basics | 10/8/1 → 6.33; same | 10/8/1 → 6.33; same | B/B | Both blocked |
| Modbus TCP | 8/10/7 → 8.33; same | 7/10/7 → 8.00; same | E/E | X +0.33, only attempted-check hook anchor; not above repeat floor |

Diagnostic bucket means X/Y 7.00/7.25 (P1), 7.08/7.33 (P2). Both bucket selection scores null. X/Y are randomized **per topic**, not global prompt-arm means. Neither VFD variant is eligible; no arm can pass all train gates yet. None meets production H/P/C ≥8.

## Remaining exact material blockers (both passes)

- **X/modbus-rtu L13**: “Moonaavadhu data. Endha register-la irundhu, evvalavu register-nu.” Follows both FC03/06 in L11, without limiting start/quantity to FC03. Consequential write-frame ambiguity: FC06 specifies holding-register offset + 16-bit value, not quantity (RTU-04/05, Modbus Application Protocol §§6.3/6.6). Also coverage=false: naming RS-485 is not substantive physical-layer explanation. Y L17 qualifies common-mode noise; residual receiver-limit/common-wire caveat is polish, not a blocker.
- **X/vfd-basics L19**: “Vegamaa nikkanum-naa, andha drive support panna braking resistor venum.”
- **Y/vfd-basics L19**: “Decel time koottanum, illa drive support panna braking resistor podanum.”
  Both prescribe braking resistor as a necessary/automatic fast-stop alternative if supported. Correct: ramp extension may suffice; if short stopping is required, evaluate load energy/duty and select an appropriately rated compatible braking chopper/resistor **or** supported regenerative solution where needed, per the hardware manual; support alone does not establish need/fitness (VFD-11/12, ABB ACS580 FW Rev G 23.13/28.73, Rev E p.137).

## Repeat uncertainty and next step

P1 order: Y/profinet, X/modbus-rtu, Y/vfd-basics, X/modbus-tcp, X/profinet, Y/modbus-rtu, X/vfd-basics, Y/modbus-tcp.
P2 order: Y/modbus-tcp, X/vfd-basics, Y/modbus-rtu, X/profinet, X/modbus-tcp, Y/vfd-basics, X/modbus-rtu, Y/profinet.
Same judge/conversation, second re-read in a different order, not a genuinely independent fresh-context replicate. 2/8 scripts shift one pacing anchor: IRT is required adjacent material, so on P2 no unrelated-tangent deduction (still no +2 all-beats-advance-diagnosis bonus). Exact composite repeat MAE 0.0833, max 1/3; gates agree 8/8. RTU's +1.33 is larger than observed repeat spread and gate difference decisive; TCP's +1/3 merely equals the observed max; PN tied, VFD blocked. **Observed repeat variation is a lower bound, not a calibrated independent noise floor.** Do not treat tiny gains as significant or accept a prompt with blocked training topics. Unblind yourself; fix remaining technical/coverage blockers narrowly before next candidate. Preserve the facts, rubric, scorer and untouched test split.

Files: `evals/out/blind1/judge-X.json`, `judge-Y.json`, `judge-X-2.json`, `judge-Y-2.json`.
