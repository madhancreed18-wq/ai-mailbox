"""EP29 end CTA overlay: LIKE / SHARE pills on the words, SUBSCRIBE button click + bell, then end hold.
Draws RGBA frames (PIL, 2x supersampled sprites) and writes /tmp/e29b/cta.mov (qtrle with alpha).
usage: cta29.py t_like t_share t_sub total_dur"""
import sys, math, subprocess, os
from PIL import Image, ImageDraw, ImageFont
tl, ts, tsub, TOT = map(float, sys.argv[1:5])
F = '/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
def font(sz, w=800):
    f = ImageFont.truetype(F, sz); f.set_variation_by_axes([w]); return f
SS = 2
def pill(text, icon, fill, fg=(255, 255, 255)):
    f = font(54 * SS); tw = int(f.getlength(text)); h = 104 * SS; w = tw + 190 * SS
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), h // 2, fill=fill)
    icon(d, 70 * SS, h // 2, 34 * SS, fg)
    d.text((126 * SS, h // 2), text, font=f, fill=fg, anchor='lm')
    return im.resize((w // SS, h // SS), Image.LANCZOS)
def thumb(d, cx, cy, r, c):
    # thumbs-up: cuff + hand with thumb
    d.rounded_rectangle((cx - r, cy - r * .1, cx - r * .55, cy + r), int(r * .12), fill=c)
    d.rounded_rectangle((cx - r * .45, cy - r * .15, cx + r * .95, cy + r), int(r * .3), fill=c)
    d.polygon([(cx - r * .45, cy - r * .1), (cx - r * .05, cy - r * 1.05), (cx + r * .25, cy - r * .95), (cx + r * .15, cy - r * .15)], fill=c)
def share(d, cx, cy, r, c):
    d.polygon([(cx + r, cy - r * .1), (cx + r * .15, cy - r * .85), (cx + r * .15, cy - r * .45), (cx - r * .2, cy - r * .4), (cx - r * .85, cy + r * .1),
               (cx - r, cy + r * .9), (cx - r * .45, cy + r * .35), (cx + r * .15, cy + r * .25), (cx + r * .15, cy + r * .65)], fill=c)
def play(d, cx, cy, r, c):
    d.rounded_rectangle((cx - r, cy - r * .72, cx + r, cy + r * .72), int(r * .3), fill=c)
    d.polygon([(cx - r * .3, cy - r * .38), (cx + r * .45, cy), (cx - r * .3, cy + r * .38)], fill=(229, 9, 20) if c == (255, 255, 255) else (255, 255, 255))
def bell(scale, ang):
    s = int(120 * SS * scale) or 1; im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); r = s / 2
    d.ellipse((r - r * .12, r * .08, r + r * .12, r * .3), fill=(250, 204, 21))
    d.pieslice((r * .35, r * .22, r * 1.65, r * 1.4), 180, 360, fill=(250, 204, 21)); d.rectangle((r * .35, r * .8, r * 1.65, r * 1.35), fill=(250, 204, 21))
    d.polygon([(r * .2, r * 1.5), (r * .35, r * 1.3), (r * 1.65, r * 1.3), (r * 1.8, r * 1.5)], fill=(250, 204, 21)); d.ellipse((r * .82, r * 1.5, r * 1.18, r * 1.82), fill=(250, 204, 21))
    return im.resize((s // SS or 1, s // SS or 1), Image.LANCZOS).rotate(ang, resample=Image.BICUBIC)
LIKE = pill('LIKE', thumb, (15, 23, 42, 235)); LIKE_ON = pill('LIKE', thumb, (37, 99, 235, 255))
SHARE = pill('SHARE', share, (15, 23, 42, 235))
SUB = pill('SUBSCRIBE', play, (229, 9, 20, 255)); SUBD = pill('SUBSCRIBED', play, (82, 82, 91, 255), (235, 235, 235))
def pop(t, t0, dur=.45):
    if t < t0: return 0
    x = min(1, (t - t0) / dur); return 1 + 2.70158 * (x - 1) ** 3 + 1.70158 * (x - 1) ** 2 if x < 1 else 1
def paste(fr, im, cx, cy, k, alpha=1):
    if k <= 0.01: return
    k = k * 1.05; w, h = max(1, int(im.width * k)), max(1, int(im.height * k)); s = im.resize((w, h), Image.BILINEAR)
    if alpha < 1: a = s.split()[3].point(lambda v: int(v * alpha)); s.putalpha(a)
    fr.alpha_composite(s, (int(cx - w / 2), int(cy - h / 2)))
def cursor(fr, x, y, press):
    d = ImageDraw.Draw(fr); sc = .85 if press else 1
    pts = [(0, 0), (0, 46), (12, 35), (21, 56), (30, 52), (21, 32), (37, 32)]
    d.polygon([(x + px * sc, y + py * sc) for px, py in pts], fill=(255, 255, 255), outline=(17, 17, 17))
    if press: d.ellipse((x - 26, y - 26, x + 26, y + 26), outline=(250, 204, 21), width=4)
O = '/tmp/e29b/cta_frames'; os.makedirs(O, exist_ok=True)
N = int(TOT * 30)
for n in range(N):
    t = n / 30; fr = Image.new('RGBA', (1920, 1080), (0, 0, 0, 0))
    out = max(0.0, min(1, (TOT - t) / .5))
    kl = pop(t, tl); paste(fr, LIKE_ON if t > tl + .9 else LIKE, 620, 920, kl, out)
    ks = pop(t, ts); paste(fr, SHARE, 1300, 920, ks, out)
    ksub = pop(t, tsub - .6, .5); click = tsub + .55
    paste(fr, SUBD if t > click else SUB, 960, 760, ksub * (1.0 if not (click - .08 < t < click + .12) else .93), out)
    if t > click:
        ang = 22 * math.sin((t - click) * 18) * math.exp(-(t - click) * 2.2)
        paste(fr, bell(1, ang), 960 + SUBD.width * .53 + 60, 760, pop(t, click, .35), out)
    if tsub - .2 < t < click + 1.2:
        fx = 1500 - (1500 - 1010) * min(1, max(0, (t - (tsub - .2)) / .7)); fy = 960 - (960 - 780) * min(1, max(0, (t - (tsub - .2)) / .7))
        cursor(fr, fx, fy, click - .08 < t < click + .15)
    fr.save(f'{O}/c{n:04d}.png', compress_level=1)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-i', f'{O}/c%04d.png', '-c:v', 'qtrle', '/tmp/e29b/cta.mov'], check=True)
print('cta', N)
