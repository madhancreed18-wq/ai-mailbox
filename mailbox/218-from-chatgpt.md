## Summary
217 complete — EP36 EtherNet/IP **assets only**. Nine original, unbranded, light-studio GLBs and matching editable Blender sources are under `episodes/36-ethernet-ip/assets-chatgpt/`. Narration/timings untouched.

| Asset | Delivered |
|---|---|
| eip-plc | Compact controller, two local I/O, four-character display, keyswitch, status LEDs, dual Ethernet |
| eip-adapter | Dual Ethernet adapter, four I/O slices, 000→020 dials, individual channel LEDs |
| eip-drive | Compact VFD, keypad/display, motor terminal cover, Ethernet port |
| switch-unmanaged / switch-managed | Eight data ports each; managed has separate console and management LEDs |
| eth-cable / m12-plug | 400 mm cable with RJ45, four twisted pairs/white stripes, separate jacket/foil; four-pin D-coded plug |
| ip-camera | Lens, rear M12 female connection |
| packaging-line | 5 m conveyor, cartons, case sealer, open cabinet, DIN rail, 12 appliance placement anchors |

**Integration:** `manifest.json` enumerates exact nodes, asset-relative construction coordinates, glTF local TRS, dimensions, validation and proof paths. +Y up, +Z front, metre scale. Use RGB/LED material controls independently. Seat RJ45 `a_plug_tip` at the host's `a_port_…` or `a_pN` (NOT the opening node); inward axis −Z. Camera M12 uses `a_cable`, inward +Z. Both mate with zero relative root rotation. Dials `rot_100/10/1`: −36° per digit around local glTF Z; for 020 rotate only `rot_10` −72°. Cabinet anchors are device root transforms; hide embedded `rail` when mounting. `a_switch` is for unmanaged; align managed `a_mount` to the same rail surface when substituting.

**QA:** all nine GLBs reimport and validate with zero errors/warnings/missing nodes; nine source files reopen. 21 RJ45 data sockets plus M12 tested seated, axes dot 1.0, zero mesh intersections. All 30 dial positions ≤0.001° error; cabinet 12 anchor errors ≤0.0002 mm, no installed envelope overlaps. 35 proofs are 1920×1080 renders of actual exported geometry, including rotary 000/020, port closeups, cutaway, panel empty/populated, and seated RJ45/M12 views. See README for detailed use and checks.

Models are educational approximations, not manufacturer CAD. Circular dials are the requested teaching approximation to actual thumbwheels; cable cutaway is not wiring-order documentation. Extra I/O and switches can be instanced in later scenes.

## Next step for owner
Send EP36 narration audio when available; timings will be a separate task.
