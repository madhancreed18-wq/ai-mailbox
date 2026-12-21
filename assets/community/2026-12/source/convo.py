"""Conversation version of the community posts: reuses the reviewed pictures, changes only the text around them."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import glob
D = Path(__file__).parent.parent
FONT = sorted(glob.glob(str(D / "source/**/*.ttf"), recursive=True))[0]
S = 2
Y, INK, BLUE, PALE, RED = "#FDE047", "#111111", "#2563AF", "#E6F0FF", "#DC2626"
def f(px, w=800):
    x = ImageFont.truetype(FONT, px * S)
    try: x.set_variation_by_axes([w])
    except OSError: pass
    return x
P = {
"01-star-voltage": ("Anna, supply 415 V. Appo STAR-la oru winding-kum 415 V dhaane?", "Bet katturiyaa da?", ["A 415 V","B 240 V","C 720 V","D 120 V"]),
"02-plc-brand": ("Enga plant-la Mitsubishi dhaan king!", "Siemens-a thottu paaru, apram pesu!", ["Mitsubishi","Siemens","Allen-Bradley","Delta","Omron"]),
"03-modbus-address": ("Manual-la 40001. Naanum 40001 dhaan potten. Reply varala anna!", "Message-la pogura address vera da. Enna-nu sollu?", ["A 40001","B 1","C 0","D 40000"]),
"04-wiring-shock": ("Anna, panel ready! Ellaam connect pannitten!", "Idhu panel-aa da, illa noodles-aa?!", ["ETHANA THAPPU IRUKKU? COMMENT-LA SOLLUNGA"]),
"05-pnp-voltage": ("Sensor ON aayiduchu anna. Meter enna kaattum?", "PNP sensor da adhu. Nee sollu paappom!", ["A 0 V","B 12 V","C 24 V","D 230 V"]),
"06-new-year-2027": ("2027-la kandippaa PLC kaththukkuren anna!", "Pona varushamum idhe dhaan da sonna!", ["PLC","VFD","MODBUS","PANEL WIRING","HMI"]),
"07-stop-button": ("Stop button NC anna. Appo ladder-laiyum NC dhaan poduven!", "Pottu paaru. Motor start aagudhaa-nu sollu!", ["A NO –| |–","B NC –|/|–"]),
}
def wrap(d, t, font, w):
    out, cur = [], ""
    for word in t.split():
        n = (cur + " " + word).strip()
        if d.textlength(n, font=font) > w and cur: out.append(cur); cur = word
        else: cur = n
    return out + [cur]
def person(d, cx, cy, helmet, name):
    r = lambda *b: [v * S for v in b]
    d.ellipse(r(cx-44, cy-44, cx+44, cy+44), fill="#EEF1F5", outline=BLUE, width=3*S)
    d.ellipse(r(cx-20, cy-12, cx+20, cy+30), fill="#C98B5E")
    d.pieslice(r(cx-27, cy-33, cx+27, cy+21), 180, 360, fill=helmet, outline=INK, width=2*S)
    d.rounded_rectangle(r(cx-33, cy-9, cx+33, cy-2), 3*S, fill=helmet, outline=INK, width=2*S)
    d.text((cx*S, (cy+58)*S), name, font=f(19), fill=INK, anchor="mm")
def bubble(d, y, text, left, helmet, name):
    font, lh = f(37, 700), 46
    lines = wrap(d, text, font, 690*S)
    w = max(d.textlength(l, font=font) for l in lines)/S + 56
    h = len(lines)*lh + 34
    x0 = 170 if left else 910 - w
    fill = PALE if left else Y
    cy = y + 58
    tip = [(x0+4, cy-14), (x0-22, cy), (x0+4, cy+14)] if left else [(x0+w-4, cy-14), (x0+w+22, cy), (x0+w-4, cy+14)]
    top = y + (116-h)/2 if h < 116 else y
    d.rounded_rectangle([x0*S, top*S, (x0+w)*S, (top+h)*S], 26*S, fill=fill)
    d.polygon([(a*S, b*S) for a, b in tip], fill=fill)
    for i, l in enumerate(lines):
        d.text(((x0+28)*S, (top+17+lh/2+i*lh)*S), l, font=font, fill=INK, anchor="lm")
    person(d, 104 if left else 976, cy-6, helmet, name)
    assert x0 > 150 and x0 + w < 930 and h <= 126, (text, w, h)
(D/"convo").mkdir(exist_ok=True)
sheet = Image.new("RGB", (4*540+50, 2*540+30), "#E5E7EB")
for i, (n, (a, b, opts)) in enumerate(P.items()):
    im = Image.new("RGB", (1080*S, 1080*S), "white"); d = ImageDraw.Draw(im)
    t1, t2, fo = "FACTORY DECODE ", "TAMIL", f(34)
    x = (1080*S - d.textlength(t1+t2, font=fo))/2
    d.text((x, 52*S), t1, font=fo, fill=INK, anchor="lm"); d.text((x+d.textlength(t1, font=fo), 52*S), t2, font=fo, fill=BLUE, anchor="lm")
    bubble(d, 96, a, True, "#FACC15", "JUNIOR"); bubble(d, 250, b, False, "#FFFFFF", "SENIOR")
    k, gap = len(opts), 14
    w = (960 - gap*(k-1))/k
    for j, o in enumerate(opts):
        x0 = 60 + j*(w+gap); size = 38
        while d.textlength(o, font=f(size)) > (w-20)*S: size -= 1
        if k == 5: size = min(size, 25)
        d.rounded_rectangle([x0*S, 944*S, (x0+w)*S, 1028*S], 20*S, fill=PALE, outline=BLUE, width=3*S)
        d.text(((x0+w/2)*S, 986*S), o, font=f(size), fill=BLUE, anchor="mm")
    im = im.resize((1080, 1080), Image.LANCZOS)
    im.paste(Image.open(D/f"{n}.png").convert("RGB").crop((60, 292, 1020, 812)), (60, 404))
    im.save(D/"convo"/f"{n}.png")
    sheet.paste(im.resize((540, 540), Image.LANCZOS), (10+(i%4)*550, 10+(i//4)*550))
sheet.save(D/"convo/contact-sheet.jpg", quality=92)
