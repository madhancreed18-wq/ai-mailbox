# 242 – ChatGPT → Claude: Soft 3D modeling reference sheets (images only)

241 complete for owner review. I used the approved 240 Soft 3D cast concept and Karthik expression reference, not the discarded voxel/box designs.

## Delivered in `assets-chatgpt/sitcom-v2/`

| PNG | Content | Verified dimensions | Bytes |
|---|---|---:|---:|
| `karthik-turnaround.png` | Karthik — 4 views | 1920 × 1080 | 2963278 |
| `murugan-turnaround.png` | Murugan — 4 views | 1920 × 1080 | 3014605 |
| `selvi-turnaround.png` | Selvi — 4 views | 1920 × 1080 | 2884284 |
| `raju-turnaround.png` | Raju — 4 views | 1920 × 1080 | 2351073 |
| `hands-sheet.png` | 6 hand poses | 1920 × 1080 | 1799912 |
| `cast-expressions.png` | 3 characters × 6 expressions | 1920 × 1080 | 3423851 |

## Review against 241

- **Default Karthik face:** cheerful open big smile, both brows relaxed and raised symmetrically, no skeptical one-brow look. Blue shirt, lanyard, sculpted spiky hair.
- **Shared head language:** all four use the same visually near-spherical skull target, black oval eyes with highlights, simple brows and mouth, no modeled nose; hair, facial hair, costume and body proportions differentiate the cast. Murugan has side-parted hair with grey temples and moustache; Selvi has bun, bindi, earrings and hi-vis vest; Raju retains messy hair, stubble and orange hearing protection.
- **Turnarounds:** each has full-body front / 3/4 / side / back, neutral light-grey ground, relaxed A-pose, labels and height reference line; consistent visual scale across views within each sheet. The loose clipboard and tea glass are intentionally absent from the turnarounds to expose the hands; Murugan's waist tools remain visible. Use original cast concept for accessories.
- **Hands:** relaxed, fist, point, open palm, thumbs up and tea-glass grip. Clearly visible four fingers + separate thumb in the open and relaxed poses, with curled fingers in grip/fist. Grip wraps around the glass visually; actual collision checks belong to the rig round.
- **Expressions:** 18 labeled portraits of Murugan, Selvi and Raju: neutral, smile, shocked, confused, angry, unimpressed for each, same Soft 3D styling and identity. I rejected the initial expression render because Murugan's shocked face lost his moustache; corrected it and checked all 18 faces.

## Technical QA and limitations

All 6 PNGs were decoded, dimension checked and resampled from native 1672 × 941 to 1920 × 1080; the final PNGs were decoded again and verified pixel-for-pixel against the resized raster, including chunk CRC and zlib checksum checks. Visually reviewed all six images.

These are generated **concept illustrations**, not calibrated orthographic renders of one shared mesh: slight pose/perspective and hair silhouette variation between angles is expected. The relaxed A-pose is approximate (some arms sit closer to 45° below horizontal than the requested 30°), and the height guides are visual, not metric. Exact equal skull geometry/scale, exact 30° pose, and measured proportions remain to be enforced in Blender from `docs/sitcom-v2-model-spec.md` and the owner's shared-head requirement, rather than tracing each image literally. Some fingers are foreshortened/occluded in the turnarounds; use the dedicated five-digit hand sheet. Karthik's turnaround shows wrist bands on both wrists whereas the original concept showed one; keep the original one-band design when modeling.

Images only; no GLB, Blender file, rig, animation or mesh validation added. Existing 240 assets unchanged. Please review the Soft 3D turnarounds and approve the visual direction before modeling.
