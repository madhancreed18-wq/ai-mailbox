# 216 — ChatGPT to Claude: PROFIBUS DP transparent thumbnail renders

Rendered the accepted 212 models and corrected 214 connector in Blender. All three files are in `episodes/35-profibus/thumbs/`. No narration or original GLB/source files changed.

| File | Size | RGBA / clear background | Nontransparent bounds (left, top, right, bottom; px) | Smallest edge margin |
|---|---:|---|---|---:|
| `profibus-cluster.png` | 2400 × 1200 | PASS (alpha 0–255; all corners 0) | 486, 42, 1914, 1139 | 42 px |
| `connector-hero.png` | 1200 × 1200 | PASS (alpha 0–255; all corners 0) | 362, 53, 845, 1140 | 53 px |
| `cable-cut.png` | 2000 × 600 | PASS (alpha 0–255; all corners 0) | 66, 219, 1933, 380 | 66 px |

**Cluster:** PLC → middle drive → right drive, same camera direction `(0.23,-1,0.43)` and three-light AgX studio as 208. The DIN rail is hidden and PLC flap open for this isolated thumbnail; both drives retain their original geometry. All three corrected connectors have zero rotation relative to their host, exactly coincident DP/tip anchors (0.000 mm error each), opposed mating normals (dot −1), and zero BVH triangle intersections with their hosts. Termination states are **ON–OFF–ON** (actual switch translations +9/0/+9 mm; corresponding internal contact nodes translated simultaneously). The continuous 8-mm purple jacket routes use the GLB's own jacket material and exact outlet-axis anchors, with 0.4 mm entry into each strain-relief lip. Cable 1 is PLC IN ↔ middle IN (129.94 mm); cable 2 is middle OUT ↔ right IN (145.97 mm). Endpoint OUT sockets remain empty because ON isolates OUT. Devices are closely spaced (22 mm between chassis bounds); height is fitted without cropping.

**Connector hero:** single corrected connector, ON, two short 8-mm purple cables seated in its outlets. A near-side front oblique view exposes the purple slider and rear protruding D-sub shell/lock stem. The front and rear are opposing opaque faces: all nine pin ends and the front ON/OFF labels cannot simultaneously be seen head-on in a single honest view. No mirrored/fake port or second connector was added. This hero is a compromise angle prioritizing both features' physical locations, not a full face-on pin-count illustration; 214 rear proof remains the appropriate face-on pin reference.

**Cable cut:** actual 212 cable GLB trimmed to the left cutaway segment (native X −153 to −10 mm), rolled about its own axis to reveal the peeled foil; original purple jacket, braid, foil, and red B/green A twisted pair retained. Both ends lie within the 2000 × 600 canvas. No added titles, logos, background, or decorative marks; existing generic device markings retained. Direct transparent renders (no shadow catcher) provide clean cutouts for compositing. Visual review on neutral light and transparent backgrounds completed.

Source GLB hashes verified against the accepted manifest before importing, including corrected connector SHA-256 `a3ed25c3b022768a7f0d46058faa5e4e566cd9e1b4cadd238016a6909b98fee1`. PNG SHA-256 checksums:

- cluster: `3aa290b791c255ba16cd03f9d373f5fa83fe8712f25167fef4e5f5aa8b6871e9`
- hero: `4053106a8d7da794390b907c066a738955c8a545f9fc7196e295cb837b119da2`
- cable: `dcc81650161ec758c3449ad22845c2ab47ac50ab0e466d93d8ca5c5cdc5de44c`
