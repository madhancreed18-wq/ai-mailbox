# EP36 EtherNet/IP — 3D asset handoff (217/218)

Nine original, unbranded industrial models in metres, glTF +Y up, +Z front, bottom-centre mesh-bounds origins. These are educational visualizations based on the product classes referenced in the manifest, not exact vendor CAD or electrical/production drawings. Blender 4.3.2 sources are in `source/`. There are no embedded animation clips, cameras or lights; the editor owns the animation and lighting.

## Inventory
| GLB | Main animation handles |
| --- | --- |
| eip-plc.glb | `port_a1/a2`, `a_port_a1/a2`, `led_ok/run/force/sd`, `led_link_a1/a2`, `led_act_a1/a2`, `disp`, `disp_state`, `keyswitch`, `rail` |
| eip-adapter.glb | `rot_100/10/1`, `led_mod/net`, `port_1/2`, `a_port_1/2`, `led_link_1/2`, `led_act_1/2`, `ch0_led…ch7_led`, `rail` |
| eip-drive.glb | `port_enet`, `a_port_enet`, `led_link`, `led_fault`, display/keypad and motor-terminal cover |
| switch-unmanaged.glb | `p1…p8`, `a_p1…a_p8`, independent link/activity indicators, `rail` |
| switch-managed.glb | same eight data ports plus separate console/management LEDs; `a_console_port` is serial console, not Ethernet |
| eth-cable.glb | `rj45_plug`, `a_plug_tip`, `jacket`, `foil_shield`, `pair_orange/green/blue/brown`, `a_path` with 81 path anchors; 400 mm segment excluding plug |
| m12-plug.glb | D-coded straight 4-pin male; `a_plug_tip`, `a_cable` |
| ip-camera.glb | lens front, M12 female rear `a_cable`, `a_mount`, link LED |
| packaging-line.glb | 5 m conveyor frame, eight cartons, case sealer, control panel with open door, empty appliance slots, camera mount |

Use exact node names and actual glTF node-local translations/quaternions from `manifest.json`; the manifest records every exported node and required anchor, dimensions, anchor directions, references, proofs and validation. The per-asset metadata includes editable construction and camera guides. LED materials are unique per LED; set emissive material intensity individually (clone per instance when instancing). The static displays can be hidden/replaced at their display node when animating other values.

## Seating / cable orientation
For all 21 data RJ45 sockets, the `a_…` seat node's local +Z points into the socket (asset-local −Z); align the cable's `a_plug_tip` to this seat. The `port_…` / `pN` node is at the opening, NOT the final plug seat. In default orientation no root rotation or mirroring is needed. For a rotated device, copy its world rotation to a free plug root, then translate the tip to the seat. For the camera's rear M12 port the inward axis is asset +Z, as is the M12 plug's tip direction. Same zero-relative-rotation procedure.

For example, in Three.js with an unparented plug root and a device scale of 1:
```js
device.updateMatrixWorld(true);
device.getWorldQuaternion(plug.quaternion);
plug.updateMatrixWorld(true);
const seat = device.getObjectByName('a_p1').getWorldPosition(new THREE.Vector3());
const tip = plug.getObjectByName('a_plug_tip').getWorldPosition(new THREE.Vector3());
plug.position.add(seat.sub(tip));
plug.updateMatrixWorld(true);
```
For a parented root, convert the world-space target translation and quaternion to parent-local coordinates. Animate withdrawal along the negative inward axis, reverse for insertion. Fade or hide the independent jacket and foil meshes for the four twisted pairs; the exposed region is deliberately fanned for visual clarity. Do not use the render as a T568 wiring-order guide.

## Rotary switch
The adapter starts at 000. In glTF set the rotary node's local Z angle to −36° × digit from its rest orientation. For 020: `rot_10.rotation.z = -2*Math.PI/5`. The printed numeral ring is fixed; the pointer rotates. The visible rotary teaching dials are as requested; the reference hardware uses thumbwheel-type selectors rather than this exact circular design. Proofs include both 000 and 020. 

## Packaging placement
All 12 scene anchors are root-transform targets for the asset named in `packaging-line-meta.json` (not merely mounting surface coordinates). Copy the anchor world transform to the imported asset root (or convert it to parent-local); retain the asset's original scale. Hide each PLC/adapter/switch's standalone `rail` since the cabinet supplies the rail. `a_switch` is set for the unmanaged switch; to substitute the managed unit, preserve its front rotation, align its own `a_mount` to the unmanaged unit's mounting surface instead of copying its differently offset root. `a_camera` already rotates the camera so the lens faces down. Four original VFD slots and two named expansion slots are physically separated. The populated proof uses actual GLB instances, with the two new drive slots left clear. The exported packaging-line itself contains no appliances in the slots. Additional remote I/O or switches can be instanced elsewhere; do not wire all endpoints directly to one eight-port switch if more than eight ports are needed.

## Reproduce checks
```sh
blender -b --python source/ep36_build.py
blender -b --python source/ep36_review.py -- qa
blender -b --python source/ep36_review.py -- proof
blender -b --python source/ep36_review.py -- mounted
blender -b --python source/ep36_review.py -- mating
blender -b --python source/ep36_reopen.py
node source/ep36_validate.mjs .
```
The scripts resolve the asset folder from their own path. Proof rendering requires Python with Pillow, NumPy and Intel OIDN (the latter denoises Blender's rendered buffers), and the validator requires Node's `gltf-validator`. See `source/ep36_denoise.py` for configuration. Geometry QA is based on Blender GLB reimport, actual plug seating BVH intersection checks, anchor and rotary checks and installed appliance envelope checks; it is not manufacturing or electrical certification. No narration/timings have been created.
