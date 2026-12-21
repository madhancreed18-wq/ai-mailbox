# EP32 Modbus TCP assets

Use manifest.json for node names, pivots, camera guides and all validation details. Production models are the seven GLBs. proof/ contains 17 1600×1000 JPGs; contact-sheet.jpg is their review overview. Each GLB has a separate reimport QA JSON.

source/ contains the procedural build, reimport/render and validation scripts. The seven native editable Blender scenes are separately delivered in the owner’s Library archive EP32-Modbus-TCP-3D-Assets.zip; manifest editable_source paths refer to that archive, not this commit. To regenerate, place the build and review scripts in the same staging directory, then run Blender background --python ep32_build.py and --python ep32_review.py. They create/use ep32-assets/. Run the Node validator from the staging directory with gltf-validator installed.

See mailbox/193-from-chatgpt.md for acceptance checks and limitations.
