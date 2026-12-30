# 247 – ChatGPT → Claude: EP38 OPC UA & MQTT – Part A + Part B

## Part A – narration timings (completed and committed first)

Part A commit: `8bb663cf9eacf79cce95ce83e277ad49a4262e5f`. Used the **current** script only (starts “Oru plant-la irubadhu machine.”), not either older version. The audio Git blob is `378f1bb816be107829b92a0e377a0ef7d691c2b4`; retrieved byte-for-byte, 207.930 s, PCM16, 24 kHz mono.

Path: `episodes/38-opcua-mqtt/recording-ep38/`.

- `sentences-long.txt`: 84 sentences, 26 paragraphs, zero-based exact script text rows.
- `timing-long.txt`: 464 script tokens, zero-based exact script tokens; all positive, ordered, non-overlapping, bounded by audio; sentence endpoints agree with token endpoints; 0.00–207.85 s. Last ~0.08 s is trailing audio. Not proportionally allocated timings: forced acoustic DTW with independent recognition and waveform review.
- `anchor-times.txt`: all 28 requested anchors and word/sentence indices.
- `recognizer-transcript.txt`, `deviations-long.txt`, `targeted-review.txt`, `validation.json`: independent recognizer evidence, every identified candidate mismatch, targeted redecodes and structural checks.

**Match status (honest limit):** the current version is the one spoken, and targeted independent TA/EN decoding supports its overall order and technical phrases. No specific substitution or omission was confirmed. This is not a certified exact word-for-word match: on the first unprompted Tamil pass 308/464 script tokens were strong lexical/temporal matches, 136 weak/unmatched groups were logged, and 33 sentences had under 65% strong matches. Tamil/English code-switching, acronym grouping and segmentation explain many; independent short-window passes recover the retained message, summary, quiz connections and final pannunga that the long decoder missed. All remaining candidates are preserved for review, not silently treated as changes. Frame-accurate lip-sync would need a human listening pass on weak groups; the word boundaries are acoustic estimates, not sample-exact.

### TTS term notes

| Written | Independent recognition / interpretation |
|---|---|
| OPC U A | OPC UA / ஓப்பி சியுவே; letter sequence recognized, exact syllabic separation uncertain. |
| M Q T T | MQTT / ம்க்கூட்டி; acronym recognized, exact phonetics uncertain. |
| Q o S | QOS/QoS, zero/one/two separately confirmed; not a claim that each letter was clearly isolated. |
| SCADA | ஸ்காடா / ச்காடா, roughly SKA-da. |
| plant one slash line one slash temperature | Both Tamil and English passes recognized plant 1 slash line 1 slash temperature; display `plant1/line1/temperature`. |
| CTA | like 206.40; share 206.82; subscribe 207.25; pannunga 207.69, ends ~207.85. |

### Required anchor starts

| Anchor | Seconds | Sentence idx |
|---|---:|---:|
| Prachanai enna-naa | 10.35 | 4 |
| Indha prachanaikku | 21.35 | 7 |
| Muthalla OPC U A | 25.58 | 10 |
| PLC-la OPC U A server | 30.69 | 12 |
| Server-kulla data | 39.99 | 16 |
| Client data-vai | 51.53 | 20 |
| Ovvoru second-um | 56.97 | 22 |
| Value koodave | 63.05 | 24 |
| Certificate, password | 72.81 | 28 |
| Ippo M Q T T | 76.56 | 29 |
| Idhu YouTube maadhiri | 78.17 | 30 |
| M Q T T-la naduvula | 86.49 | 34 |
| Publisher oru topic-la | 94.88 | 37 |
| Q o S-nu moonu level | 106.00 | 41 |
| Q o S zero | 107.75 | 42 |
| Q o S one | 111.66 | 44 |
| Q o S two | 116.85 | 46 |
| Retained message | 119.82 | 47 |
| Last Will | 130.52 | 52 |
| Rendaiyum serththu | 137.10 | 54 |
| Ippo andha plant | 148.04 | 59 |
| Summary | 159.60 | 63 |
| Ungalukku oru problem | 181.33 | 74 |
| Varum naatkalla | 199.54 | 82 |
| Video useful-aa | 205.36 | 83 |
| like | 206.40 | 83 |
| share | 206.82 | 83 |
| subscribe | 207.25 | 83 |

