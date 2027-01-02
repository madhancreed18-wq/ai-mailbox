"""Murugan anna: built from the same rigged body as Karthik, different silhouette and face."""
import bpy,bmesh,math,random,re
import numpy as np
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
random.seed(9)
bpy.ops.wm.open_mainfile(filepath='/home/claude/toon/karthik.blend',use_scripts=False)
D=bpy.data.objects;rig=D['rig'];H=D['head'];S=D['shirt'];col=bpy.context.scene.collection
src=open('/home/claude/toon/intern.py').read();src_k=src+open('/home/claude/toon/formal.py').read()
def grab(n):
    m=re.search(r'^def '+n+r'\(.*?(?=^\S)',src_k,re.S|re.M);return m.group(0)
for n in('mat','tree','mk','patch','P','disc','box','text','rod','remap','bake','tube','setcol','fy'):exec(grab(n))
for o in list(D):
    if o.name.startswith(('rim','lens','temple','bridge','tape','hair_','lan','card','clip','photo','badge','pen','tester','line','buckle','belt','collar','pocket','placket','button')):bpy.data.objects.remove(o)
# ---- colours
CV=mat('coverall',(.135,.150,.165),.85);CT=mat('coverall_trim',(.085,.095,.108),.85);ZIP=mat('zip',(.55,.56,.58),.3);PATCH=mat('patch',(.80,.80,.76),.7);INK=mat('patch_ink',(.45,.03,.02),.6)
S.data.materials.clear();S.data.materials.append(CV);D['trousers'].data.materials[0]=CV
for m in H.data.materials[0].node_tree.nodes:
    if m.type=='MIX' and m.blend_type=='MULTIPLY':m.inputs[7].default_value=(.66,.49,.375,1)
SK=(.395,.195,.118);setcol(bpy.data.materials['Material.007'],SK,.6);setcol(bpy.data.materials['ear_skin'],(.31,.145,.088),.6)
# ---- body: pot belly, thicker trunk
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))))
def belly(p):
    if abs(p.x)>1.75 or p.z<4.2 or p.z>8.7:return p
    edge=1-sm(1.25,1.75,abs(p.x)) if p.z>7.7 else 1
    g=math.exp(-((p.z-6.55)/.85)**2)*edge;fr=sm(.55,-.35,p.y) if 0 else 1-sm(-.45,.75,p.y)
    dx=p.x/1.25;return Vector((p.x*(1+.17*g),p.y-.78*g*fr*max(0,1-dx*dx*.75)**.8+.06*g*(1-fr),p.z))
for n in('shirt','trousers'):remap(D[n],belly)
TS=tree(S)
# ---- coverall details
patch('placket',lambda u,v:P(-.085+.17*u,8.93-(8.93-6.48)*v,.022),4,44,CT,solid=.02)
patch('zip',lambda u,v:P(-.016+.032*u,8.88-(8.88-6.47)*v,.046),2,44,ZIP)
cy=.30;k=72;vs=[];fs=[];TT=tree(D['trousers'])
def rr(T,d,z):
    h=T.ray_cast(Vector((0,cy,z))+d*3,-d);return (h[0]-Vector((0,cy,z))).length if h[0] else 0
for a in range(k):
    q=a*math.tau/k;d=Vector((math.cos(q),math.sin(q),0));s1=max(rr(TS,d,6.46),rr(TS,d,6.52));t1=max(rr(TT,d,6.30),rr(TT,d,6.25));t2=rr(TT,d,6.04)
    for R,z in((s1-.03,6.50),(s1+.035,6.49),(max(s1,t1)+.060,6.38),(max(t1,t2)+.065,6.20),(t2+.045,6.05),(t2-.02,6.03)):vs.append(Vector((R*d.x,cy+R*d.y,z)))
for a in range(k):
    for j in range(5):fs.append((a*6+j,((a+1)%k)*6+j,((a+1)%k)*6+j+1,a*6+j+1))
