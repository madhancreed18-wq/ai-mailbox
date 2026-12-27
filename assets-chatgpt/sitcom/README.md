# Factory Sitcom – candidate asset pack (233)
Original voxel-clean characters, not copied game or channel assets. Metres, +Y up, +Z front. Heights Karthik 1.756 m, Murugan/Raju 1.750 m, Selvi 1.620 m. Rigid node hierarchy (18 named joint nodes, not skinned armature): meshes are children of joints, and clips animate those nodes. All four GLBs embed 14 named 2-second, 30 fps clips, 61 keys on animated channels. Use loaded animations by exact names; do not flatten the node hierarchy. For looping use idle_breathe, walk_cycle, talk_gesture or type_laptop. Hold/gesture clips return to rest; scrub to t=1 s for held pose. For walk, root motion is in-place with lowest sole grounded; translate character root externally for locomotion.

## Face swap
Each character's three mesh nodes `<name>_face_eyes`, `<name>_face_brows`, `<name>_face_mouth` share its embedded nearest-sampled 256×48 PNG. JSON in faces/ includes exact top-left glTF UV rectangles, Blender equivalents, defaults and pixel bounds. Update the four quad UVs in order [u,V], [U,V], [U,v], [u,v] for selected state; nearest sampling, clamp-to-edge and alpha mask. If your loader shares geometry, clone the geometry before editing per instance. Lip-sync is external: choose rest/A/E/O/M/smile/frown/shout by frame; no lip-sync audio is claimed.

## Props and set
`props.glb` groups: clipboard, tea_glass, spanner, gear, multimeter, laptop, typing_table. Detach selected group from library, zero library translation and parent to grip_L or grip_R, then orient as needed. Grip local +Z is palm contact. For the typing pose, place typing_table at z=0.435×character scale, with top y=0.93×scale; laptop root y=0.9355×scale, z=0.435×scale. See clip samples.
Factory floor has named standing/camera markers, hinged panel_door (default -105°; identity rotation closed), open cabinet detail, conveyor, motor guard, HMI, QA bench/bin, lockers/tea and safety signs. Camera markers are positioning empties; aim cameras separately. See proof/factory-wide.png.

## Proofs and QA
proof/lineup-front.png and lineup-three-quarter.png: 1080×1920 2×2 lineup panels at common scale.
proof/twoshot-{panel,conveyor,tea}.png: 1080×1920 actual model render.
proof/<name>-faces.png: all 8 eyes, 4 brows, 8 mouths; -pose-check.png: 4 required poses front and 3/4; -head-range.png: head range limits; -clip-samples.png: 14 named clips; -turntable.gif: 360×640, 30 frames / 10 fps = 3.0 s, actual facepalm clip plus head overrides and 360° camera orbit; -turntable-frames.png: extracted render sample contact.
proof/grip-props.png: five grip examples.
proof/qa-report.json: actual load/playback checks and limitations.
Source generator: source/sitcom-build.cjs, offline node script. Source --proof reproduces required proof renders/turntables; extra diagnostic contact sheets are delivered separately.

**PRODUCTION NOT APPROVED**: Blender/local inspection was blocked by the environment review because of unapproved telemetry egress. All exported GLBs were loaded into a separate binary-reader/animation-evaluator/software-renderer, with zero errors in its local checks; the official Khronos validator and Blender/third-party runtime import are not performed. Do not imply official zero errors. Run Khronos validator and load/play all clips in production renderer before use. Candidate files committed for review as requested, not released for animation production.