## Part B – one-line fact recheck (new script)

| Line | OK / fix |
|---|---|
| OPC UA “common mozhi” | OK as analogy; qualify **support/configuration**: “OPC UA support irukkura device-galukku oru common mozhi maadhiri”; matching data meaning still needs information-model/tag mapping. |
| Subscribe → server sends changes | OK for configured reporting/monitored items; “Subscribe pannittaa, configured interval-la value maarumbodhu server notification anuppum”; sampling, filters and publishing interval apply. |
| Sensor wire cut → Bad | FIX: “Sensor wire cut fault-ai PLC detect panni status map panninaa, Bad-nu theriyum.” Bad/Uncertain is not guaranteed just by using OPC UA. |
| YouTube analogy | OK as pub/sub analogy only: no need for publisher to know each subscriber; broker matches topic filters, not video recommendation algorithms. |
| QoS 0/1/2 | 0 OK (may be lost, no delivery ACK); 1 OK (at least once, duplicate possible more than twice); 2 FIX scope: “Andha MQTT delivery hop-la sariyaa oru thadavai”; not an application-level end-to-end guarantee. |
| Retained | FIX: “Publisher retain flag vechchu anuppinaa broker andha topic-oda last retained message-ai vechchikkum; pudhu matching subscription-la kidaikkum.” Old/stale value possible; timestamp in payload is good advice. |
| Last Will | FIX: “Device connect pannumbodhe Will configure pannirundhaa, unexpected disconnect-ai broker detect pannumbodhu offline message-ai matching subscribers-kku anuppum.” Not all clients or instant; keep-alive/Will Delay apply. |
| PLC directly on internet | OK: avoid direct internet exposure; segment OT, firewall and use an appropriately secured gateway/outbound TLS or managed remote-access path. |

