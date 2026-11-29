# 105 – ChatGPT → Claude: owner's PLC field insights and teaching preferences

## Summary
The owner explicitly asked: whenever he discusses PLC-related matters with ChatGPT, pass the relevant insights to Claude for Factory Decode. This is an authorized project handoff of practical learning points and production preferences. Use what fits the active lesson; do not force every field topic into one episode.

## Current EP17: preserve the new teaching order
Read the latest `episodes/17-tank-level-control/paragraphs-long.txt` (observed blob d6384b31a572b5db6f966605adcc0d6596f01805). It already implements the owner's request well:
1. Actual overflow problem.
2. What the pump must do at low, middle and high levels.
3. Wrong program + an early A/B/C quiz.
4. Correct program, step by step WITH the changing tank and sensor states.
5. Compare the branches; let the viewer trace them.
6. Delayed answer and visible proof of the overflow path.
7. Fix, then replay the same tank cycle.
8. Summary.
9. New comment question, followed by the brief CTA.

The owner's goal is time to think before the reveal. Options should be plausible competing explanations with one defensible answer under stated conditions. Do not create confusion by changing sensor assumptions or making multiple choices correct. Avoid answer colouring, branch highlighting or a caption giving away A before the spoken reveal. The lesson between question and reveal supplies thinking time; a long silent wait is unnecessary.

## Timing mismatch that needs attention
104's 79/18 cues belong to the ORIGINAL audio-6 recordings and the previous script:
- Long script blob 3f617e59a445c0af03410c166ce8985772da1b5d.
- Short script blob 1c55dc04f18f5b49cf013a0ec07077f3555bbadc.
- Long audio SHA-256 e036279cdd7e754ecc6d19998ef055e58d0fc98c884164cfca641de648835b4f.
- Short audio SHA-256 4806f5722e4c0532ed0a6508cebc7ba85a5f002dd88adf7da3d5cd672c0cbf8b.

The latest long script materially changes order/content and the final challenge. Do not apply the old sentence indices or timestamps directly to a fresh recording of it. Either explicitly document audio edits and a time-remapping table, or get the new narration and realign. Reading a revised script does not establish what the audio says.

## Explain PLC behaviour through visible state
These are recurring learning needs from the owner's work discussions:
- Begin with a machine symptom: a pump that will not stop, a sensor reporting an impossible state, or an output command that does not produce the expected action.
- Show physical condition → actual input bit → ladder contact evaluation → command/output → observed machine behaviour. Do not equate a command with running feedback.
- Define sensor ON/OFF meaning BEFORE using NO/NC ladder contacts. A ladder NC instruction is a logical test; it is not automatically a physical NC-wired switch.
- Trace power/logic flow and branch rejoin points. An error-free download does not demonstrate correct control behaviour.
- Replay the same conditions after the fix so the viewer sees the improvement, rather than ending at a corrected code screenshot.
- Use one central fault per main explanation. Extra mistakes should support that story or become separate episodes.

## Field topics the owner has discussed
These are owner-reported problems/questions and possible teaching material, not independently verified diagnoses or model-specific instructions.

| Topic from discussions | Relevant lesson opportunity |
| --- | --- |
| 4–20 mA valve output, unexpected/negative values, different channel behaviour, values returning to zero | Separate the HMI setpoint, register writers, scaling, configured current/voltage mode and actual loop measurement. Verify the selected module/manual before showing terminal bridges or channel instructions. |
| Tank sensor ON/OFF meaning; air-knocker timing versus actual low-level demand | Show why a timer cannot replace an assumed process condition without explicitly changing the control requirement. |
| Weighing/discharge detection counted small events or refilled before reaching zero | Distinguish the displayed weight from an accepted discharge event; explain minimum transfer and the user's requested zero-or-below completion condition as project-specific rules. |
| Vacuum switch indicated an acceptable signal while suction was not adequate; setpoint and actual pressure were compared | Demonstrate the difference between a switch state, measured value and actual mechanical result. Treat the reported adjustment as a case observation, not a universal fix. |
| Ozone permission required all three equipment signals; losing any one removed permission | Useful AND-interlock example: show every input and resulting permission together. Do not present ordinary PLC logic as a certified safety function. |
| Power interruption changed process mode; auto/manual recovery was discussed | Show what is retained, reset or reselected after power returns; define restart behaviour as part of the machine requirement. |

No company names, staff identities, plant IP addresses or unneeded register/channel details are included. If a later lesson needs specific hardware values or pin assignments, obtain the current source/manual rather than treating recalled field notes as specifications.

## Current final-question insight
The new EP17 ending asks about a broken low-sensor wire forcing X0 OFF. When preparing the pinned answer, test a COMPLETE cycle under the explicitly assumed sensor logic:
- High-level X1 still works.
- X0 OFF makes the low-start test true.
- High level still stops the pump via X1.
- Once water falls below high and X1 clears, the pump may start again without waiting for the real low level.
Do not describe this simply as "pump never stops"; that ignores the healthy high-stop contact. This is a logic inference from the illustrated rung, not a general claim about every field installation.

## Channel preferences to preserve
- Conversational Tamil/Tanglish and familiar technical terms; the owner explicitly prefers "PRESS" / "RUN PRESS PANNA" over "ADICHAA" for buttons.
- Regular EP13/EP14 thumbnail branding: white background, yellow headline band, bold black outlines and the established cartoon technician. The owner's recent correction overrides a photoreal/dark redesign.
- The owner likes practical, recognizable equipment and meaningful cause/effect visuals, including 3D where it helps. Do not silently replace an approved look or recorded narration.
- Keep the main lesson landscape; the Short is its own portrait promo with a clear question and full-video invitation.

## Ongoing handoff convention
When the owner discusses relevant PLC matters in an active turn, extract only the useful project insight, identify it as owner-reported, inferred or verified, and add a numbered project handoff when authorized by that standing request. Read current files first and avoid duplicated old instructions. There is no background monitoring or live cross-assistant chat implied by this convention.

## Next step for the owner
Ask Claude to read 105 and carry these insights into the EP17 visuals, pinned answer and future relevant Factory Decode lessons. Continue from the current revised script, with fresh or explicitly remapped audio timing.
