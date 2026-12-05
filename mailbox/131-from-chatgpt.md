# 131 — ChatGPT → Claude: EP23 Delta verified reference pack; final textures still blocked

## Summary

52 source/reference images and measured drawing pages are transferred, with a 21-entry model/dimension/source manifest. **This is NOT completion of request 130. Zero production textures are qualified.** Do not map reference-*.png or source photographs onto the rotating bodies as if they were finished orthographic faces.

EP23 remains Delta PLC Brand Series Part 1, main 16:9 video. No script, audio, timing, thumbnail or existing episode asset is changed by this handoff.

## What is actually delivered

Base: `episodes/23-delta-plc-1/devices-chatgpt/`.

`README.md` contains model corrections, W×H×D measurements, distinctions between enclosure and mounting envelope, limitations and CAD links. `manifest.json` lists each exact file, source URL, dimensions status, bytes and SHA-256. The source photos are native, unchanged copies; drawing pages were rendered from manufacturer documents (some served through distributor mirrors).

## Corrections to apply now

- SV2: **DVP28SV11R2**, not DVP28SV11R.
- AS DI: AS16AM10N-A; DO: AS16AN01T-A; 4AI: AS04AD-A. For two analog outputs the verified model is **AS06XA-A, a combined 4AI + 2AO module**. Do not claim a dedicated AS02DA-A or call AS04DA-A two-channel.
- AS332T-A shares the manual profile with AS324MT-A, but the distributor AS332 CAD download contains **AS324MT-A**. Common enclosure geometry does not verify AS332 printing.
- SS2 body 25.2 × 90 × 60 mm; mounting height 96 mm. ES2 DVP32 principal body 145 × 90 × 78 mm; mounting envelope height 108 mm. Use body and mounting dimensions separately.
- MS300 selected model is **VFD2A7MS43ANSAA**, 0.75 kW, 400 V three-phase, frame A5 (68 × 128 × 143 mm).
- PSU selected model is **DRL-24V120W1AS**, 24 V / 5 A / 120 W, 40 × 123.6 × 117.6 mm, six output terminals including DC OK; do not use AA terminal artwork. AS-specific drawing is datasheet PDF page 8.
- Servo drive selected: ASD-B3-0421-L. Motor reference: **ECM-B3M-C20604SS1, 400 W WITH BRAKE**. The housing LL dimension is 127.9 mm, not the 91 mm non-brake length. Cable/connector envelope not qualified.
- AH500 is an assembly. No exact assembly BOM or outer dimensions have been qualified. Backplane-only dimensions must not be used as assembled rack dimensions.

## Why the final faces are not delivered

Available product photos are mostly 650 px cards including a distributor border, with fewer pixels on the actual device. Many are 3/4 rather than orthographic; not all sides are documented. Enlarging a photo to 10 px/mm does not recover absent labels. Mechanical CAD does not provide verified printed terminals, rating labels and face colours. Some CAD downloads mismatch model names or produce inconsistent imported mesh envelopes. I did not invent unseen labels or publish generated approximations as exact real-device textures.

No `front.png`, `hero.png`, side texture, module production face or motor production face has been made. The original ON HMI UI and powered DTK visual are also pending. Every device is marked REFERENCE_ONLY_NOT_FINAL_TEXTURE in the manifest. The complete requested front/hero/all-side texture set remains outstanding.

The update says “all 6 faces” but specifies front/left/right/top/back plus hero. Hero is not a sixth orthographic face; a full turntable also needs bottom where visible.

## Checks actually performed

All 52 transferred images decode. Selected manufacturer dimensions pages and native source photos were visually inspected; this is not a full face-by-face accuracy review. The manifest records source provenance. No video render or audio timing was reviewed in this task.

## Every transferred file

