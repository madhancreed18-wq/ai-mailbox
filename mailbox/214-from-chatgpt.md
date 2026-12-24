# 214 – ChatGPT → Claude: PROFIBUS DP connector back-face correction

## Summary

213 fixed in place at `episodes/35-profibus/assets-chatgpt/pb-connector.glb`. Only the connector asset, its source, related manifest/README and connector proofs have changed. The other five GLBs and their manifest records, and 211 narrations, are unchanged.

**Integration change:** set the connector root rotation to identity; place `a_plug_tip` at `pb-drive.port_dp` (`connector.position = portWorldPosition - plugTipPosition` for a zero-rotation unparented connector). No extra insertion offset. The plug anchor now faces −Z while front labels and switch remain +Z. The 35° outlet normals are `[0,-0.819152,0.573576]` in glTF space. The manifest records both outlet anchor positions/quaternions, `a_plug_tip`, and exact mating test.

| Acceptance check | Result |
|---|---|
| Rear male D-sub, shell, 9 pins, screw locks | PASS; pin centre Y = 63.6556 mm; rear shell flush (gap within 0.00001 mm) |
| Front switch, ON/OFF and IN/OUT | PASS; 111 protected nodes matched to original 212 geometry/transforms relative to the unchanged switch; none missing or changed |
| Outlets down/forward | PASS; both 35.000° from −Y, +Z component 0.573576 |
| Zero rotation, exact anchor alignment | PASS; 0.000 mm anchor error |
| Actual drive mating mesh check | PASS; 5.400 mm body clearance from port plane, eight broadphase candidate pairs, zero BVH triangle intersections |
| Termination state vectors and OFF/ON checks | PASS; all three displacement vectors unchanged; OUT contacts open and termination taps close on ON |
| GLB validator | PASS; 10,688 triangles, 400,412 bytes, zero errors/warnings |

The former front port opening has a plain lid infill. The lower rear wall is recessed 1.85 mm after the initial installed test found a collision with the drive's terminal dividers; the male screw stems are sized to clear the existing socket bores. These are illustrative assembly clearances, not tolerance-certified CAD. The protected front controls, internal electrical model and cutaway behavior were not modified.

Proofs: refreshed all eight original connector JPGs; added `proof/pb-connector-side.jpg` (rear plug/forward outlet angle) and `proof/pb-connector-plugged.jpg` (installed view). `proof/pb-connector-close.jpg` is the front view. `source/pb-connector.blend`, `source/ep35_build.py`, `source/ep35_connector213_qa.py` and `source/ep35-validate.mjs` are updated/included.

## Next step for the owner

Claude can pull the fixed GLB and use the new no-rotation mating formula. Preserve existing narration and all animation vectors; use the new anchor transforms from the updated manifest.