mk('waistband',vs,fs,CT,sub=1)
for sx in(1,-1):
    wt=[P(sx*(.33+.20*(i%9)/8),7.95-.5*(i//9)/8) for i in range(81)]
    patch(f'pocket{sx}',lambda u,v:P(sx*.58-.25+.50*u,7.95-.52*v,.03),8,8,CT,solid=.022,wt=wt)
    patch(f'flap{sx}',lambda u,v:P(sx*.58-.27+.54*u,7.99-(.13+.05*(1-abs(2*u-1)))*v,.052),8,3,CV,solid=.022,wt=wt[:36])
patch('namepatch',lambda u,v:P(-.58-.25+.50*u,8.25-.15*v,.030),6,2,PATCH,solid=.012,wt=[P(-.43,8.1)]*21)
yn=min(P(x,8.12,.048).y for x in(.36,.58,.80))
tx=text('nametext','MURUGAN',Vector((-.58,0,8.175)),.098,INK,P(-.43,8.1))
for v in tx.data.vertices:v.co.y=P(v.co.x,v.co.z,.046).y+(v.co.y)
YEL=bpy.data.materials['tester_yellow'];MET=bpy.data.materials['metal']

# collar, open wide
def coll(u,v):
    gap=math.radians(20);a=-math.pi/2+gap+(2*math.pi-2*gap)*u;fr=max(0,-math.sin(a))**3
    if v<=.34:t=v/.34;r=(.475,.45);z=9.04+.17*t-.12*fr*(t*.3+.7)
    else:t=(v-.34)/.66;r=(.49+.22*t,.465+.20*t);z=9.21-.12*fr*.95-(.24+.15*fr)*t
    x=r[0]*math.cos(a);y=.35+r[1]*math.sin(a)
    if v>.34:y-=.13*fr*min(1,t*1.6);z+=.02*fr;x+=math.copysign(.10*fr*t,math.cos(a)) if fr>.3 else 0
    return Vector((x,y,z+.28*r[1]*math.sin(a)))
patch('collar',coll,48,10,CT,solid=.03,bone='DEF-spine.003')
# ---- face: heavy lids, broad jaw, big nose, thick brows
for n in('head','eyelasshes','eyebrows'):bake(D[n],dict(eyeWide=-.55,browSad=-.35,browUp=-.2,blink=.27,browAngry=.18))
NC=Vector((0,-.90,9.87))
def face(p):
    w=sm(10.45,9.85,p.z) if 0 else 1-sm(9.85,10.45,p.z);w*=sm(8.95,9.25,p.z);x=p.x*(1+.24*w);y=p.y-.05*w*sm(.15,.45,abs(p.x));q=Vector((x,y,p.z))
    d=q-NC;r=d.length
    if r<.30:t=1-sm(.10,.30,r);q=NC+Vector((d.x*(1+.42*t),d.y*(1+.22*t),d.z*(1+.16*t)))
    return q
for n in('head','teeth_upper','teeth_lower','tongue'):remap(D[n],face)
for n in('ear.L','ear.R'):
    sx=1 if n[-1]=='L' else -1;remap(D[n],lambda p:Vector((p.x+sx*.055,p.y,p.z+.02)))
def brow(p):
    c=Vector((.31*(1 if p.x>0 else -1),0,10.56));return Vector((p.x*1.04,p.y-.015,c.z+(p.z-c.z)*1.75-.055))
bz=[ (D['eyebrows'].matrix_world@v.co).z for v in D['eyebrows'].data.vertices];zc0=sum(bz)/len(bz)
def brow(p):return Vector((p.x*1.05+.03*(1 if p.x>0 else -1),p.y-.055+.115*sm(.22,.56,abs(p.x)),zc0-.05+(p.z-zc0)*1.7))
remap(D['eyebrows'],brow)
TH=tree(H)
# ---- hair: receding, combed back, greying sides
HB=mat('hair_salt',(.020,.019,.020),.6);HG=mat('hair_grey',(.20,.20,.205),.65)
hc=Vector((0,.046,10.54))
def sc(d,off):
    d=Vector(d).normalized();h=TH.ray_cast(hc+d*3,-d);return h[0]+d*off if h[0] else hc+d*.75
def scalp(az,el,off):
    a,e=math.radians(az),math.radians(el);return sc((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)),off)
def low(az):
    a=abs((az+180)%360-180);return float(np.interp(a,[0,18,34,50,66,80,92,108,130,180],[62,64,70,56,24,-10,-10,-10,-30,-36]))
nu,nv=72,18;vs=[];fs=[]
for j in range(nv+1):
    for i in range(nu):az=i*360/nu;L=low(az);vs.append(scalp(az,L+(89.5-L)*(j/nv),.010+.055*min(1,j/4)**.7))
for j in range(nv):
    for i in range(nu):fs.append((j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i))
fs.append(tuple(nv*nu+i for i in range(nu)));mk('hair_cap',vs,fs,HB,bone='DEF-spine.006')
exec(src[src.index("def clump(path,w,h,tip=.25,root=.45)"):src.index("PX=.24")])
vs=[];fs=[]
for c_ in range(17):
    x0=(c_/16*2-1)*.62;y0=-.50+.50*abs(x0)**1.3+random.uniform(-.02,.02);pth=[]
    for i in range(12):
        u=i/11;pth.append(sc((x0*(1+.08*u),y0+1.15*u,.80-.25*max(0,u-.6)),.065+.060*math.sin(min(1,u*1.3+.12)*math.pi)))
    clump(pth,.066,.044,tip=.4,root=.5)
mk('hair_top',vs,fs,HB,bone='DEF-spine.006')
for nm,m_,sel in(('hair_side',HG,lambda a:abs((a+180)%360-180)<118),('hair_back',HB,lambda a:abs((a+180)%360-180)>=118)):
    vs=[];fs=[]
    for c_ in range(46):
        az=60+240*c_/45
        if not sel(az):continue
        L=low(az)+random.uniform(0,3);clump([scalp(az,56+(L-56)*u/9,.062+.02*math.sin(u/9*math.pi)-.04*(u/9)**4) for u in range(10)],.062,.030,tip=.4)
    mk(nm,vs,fs,m_,bone='DEF-spine.006')
# ---- the moustache
vs=[];fs=[];lip=lambda x,z,o:(lambda h:(h[0] if h[0] else Vector((x,-.85,z)))+Vector((0,-o,0)))(TH.ray_cast(Vector((x,-4,z)),Vector((0,1,0))))
hc_=hc
for sx in(1,-1):
    for lay in range(3):
        for c_ in range(6):
            u0=c_/5;pth=[]
            for i in range(10):
                u=i/9;x=.012+u0*.10+u*(.34-.05*u0);z=9.735-.012*lay-.030*u0*0-.105*math.sin(min(1,u*1.15)*math.pi*.62)*(.55+.45*u0)+.085*max(0,u-.62)**1.2*2.2-.020*c_*(1-u)
                pth.append(lip(sx*x,z,.030+.022*lay+.016*math.sin(u*math.pi)))
            clump(pth,.040,.030,tip=.18,root=.7)
MU=mk('moustache',vs,fs,HB,bone='DEF-spine.006')
K=H.data.shape_keys.key_blocks;Mw=H.matrix_world;kd=KDTree(len(K[0].data))
for i,v in enumerate(K[0].data):kd.insert(Mw@v.co,i)
kd.balance();MU.shape_key_add(name='Basis');near=[kd.find_n(v.co-Vector((0,-.05,0)),6) for v in MU.data.vertices]
for kb in K[1:]:
    if not kb.name.startswith(('mouth','jaw','upperLip')):continue
    sk=MU.shape_key_add(name=kb.name,from_mix=False);sk.slider_min=0;sk.slider_max=1
    for i,v in enumerate(MU.data.vertices):
        # follow only the upper lip, never the jaw
        dsp=sum((Mw@kb.data[j].co-Mw@K[0].data[j].co for co,j,_ in near[i] if co.z>9.645),Vector());c_=sum(1 for co,j,_ in near[i] if co.z>9.645)
        sk.data[i].co=v.co+(dsp/c_ if c_ else Vector())*.9
    dr=sk.driver_add('value').driver;dr.type='AVERAGE';va=dr.variables.new();va.type='SINGLE_PROP';va.targets[0].id=rig;va.targets[0].data_path=f'pose.bones["head"]["{kb.name}"]'
# ---- shoulder towel (thundu)
TW=mat('towel_red',(.60,.045,.035),.9);TW2=mat('towel_white',(.82,.78,.70),.9)
def tw(u,v):
    x=.52+.46*u+.02*math.sin(v*9)
    top_=TS.ray_cast(Vector((x,.30,12)),Vector((0,0,-1)));zt=top_[0].z if top_[0] else 8.8
    L=1.15
    if v<.5: # front fall
        t=(.5-v)/.5;z=zt+.05-L*t
        y=P(x,min(z,zt-.10),.085+.014*math.sin(u*9)).y if t>.10 else .30+(P(x,zt-.16,.06).y-.30)*(t/.10)**.6
        return Vector((x,y,z if t>.10 else zt+.055-.20*(t/.10)**2*.8))
    t=(v-.5)/.5;z=zt+.05-L*.85*t;h=TS.ray_cast(Vector((x,6,min(z,zt-.10))),Vector((0,-1,0)));yb=(h[0].y if h[0] else .9)+.085+.014*math.sin(u*9)
    return Vector((x,yb if t>.12 else .30+(yb-.30)*(t/.12)**.6,z if t>.12 else zt+.055-.22*(t/.12)**2*.8))
tws=[tw(i/16,j/80) for j in range(81) for i in range(17)];tfs=[(j*17+i,j*17+i+1,(j+1)*17+i+1,(j+1)*17+i) for j in range(80) for i in range(16)]
mk('towel',tws,tfs,[TW,TW2],solid=.022,idx=[1 if (i in(1,14)) or (i%4==2 and j%2==0) or (j%8 in(3,)) or j in(2,3,76,77) else 0 for j in range(80) for i in range(16)],wt=[Vector((.50+.18*(n%17)/16,p.y,p.z)) for n,p in enumerate(tws)])
# ---- tea tumbler in the right hand (rest pose: axis towards the thumb side)
GLS=bpy.data.materials.new('tea_glass');g=GLS.node_tree;g.nodes.clear();ou=g.nodes.new('ShaderNodeOutputMaterial');tr=g.nodes.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(.93,.96,.96,1);gs=g.nodes.new('ShaderNodeBsdfGlossy');gs.inputs['Roughness'].default_value=.05;mm=g.nodes.new('ShaderNodeMixShader');mm.inputs[0].default_value=.14;g.links.new(tr.outputs[0],mm.inputs[1]);g.links.new(gs.outputs[0],mm.inputs[2]);g.links.new(mm.outputs[0],ou.inputs[0])
TEA=mat('tea',(.42,.20,.085),.35);FOAM=mat('tea_foam',(.66,.44,.26),.6)
gc=Vector((-4.70,.24,7.93))
def lathe(n,pr,m,cap=True):
    k=28;vs=[gc+Vector((r_*math.cos(a*math.tau/k),-h_,r_*math.sin(a*math.tau/k))) for r_,h_ in pr for a in range(k)];fs=[(j*k+a,j*k+(a+1)%k,(j+1)*k+(a+1)%k,(j+1)*k+a) for j in range(len(pr)-1) for a in range(k)]
    if cap:fs+=[tuple(range(k-1,-1,-1)),tuple((len(pr)-1)*k+a for a in range(k))]
    o=mk(n,vs,fs,m,sub=0,bone='DEF-hand.R');o.visible_shadow=m!=GLS;return o
lathe('tea_glass',[(.0,-.30),(.165,-.30),(.172,-.26),(.185,0),(.205,.34),(.215,.36),(.20,.36),(.19,.32),(.17,0),(.155,-.24),(0,-.24)],GLS,False)
lathe('tea_fill',[(.150,-.235),(.166,0),(.182,.20)],TEA);lathe('tea_foam',[(.182,.20),(.183,.225)],FOAM)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/toon/murugan.blend')