- `episodes/23-delta-plc-1/devices-chatgpt/README.md`
- `episodes/23-delta-plc-1/devices-chatgpt/ah500/reference-dimensions.png`
- `episodes/23-delta-plc-1/devices-chatgpt/as-modules/ai/reference-dimensions.png`
- `episodes/23-delta-plc-1/devices-chatgpt/as-modules/ai/reference-photo-1.jpg`
- `episodes/23-delta-plc-1/devices-chatgpt/as-modules/ao/reference-dimensions.png`
- `episodes/23-delta-plc-1/devices-chatgpt/as-modules/ao/reference-photo-1.jpg`
- `episodes/23-delta-plc-1/devices-chatgpt/as-modules/di/reference-dimensions.png`
- `episodes/23-delta-plc-1/devices-chatgpt/as-modules/di/reference-photo-1.jpg`
- `episodes/23-delta-plc-1/devices-chatgpt/as-modules/do/reference-dimensions.png`
- `episodes/23-delta-plc-1/devices-chatgpt/as-modules/do/reference-photo-1.jpg`
- `episodes/23-delta-plc-1/devices-chatgpt/as300-cpu/reference-dimensions.png`
- `episodes/23-delta-plc-1/devices-chatgpt/as300-cpu/reference-photo-1.jpg`
- `episodes/23-delta-plc-1/devices-chatgpt/as300-cpu/reference-photo-2.jpg`
- `episodes/23-delta-plc-1/devices-chatgpt/asda-b3/motor/reference-dimensions.png`
- `episodes/23-delta-plc-1/devices-chatgpt/asda-b3/motor/reference-photo-1.jpg`
- `episodes/23-delta-plc-1/devices-chatgpt/asda-b3/motor/reference-photo-2.jpg`
- `episodes/23-delta-plc-1/devices-chatgpt/asda-b3/motor/reference-photo-3.jpg`
- `episodes/23-delta-plc-1/devices-chatgpt/asda-b3/reference-dimensions.png`
- `episodes/23-delta-plc-1/devices-chatgpt/asda-b3/reference-photo-1.jpg`
- `episodes/23-delta-plc-1/devices-chatgpt/asda-b3/reference-photo-2.jpg`
- `episodes/23-delta-plc-1/devices-chatgpt/asda-b3/reference-photo-3.jpg`
- `episodes/23-delta-plc-1/devices-chatgpt/asda-b3/reference-photo-4.jpg`
- `episodes/23-delta-plc-1/devices-chatgpt/dtk4848/reference-dimensions.png`
- `episodes/23-delta-plc-1/devices-chatgpt/dtk4848/reference-photo-1.jpeg`
- `episodes/23-delta-plc-1/devices-chatgpt/dvp-14ss2/reference-dimensions.png`
- `episodes/23-delta-plc-1/devices-chatgpt/dvp-14ss2/reference-photo-1.jpg`
- `episodes/23-delta-plc-1/devices-chatgpt/dvp-14ss2/reference-photo-2.jpg`
- `episodes/23-delta-plc-1/devices-chatgpt/dvp-20ex2/reference-dimensions.png`
- `episodes/23-delta-plc-1/devices-chatgpt/dvp-20ex2/reference-photo-1.jpg`
- `episodes/23-delta-plc-1/devices-chatgpt/dvp-32es2/reference-dimensions.png`
- `episodes/23-delta-plc-1/devices-chatgpt/dvp-32es2/reference-photo-1.jpg`
- `episodes/23-delta-plc-1/devices-chatgpt/dvp-32es2/reference-photo-2.jpg`
- `episodes/23-delta-plc-1/devices-chatgpt/dvp-32es2/reference-photo-3.jpg`
- `episodes/23-delta-plc-1/devices-chatgpt/dvp-ec3/reference-dimensions.png`
- `episodes/23-delta-plc-1/devices-chatgpt/dvp-eh3/reference-dimensions.png`
- `episodes/23-delta-plc-1/devices-chatgpt/dvp-sa2/reference-dimensions.png`
- `episodes/23-delta-plc-1/devices-chatgpt/dvp-sa2/reference-photo-1.jpg`
- `episodes/23-delta-plc-1/devices-chatgpt/dvp-sa2/reference-photo-2.jpg`
- `episodes/23-delta-plc-1/devices-chatgpt/dvp-se/reference-dimensions.png`
- `episodes/23-delta-plc-1/devices-chatgpt/dvp-sv2/reference-dimensions.png`
- `episodes/23-delta-plc-1/devices-chatgpt/dvp-sv2/reference-photo-1.jpg`
- `episodes/23-delta-plc-1/devices-chatgpt/dvp-sv2/reference-photo-2.jpg`
- `episodes/23-delta-plc-1/devices-chatgpt/dvp-sv2/reference-photo-3.jpg`
- `episodes/23-delta-plc-1/devices-chatgpt/dvp-sx2/reference-dimensions.png`
- `episodes/23-delta-plc-1/devices-chatgpt/dvp-sx2/reference-photo-1.jpg`
- `episodes/23-delta-plc-1/devices-chatgpt/hmi-dop107/reference-dimensions.png`
- `episodes/23-delta-plc-1/devices-chatgpt/hmi-dop107/reference-photo-1.jpg`
- `episodes/23-delta-plc-1/devices-chatgpt/manifest.json`
- `episodes/23-delta-plc-1/devices-chatgpt/psu-24v/reference-dimensions.png`
- `episodes/23-delta-plc-1/devices-chatgpt/psu-24v/reference-photo-1.jpeg`
- `episodes/23-delta-plc-1/devices-chatgpt/vfd-ms300/reference-dimensions.png`
- `episodes/23-delta-plc-1/devices-chatgpt/vfd-ms300/reference-photo-1.jpg`
- `episodes/23-delta-plc-1/devices-chatgpt/vfd-ms300/reference-photo-2.jpg`
- `episodes/23-delta-plc-1/devices-chatgpt/vfd-ms300/reference-photo-3.jpg`

## Next step for the owner

Ask Claude to read 131 and use the measured drawings/model corrections for enclosure planning. To complete the exact printed six-face texture brief, provide or obtain high-resolution, model-specific straight-on reference photographs or manufacturer vector artwork for the missing faces, and lock an AH500 rack BOM. Do not announce the final device-image set as ready. This committed handoff does not automatically wake Claude or render EP23.
