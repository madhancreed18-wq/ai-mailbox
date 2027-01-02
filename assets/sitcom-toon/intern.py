"""Dress the face-rigged male as Karthik: open-neck factory shirt, hair, ears, ID card, wheat-brown skin."""
import bpy,bmesh,math,random
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
random.seed(4)
bpy.ops.wm.open_mainfile(filepath='/home/claude/toon/karthik_face.blend',use_scripts=False)
D=bpy.data.objects;rig=D['rig'];H=D['head'];S=D['hoodieSweer'];S.name='shirt';col=bpy.context.scene.collection
D['eyelasshes'].visible_shadow=False
def mat(n,c,r=.7):
    m=bpy.data.materials.new(n);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;return m
SHIRT=mat('shirt_blue',(.10,.235,.46));
nt_=SHIRT.node_tree;N_=nt_.nodes;tc=N_.new('ShaderNodeTexCoord');sp=N_.new('ShaderNodeSeparateXYZ');nt_.links.new(tc.outputs['Generated'],sp.inputs[0])
def line(ax,f,w):
    a=N_.new('ShaderNodeMath');a.operation='MULTIPLY';a.inputs[1].default_value=f;nt_.links.new(sp.outputs[ax],a.inputs[0])
    b=N_.new('ShaderNodeMath');b.operation='FRACT';nt_.links.new(a.outputs[0],b.inputs[0])
    c=N_.new('ShaderNodeMath');c.operation='LESS_THAN';c.inputs[1].default_value=w;nt_.links.new(b.outputs[0],c.inputs[0]);return c
ad=N_.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.5
l1,l2=line(0,24,.16),line(2,9,.16);nt_.links.new(l1.outputs[0],ad.inputs[0]);h_=N_.new('ShaderNodeMath');h_.operation='MULTIPLY';h_.inputs[1].default_value=.5;nt_.links.new(l2.outputs[0],h_.inputs[0]);nt_.links.new(h_.outputs[0],ad.inputs[2])
mi_=N_.new('ShaderNodeMix');mi_.data_type='RGBA';mi_.inputs[6].default_value=(.62,.72,.80,1);mi_.inputs[7].default_value=(.06,.16,.36,1);nt_.links.new(ad.outputs[0],mi_.inputs[0]);nt_.links.new(mi_.outputs[2],N_['Principled BSDF'].inputs['Base Color'])
TRIM=mat('shirt_trim',(.50,.61,.71));PANT=mat('pant_khaki',(.25,.17,.095));HAIR=mat('hair_black',(.014,.011,.010),.62)
BTN=mat('button',(.75,.78,.82),.35);LAN=mat('lanyard',(.75,.13,.05),.6);CARD=mat('card',(.9,.9,.88),.35);CARDH=mat('card_head',(.03,.16,.42),.4);PH=mat('card_photo',(.42,.27,.19),.5)
for n in('hoodieaccecory','hoodieaccecory.001','hoodiStraps','pantsStraps','hoodiepoket'):bpy.data.objects.remove(D[n])
for n in('sweterPants','pocets'):
    D[n].data.materials.clear();D[n].data.materials.append(PANT)
# ---- skin
T=(.80,.63,.50)
M=H.data.materials[0];EM=M.copy();en=EM.node_tree;eb=en.nodes['Principled BSDF'];eg=en.nodes.new('ShaderNodeGamma');eg.inputs[1].default_value=1.7;en.links.new(eb.inputs['Base Color'].links[0].from_socket,eg.inputs[0]);eh=en.nodes.new('ShaderNodeHueSaturation');eh.inputs['Saturation'].default_value=.45;eh.inputs['Value'].default_value=1.35;en.links.new(eg.outputs[0],eh.inputs['Color']);en.links.new(eh.outputs[0],eb.inputs['Base Color']);D['eyes'].data.materials[0]=EM
nt=M.node_tree;b=nt.nodes['Principled BSDF'];src=b.inputs['Base Color'].links[0].from_socket
mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;mx.inputs[7].default_value=(*T,1)
nt.links.new(src,mx.inputs[6]);nt.links.new(mx.outputs[2],b.inputs['Base Color'])
SK=(.52,.285,.185);bpy.data.materials['Material.007'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*SK,1);SKIN=mat('ear_skin',(.40,.205,.13),.6)
# ---- shirt body: bake multires, cut hood off, build the yoke up to the neck
bpy.context.view_layer.objects.active=S
m=[m for m in S.modifiers if m.type=='MULTIRES'][0];m.levels=2;bpy.ops.object.modifier_apply(modifier=m.name)
S.data.materials.clear();S.data.materials.append(SHIRT);S.data.materials.append(TRIM)
bm=bmesh.new();bm.from_mesh(S.data);bm.transform(S.matrix_world)
no=Vector((0,-.30,1)).normalized();pc=Vector((0,.3,9.0))
bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=pc,plane_no=no,clear_outer=True)
# drop loose inner shells left by the hood lining
E=[e for e in bm.edges if e.is_boundary and all(v.co.z>8.7 for v in e.verts)]
adj={}
for e in E:
    for v in e.verts:adj.setdefault(v,[]).append(e)
