import sys,json,math,os
exec(open('/home/claude/toon/act.py').read().split("if __name__=='__main__'")[0])
W,N=int(sys.argv[1]),int(sys.argv[2]);only=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else None
FPS=24;T=7.0
bpy.data.materials['Material.007'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.60,.36,.27,1)
def P_thumb():
    P_idle();arm('R',(.10,-.35,-.92),(.06,-.72,.68),(.02,-.8,.58));fingers('R',all=.62,thumb=-.05);rot('head',y=7,x=-3)
def P_shock():
    for S in'LR':arm(S,(.14,-.25,-.95),(.08,-.62,.75),(.12,-.35,.9));fingers(S,all=.02)
    rot('chest',x=5);rot('head',x=-5)
def P_call():
    P_idle();arm('R',(.14,-.25,-.95),(.14,-.50,.86),(.08,-.2,1));fingers('R',all=.03);rot('head',z=-8,x=-3)
def P_worry():
    P_idle();rot('head',x=7,z=16);rot('chest',z=4)
import bmesh
ho=bpy.data.objects['hair'];bm=bmesh.new();bm.from_mesh(ho.data);seen=set();L_=[]
for v in bm.verts:
    if v in seen:continue
    st=[v];seen.add(v);c=[]
    while st:
        q=st.pop();c.append(q)
        for e in q.link_edges:
            x=e.other_vert(q)
            if x not in seen:seen.add(x);st.append(x)
    P=[ho.matrix_world@x.co for x in c];L_.append((min(p.x for p in P),min(p.y for p in P),max(p.x for p in P)-min(p.x for p in P),len(c),c))
L_.sort(key=lambda a:a[0]);print('HAIR',[(round(a[0],2),round(a[1],2),round(a[2],2),a[3]) for a in L_[:8]],len(L_))
bmesh.ops.delete(bm,geom=[v for a in L_ if a[0]<-.44 for v in a[4]]+list(L_[3][4]),context='VERTS');bm.to_mesh(ho.data)
CAP={}
for n,f in(('idle',P_idle),('call',P_call),('shock',P_shock),('proud',P_proud),('thumb',P_thumb),('worry',P_worry)):
    reset();f();CAP[n]={b:tuple(x.copy() for x in pb[b].matrix_basis.decompose()) for b in BONES}
reset()
KEY=[(0,'idle'),(.28,'call'),(1.15,'call'),(1.5,'shock'),(3.1,'shock'),(3.75,'proud'),(4.55,'proud'),(4.95,'thumb'),(5.75,'thumb'),(6.3,'worry'),(8,'worry')]
def ease(u):return u*u*u*(u*(6*u-15)+10)
LAG={'upper':0,'shoul':0,'chest':0,'forea':.04,'hand_':.09,'thumb':.10,'f_ind':.08,'f_mid':.10,'f_rin':.12,'f_pin':.14,'head':-.05,'neck':-.03}
def body(t):
    for b in BONES:
        tt=max(0,t-LAG.get(b[:5],0));i=max(k for k in range(len(KEY)-1) if KEY[k][0]<=tt);a,c=KEY[i],KEY[i+1];u=ease((tt-a[0])/(c[0]-a[0]))
        A,B=CAP[a[1]][b],CAP[c[1]][b];pb[b].matrix_basis=Matrix.LocRotScale(A[0].lerp(B[0],u),A[1].slerp(B[1],u),A[2].lerp(B[2],u))
    up();br=math.sin(t*2*math.pi/2.8);rot('chest',x=.8*br);rot('head',x=1.0*math.sin(t*4.1)+(2.2*math.sin(t*11) if any(a<t<b for a,b in((.5,1),(1.5,3.15),(3.9,5.5))) else 0),y=1.2*math.sin(t*2.3),z=1.5*math.sin(t*1.7))
