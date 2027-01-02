"""Raju: night-shift operator. Same rigged body, lanky and sleepy."""
M=open('/home/claude/toon/murugan.py').read()
def part(a,b=None):
    i=M.index('# ---- '+a);return M[i:M.index('# ---- '+b) if b else None]
exec(M[:M.index("# ---- colours")]);random.seed(21)
# ---- colours
CV=mat('work_shirt',(.30,.34,.37),.85);CT=mat('work_trim',(.20,.235,.26),.85);PN=mat('work_pant',(.022,.026,.036),.85);VO=mat('vest_orange',(.95,.16,.012),.65);SIL=mat('tape_silver',(.74,.76,.78),.28);LIM=mat('tape_lime',(.62,.80,.05),.5);BK=mat('tool_black',(.015,.015,.017),.45)
S.data.materials.clear();S.data.materials.append(CV);D['trousers'].data.materials[0]=PN
for m in H.data.materials[0].node_tree.nodes:
    if m.type=='MIX' and m.blend_type=='MULTIPLY':m.inputs[7].default_value=(.58,.42,.32,1)
SK=(.325,.155,.092);setcol(bpy.data.materials['Material.007'],SK,.6);setcol(bpy.data.materials['ear_skin'],(.255,.115,.068),.6)
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))))
cy=.30
def slim(p):
    if abs(p.x)>1.7 or p.z<4.0 or p.z>8.2:return p
    g=sm(4.2,5.6,p.z)*(1-sm(7.3,8.2,p.z));return Vector((p.x*(1-.11*g),cy+(p.y-cy)*(1-.12*g),p.z))
for n in('shirt','trousers'):remap(D[n],slim)
TS=tree(S);TT=tree(D['trousers'])
def rr(T,d,z):
    h=T.ray_cast(Vector((0,cy,z))+d*3,-d);return (h[0]-Vector((0,cy,z))).length if h[0] else 0
c0=M.index("def coll(u,v):");exec(M[c0:M.index("# ---- face: heavy")])
# ---- hi-vis vest, cut from the shirt itself so it bends with it
bm=bmesh.new();bm.from_mesh(S.data);bm.transform(S.matrix_world);bm.normal_update()
def cut(co,no,keep=None):
    g=[f for f in bm.faces if keep is None or keep(f)];ge=list({x for f in g for x in list(f.verts)+list(f.edges)})+g;bmesh.ops.bisect_plane(bm,geom=ge,plane_co=co,plane_no=no)
for z in(6.50,6.98,7.04,7.24,7.30):cut((0,0,z),(0,0,1))
for x in(1.17,-1.17):cut((x,0,0),(1,0,0))
for x in(.58,.64,.84,.90):
    for s_ in(1,-1):cut((s_*x,0,0),(1,0,0),lambda f:f.calc_center_median().z>7.2)
front=lambda f:f.calc_center_median().y<.25
Vn=[Vector((s_*.075,0,7.35)) for s_ in(1,-1)]
for s_ in(1,-1):
    cut((s_*.06,0,0),(1,0,0),front);d=Vector((s_*.44,0,1.55)).normalized();cut((s_*.06,0,7.45),(d.z,0,-d.x),lambda f:front(f) and f.calc_center_median().z>7.3)
cut((0,0,9.02),(0,-.30,1))
def inside(f):
    c=f.calc_center_median()
    if abs(c.x)>1.17 or c.z<6.50:return False
    if (c-Vector((0,0,9.02))).dot(Vector((0,-.30,1)))>0:return False
    if c.y<.25:
        lim=.06+max(0,c.z-7.45)*.44/1.55
        if abs(c.x)<lim:return False
    elif abs(c.x)<.42 and c.z>8.95:return False
    return True
bmesh.ops.delete(bm,geom=[f for f in bm.faces if not inside(f)],context='FACES')
for f in bm.faces:
    c=f.calc_center_median();f.smooth=True;f.material_index=0;ax=abs(c.x)
    if 6.98<c.z<7.30:f.material_index=1 if 7.04<c.z<7.24 else 2
    elif c.z>7.30 and .58<ax<.90:f.material_index=1 if .64<ax<.84 else 2
