"""Factory-made comedy sounds: every cue comes from an object that exists on the shop floor. 48 kHz."""
import numpy as np
SR=48000;R=np.random.default_rng(7)
def tt(d):return np.arange(int(d*SR))/SR
def nz(d):return R.normal(size=int(d*SR))
def band(x,a,b):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR)+1e-9;return np.fft.irfft(X/(1+(a/f)**4)/(1+(f/b)**4),len(x))
def modes(d,M):
    q=tt(d);return sum(a*np.sin(2*np.pi*f*q+p)*np.exp(-q/c) for (f,a,c),p in zip(M,R.uniform(0,6,len(M))))*np.minimum(1,q*3000)
def put(y,x,at,g=1):
    i=int(at*SR);n=min(len(x),len(y)-i)
    if n>0:y[i:i+n]+=x[:n]*g
def hall(x,wet=.25,rt=.9,lo=250,hi=4200):   # empty factory shed
    q=tt(rt*1.4);ir=band(R.normal(size=len(q))*np.exp(-q*6.9/rt)*np.minimum(1,q*60),lo,hi);ir/=np.sqrt((ir**2).sum())
    n=len(x)+len(ir);w=np.fft.irfft(np.fft.rfft(x,n)*np.fft.rfft(ir,n),n);y=w*wet;y[:len(x)]+=x;return y
def nrm(x,p=.8):
    x=x*p/np.abs(x).max();k=int(.02*SR);x[-k:]*=np.linspace(1,0,k);return x
def relay(f=3100):return modes(.06,[(f,1,.004),(f*1.63,.7,.003),(f*.47,.8,.006)])+.5*band(nz(.06),1500,9000)*np.exp(-tt(.06)*400)
def contactor():
    y=np.zeros(int(1.1*SR));put(y,relay(1500),0,.5);put(y,modes(.5,[(74,1.5,.07),(128,1,.05),(311,.6,.06),(547,.8,.05),(1210,.7,.03),(2150,.35,.015)]),.028)
    put(y,modes(.9,[(203,.25,.25),(418,.18,.2),(691,.1,.16)]),.03);put(y,relay(1900),.062,.35);return nrm(hall(y,.3,1.1))
def air(d=.75,tail=True):      # solenoid valve exhaust
    q=tt(d);e=np.minimum(1,q*250)*(.25+.75*np.exp(-q*5))*np.clip((d-q)*14,0,1);y=band(nz(d),1800,11000)*e+.25*band(nz(d),500,1500)*e
    z=np.zeros(len(y)+int(.15*SR));put(z,y,0);put(z,relay(2200),0,.5)
    if tail:put(z,relay(1700),d-.03,.6)
    return nrm(hall(z,.15,.6),.6)
def spanner():                 # dropped spanner: hit, bounces, rattle to rest
    y=np.zeros(int(1.9*SR));t=0;gap=.27;g=1
    while gap>.018:
        k=R.uniform(.985,1.015);put(y,modes(.7,[(1180*k,1,.16),(2740*k,.8,.11),(4390*k,.55,.07),(6150*k,.3,.05),(190,.6,.02)]),t,g);t+=gap;gap*=.70;g*=.74
    return nrm(hall(y,.35,1.2))
def drip(n=1):                 # one drop in a silent shed
    y=np.zeros(int((.5+.9*n)*SR))
    for i in range(n):
        q=tt(.11);f=900+1900*(q/.11)**1.6;put(y,np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-q*38)*np.minimum(1,q*900),.02+i*.9,1-.25*i)
    return nrm(hall(y,.6,1.6,500,6000),.5)
def motor_die(d=1.7):          # motor coasting down = sad trombone
    q=tt(d);u=np.clip(1-q/d,0,1)**1.3;f=40+210*u;ph=2*np.pi*np.cumsum(f)/SR;bl=1+.35*np.sin(ph/7)
    y=(np.sin(ph)+.5*np.sin(2*ph)+.45*np.sin(3*ph)+.4*np.sin(5*ph)+.3*np.sin(7*ph)+.2*np.sin(9*ph))*bl*(.25+.75*u)+.35*band(nz(d),300,1600)*u
    y*=np.minimum(1,q*25)*np.clip((d-q)*12,0,1);z=np.zeros(len(y)+int(.3*SR));put(z,y,0,.5);put(z,modes(.25,[(88,1,.05),(240,.5,.04)]),d-.02,.5);return nrm(hall(z,.2,.9),.65)
def glass():                   # tea glass set down on a steel table
    y=np.zeros(int(1.0*SR));M=[(2310,1,.14),(4870,.6,.09),(7420,.3,.05),(310,.5,.03),(655,.3,.05)];put(y,modes(.8,M),0);put(y,modes(.5,M),.085,.33);put(y,modes(.3,M),.13,.14);return nrm(hall(y,.2,.7),.6)
def hmi():                     # touch panel key beep, dry and proud
    y=np.zeros(int(.45*SR))
    for a,f in((0,1760),(.12,2349)):
        q=tt(.085);put(y,np.sign(np.sin(2*np.pi*f*q))*.3*np.minimum(1,np.minimum(q,.085-q)*400),a)
    return nrm(hall(band(y,700,6000),.12,.5),.35)
def rollers(d=2.2,stop=True):  # conveyor roller ticks that slow to nothing: tension, then silence
    y=np.zeros(int((d+.6)*SR));t=0;g=.085
    while t<d:
        put(y,modes(.09,[(620*R.uniform(.97,1.03),1,.012),(1480,.5,.008),(2900,.25,.005),(140,.7,.02)]),t,.5+.5*R.random()*.5);t+=g;g*=1.135 if stop else 1
    return nrm(hall(y,.18,.7),.5)
def cloth(d=.26,g=.16):        # sleeve rustle for hand moves (not a whoosh)
    q=tt(d);e=np.sin(np.pi*np.clip(q/d,0,1))**1.5*(.55+.45*np.abs(band(nz(d),12,45))/.05).clip(0,1.6);return nrm(band(nz(d),900,5200)*e,g)
def pat(g=.3):return nrm(modes(.12,[(170,1,.018),(390,.5,.012)])+.35*band(nz(.12),500,3500)*np.exp(-tt(.12)*120),g)
def box(g=.45):return nrm(hall(modes(.3,[(118,1,.045),(236,.7,.03),(415,.35,.02)])+.4*band(nz(.3),300,2200)*np.exp(-tt(.3)*45),.12,.5),g)
def boot(g=.3):return nrm(modes(.16,[(82,1,.03),(150,.5,.02)])+.3*band(nz(.16),700,4200)*np.exp(-tt(.16)*55),g*R.uniform(.8,1.1))
def key():return nrm(relay(2500)+np.r_[np.zeros(int(.01*SR)),relay(1400)[:-int(.01*SR)]],.4)
def snap():return nrm(modes(.05,[(1900,1,.006),(3300,.6,.004)])+.5*band(nz(.05),1200,7000)*np.exp(-tt(.05)*300),.3)
