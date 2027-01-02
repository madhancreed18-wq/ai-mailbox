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
CV=mat('coverall',(.030,.066,.150),.85);CT=mat('coverall_trim',(.019,.042,.100),.85);ZIP=mat('zip',(.55,.56,.58),.3);PATCH=mat('patch',(.80,.80,.76),.7);INK=mat('patch_ink',(.45,.03,.02),.6)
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
# ---- reflective tape on sleeves, trunk and trouser legs
SIL=mat('tape_silver',(.74,.76,.78),.28);LIM=mat('tape_lime',(.62,.80,.05),.5)
def band(n,T,cen,ax,e1,e2,w,off,bone=None,wtp=None,inside=False):
    """tape loop around a limb: cen on the axis, ax axis direction, e1/e2 span the cross-section"""
    k=40;rows=(-.5,-.5,-.25,.25,.5,.5);vs=[];fs=[];ix=[]
    for a in range(k):
        q=a*math.tau/k;d=e1*math.cos(q)+e2*math.sin(q)
        for j,t in enumerate(rows):
            c=cen+ax*(t*w);h=T.ray_cast(c,d) if inside else T.ray_cast(c+d*2.4,-d);R=(h[0]-c).length if h[0] else .4;vs.append(c+d*(R+(off if 0<j<5 else -.02)))
    for a in range(k):
        for j in range(5):fs.append((a*6+j,((a+1)%k)*6+j,((a+1)%k)*6+j+1,a*6+j+1));ix.append(0 if j==2 else 1)
    return mk(n,vs,fs,[SIL,LIM],sub=1,idx=ix,wt=wtp(vs) if wtp else None)
X_,Y_,Z_=Vector((1,0,0)),Vector((0,1,0)),Vector((0,0,1))
for sx in(1,-1):
    fa=rig.data.bones['forearm_fk.'+('L' if sx>0 else 'R')];ua=rig.data.bones['upper_arm_fk.'+('L' if sx>0 else 'R')]
    for nm,bn,t in(('fore',fa,.45),('upper',ua,.62)):
        d=(bn.tail_local-bn.head_local).normalized();e2=d.cross(Z_).normalized();band(f'tape_{nm}{sx}',TS,bn.head_local.lerp(bn.tail_local,t),d,Z_,e2,.27,.045)
cyc=Vector((0,.30,7.12));band('tape_trunk',TS,cyc,Z_,X_,Y_,.27,.068)
# leg tape takes its weights from the trousers
TRO=D['trousers'];kt=KDTree(len(TRO.data.vertices))
for v in TRO.data.vertices:kt.insert(TRO.matrix_world@v.co,v.index)
kt.balance()
for sx in(1,-1):
    o=band(f'tape_leg{sx}',TT,Vector((sx*.83,.22,2.05)),Z_,X_,Y_,.27,.045,inside=True)
    for g in list(o.vertex_groups):o.vertex_groups.remove(g)
    for v in o.data.vertices:
        for g in TRO.data.vertices[kt.find(v.co)[1]].groups:
            nm=TRO.vertex_groups[g.group].name;(o.vertex_groups.get(nm) or o.vertex_groups.new(name=nm)).add([v.index],g.weight,'REPLACE')
# ---- MAINTENANCE across the back
WH=mat('print_white',(.85,.86,.86),.6)
cu=bpy.data.curves.new('bk','FONT');cu.body='MAINTENANCE';cu.size=.215;cu.align_x='CENTER';cu.align_y='CENTER';cu.resolution_u=3;o=bpy.data.objects.new('bk',cu);col.objects.link(o);bpy.context.view_layer.update()
me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o)
b2=bmesh.new();b2.from_mesh(me);bmesh.ops.triangulate(b2,faces=b2.faces);bmesh.ops.subdivide_edges(b2,edges=[e for e in b2.edges if e.calc_length()>.06],cuts=2);bmesh.ops.triangulate(b2,faces=b2.faces)
def bky(x,z):h=TS.ray_cast(Vector((x,6,z)),Vector((0,-1,0)));return h[0].y+.018
b2.verts.index_update();vs=[Vector((-v.co.x,bky(-v.co.x,8.05+v.co.y),8.05+v.co.y)) for v in b2.verts];fs=[tuple(v.index for v in f.verts) for f in b2.faces];b2.free();mk('backprint',vs,fs,WH,sub=0)
# ---- tool belt
LEB=mat('belt_leather',(.20,.085,.030),.55);LED=mat('pouch_leather',(.15,.060,.022),.6);RD=mat('tool_red',(.62,.03,.02),.35);YL=mat('tool_yellow',(.90,.50,.02),.35);BK=mat('tool_black',(.015,.015,.017),.45);MET=bpy.data.materials['metal']
WB=tree(D['waistband'])
def hipP(a,z,off):
    d=Vector((math.cos(a),math.sin(a),0));h=WB.ray_cast(Vector((0,cy,z))+d*3,-d);R=(h[0]-Vector((0,cy,z))).length if h[0] else 1.3;return Vector((0,cy,z))+d*(R+off)