# keep the biggest shell only
bm.normal_update();cen=Vector((0,cy,0))
for v in bm.verts:
    n=v.normal.copy();out=Vector((v.co.x,v.co.y-cy,0))
    if v.co.z<8.5 and n.dot(out)<0:n=-n
    v.co+=n*.055
bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.012)
for it in range(14):
    mv={}
    for v in bm.verts:
        nb=[e.other_vert(v) for e in v.link_edges if e.is_boundary]
        if len(nb)==2 and v.co.z>6.6:mv[v]=v.co.lerp((nb[0].co+nb[1].co)/2,.5)
    for v,c in mv.items():v.co=c
bot=[e for e in bm.edges if e.is_boundary and all(abs(v.co.z-6.50)<.06 for v in e.verts)]
ext=bmesh.ops.extrude_edge_only(bm,edges=bot)['geom']
for v in[g for g in ext if isinstance(g,bmesh.types.BMVert)]:
    d=Vector((v.co.x,v.co.y-cy,0)).normalized();R=max(Vector((v.co.x,v.co.y-cy,0)).length,rr(TT,d,6.20)+.13,rr(TT,d,6.05)+.13,rr(TT,d,6.34)+.13);v.co=Vector((d.x*R,cy+d.y*R,6.08))
bm.transform(S.matrix_world.inverted());ve=S.copy();ve.data=S.data.copy();ve.name='vest';ve.data.materials.clear()
for m in(VO,SIL,LIM):ve.data.materials.append(m)
bm.to_mesh(ve.data);bm.free();col.objects.link(ve)
for m in list(ve.modifiers):
    if m.type!='ARMATURE':ve.modifiers.remove(m)
so=ve.modifiers.new('So','SOLIDIFY');so.thickness=.022;so.offset=1
# ---- face: long, narrow, worn out
for n in('head','eyelasshes','eyebrows'):bake(D[n],dict(eyeWide=-.55,browSad=.35,browUp=.10,blink=.34))
def face(p):
    w=(1-sm(9.62,10.02,p.z))*sm(9.0,9.3,p.z);return Vector((p.x*(1-.10*w),p.y,p.z-.10*w*(1-sm(9.35,9.9,p.z))))
for n in('head','teeth_upper','teeth_lower','tongue'):remap(D[n],face)
remap(D['eyebrows'],lambda p:Vector((p.x,p.y-.03+.05*sm(.22,.56,abs(p.x)),p.z-.03)))
TH=tree(H)
# tired bags under the eyes
BAG=mat('eye_bag',(.185,.075,.055),.7)
def fs_(x,z,o):h=TH.ray_cast(Vector((x,-4,z)),Vector((0,1,0)));return Vector((x,(h[0].y if h[0] else -.8)-o,z))
for sx in(1,-1):
    vs=[];fs=[]
    for i in range(15):
        u=i/14;x=.315+.165*(u*2-1);zt=10.115-.070*math.sin(u*math.pi);th=.040*math.sin(u*math.pi)
        for t in(0,.5,1):vs.append(fs_(sx*x,zt-th*t,.010+.014*math.sin(t*math.pi)*math.sin(u*math.pi)))
    for i in range(14):
        for j in range(2):fs.append((i*3+j,i*3+j+1,(i+1)*3+j+1,(i+1)*3+j))
    mk(f'eyebag{sx}',vs,fs,BAG,bone='DEF-spine.006',sub=1)
# ---- hair: uncombed, pushed out by the helmet
h_=part('hair: receding','the moustache');h0=h_[:h_.index("nu,nv=72,18")].replace("[62,64,70,56,24,-10,-10,-10,-30,-36]","[50,48,46,38,16,-14,-16,-12,-40,-50]");exec(h0)
exec(h_[h_.index("nu,nv=72,18"):h_.index("vs=[];fs=[]\nfor c_ in range(17)")])
HB.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.016,.012,.010,1)
vs=[];fs=[]
for c_ in range(40):
    az=54+252*c_/39+random.uniform(-4,4);L=low(az)-random.uniform(0,11);fl=random.uniform(.02,.15);sw=random.uniform(-9,9)
    clump([scalp(az+sw*(u/9)**2,34+(L-34)*u/9,.07+.03*math.sin(u/9*math.pi)+fl*(u/9)**3) for u in range(10)],.070,.042,tip=.12)
