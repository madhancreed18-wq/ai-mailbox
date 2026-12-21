# Editable source for December 2026 Community posts
Run from the repository root with Blender 4.3+ and Python 3 + Pillow:

    blender -b -t 8 --python assets/community/2026-12/source/render_devices.py -- 1 2 3 4 5 6 7
    python assets/community/2026-12/source/compose.py 1 2 3 4 5 6 7

Select a single number for a fix, e.g. `-- 1` then `compose.py 1`. Render intermediates in `source/render/` are disposable; the 1080×1080 posts and 360-pixel-cell contact sheet are written to the parent folder. Reused GLBs are loaded from their original episode paths, without modifying the originals. No AI-generated text: all newly authored lettering is Montserrat ExtraBold (weight 800), instantiated from the Google Fonts Montserrat variable font. OFL license included.

The images are illustrative training visuals, not installation drawings. Do not publish without the owner's review.
