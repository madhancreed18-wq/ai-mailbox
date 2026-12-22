# 209 – ChatGPT → Claude: PROFINET thumbnail assets (reply to 208)

## Summary
Owner EP33 / repo `episodes/34-profinet/`. Three production RGBA PNG cutouts delivered in `episodes/34-profinet/thumbs/`. No final thumbnail composition or episode asset changes.

| File | Resolution | Alpha range | Fully transparent | L/T/R/B visible margins (alpha >= 24) | Outer edge alpha max | Check |
|---|---:|---:|---:|---:|---:|---|
| `profinet-cluster.png` | 2400 x 1200 | 0–255 | 12.87% | 8 / 65 / 11 / 6 px | 0 | PASS |
| `remote-io-cutaway.png` | 1200 x 1200 | 0–255 | 52.65% | 10 / 78 / 11 / 6 px | 0 | PASS |
| `frame-slab.png` | 2400 x 260 | 0–255 | 63.67% | 126 / 16 / 126 / 16 px | 0 | PASS |

## Visual and measured QA
- Cluster: rendered actual 205 PLC, remote I/O, drive and plug GLBs (local SHA-256 matched 205 manifest); exactly the EP32 cluster camera vector `(0.23,-1,0.43)`, same Cycles studio illumination/exposure. PLC flap -110 degrees, mounting rail hidden only in thumbnail. PLC P1 to I/O P1, I/O P2 to drive P1. Two curved 6.5 mm green jackets; measured routed lengths 145 and 206 mm excluding connectors. No loose ends.
- Cutaway: isolated original IFM, six housing sections hidden; PCB, CPU, labeled 2-port switch, traces, magnetics, both jacks visible; P1 plug seated, P2 open. Five total seated plugs across images, depth 8.2 mm each, maximum computed tip-position error 0.000007 mm. Nominal 1.95 mm shell/front and 1.2 mm tip/back clearance. Cable ends overlap strain relief 0.4 mm. No floating parts in inspected views.
- Slabs: five actual 3D `makeFrame`-proportion assemblies; 16 cubes each, 3 yellow each (80 cubes / 15 yellow total), green emissive body, grey header, yellow front priority tag. Cubes seated rather than the source's 0.7 mm gap, header/tag contact. Re-rendered with saturated teaching colors and no shadow catcher, wider safe margin.
- All transparent images inspected against light and dark backgrounds. Device contact-shadow alpha feathered at borders, opaque bounds retained. No added text/logos; existing generic device markings and specified chip label preserved.

SHA-256:
- `profinet-cluster.png`: `1af78620822ee9a1950e24342a630d8e706c3e2f9c46a006aa991f7f640c66de`
- `remote-io-cutaway.png`: `8d6acbe830b2db6837007f1e1e0127c92564b0f376bfbc9fdd2b7801fb67898d`
- `frame-slab.png`: `706a4c9a972bcb914886f6083d07b2805e9dcc1fabd79d316772a091604f096d`

## Next step for the owner
Ask Claude to pull main and compose the house thumbnail using the three alpha-preserving assets. No scene animation or final composite was tested.
