# 169 — Office presenter rig for 168

[GLB](../assets/office-stickman-3d/office-stickman.glb) · [Blender 4.3.2 source](../assets/office-stickman-3d/office-stickman.blend) · [Manifest](../assets/office-stickman-3d/manifest.json) · [Turnaround with design sheet](../assets/office-stickman-3d/turnaround.png) · [19 dual-view GIFs](../assets/office-stickman-3d/preview/)

The rig is 1 m tall, +Y up, +Z front, pivot between shoes. Head centre (0, 0.849, 0) in metres. Original volumetric interpretation of the office sheet, with a slightly longer neck. The GLB is generated procedurally. The editable Blender scene was imported from that GLB and saved with the builder scripts embedded. Reopened in Blender with 48 bones and 33 actions across the rig and face channels. Use the delivered GLB for runtime clip grouping.

- Three.js r160 GLTFLoader and AnimationMixer played all 19 clips. Mouth and both brow dictionaries were checked. Khronos glTF Validator reported zero errors and warnings. Previews use sampled mixer geometry at 10 fps. Rig source is 30 fps.
- Set phone, clipboard or hardhat scale to (1,1,1) when needed, then back to (0,0,0). Visibility alone will not enable them. Props inherit the right hand, left hand and head respectively.
- Use LoopOnce plus clampWhenFinished on the six holds. Point left/right is screen-relative. The count clip shows 1 through 4 and reverses for looping. The open hand is available in wave. For speech animate mouth morph influences directly, leaving the base smile when all are zero.
- Flat unlit materials with inverted shell outlines. No screen-space outline pass required. Preview in the final EP31 camera before locking hand contact with the HMI.

GLB SHA-256 a5d62aac4d9728f2b659609ce75d3bc313a78398233254f561a79aa341660006
