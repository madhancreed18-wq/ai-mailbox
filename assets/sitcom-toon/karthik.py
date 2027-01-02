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
SHIRT=mat('shirt_blue',(.10,.235,.46));TRIM=mat('shirt_trim',(.07,.175,.36));PANT=mat('pant_navy',(.022,.035,.075));HAIR=mat('hair_black',(.014,.011,.010),.62)
BTN=mat('button',(.75,.78,.82),.35);LAN=mat('lanyard',(.75,.13,.05),.6);CARD=mat('card',(.9,.9,.88),.35);CARDH=mat('card_head',(.03,.16,.42),.4);PH=mat('card_photo',(.42,.27,.19),.5)
for n in('hoodieaccecory','hoodieaccecory.001','hoodiStraps','pantsStraps','hoodiepoket'):bpy.data.objects.remove(D[n])
for n in('sweterPants','pocets'):
    D[n].data.materials.clear();D[n].data.materials.append(PANT)
# ---- skin
T=(.80,.63,.50)
M=H.data.materials[0];EM=M.copy();D['eyes'].data.materials[0]=EM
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
zn=8.80
patch('placket',lambda u,v:P(-.10+.20*u,zn-(zn-5.75)*v,.022),4,40,TRIM,solid=.02)
patch('pocket',lambda u,v:P(.33+.46*u,7.92-(.55+.07*(1-abs(2*u-1)))*v,.035),8,8,TRIM,solid=.025,wt=[P(.33+.20*(i%9)/8,7.92-.55*(i//9)/8) for i in range(81)])
patch('pocket_flap',lambda u,v:P(.31+.50*u,7.96-.13*v,.058),8,3,SHIRT,solid=.025,wt=[P(.33+.20*(i%9)/8,7.92-.13*(i//9)/3) for i in range(36)])
def disc(n,c,r,m,off=.05,k=12):
    vs=[c+Vector((0,-off,0))]+[c+Vector((r*math.cos(a*2*math.pi/k),-off*.6,r*math.sin(a*2*math.pi/k))) for a in range(k)]+[c+Vector((r*math.cos(a*2*math.pi/k),.02,r*math.sin(a*2*math.pi/k))) for a in range(k)]
    fs=[(0,1+(a+1)%k,1+a) for a in range(k)]+[(1+a,1+(a+1)%k,1+k+(a+1)%k,1+k+a) for a in range(k)];return mk(n,vs,fs,m,wt=[c]*len(vs),sub=0)
for i,z in enumerate((8.45,7.90,7.35,6.80,6.25)):disc(f'button{i}',P(0,z,.04),.042,BTN,.02)
# ---- collar: stand + folded leaf, open at the front
def coll(u,v):
    gap=math.radians(15);a=-math.pi/2+gap+(2*math.pi-2*gap)*u;fr=max(0,-math.sin(a))**3
    # v 0 inside base -> .35 top fold -> 1 leaf tip
    if v<=.34:t=v/.34;r=(.445,.415);z=9.06+.21*t-.10*fr*(t*.3+.7)
    else:t=(v-.34)/.66;r=(.46+.20*t,.43+.18*t);z=9.27-.10*fr*.95-(.27+.16*fr)*t
    x=r[0]*math.cos(a);y=.37+r[1]*math.sin(a)
    if v>.34:y-=.13*fr*min(1,t*1.6);z+=.02*fr
    z+=.28*(r[1]*math.sin(a))
    if v>.34:x+=math.copysign(.10*fr*t,math.cos(a)) if fr>.3 else 0
    return Vector((x,y,z))
c=patch('collar',coll,48,10,SHIRT,solid=.03,bone='DEF-spine.003')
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
# ---- hair
hc=Vector((0,.08,10.28))
def scalp(az,el,off):
    """az 0=front(-y), +90 = +x; el from horizon"""
    a,e=math.radians(az),math.radians(el);d=Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))
    h=TH.ray_cast(hc+d*3,-d);return h[0]+d*off if h[0] else hc+d*.6
def low(az): # hairline elevation by azimuth
    a=abs((az+180)%360-180)
    return __import__('numpy').interp(a,[0,40,58,70,84,96,112,130,180],[50,48,36,6,-6,8,-14,-34,-42])
nu,nv=72,18
vs=[];fs=[]
for j in range(nv+1):
    for i in range(nu):
        az=i*360/nu;L=low(az);el=L+(89.5-L)*(j/nv);vs.append(scalp(az,el,.012+.075*min(1,j/4)**.7))
for j in range(nv):
    for i in range(nu):fs.append((j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i))
fs.append(tuple(nv*nu+i for i in range(nu)))
mk('hair_cap',vs,fs,HAIR,bone='DEF-spine.006')
# clumps swept back over the top, and short ones on the sides and back
vs=[];fs=[]
def clump(path,w,h,tip=.25):
    n=len(path);k=8;b0=len(vs)
    for i,p in enumerate(path):
        t=(path[min(i+1,n-1)]-path[max(i-1,0)]).normalized();up=(p-hc).normalized();sd=t.cross(up).normalized();up=sd.cross(t)
        u=i/(n-1);s=min(1,.45+u*3)*(1-(1-tip)*max(0,(u-.55)/.45)**1.5)
        for a in range(k):q=a*2*math.pi/k;vs.append(p+sd*math.cos(q)*w*s+up*math.sin(q)*h*s)
    for i in range(n-1):
        for a in range(k):fs.append((b0+i*k+a,b0+i*k+(a+1)%k,b0+(i+1)*k+(a+1)%k,b0+(i+1)*k+a))
    fs.append(tuple(b0+a for a in range(k-1,-1,-1)));fs.append(tuple(b0+(n-1)*k+a for a in range(k)))
def surf(x,y,off):
    h=TH.ray_cast(Vector((x,y,13)),Vector((0,0,-1)));return h[0]+Vector((0,0,1))*off if h[0] else None
for lay,(cnt,lift) in enumerate(((11,.07),(9,.13))):
    for c_ in range(cnt):
        x0=(c_/(cnt-1)*2-1)*(.47 if lay==0 else .36)+random.uniform(-.02,.02);pth=[]
        y0=-.47+.55*abs(x0)**1.6+random.uniform(-.03,.03);ln=(.95 if lay==0 else .7)*random.uniform(.9,1.1)
        for i in range(12):
            u=i/11;x=x0*(1+.12*u)+.05*math.sin(u*2.5+c_);y=y0+ln*u
            p=surf(x,y,lift+.13*math.sin(min(1,u*1.4+.25)*math.pi)*(1.2-abs(x0)))
            if p:pth.append(p)
        if len(pth)>5:clump(pth,.080,.058)
for c_ in range(54):
    az=46+268*c_/53+random.uniform(-2,2);L=low(az)+random.uniform(0,5);top=random.uniform(66,80)
    clump([scalp(az+random.uniform(-.5,.5)+5*math.sin(u/9*2),top+(L-top)*u/9,.07+.022*math.sin(u/9*math.pi)-.045*(u/9)**4) for u in range(10)],.058,.030,tip=.35)
mk('hair_top',vs,fs,HAIR,bone='DEF-spine.006')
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
bpy.data.objects.remove(D['hair'])
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/toon/karthik.blend')