k=72;vs=[];fs=[]
for a in range(k):
    q=a*math.tau/k
    for z,o_ in((6.17,-.02),(6.17,.045),(6.37,.045),(6.37,-.02)):vs.append(hipP(q,z,o_))
for a in range(k):
    for j in range(3):fs.append((a*4+j,((a+1)%k)*4+j,((a+1)%k)*4+j+1,a*4+j+1))
mk('toolbelt',vs,fs,LEB,sub=1)
def obox(n,c,t,nrm,w,h,d,m,taper=1.,bev=.02):
    vs=[c+t*(x*w/2*(taper if z<0 else 1))+nrm*(y*d/2)+Z_*(z*h/2) for y in(-1,1) for x in(-1,1) for z in(-1,1)];fs=[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(1,3,7,5),(0,4,6,2)]
    o=mk(n,vs,fs,m,wt=[c]*8,sub=0);b=o.modifiers.new('B','BEVEL');b.width=bev;b.segments=3
    for p in o.data.polygons:p.use_smooth=False
    return o
def stick(n,c,rad,h,m,lean=Vector((0,0,0))):
    k=12;vs=[c+Vector((rad*math.cos(a*math.tau/k),rad*math.sin(a*math.tau/k),0))+(Z_+lean)*z for z in(0,h) for a in range(k)];fs=[(a,(a+1)%k,k+(a+1)%k,k+a) for a in range(k)]+[tuple(range(k-1,-1,-1)),tuple(range(k,2*k))];return mk(n,vs,fs,m,wt=[c]*len(vs),sub=0)
q0=math.radians(-90);b_=hipP(q0,6.27,.06);obox('tb_buckle',b_,X_,-Y_,.26,.24,.05,MET)
for nm,dg in(('L',-48),('R',-132)):
    q=math.radians(dg);nrm=Vector((math.cos(q),math.sin(q),0));t=Vector((-nrm.y,nrm.x,0));c=hipP(q,6.20,.13);c.z=6.02
    obox('pouch.'+nm,c,t,nrm,.50,.52,.20,LED,.86,.04);obox('pouchfront.'+nm,c+nrm*.11-Z_*.06,t,nrm,.42,.34,.05,LEB,.88,.02)
    base=c+Z_*.20
    if nm=='L':
        for i,(x,m) in enumerate(((-.16,YL),(-.04,RD))):
            stick(f'sd{i}',base+t*x,.048,.25,m);stick(f'sdc{i}',base+t*x+Z_*.25,.034,.03,BK)
        for i,x in enumerate((.09,.19)):stick(f'plier{i}',base+t*x,.032,.27,BK if 0 else RD,lean=t*(.18 if i else -.12))
    else:
        stick('tape_roll_h',base+t*.12,.05,.16,BK);stick('tester',base-t*.02,.038,.27,YL);stick('testercap',base-t*.02+Z_*.27,.026,.05,MET);stick('sp',base-t*.15,.030,.22,MET);obox('sp_head',base-t*.15+Z_*.26,t,nrm,.13,.11,.04,MET,1,.012)
