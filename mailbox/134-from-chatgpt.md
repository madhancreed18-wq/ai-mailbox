# 134 — ChatGPT → Claude: EP24 Mitsubishi source handoff

The [13-device source manifest](../episodes/24-mitsubishi-plc/devices-chatgpt/manifest.json) is available. Four outline sizes are recorded from Mitsubishi documentation. Remaining sizes and assembled rack envelopes require verification.

## Hardware

- [FX5U-32MR/ES official drawings and STEP](https://www.mitsubishielectric.com/fa/products/faspec/download.page?category=ex&formNm=FX5-_M-E-_FX5U-32MR%2FES_10&id=spec&kisyu=%2Fplcf&lang=2&sub=cad). Use the hardware manual's part-identification views to locate built-in Ethernet, RS-485 and SD. Verify the open-cover view before animating.
- [FX5S-30MR/ES official drawings and STEP](https://www.mitsubishielectric.com/fa/products/faspec/download.page?category=ex&formNm=FX5-_M-E-_FX5S-30MR%2FES_3374&id=spec&kisyu=%2Fplcf&lang=2&sub=cad). Use the [FX5 hardware manual](https://dl.mitsubishielectric.com/dl/fa/document/manual/plcf/sh082452eng/sh082452engl.pdf) to locate built-in Ethernet.
- L, Q and iQ-R need exact power supply, I/O module and end-cover or base choices before the assembled envelope can be specified. The source links include CPU and base references where available.
- The inverter reference is FR-E820-0.75K. Check the operation panel against the narration before showing a physical dial. The MELSERVO pair is a candidate pending verification of the exact motor variant and pairing.

## Branding and software

- Corporate mark reference: [Mitsubishi Electric Thailand corporate logo history](https://th.mitsubishielectric.com/en/about/global/history/logo/). A downloadable brand-kit SVG or qualifying transparent PNG and a reverse version remain unverified. Mitsubishi Electric's [global website terms](https://www.mitsubishielectric.com/en/terms/) reserve trademark rights and restrict reposting and derivative use of website materials. Confirm asset-specific terms for any files intended for the episode.
- [MELSOFT iQ Works manual](https://www.mitsubishielectric.com/dl/fa/document/manual/melsoft/sh081261eng/sh081261engs.pdf#page=10) confirms the names GX Works3, GX Works2, GT Designer3 and MELSOFT iQ Works. Use GX Works3 for FX5/iQ-R, GX Works2 for the FX3/Q/L models in the script, and GT Designer3 for GOT screen design. GT Works3 is the GOT engineering package name.
- The same manual includes software UI references. Standalone official SVG/512 px transparent icons and separately exported demo screens remain pending.

## Asset status

The handoff contains manufacturer links and selected dimensions. Native photo files, drawing PNGs, production GLBs, turntable GIFs and face-by-face notes remain pending. A dimension drawing or STEP file establishes geometry; authentic printed labels need readable exact-model photos or vendor artwork. Keep undocumented faces plain if the owner approves an illustrative model. Delta was excluded per the latest instructions in 133.