mk('hair_side',vs,fs,HB,bone='DEF-spine.006')
vs=[];fs=[]
for x0,x1,ln in((-.30,-.40,.36),(-.17,-.30,.46),(-.03,-.17,.42),(.10,.02,.50),(.22,.17,.38),(.33,.36,.30)):
    clump([fs_(x0+(x1-x0)*(u/9)**1.3,11.02-ln*u/9,.07+.05*math.sin(u/9*math.pi)) for u in range(10)],.066,.040,tip=.10,root=.8)
mk('hair_back',vs,fs,HB,bone='DEF-spine.006')
# ---- thin moustache
mu=part('the moustache','reflective tape').replace("for lay in range(3)","for lay in range(1)").replace("clump(pth,.040,.030,tip=.18,root=.7)","clump(pth,.017,.014,tip=.3,root=.5)").replace(".030+.022*lay+.016","0.012+.022*lay+.006").replace("u*(.34-.05*u0)","u*(.22-.05*u0)").replace("z=9.735","z=9.70").replace(".085*max(0,u-.62)**1.2*2.2","0");exec(mu)
# ---- helmet, blue, tipped back
hz=part('safety helmet','tea tumbler');hz=hz[hz.index("HEL=mat"):].replace("(.92,.52,.015)","(.03,.17,.52)");exec(hz)
def tip(p):
    a=math.radians(-9);c=Vector((0,.3,10.9));d=p-c;return c+Vector((d.x,d.y*math.cos(a)-d.z*math.sin(a),d.y*math.sin(a)+d.z*math.cos(a)))+Vector((0,.04,.05))
for n in('helmet','helmet_brim'):remap(D[n],tip)
# ---- corded ear plugs round the neck
CORD=mat('plug_cord',(.08,.30,.75),.5);PLUG=mat('plug_foam',(.95,.42,.02),.8);TV=tree(D['vest'])
def fv(x,z,o):
    ys=[h[0].y for h in(TV.ray_cast(Vector((x,-5,z)),Vector((0,1,0))),TS.ray_cast(Vector((x,-5,z)),Vector((0,1,0)))) if h[0]];return Vector((x,min(ys)-o,z))
for sx,zb in((1,7.95),(-1,7.72)):
    pts=[fv(sx*(.34-.20*(i/14)),9.0-(9.0-zb)*i/14,.045) for i in range(15)];tube(f'cord{sx}',pts,.016,CORD);e=pts[-1]
    o=tube(f'plug{sx}',[e+Vector((0,-.01,.02)),e+Vector((0,-.01,-.06)),e+Vector((0,-.01,-.15))],.052,PLUG)
    for n in(f'cord{sx}',f'plug{sx}'):
        q=D[n];g=q.vertex_groups[0];g.name='DEF-spine.003'
# ---- boots
bt=part('steel-toe safety boots','clamp meter').replace("(.30,.155,.055)","(.035,.033,.034)").replace("(.80,.55,.06)","(.45,.45,.46)");exec(bt)
# ---- phone in the right hand
mt=part('clamp meter');exec(mt[mt.index("def hb("):mt.index("mc=gc")]);gc=Vector((-4.70,.24,7.93))
SCR=bpy.data.materials.new('phone_screen');b=SCR.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.25,.55,.95,1);b.inputs['Emission Color'].default_value=(.35,.65,1,1);b.inputs['Emission Strength'].default_value=1.1
pc=gc+Vector((0,-.10,.19));hb('phone_body',pc,.44,.88,.06,BK,.025);hb('phone_screen',pc+Vector((0,0,-.034)),.39,.80,.01,SCR,.004)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/toon/raju.blend')
