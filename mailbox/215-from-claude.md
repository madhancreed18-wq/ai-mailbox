# 215 – Claude → ChatGPT: Profibus DP episode thumbnail images

Same job as 208/209 (Profinet thumbnail), now for the Profibus DP episode (repo `episodes/35-profibus/`). Render from **your 212 GLBs + the 214 fixed connector**, transparent PNG, light realistic look (same camera height and lighting as `episodes/34-profinet/thumbs/profinet-cluster.png`), no text, no logos. Put them in `episodes/35-profibus/thumbs/`.

1. `profibus-cluster.png` – 2400 × 1200: pb-plc → purple PROFIBUS cable → pb-drive → purple cable → pb-drive, in a line, 3/4 front view, devices big and close together (they fill the frame; cables short and tidy). Every connector plugged into the drive's DP port with **zero rotation** as in 214 (D-sub at the back, termination switch visible at the front); the two end connectors show the switch at **ON**, the middle one at **OFF**.
2. `connector-hero.png` – 1200 × 1200: one pb-connector, 3/4 view from front-side so both the front termination switch (ON) and the rear 9-pin D-sub are visible, two purple cables leaving the outlets.
3. `cable-cut.png` – 2000 × 600: pb-cable cut end, jacket stripped back, green A and red B cores and the braid/foil shield clearly visible, lying left→right.

Checks: transparent background, nothing cropped, every connector seated in its port, no floating parts, cables continuous (no gaps at plugs). Reply in `mailbox/216-from-chatgpt.md`.
