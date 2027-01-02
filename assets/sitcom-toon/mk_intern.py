s=open('karthik.py').read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b,1)
i=s.index("# ---- hair\n");pre=s[:i]
ears=s[s.index("# ---- ears"):s.index("bpy.data.objects.remove(D['hair'])")]
s=pre
# checked shirt, black shoes
r("TRIM=mat(","""
nt_=SHIRT.node_tree;N_=nt_.nodes;tc=N_.new('ShaderNodeTexCoord');sp=N_.new('ShaderNodeSeparateXYZ');nt_.links.new(tc.outputs['Generated'],sp.inputs[0])
def line(ax,f,w):
    a=N_.new('ShaderNodeMath');a.operation='MULTIPLY';a.inputs[1].default_value=f;nt_.links.new(sp.outputs[ax],a.inputs[0])
    b=N_.new('ShaderNodeMath');b.operation='FRACT';nt_.links.new(a.outputs[0],b.inputs[0])
    c=N_.new('ShaderNodeMath');c.operation='LESS_THAN';c.inputs[1].default_value=w;nt_.links.new(b.outputs[0],c.inputs[0]);return c
ad=N_.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.5
l1,l2=line(0,24,.16),line(2,9,.16);nt_.links.new(l1.outputs[0],ad.inputs[0]);h_=N_.new('ShaderNodeMath');h_.operation='MULTIPLY';h_.inputs[1].default_value=.5;nt_.links.new(l2.outputs[0],h_.inputs[0]);nt_.links.new(h_.outputs[0],ad.inputs[2])
mi_=N_.new('ShaderNodeMix');mi_.data_type='RGBA';mi_.inputs[6].default_value=(.62,.72,.80,1);mi_.inputs[7].default_value=(.06,.16,.36,1);nt_.links.new(ad.outputs[0],mi_.inputs[0]);nt_.links.new(mi_.outputs[2],N_['Principled BSDF'].inputs['Base Color'])
TRIM=mat(""")
r("(.07,.175,.36)","(.50,.61,.71)")
r("PANT=mat('pant_navy',(.022,.035,.075))","PANT=mat('pant_khaki',(.25,.17,.095))")
r("gap=math.radians(15)","gap=math.radians(7)")
r("zn=8.80","zn=8.93");r("zn-(zn-5.75)*v","zn-(zn-6.36)*v")
k=s.index("patch('pocket_flap'");s=s[:k]+s[s.index("\n",k)+1:]
r("(8.45,7.90,7.35,6.80,6.25)","(8.82,8.35,7.88,7.41,6.94,6.5)")
s+='''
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
lo=[v for v in b.verts if v.co.z<6.34 and abs(v.co.x)<2];cy=.30
for v in lo:
    t=min(1,(6.34-v.co.z)/.14);q=Vector((v.co.x,v.co.y-cy,0))*(1-.30*t);v.co.x=q.x;v.co.y=q.y+cy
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
'''
s+=ears
s+='''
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
'''
s=s.replace("patch('collar',coll,48,10,SHIRT","patch('collar',coll,48,10,TRIM").replace("EM=M.copy();","EM=M.copy();en=EM.node_tree;eb=en.nodes['Principled BSDF'];eg=en.nodes.new('ShaderNodeGamma');eg.inputs[1].default_value=1.7;en.links.new(eb.inputs['Base Color'].links[0].from_socket,eg.inputs[0]);eh=en.nodes.new('ShaderNodeHueSaturation');eh.inputs['Saturation'].default_value=.45;eh.inputs['Value'].default_value=1.35;en.links.new(eg.outputs[0],eh.inputs['Color']);en.links.new(eh.outputs[0],eb.inputs['Base Color']);")
open('intern.py','w').write(s)
