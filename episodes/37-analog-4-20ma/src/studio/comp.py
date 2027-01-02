import json,math,sys,os,functools,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,'/tmp/b37');import screens as S
W,H,RW,RH=1920,1080,2304,1296
T,O,G,Y,R,B,PU,WH=(20,184,166),(249,115,22),(34,197,94),(250,204,21),(239,68,68),(59,130,246),(168,85,247),(255,255,255)
ease=lambda x:0 if x<=0 else 1 if x>=1 else x*x*(3-2*x)
LF='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
@functools.lru_cache(400)
def pill(t,c,fz,cap=False):
    f=ImageFont.truetype(LF,fz*2);w=f.getlength(t);pw,ph=int(w+fz*2.0),int(fz*3.3);im=Image.new('RGBA',(pw+8,ph+8),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((4,4,pw+3,ph+3),fz*.6,fill=(15,23,42,238),outline=(*c,255),width=max(5,fz//6));d.text((pw/2+4,ph/2+4),t,font=f,fill=(255,255,255,255),anchor='mm');im=im.resize((im.width//2,im.height//2),Image.LANCZOS);return np.asarray(im).astype(np.float32)
@functools.lru_cache(90)
def plate(n):
    return cv2.imread(f'/tmp/b37/pl/{n}.png')[:,:,::-1],json.load(open(f'/tmp/b37/pl/{n}.json'))
@functools.lru_cache(200)
def mask(n,q):return cv2.GaussianBlur(cv2.resize(cv2.imread(f'/tmp/b37/pl/{n}_{q}.png',0),(800,448),interpolation=cv2.INTER_CUBIC),(0,0),1.5)
@functools.lru_cache(260)
def tex(fn,*a):
    im=np.asarray(getattr(S,fn)(*a).convert('RGB'));return im
ENV={}
def paste(img,sp,cx,cy,sc=1.,op=1.):
    if abs(sc-1)>.01:sp=cv2.resize(sp,(max(1,int(sp.shape[1]*sc)),max(1,int(sp.shape[0]*sc))),interpolation=cv2.INTER_AREA)
    h,w=sp.shape[:2];x,y=int(round(cx-w/2)),int(round(cy-h/2));x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0:return
    s=sp[y0-y:y1-y,x0-x:x1-x];a=s[:,:,3:]/255*op;img[y0:y1,x0:x1]=(img[y0:y1,x0:x1]*(1-a)+s[:,:,:3]*a)
class F:
    def __init__(s,n,M):
        s.n=n;s.p,s.j=plate(n);s.M=M;s.k=M[0,0]
        if 'mon1' in s.j['quad']:q=s.j['quad']['mon1'];s.j['anch']['m1']=((q[0][0]+q[1][0])/2,(q[0][1]+q[1][1])/2,1)
    def A(s,n):
        if n in s.j['anch']:return s.P(s.j['anch'][n])
        c,i={'p24r':('w1',0),'tpr':('w1',-1),'apr':('w2',-1),'p0r':('w3',-1),'lpr':('w1',0),'txm':('w1',-1)}[n];a=s.j['cur'][c][i]
        if n=='txm':b=s.j['cur']['w2'][0];a=((a[0]+b[0])/2,(a[1]+b[1])/2)
        return s.P(a)
    def P(s,q):return s.k*q[0]+s.M[0,2],s.k*q[1]+s.M[1,2]
def screens(img,fr,scr,t):
    for q,fn in scr.items():
        if q not in fr.j['quad']:continue
        a=fn(t)
        if a is None:continue
        tx=tex(*a);h,w=tx.shape[:2];Q=np.float32([fr.P(c) for c in fr.j['quad'][q]]);x0,y0=np.floor(Q.min(0)).astype(int);x1,y1=np.ceil(Q.max(0)).astype(int);x0,y0,x1,y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
        if x1-x0<4 or y1-y0<4:continue
        ss=max(1,int(w/max(1,np.linalg.norm(Q[1]-Q[0]))+.3))
        if ss>1:tx=cv2.resize(tx,(w//ss,h//ss),interpolation=cv2.INTER_AREA);h,w=tx.shape[:2]
        m=cv2.resize(mask(fr.n,q),(w,h));Mx=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),Q-np.float32([x0,y0]))
        o=cv2.warpPerspective(tx,Mx,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR);al=cv2.warpPerspective(m,Mx,(x1-x0,y1-y0))[:,:,None]/255.;r=img[y0:y1,x0:x1];img[y0:y1,x0:x1]=r*(1-al)+(o*.90+6)*al
def path(fr,c):
    P=fr.j['cur'][c];a=np.array([(*fr.P(p),p[2],p[3]*fr.k) for p in P]);d=np.r_[0,np.cumsum(np.hypot(np.diff(a[:,0]),np.diff(a[:,1])))];return a,d
def pulse(L,fr,c,u,ln,col,txt=None,img=None):
    if c not in fr.j['cur']:return
    a,d=path(fr,c);N=d[-1];e=u*(N+ln);s=e-ln
    for i in range(len(a)-1):
        if d[i+1]<s or d[i]>e or not(a[i,2] and a[i+1,2]):continue
        f0=max(0,(s-d[i])/max(1e-6,d[i+1]-d[i]));f1=min(1,(e-d[i])/max(1e-6,d[i+1]-d[i]))
        p=a[i,:2]+(a[i+1,:2]-a[i,:2])*f0;q=a[i,:2]+(a[i+1,:2]-a[i,:2])*f1;w=max(5,a[i,3]*2.5)
        L.append((p,q,w,col))
    i=int(np.clip(np.searchsorted(d,e),0,len(a)-1))
    return (a[i,0],a[i,1],a[i,2])
def drawL(img,L):
    if not L:return
    g=np.zeros((H//2,W//2,3),np.float32);m=np.zeros((H,W),np.float32);c3=np.zeros((H,W,3),np.float32)
    for p,q,w,c in L:
        A=tuple(int(v*8) for v in p);B_=tuple(int(v*8) for v in q);cv2.line(m,A,B_,1.,int(round(w)),cv2.LINE_AA,3);cv2.line(c3,A,B_,tuple(map(float,c)),int(round(w))+4,cv2.LINE_8,3)
        cv2.line(g,tuple(v//2 for v in A),tuple(v//2 for v in B_),tuple(float(v) for v in c),int(round(w*.9))+2,cv2.LINE_8,3)
    m=m[:,:,None];core=cv2.GaussianBlur(m,(0,0),1.2)[:,:,None];hl=cv2.erode(m,np.ones((3,3)),iterations=1)[:,:,None]
    gb=cv2.resize(cv2.GaussianBlur(g,(0,0),9),(W,H));ga=np.clip(gb.max(2,keepdims=True)/255,0,1)*.62;n=gb/np.maximum(gb.max(2,keepdims=True),1e-3)*255
    img[:]=img*(1-ga)+n*ga;c3=np.where(c3.sum(2,keepdims=True)>0,c3,img);img[:]=img*(1-core)+(c3*.82+255*.18)*core
    img[:]=img*(1-hl*.35)+255*hl*.35
def _tex():
    rg=np.random.RandomState(7);L=[]
    for k in range(6):
        n=np.zeros((192,192),np.float32)
        for o,w in((6,1.),(12,.6),(24,.35),(48,.18)):n+=w*cv2.resize(rg.rand(o,o).astype(np.float32),(192,192),interpolation=cv2.INTER_CUBIC)
        n=(n-n.min())/(n.max()-n.min());y,x=np.mgrid[0:192,0:192];d=np.hypot(x-96,y-96)/96;a=np.clip(1-d,0,1)**.9*np.clip(n*1.7-.25,0,1);sh=cv2.GaussianBlur(n,(0,0),6);c=np.clip(252-(1-sh)*74-(y/192)*26,120,255)
        L.append(np.dstack([c,c+1,c+4,np.clip(a*255,0,255)]).astype(np.float32))
    return L
PUFF=_tex()
def steam(img,fr,t,a,b,g):
    if 'svo' not in fr.j['anch']:return
    x0,y0=fr.P(fr.j['anch']['svo']);k=fr.k
    sc_=abs(fr.j['anch']['sv'][1]-fr.j['anch']['svo'][1])*k*1.0+1;rate=34;n0=int(max(a,t-1.9)*rate);n1=int(min(t,b)*rate)
    for n in range(n0,n1+1):
        bt=n/rate
        if bt<a or bt>b:continue
        u=(t-bt)/1.8
        if not 0<=u<1:continue
        q=(n*.6180339)%1;w=(n*.7548776)%1;v=1-(1-u)**2.1
        x=x0+(q-.5)*sc_*(.25+2.6*v)+math.sin(n*1.7+t*2)*sc_*.10*v+v*sc_*.5;y=y0-sc_*(.05+4.6*v)*(.8+.4*w)
        R_=sc_*(.28+2.5*v)*(.8+.5*w)*g;op=min(1,u/.05)*(1-u)**1.15*.85
        if R_<3 or y+R_<0:continue
        sp=cv2.resize(PUFF[n%6],(int(R_*2),)*2,interpolation=cv2.INTER_LINEAR);paste(img,sp,x,y,1.,op)
def glow(img,fr,t,g):
    if 'fl' not in fr.j['anch']:return
    A_=fr.P(fr.j['anch']['fl']);B_=fr.P(fr.j['anch']['fl2']);L=abs(A_[0]-B_[0])+1;ov=np.zeros((H//4,W//4,3),np.float32)
    for q in range(9):
        v=q/8;nx=math.sin(t*17+q*2.1)*.05+math.sin(t*31+q)*.04;x=A_[0]+(B_[0]-A_[0])*v*1.9*min(1.25,g);y=A_[1]+(B_[1]-A_[1])*v*1.9+nx*L*.5;rr=L*(.62-.34*v)*(.85+.15*math.sin(t*23+q*1.3))*(.7+.35*g)
        cv2.circle(ov,(int(x/4),int(y/4)),max(1,int(rr/4*.55)),(255.,150-70*v,40-20*v),-1,cv2.LINE_AA)
    a=cv2.GaussianBlur(ov,(0,0),max(2,L/4*.16));b=cv2.GaussianBlur(ov,(0,0),max(3,L/4*.5));fk=.85+.1*math.sin(t*19)+.07*math.sin(t*43)
    o=cv2.resize(a*.75+b*.45,(W,H))*g*fk;al=np.clip(o.max(2,keepdims=True)/255,0,.92);img[:]=img*(1-al*.75)+np.clip(o*1.25,0,255)*al
def needle(img,fr,bar):
    j=fr.j['anch']
    if 'gc' not in j:return
    c,u,rr=[np.array(fr.P(j[k])) for k in('gc','gu','gr')];L=np.hypot(*(u-c))
    if L<5 or not(-50<c[0]<W+50 and -50<c[1]<H+50):return
    th=math.radians((bar-10)*13.5);d=(u-c)*math.cos(th)+(rr-c)*math.sin(th);p=c+d;q=c-d*.22;n=np.array([-d[1],d[0]])/max(1,np.hypot(*d));w=max(1.2,L*.035);ov=img.copy();sh=np.array((L*.03,L*.05))
    P_=lambda *k:(np.array(k)*16).astype(np.int32)
    o2=img.copy();cv2.fillPoly(o2,[P_(p+sh,q+n*w*1.5+sh,q-n*w*1.5+sh)],(120.,124.,130.),cv2.LINE_AA,4);img[:]=img*.65+o2*.35;ov=img.copy()
    cv2.fillPoly(ov,[P_(p+n*w*.35,p-n*w*.35,q-n*w*1.5,q+n*w*1.5)],(222.,44.,44.),cv2.LINE_AA,4);cv2.circle(ov,tuple(int(v*16) for v in c),int(L*.085*16),(70.,80.,90.),-1,cv2.LINE_AA,4);img[:]=ov
def flow(L,fr,c,t,a,col,sp,dr,lim=None):
    if c not in fr.j['cur']:return
    A_,d=path(fr,c);N=d[-1];k=fr.k/(W/RW);gap=105*k;ph=(t*sp*k*dr)%gap;s=ph
    while s<N:
        if (lim is None) or (dr>0 and s<N*lim) or (dr<0 and s>N*(1-lim)):
            e=min(N,s+30*k);i=int(np.clip(np.searchsorted(d,s),1,len(A_)-1));m=int(np.clip(np.searchsorted(d,e),1,len(A_)-1))
            if A_[i,2] and A_[m,2] and A_[i-1,2]:
                g=lambda x,q:A_[q-1,:2]+(A_[q,:2]-A_[q-1,:2])*((x-d[q-1])/max(1e-6,d[q]-d[q-1]))
                L.append((g(s,i),g(e,m),max(7,A_[i,3]*1.75),(255,225,120) if col==O else col))
        s+=gap
def arcp(A,Bp,u,h):
    M=((A[0]+Bp[0])/2,min(A[1],Bp[1])-h);return ((1-u)**2*A[0]+2*u*(1-u)*M[0]+u*u*Bp[0],(1-u)**2*A[1]+2*u*(1-u)*M[1]+u*u*Bp[1])
from tl37 import SHOTS,CAPS,BASESCR
def xform(sh,t):
    z0,z1,cx,cy=sh.get('cam',(1.0,1.08,.5,.5));u=(t-sh['t0'])/max(.1,sh['t1']-sh['t0']);z=z0+(z1-z0)*(u*.7+.3*ease(u))
    dx=sh.get('pan',0)*(u-.5);k=W/RW*z;X=np.clip((cx+dx)*RW,W/2/k,RW-W/2/k);Yy=np.clip(cy*RH,H/2/k,RH-H/2/k);ox=oy=0
    if sh.get('shake') and sh['shake'][0]<=t<=sh['shake'][1]:
        a,b=sh['shake'];g=(b-t)/(b-a)*9;ox=math.sin(t*71)*g;oy=math.sin(t*93+1)*g
    return np.float32([[k,0,W/2-k*X+ox],[0,k,H/2-k*Yy+oy]])
def render(i,t):
    sh=SHOTS[i];M=xform(sh,t);fr=F(sh['p'],M);wf=lambda p:cv2.warpAffine(p,M,(W,H),flags=cv2.INTER_AREA if M[0,0]<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    img=wf(fr.p)
    if sh.get('wires'):
        pr={c:min(1,max(0,(t-a)/d)) for c,(a,d) in sh['wires'].items()}
        if min(pr.values())<1:
            z_=wf(plate(sh['p']+'n')[0]);m=np.zeros((H,W),np.float32);tip=[]
            for c,u in pr.items():
                if u<=0:continue
                A_,d=path(fr,c);e=ease(u)*d[-1]
                for i in range(len(A_)-1):
                    if d[i]>=e:break
                    f=min(1,(e-d[i])/max(1e-6,d[i+1]-d[i]));q=A_[i,:2]+(A_[i+1,:2]-A_[i,:2])*f;cv2.line(m,tuple(int(v*8) for v in A_[i,:2]),tuple(int(v*8) for v in q),1.,int(max(8,A_[i,3]*4.6)),cv2.LINE_AA,3)
                if u<1:tip.append((q,max(6,A_[i,3]*2.2)))
            # the unrevealed wires must not leak where paths run side by side
            n_=np.zeros((H,W),np.float32)
            for c,u in pr.items():
                if u<1:
                    A_,d=path(fr,c);e=ease(u)*d[-1]
                    for i in range(len(A_)-1):
                        if d[i+1]>e+4:cv2.line(n_,tuple(int(v*8) for v in A_[i,:2]),tuple(int(v*8) for v in A_[i+1,:2]),1.,int(max(3,A_[i,3]*2.5)),cv2.LINE_AA,3)
            k2=np.zeros((H,W),np.float32)
            for c,u in pr.items():
                if u>0:
                    A_,d=path(fr,c);e=ease(u)*d[-1]
                    for i in range(len(A_)-1):
                        if d[i+1]<=e:cv2.line(k2,tuple(int(v*8) for v in A_[i,:2]),tuple(int(v*8) for v in A_[i+1,:2]),1.,int(max(3,A_[i,3]*2.1)),cv2.LINE_AA,3)
            m=np.maximum(m*(1-n_),k2);m=cv2.GaussianBlur(m,(0,0),1.3)[:,:,None];img=z_*(1-m)+img*m
            for q,w in tip:
                o_=img.copy();cv2.circle(o_,(int(q[0]),int(q[1])),int(w*1.5),(255.,214.,90.),-1,cv2.LINE_AA);img=img*.25+o_*.75
    sc=dict(BASESCR.get(sh['p'],{}));sc.update(sh.get('scr',{}));screens(img,fr,sc,t)
    if 'bar' in sh:needle(img,fr,sh['bar'](t))
    for e in sh.get('ev',()):
        if e[0]=='glow' and e[1]<=t<=e[2]:glow(img,fr,t,e[3]*min(1,(t-e[1])/.15,(e[2]-t)/.1+.02))
        if e[0]=='steam' and e[1]<=t<=e[2]+1.9:steam(img,fr,t,e[1],e[2],e[3])
    L=[];tags=[];late=[]
    for e in sh.get('ev',()):
        k=e[0]
        if k=='pulse':
            _,a,b,c,col,per,dur,dr,ln=e;n=0
            while a+n*per<min(b,t+.001):
                u=(t-a-n*per)/dur
                if 0<=u<=1:pulse(L,fr,c,u if dr>0 else 1-u,ln,col)
                n+=1
        elif k=='flow':
            _,a,b,cs,col,sp,dr=e
            if a<=t<=b:
                for c in cs:flow(L,fr,c,t,a,col,sp,dr)
        elif k=='flowto':
            _,a,b,c,col,dr=e
            if a<=t<=b:flow(L,fr,c,t,a,(255,90,70) if dr>0 else (70,225,120),420,dr,.49)
        elif k=='p1':
            _,a,dur,c,col,dr,ln,txt=e;u=(t-a)/dur
            if 0<=u<=1:
                r=pulse(L,fr,c,u if dr>0 else 1-u,ln,col)
                if txt and r:tags.append((txt,col,r[0],r[1]-44))
        elif k=='hl':
            _,a,b,c,col=e
            if a<=t<=b and c in fr.j['cur']:
                A_,d=path(fr,c)
                for q in range(len(A_)-1):
                    if A_[q,2] and A_[q+1,2]:L.append((A_[q,:2],A_[q+1,:2],max(5,A_[q,3]*2.3),col))
        elif k=='ring':
            _,a,b,an,col,rr=e
            if a<=t<=b:
                x,y=fr.A(an);u=((t-a)%.9)/.9;ov=img.copy();rad=rr*M[0,0]/(W/RW)*(.75+.45*u);cv2.circle(ov,(int(x),int(y)),int(rad),tuple(map(float,col)),int(8-5*u)+2,cv2.LINE_AA);al=(1-u)*.9*min(1,(t-a)/.15,(b-t)/.15+.01);img[:]=img*(1-al)+ov*al
        elif k=='arc':
            _,a,dur,A,Bn,cl,txt,h,lost=e;u=(t-a)/dur
            if 0<=u<=1:
                pa,pb=fr.A(A),fr.A(Bn);col=O if cl=='o' else R
                v=ease(u);lim=.55 if lost else 1
                if lost and u>.72:continue
                op=1.
                if lost and v>.5:op=max(0,1-(v-.5)/.3)
                for q in range(1,26):
                    w=v-q*.018
                    if w<0:break
                    x0,y0=arcp(pa,pb,w,h);x1_,y1_=arcp(pa,pb,w+.018,h);L.append((np.array((x0,y0)),np.array((x1_,y1_)),max(3,15*(1-q/26)*op),col))
                late.append((cl,arcp(pa,pb,v,h),op,txt,col,min(1,u/.12,(1-u)/.1+.25) if not lost else min(1,u/.12)))
    for e in sh.get('ev',()):
        if e[0]=='ball':
            _,a,d,A,Bn,col,txt=e;u=(t-a)/d
            if 0<=u<=1 and d>.05:
                pa,pb=fr.A(A),fr.A(Bn);v=ease(u)
                for q in range(0,22):
                    w=v-q*.016
                    if w<0:break
                    L.append((np.array(arcp(pa,pb,w,150)),np.array(arcp(pa,pb,min(1,w+.016),150)),max(3,22*(1-q/22)),col))
                if txt:x_,y_=arcp(pa,pb,v,150);tags.append((txt,col,x_,y_-52))
    drawL(img,L)
    for cl,(x,y),op,txt,col,sz in late:
        paste(img,ENV[cl],x,y,.36*sz,op)
        if txt:paste(img,pill(txt,col,30),x,y-78,1,op)
    for txt,col,x,y in tags:paste(img,pill(txt,col,30),x,y)
    for e in sh.get('ev',()):
        if e[0]=='lab':
            _,a,b,txt,col,an,dy,fz,dx=e
            if a<=t<=b:
                x,y=fr.A(an);p=pill(txt,col,fz);u=min(1,(t-a)/.2);s_=.55+.45*ease(u)+.08*math.sin(min(1,u)*math.pi);op=min(1,(t-a)/.12+.05,(b-t)/.12+.05);hw=p.shape[1]/2+24;hh=p.shape[0]/2+20;paste(img,p,min(max(x+dx,hw),W-hw),min(max(y+dy,hh),H-hh),s_,op)
        if e[0]=='x':
            _,a,b,an,r=e
            if a<=t<=b:
                x,y=fr.A(an);ov=img.copy();r*=ease((t-a)/.2)
                for sg in(-1,1):cv2.line(ov,(int(x-r),int(y-r*sg)),(int(x+r),int(y+r*sg)),(239.,45.,45.),int(r*.3)+2,cv2.LINE_AA)
                img[:]=ov
    return img
def frame(t):
    i=max(k for k,s in enumerate(SHOTS) if s['t0']<=t+1e-6);img=render(i,t);xf=SHOTS[i].get('xf',0)
    if xf and i and t-SHOTS[i]['t0']<xf:a=ease((t-SHOTS[i]['t0'])/xf);img=render(i-1,t)*(1-a)+img*a
    for a,b,txt,col in CAPS:
        if a<=t<=b:
            p=pill(txt,col,52);s=min(1,1720/p.shape[1]);paste(img,p,W/2,H-95+30*(1-ease((t-a)/.25)),s,min(1,(t-a)/.2+.02,(b-t)/.2+.02))
    return np.clip(img,0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='t':
        for x in sys.argv[2:]:Image.fromarray(frame(float(x))).save(f'/tmp/b37/f{x}.jpg',quality=90)
    else:
        import subprocess
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];cv2.setNumThreads(1)
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',out+'.part.mp4'],stdin=subprocess.PIPE)
        for n in range(a,b):p.stdin.write(frame(n/30).tobytes())
        p.stdin.close();assert p.wait()==0;os.replace(out+'.part.mp4',out);print('done',out)
