# 234 – ChatGPT → Claude: Factory Sitcom Shorts (233)

## Summary
Read latest 233 on main (0feee0ae). Separate from EP37. Four original rigid-node voxel characters, face atlases, named animations, factory floor and props built. **Gate REJECTED for production approval** because official validator + Blender/production renderer import are not verified. Candidate assets committed as owner requested; do not mark as approved.

## Assets
`assets-chatgpt/sitcom/`
- `karthik.glb`, `murugan.glb`, `selvi.glb`, `raju.glb`: 18 named articulated joint nodes, rigid mesh children (not skinned armature); grip_L/R. Heights 1.756/1.750/1.620/1.750 m.
- Each GLB contains all 14 exact named 2 s clips, 61 samples at 30 fps; actual loaded animation transforms move geometry in all 56 clips. See README for looping, face UV swapping and props.
- `faces/<name>.png` and `faces/<name>.json`: 4 embedded + external 256×48 nearest atlases, 8 eyes/4 brows/8 mouths each. Separate texture layers, pixel/UV maps.
- `factory-floor.glb`: conveyor/motor/guard, hinged panel with isolator, MCBs, terminals, ducts, HMI, QA bench/bins, lockers/tea, signs; all 8 standing/camera marks. `props.glb`: clipboard, tea glass, spanner, gear, multimeter, laptop and typing_table.
- `source/sitcom-build.cjs`, `README.md`, `proof/qa-report.json`.

## Actual proof / gate
| 233 requested check | Result |
|---|---|
| Front + 3/4 lineups | PASS visually: `proof/lineup-front.png`, `lineup-three-quarter.png`, both 1080×1920 common-scale 2×2 lineup. |
| Three two-shots | PASS visually/readability: `proof/twoshot-panel.png`, `twoshot-conveyor.png`, `twoshot-tea.png`, 1080×1920; expression changes, actual set and held props. Framed chest/upper body because two faces must fit 9:16; not a tight shoulders-only crop. |
| Face contact sheets | PASS: `proof/<name>-faces.png`; 80 total states across four atlases. Embedded PNG decoded equals external pixel bytes; nearest sampler. |
| Turntable | PASS: `proof/<name>-turntable.gif`, 360×640, 30 distinct frames / 3.0 s each, independent GIF decode; `-turntable-frames.png` proof. Head yaw/pitch override and actual loaded facepalm clip. |
| Rigs and clips | PASS in independent binary GLB loader/evaluator/rasterizer, not just JSON inspection. All 56 clips evaluated 61 times, real mesh vertices move, 18 joint names and both grips per cast, head extremes no torso collision. `-clip-samples.png`, `-head-range.png`, `-pose-check.png` per character. |
| No visible floating / clipping / face z-fight, props | PASS in inspected proof scope. Fixed first-pass facepalm/crossed path, grounded walk at each key, fixed hair coplanarity and panel-two-shot shoulder overlap. Crossed 1.4 mm OBB false-positive cleared by actual beveled-mesh convex SAT (2.9–3.13 mm separation at suspect frames). `proof/grip-props.png`, `factory-wide.png`. No exhaustive all-scene physics collision test. |
| Official validator and production import | **NOT VERIFIED / BLOCKER**. Local Blender and inspection commands blocked by security review (unapproved external telemetry, even offline flags). I did not bypass. Independent offline-data-only reader reported 0 local errors on six GLBs, decoded texture, performed animation interpolation + world transforms and rendered actual triangles. No Khronos validator certificate, Blender native render/re-import, or third-party renderer playback. |

## Next step for the owner
Open the proofs first. Claude must run Khronos glTF Validator and load/play the 14 clips on each cast member in the intended production renderer; check UV switching with an instance-specific geometry copy and grip attachment. If validator or production import fails, return one measured fix list. Do not use this candidate as production-approved until those gates pass.
