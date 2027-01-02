"""Gesture + walk layer on the sitcom rigs: anticipation, overshoot, voice-driven beats, weight shift, living listeners, planted-foot walk."""
import sys
_a=sys.argv;src=open('/home/claude/ep1/shots.py').read().split("if __name__=='__main__'")[0];exec(src)
from mathutils import Quaternion
LEG=['torso','foot_ik.L','foot_ik.R','hips']
def spring(u):
    if u<=0:return 0.
    if u>=1:return 1.
    if u<.20:return -.07*math.sin(math.pi*u/.20)          # wind-up against the move
    v=(u-.20)/.80;return 1-math.exp(-5.2*v)*math.cos(7.0*v)*(1-v) # fast hit, soft settle
def soft(u):return ease(u)
def qx(a,b,u):
    d=a.inverted()@b
    if d.w<0:d.negate()
    ax,an=d.to_axis_angle();return a@Quaternion(ax,an*u)
def keyed(keys,t):
    i=max([k for k in range(len(keys)) if keys[k][0]<=t] or [0]);a=keys[i]
    if i+1>=len(keys):return a[1],a[1],1
    b=keys[i+1];d=b[2] if len(b)>2 else .42   # every move takes d seconds and ENDS on its key time
    u=(t-(b[0]-d))/d;return a[1],b[1],u
PK=None
def peaks():
    global PK
    e=np.array(ENV);k=np.ones(9)/9;e=np.convolve(e,k,'same');PK=[i/100 for i in range(12,len(e)-12) if e[i]>.07 and e[i]==e[i-12:i+13].max()]
import numpy as np
peaks()
def beat(k,t):
    """sharp downward accent that lands on each loud syllable of this speaker"""
    v=0
    for p in PK:
        if abs(t-p)<.35 and any(a-.05<=p<b+.05 for a,b,_ in SEGS[k]):
            x=t-p;v+=(-.45*math.exp(-((x+.13)/.05)**2)+math.exp(-(max(0,x)/.16)**2)*(1 if x>-.04 else math.exp(-((x+.04)/.03)**2)))
    return max(-.6,min(1.2,v))
LAGS={'upper':0,'shoul':-.02,'chest':-.03,'forea':.045,'hand_':.10,'thumb':.12,'f_ind':.10,'f_mid':.115,'f_rin':.13,'f_pin':.145,'head':-.09,'neck':-.07,'torso':-.06,'hips':-.05}
def perform(k,t,body,face,blinks,energy=1.,beats='LR',sway=1.,glance=()):
    use(k)
    for b in BONES:
        A,B,u=keyed(body,t-LAGS.get(b[:5],0));A,B=CAPS[(k,A)][b],CAPS[(k,B)][b];w=spring(u) if b[:4] not in('head','neck') else soft(u)
        pb[b].matrix_basis=Matrix.LocRotScale(A[0].lerp(B[0],min(1,max(0,w))),qx(A[1],B[1],w),A[2].lerp(B[2],min(1,max(0,w))))
    for b in('foot_ik.L','foot_ik.R'):pb[b].matrix_basis=Matrix()
    ph=PHASE[k]
    # weight drifts from leg to leg, feet stay planted
    sh=math.sin(t*.95+ph)+.4*math.sin(t*1.7+2*ph);tb=pb['torso'];M0=tb.matrix_basis.copy();tb.matrix_basis=Matrix.Translation((.11*sway*sh,0,-.035*sway*abs(sh)))@M0;up()
    rot('hips',y=-2.2*sway*sh);rot('chest',x=1.1*math.sin(t*2.1+ph),y=1.8*sway*sh,z=1.6*math.sin(t*.8+ph))
    talk=any(a-.1<=t<b+.1 for a,b,_ in SEGS[k]);bt=beat(k,t)*energy if talk else 0
    for S_ in beats:
        q=1 if S_=='L' else -1;rot('upper_arm_fk.'+S_,x=-3.5*bt,z=-2*q*bt);rot('forearm_fk.'+S_,x=10*bt);rot('hand_fk.'+S_,x=9*beat(k,t-.05)*energy if talk else 0)
    gl=0
    for a,b,z in glance:gl+=z*ease((t-a)/.22)*(1-ease((t-b)/.25))
    rot('head',x=.9*math.sin(t*1.8+ph)+4.2*bt,y=1.6*math.sin(t*1.25+ph)+(2.2*math.sin(t*3.1) if talk else 0),z=gl+1.8*math.sin(t*.9+ph)+(3*math.sin(t*2.3+ph) if talk else 0))
    L=lips_(k,t);al=[q for q in pb['head'].keys() if isinstance(pb['head'][q],float)];v=mix(face,t,lambda a,b,u:{q:a.get(q,0)*(1-u)+b.get(q,0)*u for q in al});tk=min(1,L['jawOpen']*2+L['mouthPucker']+L['mouthPress'])
    for q in('mouthSmile','mouthFrown','mouthWide'):v[q]*=1-.5*tk
    v['jawOpen']*=1-tk;v['browUp']+=.28*max(0,bt)
    for q,z in L.items():v[q]+=z
    v['mouthPress']*=.45
    bl=max([0]+[min(1,1.35*max(0,1-abs(t-c)/(.085 if t<c else .13))) for c in blinks])
    for q in('eyeWide','squint'):v[q]*=1-bl
    v['blink']=max(v['blink'],bl)
    for q in al:pb['head'][q]=float(min(1,max(0,v[q])))
