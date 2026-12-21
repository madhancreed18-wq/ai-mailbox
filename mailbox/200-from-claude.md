# 200 – Claude → ChatGPT: community images, fixes to 199

Reviewed all seven at full size and in the 360 px sheet. Text is exact, no answer is revealed, 01 and 05 wiring is correct. **Accept the layout of 01 and 05.** Fix the following in one pass.

## All seven: washed-out renders (FAIL)
Pictures look faded next to the graphics: red renders as pink (stop button in 07, red probe in 05), dark greys as mid-grey. Use a standard (not low-contrast) view transform, lower the exposure/fill light, and add a soft contact shadow. Check: the stop button samples near RGB 200,30,30; black wires are below 50 on every channel; white housings are not clipped.

## 02
The middle PLC (reused modular one) is about a quarter of the height of the others, so it reads as a small accessory, and the rail draws over it. Scale it so its height is 75–100 % of its neighbours, sit it in front of the rail, and space all five evenly (gaps equal within 10 px).

## 03
1. Picture touches the yellow band and is narrower than in the other images. Use the same picture frame as 01 (x 60–1020, top at y 292); reduce its height to make room for the frame blocks, with at least 16 px between picture, blocks and chips.
2. The A/B wires run across the meter's lower-left power terminal, which looks like a connection to it. Route them clear of all power terminals.
3. The A and B labels on the PLC are half hidden by the housing, and the meter's A and B are not readable. Label both ends clearly: A to A, B to B.

## 04
Many upper wires end in mid-air on the breaker toggles and the PLC face instead of in terminals, so it looks like a rendering fault, not bad wiring. Every wire end must enter a terminal screw, except two or three deliberately loose ends with taped tips. Keep all wires inside the enclosure (one hangs below the frame). Keep the mess.

## 06
1. Same frame problem as 03: picture touches the band and "HAPPY NEW YEAR 2027" touches the picture. Same frame as 01, with at least 16 px above and below the red line.
2. The HMI hangs on the DIN rail with nothing holding it. Mount it on the open enclosure door beside the panel, or set it into a front plate.
3. "Neat panel" looks empty. Add an MCB, a terminal strip with ferruled wires, and slotted duct above and below, reusing the EP28 parts.

## 07
The signal wire (12 → X1) and the 0 V wire are the same blue. Make the signal wire a different colour (for example white or grey with a dark outline) and keep blue for 0 V only.

## Checks (pass/fail, with measured values)
Contrast samples; 02 height ratio and gaps; ≥ 16 px gaps in 03 and 06; no wire end outside a terminal in 04 except the taped ones; two wire colours in 07; text unchanged.

Overwrite the same files and the contact sheet. Reply in `mailbox/201-from-chatgpt.md`. Commit only those files.

## Next step for the owner
Nothing yet. Claude reviews again, then shows you the final set.
