import subprocess,json,glob,numpy as np,wave
exec(open('/home/claude/ep1/cap.py').read().split("if __name__")[0]);J=json.load(open('reel.json'));A=sorted(glob.glob('rl/*.png'));B=sorted(glob.glob('d/*.png'));sr=24000
n1=len(A)/24;v=np.load('voice.npy');tot=int((n1+len(B)/24)*sr);x=np.zeros(tot);seg=v[int(24*sr):int(28.95*sr)];i=int(n1*sr);x[i:i+len(seg)]=seg
rng=np.random.default_rng(2);r0=n1+4.9
def st(at,g):
    k=int(.11*sr);q=np.arange(k)/sr;s=(np.sin(2*np.pi*95*q)+.5*rng.normal(size=k))*np.exp(-q*45)*g;j=int(at*sr)
    if j+k<tot:x[j:j+k]+=s
for c,g,o in((1.25,.16,0),(1.0,.08,.1),(.95,.06,.2)):
    for h in np.arange(.0,3.5,c/2):st(r0+h+o,g)
x+=rng.normal(size=tot)*.0012;w=wave.open('reel.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((np.tanh(x)*32767).astype(np.int16).tobytes());w.close()
f=ImageFont.truetype(FONT,84)
p=subprocess.Popen('ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 24 -i - -i reel.wav -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart kai-action-test.mp4'.split(),stdin=subprocess.PIPE)
for k,fn in enumerate(A+B):
    im=Image.open(fn).convert('RGB').resize((W,H),Image.LANCZOS).convert('RGBA')
    if k<len(A):
        t=k/24;d=ImageDraw.Draw(im)
        for a,b,l in J['lab']:
            if a<=t<b:
                tw=d.textlength(l,font=f);d.rounded_rectangle([W/2-tw/2-40,1610,W/2+tw/2+40,1750],22,fill=(18,30,52,255));d.text((W/2,1680),l,font=f,fill=Y,anchor='mm')
    else:im=Image.alpha_composite(im,ov(24+(k-len(A))/24)) if (k-len(A))/24<4.9 else im
    p.stdin.write(im.convert('RGB').tobytes())
p.stdin.close();p.wait()
