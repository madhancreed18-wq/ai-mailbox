from PIL import Image,ImageDraw,ImageFont
import glob,os
FONT='/home/claude/ai-mailbox/assets/community/2026-12/source/Montserrat-ExtraBold.ttf'
W,H=1080,1920
caps=[(0.2,3.2,'KARTHIK · JUNIOR',(46,125,210),[('Overload trip dhaan anna. ',None),('Reset',(255,214,0)),(' amukkitten!',None)]),
      (3.5,6.8,'MURUGAN ANNA · SENIOR',(32,60,110),[('Yen',(255,214,0)),(' trip aachu-nu paathiyaa?',None)]),
      (7.1,10.0,'KARTHIK · JUNIOR',(46,125,210),[('Adhu... ',None),('trip',(255,214,0)),(' aachu... reset panninen?!',None)])]
f1=ImageFont.truetype(FONT,52);f2=ImageFont.truetype(FONT,30);fh=ImageFont.truetype(FONT,28)
def wrap(parts,maxw,d):
    words=[];[words.extend([(w,c) for w in t.split(' ') if w]) for t,c in parts]
    lines=[[]];
    for w,c in words:
        test=' '.join(x for x,_ in lines[-1]+[(w,c)])
        if d.textlength(test,font=f1)>maxw and lines[-1]: lines.append([])
        lines[-1].append((w,c))
    return lines
def overlay(t):
    im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im)
    d.text((W-40,H-60),'Factory Decode Tamil',font=fh,fill=(255,255,255,220),anchor='rd',stroke_width=2,stroke_fill=(0,0,0,160))
    for a,b,tag,col,parts in caps:
        if a<=t<b:
            lines=wrap(parts,860,d);lh=66;bh=len(lines)*lh+36;y0=1440
            bw=max(d.textlength(' '.join(w for w,_ in l),font=f1) for l in lines)+64;x0=(W-bw)//2
            tw=d.textlength(tag,font=f2)+36
            d.rectangle([x0,y0-52,x0+tw,y0],fill=col+(255,));d.text((x0+18,y0-26),tag,font=f2,fill='white',anchor='lm')
            d.rectangle([x0,y0,x0+bw,y0+bh],fill=(18,30,52,235),outline=(255,255,255,255),width=4)
            y=y0+18
            for l in lines:
                lw=d.textlength(' '.join(w for w,_ in l),font=f1);x=(W-lw)/2
                for w,c in l:
                    d.text((x,y),w,font=f1,fill=c or (255,255,255));x+=d.textlength(w+' ',font=f1)
                y+=lh
    return im
os.makedirs('/tmp/vid/o',exist_ok=True)
for p in sorted(glob.glob('/tmp/vid/f/*.jpg')):
    n=int(os.path.basename(p)[:4]);t=(n-1)/24
    fr=Image.open(p).convert('RGB').resize((W,H),Image.LANCZOS).convert('RGBA')
    Image.alpha_composite(fr,overlay(t)).convert('RGB').save('/tmp/vid/o/%04d.jpg'%n,quality=93)
print('ok')