PH=json.load(open('/home/claude/toon/ph.json'))
def vis(p):
    q=p.strip('ˈˌ')
    if q in('','_'):return{}
    if q[0] in'aʌ':return dict(jawOpen=.72 if 'ː' in q or 'ˈ' in p else .5,mouthWide=.15)
    if q[0]=='i':return dict(jawOpen=.16,mouthWide=.85,upperLipUp=.25,lowerLipDown=.3)
    if q[0]=='e':return dict(jawOpen=.34,mouthWide=.6,lowerLipDown=.15)
    if q[0] in'oɔ':return dict(jawOpen=.42,mouthPucker=.75)
    if q[0] in'uʉ':return dict(jawOpen=.16,mouthPucker=.9)
    if q[0] in'mbp':return dict(mouthPress=1.)
    if q[0]=='s' or q[0]=='t':return dict(jawOpen=.06,mouthWide=.45,upperLipUp=.35,lowerLipDown=.5)
    return dict(jawOpen=.17,mouthWide=.2,lowerLipDown=.25)
SEG=[(PH[i][0],PH[i+1][0],vis(PH[i][1])) for i in range(len(PH)-1) if PH[i][1]!='_']
VK=('jawOpen','mouthWide','mouthPucker','mouthPress','upperLipUp','lowerLipDown')
def lipv(t):
    t+=.035;r=dict.fromkeys(VK,0.);w=0
    for k in range(-8,9):
        x=t+k*.0095;g=math.exp(-.5*(k*.0095/.032)**2);w+=g
        for a,b,v in SEG:
            if a<=x<b:
                for q,z in v.items():r[q]+=g*z
    return{k:v/w for k,v in r.items()}
# expression keys: time -> values
EX=[(0,{}),(.25,{}),(.5,dict(browUp=.5,eyeWide=.3)),(1.2,dict(browUp=.4,eyeWide=.3)),(1.5,dict(browUp=1,eyeWide=.95)),(2.7,dict(browSad=.7,eyeWide=.7,browUp=.3)),(3.3,dict(browSad=.5,eyeWide=.4)),(3.8,dict(mouthSmile=.55,browUp=.5)),(4.9,dict(mouthSmile=.7,browUp=.5)),(5.25,dict(mouthSmile=1,browUp=.35,squint=.45)),(5.85,dict(mouthSmile=1,browUp=.35,squint=.45)),(6.15,dict(mouthSmile=.3,eyeWide=.6,browUp=.5,lookRight=0)),(6.35,dict(eyeWide=.85,browSad=1,mouthFrown=.55,lookRight=.95)),(8,dict(eyeWide=.7,browSad=1,mouthFrown=.7,lookRight=.95))]
BL=[.2,1.38,2.95,3.62,5.0,6.08]
ALL=[k for k in pb['head'].keys() if isinstance(pb['head'][k],float)]
def face(t):
    i=max(k for k in range(len(EX)-1) if EX[k][0]<=t);a,b=EX[i],EX[i+1];u=ease((t-a[0])/(b[0]-a[0]))
    v={k:a[1].get(k,0)*(1-u)+b[1].get(k,0)*u for k in ALL};L=lipv(t)
    talk=min(1,L['jawOpen']*2+L['mouthPucker']+L['mouthPress']);v['mouthSmile']*=1-.45*talk;v['mouthFrown']*=1-.8*talk
    for k,z in L.items():v[k]+=z
    bl=max([max(0,1-abs(t-c)/.085) if t<c else max(0,1-abs(t-c)/.13) for c in BL]);bl=min(1,bl*1.35)
    v['blink']=bl
    for k in('eyeWide','squint'):v[k]*=1-bl
    for k in ALL:pb['head'][k]=min(1,max(0,v[k]))
co=setup(540,960,6)
for f in (only or range(W,int(T*FPS),N)):
    t=f/FPS;out=f'/home/claude/toon/fr/{f:04d}.png'
    if not only and os.path.exists(out):continue
    body(t);face(t);up()
    u=ease(min(1,max(0,(t-1.2)/.5)));u2=ease(min(1,max(0,(t-5.9)/.6)))
    d=14.4-.5*u-3.9*u2;cam(co,(0-.25*u2,0,8.55+.15*u+.45*u2),d,16-22*u+14*u2,.2)
    s.render.filepath=out;bpy.ops.render.render(write_still=True)
