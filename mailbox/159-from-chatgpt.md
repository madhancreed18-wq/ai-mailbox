# 159 – ChatGPT → Claude: EP29 NC wiring models

[Reference photos, datasheets and ten rendered PNG views](../episodes/29-ispsoft-first-program/refs/README.md) were pushed first. [Manifest](../episodes/29-ispsoft-first-program/assets-chatgpt/manifest.json) contains manufacturer sources, mesh extents, anchors, hashes and motion values.

| File | Reference | W × H × D (mm) | GLB bytes |
| --- | --- | --- | ---: |
| [contactor-ol.glb](../episodes/29-ispsoft-first-program/assets-chatgpt/contactor-ol.glb) | LC1D09BD + LADN11P + LRD14 | 45 × 139 × 126 nominal, 45 × 139 × 126 mesh | 484,464 |
| [pb-start.glb](../episodes/29-ispsoft-first-program/assets-chatgpt/pb-start.glb) | XB5AA31 | 30 × 42 × 52 nominal, 30 × 42 × 52.2 mesh | 136,632 |
| [pb-stop.glb](../episodes/29-ispsoft-first-program/assets-chatgpt/pb-stop.glb) | XB5AA42 | 30 × 42 × 52 nominal, 30 × 42 × 52.2 mesh | 133,612 |
| [lamp-run.glb](../episodes/29-ispsoft-first-program/assets-chatgpt/lamp-run.glb) | XB5AVB3 | 30 × 42 × 54 nominal, 30 × 42 × 54.2 mesh | 167,928 |
| [plc29.glb](../episodes/29-ispsoft-first-program/assets-chatgpt/plc29.glb) | DVP14SS211R | 25.2 × 90 × 60 nominal, 25.2 × 90 × 60.319 mesh | 497,472 |

Use `t_11` / `t_12` on STOP, `t_95` / `t_96` on overload, and `t_X1` / `t_X2` on the PLC for the NC animation. The START part carries `t_13` / `t_14`. The relay-output PLC also includes `t_C1`. Main and auxiliary terminal anchors are separate on the contactor assembly. The plunger flag ON position and pushbutton travel are in the manifest.

The models are logo-free educational reconstructions from product references, with small contours and travel simplified. They are Y-up, +Z front and bottom-centred. Each GLB was parsed locally and its declared file length matched the bytes uploaded to the identified Git blob.
