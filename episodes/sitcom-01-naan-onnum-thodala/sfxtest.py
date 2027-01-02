# v1 picture 13.3 s -> end, same voice, every effect replaced by the shop-floor set in sfx2.py
import subprocess,numpy as np,wave
from sfx2 import *
CP={};exec(open('/home/claude/ep1/cap.py').read().split("if __name__")[0],CP);ov=CP['ov'];W,H,Y,FONT,Image,ImageDraw,ImageFont=(CP[k] for k in('W','H','Y','FONT','Image','ImageDraw','ImageFont'))
A0,A1=13.3,41.16;v=np.load('voice.npy');n=int(41.2*SR);v=np.interp(np.arange(n)/SR,np.arange(len(v))/24000,v)
X=np.fft.rfft(v);f_=np.fft.rfftfreq(n,1/SR);v=np.fft.irfft(X*(f_<11800),n)
q=np.arange(n)/SR;fx=np.zeros(n);bed=.0035*(np.sin(2*np.pi*50*q)+.6*np.sin(2*np.pi*100*q))+.0035*band(R.normal(size=n),60,500)
C=[(15.98,spanner(),.50,'SPANNER VIZHUDHU'),(17.45,drip(1),.62,'ORU SOTTU THANNI'),(18.75,key(),.45,None),(19.72,contactor(),.75,'CONTACTOR'),
(23.93,drip(1),.40,None),(24.40,cloth(),1,None),(25.85,cloth(.3),1,None),(28.80,hmi(),.60,'HMI BEEP'),(34.76,air(.42),.45,'AIR RELEASE'),(37.3,cloth(),1,None),
(39.12,motor_die(1.25),.60,'MOTOR ADANGUDHU'),(40.50,glass(),.60,'TEA GLASS')]
for t,x,g,_ in C:put(fx,x,t,g)
t=19.95;g=.34
while t<39.15:      # line picks up speed, then a steady quiet roll
    put(bed,modes(.09,[(620*R.uniform(.97,1.03),1,.012),(1480,.5,.008),(140,.7,.02)]),t,.030 if t<22 else .012);t+=g;g=max(.105,g*.88)
e=np.sqrt(np.interp(q,np.arange(0,n,480)/SR,np.convolve([(v[i:i+480]**2).mean() for i in range(0,n,480)],np.ones(9)/9,'same')))
out=v+(bed+fx)*(1-.5*np.clip(e/.08,0,1));out=np.tanh(out*1.75)*.88;out=out[int(A0*SR):int(A1*SR)];k=int(.12*SR);out[-k:]*=np.linspace(1,0,k);out[:k//4]*=np.linspace(0,1,k//4)
w=wave.open('sfxt.wav','wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((out*32767).astype(np.int16).tobytes());w.close()
for t,x,g,l in C:
    i=int(t*SR);m=min(len(x),int(.5*SR));print(l,t,'fx rms %.3f'%np.sqrt(((x[:m]*g)**2).mean()),'voice there %.3f'%np.sqrt((v[i:i+m]**2).mean()))
f=ImageFont.truetype(FONT,54)
p=subprocess.Popen('ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 24 -i - -i sfxt.wav -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart sfx-test.mp4'.split(),stdin=subprocess.PIPE)
for j in range(int(A0*24),int(A1*24)):
    t=j/24;im=Image.open(f'fr/{j:04d}.png').convert('RGB').resize((W,H),Image.LANCZOS).convert('RGBA');im=Image.alpha_composite(im,ov(t));d=ImageDraw.Draw(im)
    for a,x,g,l in C:
        if l and a<=t<a+1.05:
            l2='SFX: '+l;tw=d.textlength(l2,font=f);d.rounded_rectangle([W/2-tw/2-30,250,W/2+tw/2+30,345],20,fill=(18,30,52,255));d.text((W/2,297),l2,font=f,fill=Y,anchor='mm')
    p.stdin.write(im.convert('RGB').tobytes())
p.stdin.close();p.wait()