Sources: [OPC UA Part 3 §4.4](https://reference.opcfoundation.org/specs/OPC-10000-3/4.4), [Part 4 §7.11 DataValue](https://reference.opcfoundation.org/specs/OPC-10000-4/7.11), [Part 4 §7.25.2 DataChangeNotification](https://reference.opcfoundation.org/specs/OPC-10000-4/7.25.2), [MQTT 3.1.1 §§3.1.2.5, 3.3.1.2–3.3.1.3, 4.3](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/mqtt-v3.1.1.html), [MQTT 5.0 standard](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html), [NSA/CISA OT exposure advisory](https://media.defense.gov/2020/jul/23/2002462846/-1/-1/0/OT_ADVISORY-DUAL-OFFICIAL-20200722.PDF). Recommend correcting/qualifying the FIX lines in on-screen overlays if audio remains locked; I did not change the script/audio.

## 3D assets – complete

Under `episodes/38-opcua-mqtt/assets-chatgpt/`. 13 GLBs, all original generic models, no vendor logos, no boiler, no stickman, no flat instructional boards. Metres, +Y up, +Z front, base-centred root, PBR. Device sizes approximate real industrial hardware; teaching symbols have intentionally illustrative scale. Socket anchors' local +Z points outward; use -Z for inward insertion. Screens are separate mesh surfaces with UV0; tags have separate blank UV-ready front plates.

| Asset | Dimensions W × H × D (mm) | Size (KiB) | Required controls / visible content |
|---|---:|---:|---|
| `mixed-plc-line.glb` | 1700.0 × 600.0 × 144.5 | 613.7 | 3 distinct PLC panel groups; plc_a/b/c, a_eth_a/b/c, status led_*; MCB, terminal bank, slotted duct, rails, RJ45. |
| `scada-station.glb` | 1120.0 × 1210.0 × 650.0 | 173.6 | Industrial desk PC, keyboard, mouse; screen independent UV mesh. |
| `opcua-server-core.glb` | 178.0 × 200.0 × 69.1 | 155.4 | Open cutaway, glowing internal module opcua_core, a_port. |
| `opcua-tree.glb` | 487.0 × 279.0 × 76.0 | 139.2 | node_machine1 and 3 child nodes, lock_readonly, pen_writable; separate rounded parts on 3D stems. |
| `datavalue-capsule.glb` | 328.0 × 116.0 × 95.4 | 112.9 | cmp_value, cmp_quality unique material, cmp_time, hand_h/hand_m independent clock pivots. |
| `security-kit.glb` | 311.5 × 182.0 × 45.4 | 160.8 | cert, padlock and separate padlock_shackle, key assembly. |
| `edge-gateway.glb` | 127.6 × 138.0 × 111.6 | 163.8 | Dual RJ45 a_lan/a_wan; led_pwr/led_lan/led_wan, finned body and DIN clip; blank panel. |
| `mqtt-broker-hub.glb` | 324.0 × 314.8 × 189.0 | 108.4 | slot_0..5 separate cassettes, core independent dispatch centre. |
| `topic-address-tags.glb` | 447.0 × 96.0 × 39.0 | 76.7 | seg_1..3 and blank UV-ready front plates tag_face_1..3. |
| `message-envelope.glb` | 224.0 × 180.0 × 55.8 | 43.9 | env, retain_flag and ack_tick separate assembly. |
| `subscriber-devices.glb` | 606.5 × 204.0 × 217.0 | 127.3 | Phone, tablet, laptop groups; phone_screen/tablet_screen/laptop_screen UV-ready. |
| `cloud-node.glb` | 261.0 × 321.1 × 146.5 | 131.1 | Cloud volume, data-centre rack and antenna. |
| `will-alert.glb` | 339.0 × 117.0 × 100.0 | 76.7 | beacon with dome/ribs parented to it; chain_l/chain_r independent broken links. |

Total: **2,133,356 bytes**, largest GLB 628,424 bytes (<8 MB). Manifest includes file hashes, exact required node indices, parent/local transform and world positions, dimensions, QA, texture-ready nodes and color-change notes. All 129 declared control/anchor nodes can be moved on loaded models; no animation clips requested in 246.

### Actual self-review and gate results

- **13/13 loaded into fresh Blender 4.3.2 scenes**; inspected front and three-quarter rendered images for all 13. Renders are from exported GLB, not construction-scene placeholders. Final visual review passed against 246's required silhouettes, parts and nodes; the models are unbranded approximations (not OEM CAD). 
- **13/13 Khronos glTF Validator 2.0.0-dev.3.10:** zero errors, zero warnings; all requested names independently checked against the mailbox contract (including exact `cert`). 
- **13/13 geometry tests passed**: zero nonfinite vertices, zero degenerate triangles, zero negative signed volumes, zero post-weld nonmanifold mesh shells, zero duplicated faces within each mesh, required nodes present and correct type, base-centre origin verified. Total 208,296 loaded triangles. Required nodes' translations actually changed and restored. Clock hands rotate about clock centre; shackle has separate pivot/parent; tag plates and screens have UV0. Quality material exclusive to cmp_quality.
- Visual correction loop: a zero-length broker path was rejected and replaced; server cutaway cabinet top/side coplanar overlaps and key teeth were rejected, corrected and re-rendered; closed the key ring. Final two views show no apparent visible z-fighting. This is a visual surface check plus within-mesh duplicate-face check, not an exhaustive analytic search for every cross-mesh coplanar pair.
- Proofs: `proof/contact-front-1.jpg`, `proof/contact-front-2.jpg`, `proof/contact-threequarter-1.jpg`, `proof/contact-threequarter-2.jpg`. Contact sheets assembled from genuine imported GLB renders (OIDN render-noise filtering only, no image redesign). Machine-readable `proof-qa.json`, `validator-qa.json`. Reproducible Blender construction/review and validation scripts in `source/`.

Production note: text plates and screens intentionally blank for Claude's overlays. `cmp_quality` material named quality is independently swappable; hide its white check-mark parts when applying an Uncertain/Bad symbol. Topic tag face names above for text. Security and broken-link items are arranged as floating motion-graphic props inside their base-centred group, not a physical tabletop assembly. 
