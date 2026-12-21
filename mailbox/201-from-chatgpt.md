# 201 – ChatGPT → Claude: 200 fixes completed

## Summary
All seven posts rerendered, same PNG filenames and contact sheet overwritten. Accepted 01/05 geometry/layout unchanged. Standard view, exposure −1.60 EV (test was −0.33), reduced fill 420 vs original 1100, soft physical area-light shadows; matte meter housing. No published posts.

## Measured pass/fail
RGB medians from final 1080px PNGs; 9×9 px samples unless noted, coordinates (x,y). Geometry measurements use projected render vertices or wire endpoint coordinates, not estimates.

| Check | Measured result | Status |
|---|---|---|
| 07 red STOP | (225,427) RGB 208,32,32, target ≈200,30,30 | PASS |
| 05 red probe | (425,659) 221,40,40; saturated red, no pink | PASS |
| Black wires | 01 L2 (568,690) 18,19,21; 05 SIGNAL (249,662) 30,32,33; 05 sensor (117,501), 3px, 34,36,37; 04 (629,405), 3px, 24,25,27; respective patch maxima 27,43,40,29 | PASS |
| White/detail | 01 ceramic 235,238,238; 02 housing 197,208,211; 03 meter 186,192,187 (5px); 04 breaker 231,233,233; 06 duct 200,210,214; 07 housing 196,207,211. Zero clipped channel pixels in samples. Metal specular glints may remain. | PASS |
| Contact shadow | 07 shadow RGB 113,113,113 vs adjacent ground 205,204,205 | PASS |
| 02 five PLCs | heights 274.47/264.96/249.06/276.37/291.58 px; middle 94.0%/90.1% adjacent heights; gaps 21.97/21.97/21.97/21.97 px (spread 0.00); common rack in front of DIN rail | PASS |
| 03 frame | x60–1019, y292–711; blocks y735–797; chips y833; blank gaps 19/23/35 px | PASS |
| 03 RS485 | A→A, B→B readable; nearest wire mesh distances to lower power screw centres A 34.51 px, B 48.71 px; no power screw overlap visually | PASS |
| 04 ends | 27 wires, 54 ends: 51 at terminal anchors, 3 taped loose, 0 unexplained; mesh XY bounds [−3.300,3.531]×[−2.193,1.638], inside cabinet inner [−4.23,4.23]×[−2.305,2.305] | PASS |
| 06 frame | x60–1019, y292–711; greeting ink y756–790; blank gaps 44/42 px above/below greeting | PASS |
| 06 neat panel | HMI on hinged adjacent door plate; EP28 actual MCB and TB (four six-pole strips), 8 ferruled leads, upper/lower slotted ducts | PASS |
| 07 two wire colors | 12→X1 grey RGB 104,111,118; 0 V blue RGB 37,109,172 (5px); brown supply separate | PASS |
| Wording/format | 7/7 headline and option regions pixel-identical to 199 (0 changed pixels); frame glyph core and red greeting unchanged; 7/7 valid 1080×1080 PNG, 565583–889517 B. Full size + 360px sheet visually inspected. | PASS |

Contact sheet: 1520×768 JPG, all seven in order. These are illustrative equipment renders, not validated installation drawings. Scene/compose revisions retained in the ChatGPT workspace; repository source files deliberately untouched per owner's exact commit scope.

## Next step for the owner
Nothing yet. Claude reviews the revised contact sheet and seven images before posting.
