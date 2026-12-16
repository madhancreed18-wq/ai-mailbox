"""Factory Decode Tamil thumbnail composer (house layout measured from the EP23 Delta thumbnail).

usage: python3 compose.py spec.json out.png
spec: {"headline": "...", "chip": "...", "board_title": "WHICH SERIES?", "board_lines": ["A?","B?","C?"],
       "devices": [{"png": "path", "box": [x0,y0,x1,y1], "label": "TXT", "label_xy": [x,y]}, ...]}
Device boxes are fitted (aspect kept, bottom-centre anchored) in 1280x720 coordinates.
"""
import json, sys, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
B = '/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
def F(s, w=800):
    f = ImageFont.truetype(B, s); f.set_variation_by_axes([w]); return f
INK, BLUE, YEL, BROWN = (34, 34, 34), (37, 99, 175), (253, 224, 71), (124, 106, 85)

def ctext(d, cx, cy, t, f, fill):
    w = d.textlength(t, font=f); d.text((cx - w / 2, cy), t, font=f, fill=fill, anchor='lm')

def fit(img, box):
    img = img.crop(img.getbbox()); x0, y0, x1, y1 = box
    k = min((x1 - x0) / img.width, (y1 - y0) / img.height)
    img = img.resize((max(1, int(img.width * k)), max(1, int(img.height * k))), Image.LANCZOS)
    return img, (int((x0 + x1) / 2 - img.width / 2), int(y1 - img.height))

def main(spec, out):
    s = json.load(open(spec)); base = os.path.dirname(os.path.abspath(spec))
    im = Image.new('RGBA', (1280, 720), 'white'); d = ImageDraw.Draw(im)
    # header (x 30, cap 12-45)
    f = F(36); d.text((30, 28), 'FACTORY DECODE ', font=f, fill=INK, anchor='lm')
    d.text((30 + d.textlength('FACTORY DECODE ', font=f), 28), 'TAMIL', font=f, fill=BLUE, anchor='lm')
    # yellow band y 62-170, headline centred
    d.rectangle((0, 62, 1275, 170), fill=YEL); hf = F(s.get('headline_size', 72), 850)
    while d.textlength(s['headline'], font=hf) > 1090: hf = F(hf.size - 2, 850)
    ctext(d, 640, 116, s['headline'], hf, (17, 17, 17))
    # chip x 118, y 188-240
    cf = F(22); cw = d.textlength(s['chip'], font=cf) + 60
    d.rounded_rectangle((118, 188, 118 + cw, 240), 26, fill=(224, 238, 255), outline=(96, 150, 220), width=3)
    ctext(d, 118 + cw / 2, 214, s['chip'], cf, BLUE)
    # devices (drawn before the board so the board stays on top on the left)
    for dv in s['devices']:
        img, pos = fit(Image.open(os.path.join(base, dv['png'])).convert('RGBA'), dv['box']); im.alpha_composite(img, pos)
    for dv in s['devices']:
        lf = F(dv.get('label_size', 44), 800); x, y = dv['label_xy']
        ctext(d, x, y, dv['label'], lf, BLUE)
    # board x 130-525, y 280-665
    d.rounded_rectangle((130, 280, 525, 665), 16, fill='white', outline=BROWN, width=9)
    tf = F(33); ctext(d, 328, 333, s.get('board_title', 'WHICH SERIES?'), tf, BLUE)
    lines = s['board_lines']; lf = F(s.get('board_size', 50))
    for ln in lines:
        while d.textlength(ln, font=lf) > 250: lf = F(lf.size - 2)
    for i, ln in enumerate(lines): ctext(d, 380, 400 + i * 63, ln, lf, (17, 17, 17))
    # dashed answer box x 238-435, y 565-640
    x0, y0, x1, y1 = 238, 565, 435, 640; d.rounded_rectangle((x0, y0, x1, y1), 10, fill=(254, 249, 210))
    for x in range(x0 + 6, x1 - 6, 14): d.line((x, y0, x + 7, y0), fill=(234, 179, 8), width=3); d.line((x, y1, x + 7, y1), fill=(234, 179, 8), width=3)
    for y in range(y0 + 6, y1 - 6, 14): d.line((x0, y, x0, y + 7), fill=(234, 179, 8), width=3); d.line((x1, y, x1, y + 7), fill=(234, 179, 8), width=3)
    ctext(d, 336, 603, '?', F(52), (220, 38, 38))
    # teacher x 0-245, y 400-690, overlapping the board's left edge
    t = Image.open(os.path.join(ROOT, '../../assets/brand/thumb/' + s.get('stick', 'stick-teacher.png'))).convert('RGBA')
    th = s.get('stick_h', 290); t = t.resize((int(t.width * th / t.height), th), Image.LANCZOS); im.alpha_composite(t, tuple(s.get('stick_xy', [0, 400])))
    im.convert('RGB').save(out); print(out)

if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