# ---- safety helmet
for n in('hair_top',):bpy.data.objects.remove(D[n])
HEL=mat('helmet_yellow',(.92,.52,.015),.28);pts=[o.matrix_world@v.co for o in(H,D['hair_cap'],D['hair_side'],D['hair_back']) for v in o.data.vertices];pts=[p for p in pts if p.z>10.80]
x0=max(abs(p.x) for p in pts);yl,yh=min(p.y for p in pts),max(p.y for p in pts);zt=max(p.z for p in pts);HC=Vector((0,(yl+yh)/2,10.86));A_=(x0+.10,(yh-yl)/2+.11,zt-10.86+.20);print('HELMET',HC,A_)
k=56;m_=14;vs=[];fs=[]
for j in range(m_+1):
    e=math.radians(89.5)*j/m_
    for a in range(k):
        q=a*math.tau/k;c_=math.cos(e)**.82;rd=1+(.030*math.exp(-((math.cos(q)*c_)/.10)**2)+.022*sum(math.exp(-((math.cos(q)*c_-s_)/.055)**2) for s_ in(.34,-.34)))*sm(.10,.45,math.sin(e));vs.append(HC+Vector((A_[0]*math.cos(q)*c_*rd,A_[1]*math.sin(q)*c_*rd,A_[2]*math.sin(e)*rd)))
for j in range(m_):
    for a in range(k):fs.append((j*k+a,j*k+(a+1)%k,(j+1)*k+(a+1)%k,(j+1)*k+a))
fs.append(tuple(m_*k+a for a in range(k)));mk('helmet',vs,fs,HEL,bone='DEF-spine.006',solid=.03)
vs=[];fs=[]
for a in range(k):
    q=a*math.tau/k;fr=max(0,-math.sin(q))**2.2;ex=.07+.30*fr
    for w_,dz in((-.02,.03),(0,.035),(ex*.55,.015-.03*fr),(ex,-.015-.085*fr),(ex,-.05-.085*fr),(ex*.5,-.025-.03*fr),(-.02,-.01)):vs.append(HC+Vector(((A_[0]+w_)*math.cos(q),(A_[1]+w_)*math.sin(q),dz)))
for a in range(k):
    for j in range(6):fs.append((a*7+j,((a+1)%k)*7+j,((a+1)%k)*7+j+1,a*7+j+1))
mk('helmet_brim',vs,fs,HEL,bone='DEF-spine.006')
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
# ---- steel-toe safety boots
for o in list(D):
    if o.name.startswith(('oxford','sole','heel','toecap','lace','bow')):bpy.data.objects.remove(o)