loops=[];seen=set()
for e in E:
    if e in seen:continue
    st=[e];seen.add(e);c=[]
    while st:
        q=st.pop();c.append(q)
        for v in q.verts:
            for x in adj[v]:
                if x not in seen:seen.add(x);st.append(x)
    loops.append(c)
loops.sort(key=len,reverse=True);print('neck loops',[len(l) for l in loops]);E=loops[0]
C=Vector((0,.37,0));dl=bm.verts.layers.deform.active;g3=S.vertex_groups['DEF-spine.003'].index
R0={v:v.co.copy() for e in E for v in e.verts};cur=E;orig={v:v for v in R0}
for k,t in enumerate((.35,.7,1.)):
    r=bmesh.ops.extrude_edge_only(bm,edges=cur)['geom'];old={v for e in cur for v in e.verts};nv=[g for g in r if isinstance(g,bmesh.types.BMVert)]
    for v in nv:
        s=next(e.other_vert(v) for e in v.link_edges if e.other_vert(v) in old);o=orig[s];orig[v]=o;p=R0[o]
        a=math.atan2(p.y-C.y,p.x);tg=Vector((.46*math.cos(a),C.y+.43*math.sin(a),9.10+.30*(.45*math.sin(a))-.06*max(0,-math.sin(a))))
        v.co=p.lerp(tg,t);v.co.z+=.05*math.sin(t*math.pi)
        w=v[dl]
        for i in list(w.keys()):w[i]=w[i]*(1-t)
        w[g3]=w.get(g3,0)+t
    for f in r:
        if isinstance(f,bmesh.types.BMFace):f.smooth=True
    cur=[g for g in r if isinstance(g,bmesh.types.BMEdge) and all(v in nv for v in g.verts)]
bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
bm.transform(S.matrix_world.inverted());bm.to_mesh(S.data);bm.free()
def tree(o):
    b=bmesh.new();b.from_mesh(o.data);b.transform(o.matrix_world);t=BVHTree.FromBMesh(b);b.free();return t
TS=tree(S);TH=tree(H)
def fy(x,z,off=.02):
    h=TS.ray_cast(Vector((x,-5,z)),Vector((0,1,0)));return (h[0].y if h[0] else -.5)-off
def mk(n,vs,fs,ms,wt=None,sub=1,solid=0,bone=None,idx=None):
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(v) for v in vs],[],fs);o=bpy.data.objects.new(n,me);col.objects.link(o)
    for m in(ms if isinstance(ms,list) else [ms]):me.materials.append(m)
    for i,p in enumerate(me.polygons):
        p.use_smooth=True
        if idx:p.material_index=idx[i]
    o.parent=rig
    if bone:g=o.vertex_groups.new(name=bone);g.add(range(len(vs)),1,'REPLACE')
    else: # copy nearest shirt weights
        kd=__import__('mathutils').kdtree.KDTree(len(S.data.vertices))
        for v in S.data.vertices:kd.insert(S.matrix_world@v.co,v.index)
        kd.balance();gs={}
        for i,p in enumerate(vs):
            q=kd.find(wt[i] if wt else p)[1]
            for g in S.data.vertices[q].groups:
                nm=S.vertex_groups[g.group].name;gs.setdefault(nm,o.vertex_groups.new(name=nm) if nm not in gs else gs[nm]).add([i],g.weight,'REPLACE')
    if solid:m=o.modifiers.new('So','SOLIDIFY');m.thickness=solid;m.offset=0
    if sub:m=o.modifiers.new('Su','SUBSURF');m.levels=m.render_levels=sub
    a=o.modifiers.new('Ar','ARMATURE');a.object=rig;return o
