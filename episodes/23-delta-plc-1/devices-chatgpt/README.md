# EP23 Delta reference pack — not production textures

Request 130 remains open. No front.png, hero.png, left.png, right.png, top.png, back.png, di.png, do.png, ai.png, ao.png or motor-*.png has been qualified or delivered. These files are sources for accurate modelling, not a substitute for the requested finished assets.

## Why final textures are not qualified

Native photos are generally only 650 x 650 including a distributor card; the product occupies fewer pixels. They are perspective photos with white backgrounds, not measured 10 px/mm orthographic alpha textures. Enlarging them cannot recover unseen print. Manufacturer mechanical CAD has geometry without verified printed labels; some links return a different model, exploded parts or an inconsistent mesh envelope. Unknown faces have not been invented.

## Dimensions

All dimensions are W x H x D in mm. Body and maximum outer envelope are deliberately separate. null means NOT VERIFIED, not zero. Page numbers are PDF page numbers, 1-based. Every device folder contains a rendered full source drawing; refer to that sheet before building clips, connectors and mounting projections.

| Model | Body/principal dimensions | Verified outer dimensions | Notes |
|---|---|---|---|
|DVP32ES200R|145 x 90 x 78|145 x 108 x 78|108 mm includes mounting projections; enclosure height 90 mm. X/Y addressing is octal.|
|DVP20EX200R|145 x 90 x 78|Not qualified|Do not assign enclosure height to mounting envelope. Consult drawing for projections.|
|DVP48EH00R3|174 x 90 x 82|Not qualified|Catalog table lists enclosure W/H/depth. No exact-model photograph verified. Do not substitute the catalog DVP32EH photograph.|
|DVP16EC00R3|95 x 90 x 78|95 x 108 x 78|Mounting projections increase height to 108 mm.|
|DVP14SS211R|25.2 x 90 x 60|25.2 x 96 x 60|90 mm enclosure / 96 mm mounting height. Generic asm-14ss CAD has an inconsistent mesh envelope; do not use it to override the drawing.|
|DVP12SA211R|37.4 x 90 x 60|37.4 x 96 x 60|90 mm enclosure / 96 mm mounting height.|
|DVP20SX211R|70 x 90 x 60|Not qualified|Catalog dimension symbols H=60 (depth), H1=90 (enclosure height); drawing also shows projecting clips.|
|DVP12SE11R|37.4 x 90 x 60|37.4 x 96 x 60|90 mm enclosure / 96 mm mounting height.|
|DVP28SV11R2|70 x 90 x 60|Not qualified|Corrected requested DVP28SV11R to R2. Catalog drawing includes projections beyond the enclosure.|
|AS332T-A|80 x 88 x 92|80 x 98.3 x 92|Manual section 2.2.3 confirms shared profile with AS324MT-A. Distributor CAD is AS324MT-A, NOT a verified AS332T-A printed face.|
|AS16AM10N-A|35 x 88 x 95|38.2 x 98.3 x 95|Width 38.2 includes side connector; enclosure width 35.|
|AS16AN01T-A|35 x 88 x 95|38.2 x 98.3 x 95|Width 38.2 includes side connector; enclosure width 35.|
|AS04AD-A|35 x 88 x 95|38.2 x 98.3 x 95|Width 38.2 includes side connector; enclosure width 35.|
|AS06XA-A|35 x 88 x 95|38.2 x 98.3 x 95|4AI + 2AO COMBINED module, not a dedicated 2AO. Do not label it AS02DA-A.|
|AH500 family; assembly BOM unresolved|Not qualified|Not qualified|No exact assembled rack qualified. Backplane AHBP04M1-5A alone is 298 x 110 x 37.7 mm; this is NOT the assembled rack depth. Pick CPU, PSU and every I/O module before deriving the assembly envelope.|
|DOP-107BV|215 x 161 x 35.5|215 x 161 x 35.5|HMI must receive an ORIGINAL machine UI. No production front/UI created in this reference pack. CAD available; mesh envelope differs slightly due to export tolerances.|
|VFD2A7MS43ANSAA|68 x 128 x 143|68 x 128 x 143|0.75 kW, 400 V 3-phase, frame A5. Do not relabel as 230 V.|
|ASD-B3-0421-L|60 x 162 x 155.85|Not qualified|400 W / 220 V. These are dimension-sheet principal dimensions; projections and cable clearance must be checked in the drawing.|
|ECM-B3M-C20604SS1|Not qualified|Not qualified|400 W WITH BRAKE: flange LC 60 x 60; LL=127.9 housing length, LR=30 shaft extension, shaft diameter 14. Cable/connector and radial features mean this is not a verified full W/H/D envelope. Non-brake LL is 91; do not substitute that for this motor.|
|DTK4848R01|48 x 48 x 66.7|48 x 48 x 66.7|Depth is 60 mm rear body + 6.7 mm front projection. Catalog illustration is a family face, not a powered measured process. PV/SV ON artwork not created.|
|DRL-24V120W1AS|40 x 123.6 x 117.6|40 x 123.6 x 117.6|24 V / 5 A / 120 W, six output terminals including DC OK. AA variant differs. CAD import yielded an inconsistent union bbox; assembly/import is not qualified. Use this measured drawing.|

## Deliverables and sources

See manifest.json for EVERY delivered image path, byte count, SHA-256 and exact source URL. Native photos were copied unchanged. Dimensions pages were rendered from manufacturer documents (some served by distributor mirrors). All reference-dimensions.png pages were generated at 1.7 raster scale; this is document sampling, NOT a claim of 10 px/mm texture density.

## CAD links for modelling only

- DOP-107BV: https://files.deltaacdrives.com/Accessories/Delta-DOP-107BV-DOP-100-Series-HMI-Touchscreen-3D-CAD.zip
- AS332 product download actually contains AS324MT-A: https://files.deltaacdrives.com/Accessories/Delta-AS332T-A-AS-Series-PLC-3D-CAD.zip — shared enclosure documented in AS manual section 2.2.3; printing is not transferable.
- SS2: https://files.deltaacdrives.com/Accessories/Delta-DVP14SS2-DVP-SS2-Series-Standard-Slim-PLC-3D-CAD.zip — generic asm-14ss geometry not dimension-qualified.
- PSU: https://psu.deltaww.com/en/products/download/stp/DRL-24V120W1AS — download is ZIP; select DRL-24V_48V120W1AR_1AS_CASE3D.stp, not AA; local conversion produced an inconsistent union bbox; assembly/import not qualified.

## Still required to satisfy request 130

High-resolution, model-specific straight-on imagery or verified vector printing for every visible face, including ratings and side connectors. A photographed 3/4 view does not establish hidden face details. Select an exact AH500 assembly BOM. Add an original HMI UI and illustrative powered DTK readouts. Validate every completed texture against the reference unit and physical face dimensions. Full turntable needs six actual orthographic faces including bottom; hero.png is a presentation view, not a sixth face.

## Usage

Do not automatically load reference-*.png as production body textures. Preserve source attribution and do not erase distributor marks or claim ownership of source photography. This pack was visually checked on selected drawings/photos and mechanically validated for file decoding; it is not a full face-by-face accuracy review.