TAN=mat('boot_nubuck',(.30,.155,.055),.75);SOB=mat('boot_sole',(.018,.018,.020),.7);CAPM=mat('boot_toecap',(.030,.028,.028),.5);COL=mat('boot_collar',(.05,.045,.042),.8);LCE=mat('boot_lace',(.80,.55,.06),.7)
fsrc=open('/home/claude/toon/formal.py').read();exec(fsrc[fsrc.index("def footw(o,vs):"):fsrc.index("us=[0.004")])
yt,yb_=-.96,.84;cx=.85;U_=lambda y:(y-yt)/(yb_-yt)
half=lambda y:float(np.interp(U_(y),[0,.03,.08,.16,.30,.45,.62,.78,.90,.97,1],[0,.16,.225,.262,.275,.262,.235,.230,.215,.15,0]))
hgt=lambda y:float(np.interp(U_(y),[0,.03,.09,.20,.30,.40,.52,.64,.85,1],[.16,.30,.385,.425,.44,.53,.72,.86,.88,.84]))
base=lambda y:.145
us=[.004,.015,.04,.08,.14,.20,.255,.30,.37,.45,.53,.61,.69,.77,.85,.92,.97,.996]
for sx,sd in((1,'L'),(-1,'R')):
    pt=lambda x,y,z:Vector((sx*(cx+x+.05*max(0,-y)*.6),y,z));k=18;vs=[];fs=[];ix=[]
    def top(u,q,o_=0):
        y=yt+(yb_-yt)*u;w=half(y)+o_;H_=hgt(y)-.145+o_;c_,s_=math.cos(q),math.sin(q);return pt(w*math.copysign(abs(c_)**.62,c_),y,.145+H_*abs(s_)**.72)
    for u in us:
        for a in range(k+1):vs.append(top(u,math.pi*a/k,.012 if u<.26 else 0))
    for j in range(len(us)-1):
        for a in range(k):q=(j*(k+1)+a,j*(k+1)+a+1,(j+1)*(k+1)+a+1,(j+1)*(k+1)+a);fs.append(q if sx>0 else q[::-1]);ix.append(1 if us[j+1]<=.256 else 0)
    fs+=[tuple(range(k+1)),tuple((len(us)-1)*(k+1)+a for a in range(k,-1,-1))];ix+=[1,0]
    o=mk('boot.'+sd,vs,fs,[TAN,CAPM],sub=1,idx=ix,bone='DEF-foot.'+sd);footw(o,vs)
    out=[(half(yt+(yb_-yt)*u)+.035,yt+(yb_-yt)*u) for u in us];ring=[(0,yt-.04)]+out+[(0,yb_+.04)]+[(-w,y) for w,y in out[::-1]]
    def slab(n,rg,z0,z1,m):
        N=len(rg);vs=[pt(x,y,z0) for x,y in rg]+[pt(x,y,z1) for x,y in rg]+[pt(0,y,z0) for x,y in rg]+[pt(0,y,z1) for x,y in rg];fs=[]
        for i in range(N):b=(i+1)%N;fs+=[(i,b,N+b,N+i),(i,2*N+i,2*N+b,b),(N+i,N+b,3*N+b,3*N+i)]
        fm(n,vs,fs,m)
    slab('bootsole.'+sd,ring,.055,.165,SOB)
    for i in range(7): # lugs
        y0=yt+.05+i*.245;y1=y0+.15
        if y1>yb_:y1=yb_-.01
        if y0>yb_-.05:continue
        rg=[(half(y)+.03,y) for y in(y0,(y0+y1)/2,y1)]+[(-half(y)-.03,y) for y in(y1,(y0+y1)/2,y0)];slab(f'lug{i}.'+sd,rg,.010,.07,SOB)
    def ft(n,pts,rd,m):o=tube(n,pts,rd,m);footw(o,[v.co for v in o.data.vertices])
    ft('bootseam.'+sd,[top(.262,math.pi*a/24,.016) for a in range(25)],.012,LCE)
    for i,u in enumerate((.36,.42,.48,.54,.60)):ft(f'bootlace{i}.'+sd,[top(u+(.018 if (j%2) else 0),math.radians(dg),.016) for j,dg in enumerate((60,74,90,106,120))],.017,LCE)
# ---- clamp meter, same grip as the tumbler
def hb(n,c,w,h,d,m,bev=.03):
    vs=[c+Vector((x*w/2,-y*h/2,z*d/2)) for x in(-1,1) for y in(-1,1) for z in(-1,1)];fs=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)];o=mk(n,vs,fs,m,sub=0,bone='DEF-hand.R');b=o.modifiers.new('B','BEVEL');b.width=bev;b.segments=3
    for p in o.data.polygons:p.use_smooth=False
    return o
mc=gc+Vector((0,0,.06));CM=mat('meter_red',(.60,.035,.02),.4);LCD=mat('meter_lcd',(.42,.50,.36),.3)
hb('meter_body',mc,.34,.92,.22,BK,.05);hb('meter_front',mc+Vector((0,.06,-.10)),.27,.66,.05,CM,.02);hb('meter_lcd',mc+Vector((0,-.10,-.13)),.21,.17,.02,LCD,.008)
def ring_(n,c,R,rd,m,a0,a1):
    o=tube(n,[c+Vector((R*math.cos(a0+(a1-a0)*i/24),-R*math.sin(a0+(a1-a0)*i/24),0)) for i in range(25)],rd,m);o.vertex_groups[0].name='DEF-hand.R';return o
jc=mc+Vector((0,-.64,0));ring_('meter_jaw1',jc,.20,.055,CM,math.radians(92),math.radians(262));ring_('meter_jaw2',jc,.20,.055,CM,math.radians(-82),math.radians(88))
dial=[mc+Vector((.075*math.cos(a*math.tau/20),.16+.075*math.sin(a*math.tau/20),z)) for z in(-.12,-.155) for a in range(20)];mk('meter_dial',dial,[(a,(a+1)%20,20+(a+1)%20,20+a) for a in range(20)]+[tuple(range(20,40))],BK,sub=0,bone='DEF-hand.R')
for o in rig.children:
    if o.name.startswith('tea_'):o.hide_render=True;o.hide_set(True)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/toon/murugan.blend')

