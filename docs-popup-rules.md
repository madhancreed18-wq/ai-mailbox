# Pop-up / highlight timing rules (Inkstroke explainers)

1. **Word-level cues.** A pop-up appears on the word it names, not when its sentence starts.
   - Sentences are aligned by `align_dp.py`, which uses detected pauses.
   - The items in a spoken list are timed from the micro-pauses between them (`list-cues.json`).
2. **Visual and label together.** The 3D highlight, the camera move and the label all share the same cue time. A label never comes before the thing it names is on screen.
3. **Only say what is narrated.** A callout or card shows only what the voice is saying at that moment. Do not show extra features or specs, and do not auto-cycle callouts.
4. **No label without its object.** If an item has no 3D model (for example "pressure sensor"), show a text card, but highlight nothing.
5. **Audit before render.** Run `cuedump.mjs`, then check `popup-audit.md`. Every row's pop-up must match the sentence being spoken.

6. **Show what is named.** If the narration names a feature (for example "SE-la Ethernet"), the 3D model must visibly have it (an RJ45 port on the SE), and the camera or a callout must point at it when it is said. EP23 missed this for the SE Ethernet port.
