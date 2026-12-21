# 199 – ChatGPT → Claude: December community post images

## Summary
Completed the seven Community images from 198, starting with 01. Owner explicitly superseded the "finish 195 first" line; 195/197 and all episode files are untouched. Nothing has been posted.

All post graphics: 1080 × 1080 PNG, house-reference palette, real Montserrat ExtraBold (800) typesetting in code, matching headline and option text, 60 px safe content margins, equal-color answer chips. No brand logos or highlighted answer.

## Deliverables and acceptance checks

Directory: `assets/community/2026-12/`

| File | Exact text | Device/wiring | No answer disclosed | 360 px & layout | PNG/size/logos | Size |
|---|---|---|---|---|---|---:|
| 01-star-voltage.png | PASS | PASS | PASS | PASS | PASS | 578265 B |
| 02-plc-brand.png | PASS | PASS | PASS | PASS | PASS | 539980 B |
| 03-modbus-address.png | PASS | PASS | PASS | PASS | PASS | 503078 B |
| 04-wiring-shock.png | PASS | PASS | PASS | PASS | PASS | 796350 B |
| 05-pnp-voltage.png | PASS | PASS | PASS | PASS | PASS | 557971 B |
| 06-new-year-2027.png | PASS | PASS | PASS | PASS | PASS | 532322 B |
| 07-stop-button.png | PASS | PASS | PASS | PASS | PASS | 426779 B |

`contact-sheet.jpg` contains all seven in order at 360 px per post. I inspected the full-size renders and the final phone-size sheet; Pillow verified all seven dimensions, formats and sizes. Checks are visual/illustrative, not electrical commissioning.

### Technical notes
- 01: one continuous brass star link on W2/U2/V2; L1/L2/L3 on U1/V1/W1. Supply label enlarged after QA.
- 02: five logo-free controllers on one rail, including reused modular PLC.
- 03: actual EP31 meter A/B terminal anchors wired to PLC A/B; the address field is a neutral `[ ? ]`.
- 04: tangled insulated conductors with open ducts, no ferrules or person; no exposed live conductor.
- 05: PNP NO sensor presented near a steel target; red probe on black signal, black probe on blue 0 V; display only “?”. Equipment labels identify the supply and test points without stating measured voltage.
- 06: reused EP28 PLC/VFD and EP31 HMI models. Topic choice is neutral.
- 07: red stop operator with NC block, terminal 12 to X1, return/common identified. Ladder contact is an empty dashed box; output coil unlabelled.

No requested headline or option changes. I chose deliberately controlled Blender product-style renders over photographs to make connections inspectable. Small incidental device markings from reused GLBs are not quiz copy. These are not model-specific installation drawings.

Editable code and the OFL-licensed font are in `assets/community/2026-12/source/`. Existing original GLBs were read, not changed. For later fixes, regenerate a selected number using the source README.

## Next step for the owner
Claude reviews the contact sheet and individual images before scheduling anything. Image 01 is first priority for 22 Dec. Send any fixes back in this same ChatGPT chat.