# ---- walk: feet locked to the floor in stance, hips bob, arms counter-swing
def walk(k,t,start,dirz,cycle=1.05,A=1.05,t0=0,t1=99,armR=None,slouch_=0,face={},blinks=()):
    use(k);sc=SC[k];tt=min(max(t,t0),t1)-t0;go=ease(min(1,(t-t0)/.25))*(1-ease((t-t1+.25)/.25)) if t<t1 else 0
    v=4*A/cycle*sc;f=Vector((math.sin(dirz),-math.cos(dirz),0));rig.location=Vector((start[0],start[1],0))+f*v*tt;rig.rotation_euler=(0,0,dirz);p=tt/cycle
    for b in BONES:pb[b].matrix_basis=Matrix.LocRotScale(*CAPS[(k,'walk')][b])
    for b in('foot_ik.L','foot_ik.R'):pb[b].matrix_basis=Matrix()
    bob=.10*math.cos(4*math.pi*p)*go;tb=pb['torso'];tb.matrix_basis=Matrix.Translation((.10*math.sin(2*math.pi*p)*go,0,-.20*go-.02+bob))@tb.matrix_basis;up()
    for S_,o in(('L',0.),('R',.5)):
        q=(p+o)%1
        if q<.5:y=-A+4*A*q;z=0;pit=(-16*(1-q/.08) if q<.08 else (26*((q-.36)/.14)**1.5 if q>.36 else 0))
        else:w=(q-.5)/.5;y=A-2*A*(w*w*(3-2*w));z=.62*math.sin(math.pi*w)**1.2;pit=26*(1-w/.35) if w<.35 else -16*((w-.35)/.65)
        b=pb['foot_ik.'+S_];M=b.bone.matrix_local.copy();R=Matrix.Rotation(math.radians(pit*go),4,'X');T=M.translation.copy();lift=max(0,math.sin(math.radians(pit)))*.55 if pit>0 else 0
        N=(R@M.to_3x3().to_4x4());N.translation=T+Vector((0,y*go,(z+lift)*go));b.matrix=N;up()
    s_=math.cos(2*math.pi*p)*go
    rot('hips',y=3.5*math.sin(2*math.pi*p)*go,z=5*s_);rot('chest',x=slouch_,z=-8*s_)
    for S_ in 'LR':
        if armR and S_=='R':continue
        q=1 if S_=='L' else -1;rot('upper_arm_fk.'+S_,x=q*26*s_);rot('forearm_fk.'+S_,x=-(8+9*q*s_)*go)
    rot('head',x=-slouch_*.6+1.5*math.cos(4*math.pi*p),z=3*s_)
    al=[q for q in pb['head'].keys() if isinstance(pb['head'][q],float)];bl=max([0]+[min(1,1.35*max(0,1-abs(t-c)/.11)) for c in blinks])
    for q in al:pb['head'][q]=float(max(face.get(q,0),bl if q=='blink' else 0))
# ---- gesture vocabulary for Raju's confession
def both(ua,fa,ha=None,**f):
    for S_ in 'LR':arm(S_,ua,fa,ha);fingers(S_,**(f or dict(all=.12)))
def G_scratch():R_shy()
def G_open():           # "dhinamum": both palms roll out
    P_idle();both((.26,-.28,-.93),(.42,-.80,.18),(.62,-.72,.10),all=.06,thumb=-.02);rot('head',y=8,x=-5);rot('chest',x=-4)
def G_press():          # "adhula thaan": right palm pushes an imaginary big button
    P_idle();arm('R',(.14,-.62,-.78),(-.10,-.95,.20),(-.10,-.80,.60));fingers('R',all=.02,thumb=.0);arm('L',(.30,-.10,-.95),(.14,-.35,-.9));fingers('L',all=.2);rot('chest',x=6,z=10);rot('head',x=4,z=-8)
def G_press0():         # cocked back before the push
    G_press();arm('R',(.30,-.05,-.95),(.02,-.72,.70),(.0,-.45,.90));rot('chest',x=-8,z=-8)
def G_cut():            # "nippaattuven": flat hand slices across
    P_idle();arm('L',(.42,-.35,-.84),(.55,-.80,.10),(.72,-.66,-.08),th=60);fingers('L',all=.03);arm('R',*DOWN);rot('chest',z=12);rot('head',y=-7,z=6)
def G_cut0():
    G_cut();arm('L',(.05,-.45,-.89),(-.62,-.70,.35),(-.80,-.50,.25),th=60);rot('chest',z=-20)
def G_thumb():          # "seekiram nikkum": proud thumb up, leaning in
    P_idle();arm('R',(.16,-.48,-.86),(.06,-.82,.56),(.0,-.90,.42));fingers('R',all=.64,thumb=-.10);arm('L',(.62,.16,-.77),(-.72,-.30,-.62),(-.8,-.2,-.5));rot('chest',x=5);rot('head',y=10,x=-3)
def W_base():P_idle()
def W_murugan():M_idle()