def patch(n,f,nu,nv,m,**k):
    vs=[f(i/nu,j/nv) for j in range(nv+1) for i in range(nu+1)];fs=[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)];return mk(n,vs,fs,m,**k)
def P(x,z,off=.02):return Vector((x,fy(x,z,off),z))
zn=8.93
patch('placket',lambda u,v:P(-.10+.20*u,zn-(zn-6.36)*v,.022),4,40,TRIM,solid=.02)
patch('pocket',lambda u,v:P(.33+.46*u,7.92-(.55+.07*(1-abs(2*u-1)))*v,.035),8,8,TRIM,solid=.025,wt=[P(.33+.20*(i%9)/8,7.92-.55*(i//9)/8) for i in range(81)])
def disc(n,c,r,m,off=.05,k=12):
    vs=[c+Vector((0,-off,0))]+[c+Vector((r*math.cos(a*2*math.pi/k),-off*.6,r*math.sin(a*2*math.pi/k))) for a in range(k)]+[c+Vector((r*math.cos(a*2*math.pi/k),.02,r*math.sin(a*2*math.pi/k))) for a in range(k)]
    fs=[(0,1+(a+1)%k,1+a) for a in range(k)]+[(1+a,1+(a+1)%k,1+k+(a+1)%k,1+k+a) for a in range(k)];return mk(n,vs,fs,m,wt=[c]*len(vs),sub=0)
for i,z in enumerate((8.82,8.35,7.88,7.41,6.94,6.5)):disc(f'button{i}',P(0,z,.04),.042,BTN,.02)
# ---- collar: stand + folded leaf, open at the front
def coll(u,v):
    gap=math.radians(7);a=-math.pi/2+gap+(2*math.pi-2*gap)*u;fr=max(0,-math.sin(a))**3
    # v 0 inside base -> .35 top fold -> 1 leaf tip
    if v<=.34:t=v/.34;r=(.445,.415);z=9.06+.21*t-.10*fr*(t*.3+.7)
    else:t=(v-.34)/.66;r=(.46+.20*t,.43+.18*t);z=9.27-.10*fr*.95-(.27+.16*fr)*t
    x=r[0]*math.cos(a);y=.37+r[1]*math.sin(a)
    if v>.34:y-=.13*fr*min(1,t*1.6);z+=.02*fr
    z+=.28*(r[1]*math.sin(a))
    if v>.34:x+=math.copysign(.10*fr*t,math.cos(a)) if fr>.3 else 0
    return Vector((x,y,z))
c=patch('collar',coll,48,10,TRIM,solid=.03,bone='DEF-spine.003')
# ---- lanyard + card
def lan(sx):
    def f(u,v):
        x=sx*(.315*(1-v)+.015);z=9.03-1.56*v
        q=P(x+(u-.5)*.075,z,.05);return q
    return f
patch('lanL',lan(1),2,24,LAN,solid=.012);patch('lanR',lan(-1),2,24,LAN,solid=.012)
yc=min(fy(0,z,.085) for z in(7.45,7.1,6.75));zc=7.42
def box(n,x0,x1,z0,z1,y,d,m):
    vs=[Vector((x,yy,z)) for yy in(y-d,y) for x in(x0,x1) for z in(z0,z1)];fs=[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(1,3,7,5),(0,4,6,2)]
    o=mk(n,vs,fs,m,wt=[P(0,7.1)]*8,sub=0);o.modifiers.new('B','BEVEL').width=.006;[setattr(p,'use_smooth',False) for p in o.data.polygons];return o
box('clip',-.035,.035,zc,zc+.09,yc,.03,BTN);box('card',-.24,.24,zc-.66,zc,yc,.025,CARD);box('cardhead',-.24,.24,zc-.15,zc,yc-.022,.008,CARDH);box('photo',-.10,.10,zc-.42,zc-.19,yc-.022,.008,PH)
for i in range(2):box(f'line{i}',-.15+.04*i,.15-.04*i,zc-.51-.07*i,zc-.48-.07*i,yc-.022,.008,CARDH)

# ---- INTERN badge
def text(n,t,c,size,m,wt,bone=None):
    cu=bpy.data.curves.new(n,'FONT');cu.body=t;cu.size=size;cu.align_x='CENTER';cu.align_y='CENTER';cu.extrude=.004;o=bpy.data.objects.new(n,cu);col.objects.link(o);bpy.context.view_layer.update()
    me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o)
    vs=[c+Vector((v.co.x,-v.co.z,v.co.y)) for v in me.vertices];return mk(n,vs,[tuple(p.vertices) for p in me.polygons],m,wt=[wt]*len(vs),sub=0)
for n in('line0','line1'):bpy.data.objects.remove(D[n])
text('badge_text','INTERN',Vector((0,yc-.030,zc-.55)),.118,LAN,P(0,7.1))
# ---- pocket: two pens and a line tester
def rod(n,c,rad,z0,z1,m):
    k=12;vs=[Vector((c.x+rad*math.cos(a*math.tau/k),c.y+rad*math.sin(a*math.tau/k),z)) for z in(z0,z1) for a in range(k)];fs=[(a,(a+1)%k,k+(a+1)%k,k+a) for a in range(k)]+[tuple(range(k-1,-1,-1)),tuple(range(k,2*k))]
    return mk(n,vs,fs,m,wt=[P(.43,7.8)]*len(vs),sub=0)
RED=mat('pen_red',(.65,.03,.03),.35);BLU=mat('pen_blue',(.02,.08,.5),.35);YEL=mat('tester_yellow',(.95,.55,.02),.3);MET=mat('metal',(.6,.6,.62),.3)
for x,m,t in((.42,BLU,8.10),(.53,RED,8.07)):
    c=P(x,7.9,.03);rod(f'pen{x}',c,.030,7.55,t,m);rod(f'penclip{x}',c+Vector((0,-.035,0)),.010,7.86,t-.03,MET)
c=P(.67,7.9,.03);rod('tester',c,.042,7.55,8.16,YEL);rod('testercap',c,.030,8.16,8.21,MET)
# ---- shirt tucked into high-waist trousers, belt, ankle-high hems, white socks
if 'pocets' in D:bpy.data.objects.remove(D['pocets'])
b=bmesh.new();b.from_mesh(S.data);b.transform(S.matrix_world)
lo=[v for v in b.verts if v.co.z<6.25 and abs(v.co.x)<2];cy=.30
for v in lo:
    t=min(1,(6.25-v.co.z)/.25);q=Vector((v.co.x,v.co.y-cy,0))*(1-.16*t);v.co.x=q.x;v.co.y=q.y+cy
b.transform(S.matrix_world.inverted());b.to_mesh(S.data);b.free()
SEC={}
def rad(a,z=6.33):
    d=Vector((math.cos(a),math.sin(a),0));h=TS.ray_cast(Vector((0,cy,z))+d*2.2,-d);return (h[0]-Vector((0,cy,z))).length if h[0] else .9
Q=D['sweterPants'];bpy.context.view_layer.objects.active=Q
for m in list(Q.modifiers):
    if m.type=='MULTIRES':m.levels=min(3,m.render_levels);bpy.ops.object.modifier_apply(modifier=m.name)
W=Q.matrix_world.copy();Wi=W.inverted();top=max((W@v.co).z for v in Q.data.vertices);print('pant top',top)
for v in Q.data.vertices:
    p=W@v.co
    if p.z>5.35:
        t=(p.z-5.35)/(top-5.35);t=t*t*(3-2*t);a=math.atan2(p.y-cy,p.x);R=math.hypot(p.x,p.y-cy);R=R+(max(rad(a)+.045,0)-R)*t
        p=Vector((R*math.cos(a),cy+R*math.sin(a),p.z+.30*t))
    elif p.z<2.2:p.z=1.30+(p.z-.71)*(2.2-1.30)/(2.2-.71)
    v.co=Wi@p
k=64;zb=6.24;vs=[];fs=[]
for a in range(k):
    q=a*math.tau/k;R=rad(q)
    for dr,z in((.05,zb),(.095,zb),(.095,zb+.19),(.05,zb+.19)):vs.append(Vector(((R+dr)*math.cos(q),cy+(R+dr)*math.sin(q),z)))
for a in range(k):
    for j in range(4):fs.append((a*4+j,((a+1)%k)*4+j,((a+1)%k)*4+(j+1)%4,a*4+(j+1)%4))
BELT=mat('belt',(.035,.018,.010),.4);mk('belt',vs,fs,BELT,sub=0)
yb=cy-rad(-math.pi/2)-.11;box('buckle',-.14,.14,zb-.02,zb+.21,yb,.03,MET)
for v in D['buckle'].vertex_groups:pass
SOCK=mat('sock',(.85,.86,.88),.9)
for sx,sd in((1,'L'),(-1,'R')):
    vs=[];fs=[];k=20;zs=(.50,.75,1.0,1.25,1.5,1.62)
    bn=rig.data.bones['shin_fk.'+sd];h0,t0=bn.head_local,bn.tail_local
    for z in zs:
        u=(h0.z-z)/(h0.z-t0.z);c=h0.lerp(t0,u)
        for a in range(k):q=a*math.tau/k;vs.append(Vector((c.x+.205*math.cos(q),c.y-.02+.225*math.sin(q),z)))
    for j in range(len(zs)-1):
        for a in range(k):fs.append((j*k+a,j*k+(a+1)%k,(j+1)*k+(a+1)%k,(j+1)*k+a))
    mk('sock.'+sd,vs,fs,SOCK,bone='DEF-shin.'+sd+'.001' if 'DEF-shin.'+sd+'.001' in rig.data.bones else 'DEF-shin.'+sd)
bpy.data.materials['Material.001'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.02,.02,.022,1)
# ---- face: bigger rounder eyes, innocent rest look
EC={1:Vector((.252,-.431,10.126)),-1:Vector((-.252,-.431,10.126))}
def eyemap(p):
    c=EC[1 if p.x>0 else -1];d=p-c;rr=math.hypot(d.x,d.z)
    if p.y>-.15 or rr>.36:return p
    t=1 if rr<.18 else 1-(rr-.18)/.18;t=t*t*(3-2*t);return c+d*(1+.32*t)
def remap(o,f):
    M_=o.matrix_world;Mi=M_.inverted();sk=o.data.shape_keys
    for kb in(sk.key_blocks if sk else [o.data]):
        for v in(kb.data if sk else kb.vertices):v.co=Mi@f(M_@v.co)
    if sk:
        for v,w in zip(o.data.vertices,sk.key_blocks[0].data):v.co=w.co
def bake(o,mixd):
    K=o.data.shape_keys.key_blocks;n=len(K[0].data);d=[Vector() for _ in range(n)]
    for k_,w in mixd.items():
        if k_ in K:
            for i in range(n):d[i]+=(K[k_].data[i].co-K[0].data[i].co)*w
    for kb in K:
        if kb.name=='blink':continue
        for i in range(n):kb.data[i].co+=d[i]
for n in('head','eyelasshes','eyebrows'):bake(D[n],dict(eyeWide=.55,browSad=.35,browUp=.2))
for n in('head','eyes','eyelasshes'):remap(D[n],eyemap)
remap(D['eyebrows'],lambda p:p+Vector((0,-.012,.135)))
# ---- ears
for sx in(1,-1):
    h=TH.ray_cast(Vector((sx*4,.10,10.02)),Vector((-sx,0,0)));p=h[0];print('ear at',p)
    vs=[];fs=[];k=20;rg=((.92,-.04),(1.02,.05),(1.02,.095),(.92,.115),(.80,.10),(.70,.045),(.50,.02),(.2,.03))
    for r,o in rg:
        for a in range(k):
            q=a*2*math.pi/k;ry=.13*(1+.28*math.sin(q));vs.append(p+Vector((sx*(o+.045*math.cos(q)*r),math.cos(q)*ry*r+.02*math.sin(q)*r,math.sin(q)*.20*r)))
    for j in range(len(rg)-1):
        for a in range(k):f=(j*k+a,j*k+(a+1)%k,(j+1)*k+(a+1)%k,(j+1)*k+a);fs.append(f if sx<0 else f[::-1])
    f=tuple((len(rg)-1)*k+a for a in range(k));fs.append(f if sx<0 else f[::-1])
    mk('ear.'+('L' if sx>0 else 'R'),vs,fs,SKIN,bone='DEF-spine.006')

# ---- oiled side-part hair with one rebel cowlick
HAIR.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.38
hc=Vector((0,.08,10.28))
def sc(d,off):
    d=Vector(d).normalized();h=TH.ray_cast(hc+d*3,-d);return h[0]+d*off if h[0] else hc+d*.6
def scalp(az,el,off):
    a,e=math.radians(az),math.radians(el);return sc((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)),off)
import numpy as np
def low(az):
    a=abs((az+180)%360-180);return np.interp(a,[0,40,58,70,84,96,112,130,180],[52,47,34,6,-4,8,-14,-34,-42])
nu,nv=72,18;vs=[];fs=[]
for j in range(nv+1):
    for i in range(nu):az=i*360/nu;L=low(az);vs.append(scalp(az,L+(89.5-L)*(j/nv),.012+.055*min(1,j/4)**.7))
for j in range(nv):
    for i in range(nu):fs.append((j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i))
fs.append(tuple(nv*nu+i for i in range(nu)));mk('hair_cap',vs,fs,HAIR,bone='DEF-spine.006')
vs=[];fs=[]
def clump(path,w,h,tip=.25,root=.45):
    n=len(path);k=8;b0=len(vs)
    for i,p in enumerate(path):
        t=(path[min(i+1,n-1)]-path[max(i-1,0)]).normalized();up=(p-hc).normalized();sd=t.cross(up).normalized();up=sd.cross(t)
        u=i/(n-1);q_=min(1,root+u*3)*(1-(1-tip)*max(0,(u-.55)/.45)**1.5)
        for a in range(k):q=a*math.tau/k;vs.append(p+sd*math.cos(q)*w*q_+up*math.sin(q)*h*q_)
    for i in range(n-1):
        for a in range(k):fs.append((b0+i*k+a,b0+i*k+(a+1)%k,b0+(i+1)*k+(a+1)%k,b0+(i+1)*k+a))
    fs.append(tuple(b0+a for a in range(k-1,-1,-1)));fs.append(tuple(b0+(n-1)*k+a for a in range(k)))
PX=.24
for c_ in range(15):  # combed over from the parting to his right
    y=-.66+1.12*c_/14;pth=[]
    for i in range(14):
        u=i/13;ang=math.radians(70+ (105 if c_<3 else 112)*u) # from parting over the crown and down the side
        x=math.cos(ang)*.75;z=math.sin(ang)*.75;fwd=(-.16*math.sin(u*math.pi) if c_<4 else 0)
        pth.append(sc((x,y*(1-.10*u)+fwd*.4,z+.02),.085+.055*math.sin(min(1,u*1.5+.1)*math.pi)*(1 if c_<9 else .6)))
    clump(pth,.062,.040,tip=.4,root=.6)
for c_ in range(13):  # short side of the parting
    y=-.56+1.0*c_/12;clump([sc((math.cos(math.radians(66-64*u))*.75,y*(1-.05*u),math.sin(math.radians(66-64*u))*.75),.082+.02*math.sin(u*math.pi)-.03*u**4) for u in[i/9 for i in range(10)]],.058,.032,tip=.4,root=.6)
for c_ in range(40):
    az=82+196*c_/39;L=low(az)+random.uniform(0,3);clump([scalp(az,64+(L-64)*u/9,.066+.02*math.sin(u/9*math.pi)-.04*(u/9)**4) for u in range(10)],.056,.028,tip=.4)
b=sc((.02,.42,.85),.06)
for dx,dy,hh in((.10,.16,.34),(-.05,.24,.27),(.20,.10,.20)):clump([b+Vector((dx*u*u,dy*u*u*1.1,hh*math.sin(u*1.9)/.946)) for u in[i/9 for i in range(10)]],.036,.026,tip=.12,root=1)
mk('hair_top',vs,fs,HAIR,bone='DEF-spine.006')
# ---- thick round spectacles, taped bridge
FR=mat('specs_black',(.010,.010,.012),.25);TAPE=mat('tape_white',(.88,.87,.82),.7)
GL=bpy.data.materials.new('lens');g=GL.node_tree;g.nodes.clear();ou=g.nodes.new('ShaderNodeOutputMaterial');tr=g.nodes.new('ShaderNodeBsdfTransparent');gs=g.nodes.new('ShaderNodeBsdfGlossy');gs.inputs['Roughness'].default_value=.08;mm=g.nodes.new('ShaderNodeMixShader');mm.inputs[0].default_value=.07
g.links.new(tr.outputs[0],mm.inputs[1]);g.links.new(gs.outputs[0],mm.inputs[2]);g.links.new(mm.outputs[0],ou.inputs[0])
GY=-.735;GZ=10.115;GX=.272;GR=.232
def tube(n,pts,rd,m,closed=False,k=10):
    N=len(pts);vs=[];fs=[]
    for i,p in enumerate(pts):
        t=(pts[(i+1)%N if closed else min(i+1,N-1)]-pts[(i-1)%N if closed else max(i-1,0)]).normalized();a_=Vector((0,1,0)) if abs(t.y)<.9 else Vector((0,0,1));sd=t.cross(a_).normalized();u_=sd.cross(t)
        for a in range(k):q=a*math.tau/k;vs.append(p+sd*math.cos(q)*rd+u_*math.sin(q)*rd)
    for i in range(N if closed else N-1):
        for a in range(k):fs.append((i*k+a,i*k+(a+1)%k,((i+1)%N)*k+(a+1)%k,((i+1)%N)*k+a))
    if not closed:fs+=[tuple(range(k-1,-1,-1)),tuple((N-1)*k+a for a in range(k))]
    o=mk(n,vs,fs,m,bone='DEF-spine.006',sub=0);o.visible_shadow=False;return o
for sx in(1,-1):
    tube(f'rim{sx}',[Vector((sx*GX+GR*math.cos(a*math.tau/40),GY+.10*abs(math.cos(a*math.tau/40))*(1 if sx*math.cos(a*math.tau/40)>0 else 0)**1,GZ+GR*.95*math.sin(a*math.tau/40))) for a in range(40)],.026,FR,True)
    vs_=[Vector((sx*GX+GR*math.cos(a*math.tau/40),GY+.10*max(0,sx*math.cos(a*math.tau/40)),GZ+GR*.95*math.sin(a*math.tau/40))) for a in range(40)]
    o=mk(f'lens{sx}',vs_,[tuple(range(40))],GL,bone='DEF-spine.006',sub=0);o.visible_shadow=False
    tube(f'temple{sx}',[Vector((sx*(GX+GR),GY+.10,GZ+.06)),Vector((sx*(GX+GR+.06),GY+.14,GZ+.07)),Vector((sx*.635,-.30,GZ+.06)),Vector((sx*.625,.04,GZ+.05)),Vector((sx*.61,.17,GZ-.03))],.024,FR)
tube('bridge',[Vector((x*.05,GY-.012*(1-x*x),GZ+.045+.02*(1-x*x))) for x in(-1,-.5,0,.5,1)],.026,FR)
tube('tape',[Vector((x*.030,GY-.012,GZ+.062)) for x in(-1,0,1)],.040,TAPE)
bpy.data.objects.remove(D['hair'])
# ---- bigger head, bigger ears: comic proportion
PV=Vector((0,.22,9.20));HS=1.24
def big(p,w=1):return PV+(p-PV)*(1+(HS-1)*w)
gi=H.vertex_groups['DEF-spine.006'].index;hw=[]
for v in H.data.vertices:
    t=sum(g.weight for g in v.groups);w=sum(g.weight for g in v.groups if g.group==gi);hw.append(w/t if t else 1)
M_=H.matrix_world;Mi=M_.inverted()
for kb in H.data.shape_keys.key_blocks:
    for i,v in enumerate(kb.data):v.co=Mi@big(M_@v.co,hw[i])
for v,w in zip(H.data.vertices,H.data.shape_keys.key_blocks[0].data):v.co=w.co
for o in list(bpy.data.objects):
    if o.type=='MESH' and o.parent==rig and o!=H and (o.name in('eyes','eyelasshes','eyebrows','tongue') or o.name.startswith(('ear.','hair_','lens','rim','temple','bridge','tape','teeth_'))):
        if o.name.startswith('ear.'):
            c=sum((v.co for v in o.data.vertices),Vector())/len(o.data.vertices);remap(o,lambda p:c+(p-c)*1.22)
        if o.name in('shirt',):continue
        remap(o,big);print('big',o.name)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/toon/karthik.blend')
