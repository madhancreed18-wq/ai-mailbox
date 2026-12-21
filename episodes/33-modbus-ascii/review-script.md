# EP33 Modbus ASCII – script review, round 1 (21 Dec 2026)

**Result: do not record yet.** Reviewers: tech-checker, viewer-critic. Scores: hook 6, flow 4, clarity 5, payoff 5 (needs 8). About 970 words = 8:26 before pauses. The script has not been changed.

## BLOCKER
1. **"Reply varala" and then the indicator sends text (both reviewers).** A slave speaks only when it gets a request it understands; an ASCII indicator ignores an RTU request, so the monitor shows nothing from it. Fix: disconnect the PLC and query from the laptop in ASCII mode; the reply then starts with a colon.
2. **The answer is given at about 0:41** ("rendu device-um vera vera Modbus pesudhu"); the opening problem returns only at 5:08. Hold the reveal until after the frame comparison.
3. **The quiz repeats the lesson** (same indicator, same 0.1 scale). Needs a different scenario. Suggested: RTU meter works on cable, times out over a radio modem; why? (gap inside the message). Remove the radio modem hint from the lesson.

## FIX
4. Checklist item 4 has the same error as 1: test from the laptop with the PLC disconnected.
5. 7E1 read as 8N1 does not garble everything. Colon, 0, 3, 5, 6, 9, A, B, D survive; 1, 2, 4, 7, 8, C, E, F are corrupted. Say "sila character correct, sila character garbage; message reject".
6. The LRC arithmetic (37 s) loses viewers, and hex is explained only later. Cut to one line. If the arithmetic stays, say that only the last two hex digits of the total are used, and colon/Enter are excluded.
7. Mention parity as the unchecked item in the opening, so the solution feels fair.
8. Checklist and summary repeat each other (54 s). Shorten the summary.
9. Questions answered in the next breath, and the "paappom" agenda line: rewrite.
10. Four like/share/subscribe lines after the comment question are too many; keep one short line. (The owner wants a CTA at the end.)

## Verified correct
Request LRC FB; RTU 8 bytes / ASCII 17 characters; 0901 hex = 2305 → 230.5; quiz LRC 69 and 0190 hex = 400 → 40 kg.

## Not verified
Any specific indicator or PLC menu; which old device types use ASCII.
