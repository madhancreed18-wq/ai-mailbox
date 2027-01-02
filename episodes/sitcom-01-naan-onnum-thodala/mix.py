import numpy as np,wave
sr=24000;T=41.2;n=int(T*sr);v=np.load('voice.npy')[:n];rng=np.random.default_rng(1);t=np.arange(n)/sr
def lp(x,f):
    X=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/sr);return np.fft.irfft(X/(1+(q/f)**4),len(x))
def bp(x,a,b):return lp(x,b)-lp(x,a)
hum=.5*np.sin(2*np.pi*50*t)+.35*np.sin(2*np.pi*100*t+.4)+.15*np.sin(2*np.pi*150*t);amb=.0045*hum+.05*lp(rng.normal(size=n),300)*.35
RUN=19.75;up=1-np.exp(-np.maximum(0,t-RUN)*2.2)
ph=2*np.pi*np.cumsum(118*up)/sr;mot=(.5*np.sin(ph)+.3*np.sin(2*ph+.3)+.2*np.sin(3.02*ph))*up
roll=bp(rng.normal(size=n),250,900)*up*(1+.35*np.sin(2*np.pi*5.2*t));fx=amb+.020*mot+.030*roll
def add(x,at,g=1):
    i=int(at*sr);m=min(len(x),n-i);fx[i:i+m]+=x[:m]*g
def click(f=1800,d=.05,b=.6):
    k=int(d*sr);q=np.arange(k)/sr;return np.exp(-q*90)*(rng.normal(size=k)*.5+np.sin(2*np.pi*f*q))*b
# beacon buzzer, quiet, before the restart (stops under the talking shots)
for a in np.arange(.0,5.0,.9):
    k=int(.28*sr);q=np.arange(k)/sr;add(np.sin(2*np.pi*640*q)*np.minimum(1,np.minimum(q*80,(.28-q)*80)),a+.05,.014)
for c in(18.35,18.55):add(click(900,.03,.3),c,.25)
pop=click(420,.09,1);add(pop,18.75,.55);add(click(2400,.03,.5),18.77,.35)
add(click(700,.05,.8),19.72,.45);add(click(1500,.03,.5),19.78,.3)
k=int(.5*sr);q=np.arange(k)/sr;add(np.sin(2*np.pi*(180-60*q)*q)*np.exp(-q*7),19.80,.14) # contactor thud
# dry comic hits: two low pizzicato-like plucks under reveals
def pl(f,d=.6):k=int(d*sr);q=np.arange(k)/sr;return sum(np.sin(2*np.pi*f*h*q)/h*np.exp(-q*(6+3*h)) for h in range(1,5))
for a,f in((20.25,196),(20.50,147),(39.35,147),(39.62,139),(39.89,98)):add(pl(f),a,.085)
env=np.sqrt(lp(v**2,6).clip(0));duck=1-.55*np.clip(env/.08,0,1);out=v+fx*duck
out=np.tanh(out*1.25)*.86;out[-int(.15*sr):]*=np.linspace(1,0,int(.15*sr))
w=wave.open('mix.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((out*32767).astype(np.int16).tobytes());w.close();print('peak',abs(out).max())
