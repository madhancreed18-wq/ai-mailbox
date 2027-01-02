from PIL import Image,ImageDraw,ImageFont
import glob,os,sys
FONT='/home/claude/ai-mailbox/assets/community/2026-12/source/Montserrat-ExtraBold.ttf';W,H=1080,1920
Y=(255,214,0);N=dict(R=('RAJU · OPERATOR',(214,92,20)),M=('MURUGAN ANNA · MAINTENANCE',(28,62,120)),K=('KARTHIK · INTERN',(46,125,210)),S=('SELVI · SUPERVISOR',(140,24,62)))
C=[(.2,3.0,'R','Hello anna! *PLC* poiduchu anna!'),(3.15,5.05,'R','Udane vaanga!'),(5.8,7.5,'M','Edhaavadhu *thottiyaa?*'),(7.7,9.65,'R','Ayyo, naan *onnum thodala* anna!'),(9.9,11.72,'K','Program full-aa check panniten madam'),(11.75,13.2,'K','*CPU* thaan pochu!'),(13.4,14.9,'S','Pudhu PLC *order* potten'),(14.92,16.05,'S','*Moonu naal* aagum!'),(21.9,24.0,'M','Idha *yaaru* azhuthunadhu?'),(24.3,25.7,'R','Adhu vandhu...'),(25.75,27.95,'R','*Dhinamum* adhula thaan anna nippaattuven'),(27.97,28.85,'R','Seekiram nikkum!'),(29.95,31.6,'M','Adhu *aabathukku*'),(31.65,34.85,'M','Nippaatta *Stop button* irukku'),(35.05,36.95,'S','*Downtime reason* enna podradhu?'),(37.2,39.15,'R','*Maintenance problem-nu* podunga madam')]
f1=ImageFont.truetype(FONT,56);f2=ImageFont.truetype(FONT,30);fh=ImageFont.truetype(FONT,28);ft=ImageFont.truetype(FONT,64)
def parts(t):
    o=[];on=False
    for i,s in enumerate(t.split('*')):o+=[(w,Y if i%2 else None) for w in s.split(' ') if w]
    return o
def ov(t):
    im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im);d.text((40,60),'Factory Decode Tamil',font=fh,fill=(255,255,255,225),stroke_width=2,stroke_fill=(0,0,0,150))
    if .0<=t<2.6:
        a=int(255*min(1,t/.15+.4,(2.6-t)/.3));d.rounded_rectangle([40,110,40+350,110+92],14,fill=(18,30,52,int(a*.92)));d.text((215,156),'2:10 AM',font=ft,fill=(255,214,0,a),anchor='mm')
    for a,b,w,tx in C:
        if a<=t<b:
            ws=parts(tx);L=[[]]
            for q in ws:
                if d.textlength(' '.join(x for x,_ in L[-1]+[q]),font=f1)>800 and L[-1]:L.append([])
                L[-1].append(q)
            lh=70;bh=len(L)*lh+36;y0=1430;tag,col=N[w];bw=max([d.textlength(' '.join(x for x,_ in l),font=f1) for l in L])+64;tw=d.textlength(tag,font=f2)+36;bw=max(bw,tw+20);x0=(W-bw)//2
            d.rectangle([x0,y0-52,x0+tw,y0],fill=col+(255,));d.text((x0+18,y0-26),tag,font=f2,fill='white',anchor='lm');d.rectangle([x0,y0,x0+bw,y0+bh],fill=(18,30,52,235),outline=(255,255,255,255),width=4);y=y0+18
            for l in L:
                x=(W-d.textlength(' '.join(q for q,_ in l),font=f1))/2
                for q,c in l:d.text((x,y),q,font=f1,fill=c or (255,255,255));x+=d.textlength(q+' ',font=f1)
                y+=lh
    return im
if __name__=='__main__':
    import subprocess
    p=subprocess.Popen('ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 24 -i - -i mix.wav -af loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000 -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart naan-onnum-thodala.mp4'.split(),stdin=subprocess.PIPE)
    for i,f in enumerate(sorted(glob.glob('fr/*.png'))):
        fr=Image.open(f).convert('RGB').resize((W,H),Image.LANCZOS).convert('RGBA');p.stdin.write(Image.alpha_composite(fr,ov(i/24)).convert('RGB').tobytes())
    p.stdin.close();p.wait()
