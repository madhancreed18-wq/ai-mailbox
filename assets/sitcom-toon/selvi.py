"""Selvi: production supervisor. Same face system and rig as the others, reshaped."""
M=open('/home/claude/toon/murugan.py').read();RJ=open('/home/claude/toon/raju.py').read()
def part(a,b=None):
    i=M.index('# ---- '+a);return M[i:M.index('# ---- '+b) if b else None]
exec(M[:M.index("# ---- colours")]);random.seed(5)
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))))
KU=mat('kurta',(.36,.030,.105),.8);KT=mat('kurta_trim',(.78,.50,.12),.55);LG=mat('leggings',(.66,.58,.46),.85);VO=mat('vest_lime',(.56,.78,.03),.65);SIL=mat('tape_silver',(.74,.76,.78),.28);LIM=mat('tape_orange',(.95,.20,.015),.5);BK=mat('tool_black',(.015,.015,.017),.45);GOLD=mat('gold',(.85,.50,.10),.25);MET=bpy.data.materials['metal']
S.data.materials.clear();S.data.materials.append(KU);D['trousers'].data.materials[0]=LG
for m in H.data.materials[0].node_tree.nodes:
    if m.type=='MIX' and m.blend_type=='MULTIPLY':m.inputs[7].default_value=(.80,.60,.465,1)
SK=(.50,.265,.168);setcol(bpy.data.materials['Material.007'],SK,.55);setcol(bpy.data.materials['ear_skin'],(.385,.19,.118),.55)
cy=.30
# ---- body
AX={s_:(rig.data.bones['upper_arm_fk.'+s_].head_local,rig.data.bones['forearm_fk.'+s_].head_local,rig.data.bones['forearm_fk.'+s_].tail_local) for s_ in 'LR'}
def fem(p):
    ax=abs(p.x);A,B,C=AX['L' if p.x>0 else 'R'];q=p.copy()
    if ax>1.0 and p.z>7.3:          # slimmer sleeves
        x=p.x;c=A.lerp(B,(x-A.x)/(B.x-A.x)) if ax<abs(B.x) else B.lerp(C,(x-B.x)/(C.x-B.x));k=.70;t=sm(1.0,1.75,ax);f=1+(k-1)*t;q=Vector((p.x,c.y+(p.y-c.y)*f,c.z+(p.z-c.z)*f))
    if ax<1.75:
        t=1-sm(1.25,1.75,ax);w=math.exp(-((p.z-6.85)/.85)**2);q.x*=1-.20*w*t-.07*t*sm(7.3,8.2,p.z);q.y=cy+(q.y-cy)*(1-.17*w*t)
        if p.y<.15:
            g=math.exp(-((p.z-7.78)/.42)**2)*(math.exp(-((ax-.43)/.34)**2));q.y-=.17*g*sm(.15,-.15,p.y) if 0 else .17*g*(1-sm(-.15,.15,p.y))
    return q
remap(D['shirt'],fem)
TO=tree(D['trousers']);T_=rig.data.bones['thigh_fk.L'];Sh=rig.data.bones['shin_fk.L']
def axis(z):
    b=T_ if z>T_.tail_local.z else Sh;h,t=b.head_local,b.tail_local;return h.lerp(t,(h.z-z)/(h.z-t.z))
def legs_(p):
    if p.z>4.6:return p
    c=axis(p.z);s_=1 if p.x>0 else -1;t=1-sm(3.9,4.6,p.z);k=float(np.interp(p.z,[.5,1.2,2.2,3.4,4.5],[.56,.56,.68,.74,.85]));k=1+(k-1)*t;return Vector((s_*(c.x+(abs(p.x)-c.x)*k),c.y+(p.y-c.y)*k,p.z))
remap(D['trousers'],legs_);TS=tree(S)
# ---- kurta skirt with side flare
def rr(T,d,z):
    h=T.ray_cast(Vector((0,cy,z))+d*3,-d);return (h[0]-Vector((0,cy,z))).length if h[0] else 0
k=72;ZS=[6.62,6.5,6.3,6.0,5.6,5.1,4.6,4.1,3.6,3.25,3.17];vs=[];fs=[];ix=[]
for z in ZS:
    for a in range(k):
        q=a*math.tau/k;c_,s_=math.cos(q),math.sin(q);d=Vector((c_,s_,0));t=sm(0,1,(6.62-z)/1.35)
        W_=float(np.interp(z,[3.1,4.6,5.2,6.2],[1.50,1.40,1.33,1.12]));Dp=float(np.interp(z,[3.1,4.6,5.2,6.2],[.90,.84,.80,.66]));e=1/math.sqrt((c_/W_)**2+(s_/Dp)**2)
        R=(rr(TS,d,max(z,6.52))+.02)*(1-t)+e*t;R*=1+.030*math.sin(q*9+.6)*sm(0,1,(5.6-z)/2.2);vs.append(Vector((R*c_,cy+R*s_-.02,z)))
for j in range(len(ZS)-1):
    for a in range(k):fs.append((j*k+a,(j+1)*k+a,(j+1)*k+(a+1)%k,j*k+(a+1)%k));ix.append(1 if ZS[j]<3.65 and ZS[j]>3.2 else 0)
me=bpy.data.meshes.new('kurta_skirt');me.from_pydata([tuple(v) for v in vs],[],fs);o=bpy.data.objects.new('kurta_skirt',me);col.objects.link(o);me.materials.append(KU);me.materials.append(KT)
for p,i in zip(me.polygons,ix):p.use_smooth=True;p.material_index=i
o.parent=rig;TR=D['trousers'];nm0=[g.name for g in TR.vertex_groups]
hips=next(n for n in('DEF-spine','DEF-spine.001') if n in nm0);gh=o.vertex_groups.new(name='DEF-spine');gl=o.vertex_groups.new(name='DEF-thigh.L');gr=o.vertex_groups.new(name='DEF-thigh.R');g1=o.vertex_groups.new(name='DEF-spine.001')
for i,p in enumerate(vs):
    t=sm(0,1,(5.5-p.z)/2.4)*.72;l=sm(-.9,.9,p.x);u=sm(5.6,6.6,p.z);gh.add([i],(1-t)*(1-u),'REPLACE');g1.add([i],u,'REPLACE');gl.add([i],t*l,'REPLACE');gr.add([i],t*(1-l),'REPLACE')
m=o.modifiers.new('So','SOLIDIFY');m.thickness=.025;m=o.modifiers.new('Su','SUBSURF');m.levels=m.render_levels=1;m=o.modifiers.new('Ar','ARMATURE');m.object=rig
TT=tree(o)
# ---- neck band, placket, buttons
def stand(u,v):
    gap=math.radians(9);a=-math.pi/2+gap+(2*math.pi-2*gap)*u;fr=max(0,-math.sin(a))**3;return Vector(((.445+.01*v)*math.cos(a),.37+(.415+.01*v)*math.sin(a)-.02*fr,9.02+.26*v-.10*fr*(v*.3+.7)+.28*.42*math.sin(a)))
patch('collar',stand,48,4,KT,solid=.03,bone='DEF-spine.003')
patch('placket',lambda u,v:P(-.07+.14*u,8.92-1.35*v,.024),4,24,KT,solid=.016)
for i,z in enumerate((8.75,8.45,8.15,7.85)):
    c=P(0,z,.045);vs=[c+Vector((.036*math.cos(a*math.tau/12),-.01,.036*math.sin(a*math.tau/12))) for a in range(12)]+[c+Vector((.036*math.cos(a*math.tau/12),.03,.036*math.sin(a*math.tau/12))) for a in range(12)];mk(f'button{i}',vs,[tuple(range(12))]+[(a,(a+1)%12,12+(a+1)%12,12+a) for a in range(12)],GOLD,wt=[c]*24,sub=0)
# ---- vest (shares Raju's cutter)
v0=RJ.index("# ---- hi-vis vest");vt=RJ[v0:RJ.index("# ---- face: long")];vt=vt.replace("rr(TT,d,6.20)+.13,rr(TT,d,6.05)+.13,rr(TT,d,6.34)+.13","rr(TT,d,6.20)+.14,rr(TT,d,6.08)+.14,rr(TT,d,6.34)+.14").replace("(1.17,-1.17)","(1.10,-1.10)").replace("abs(c.x)>1.17","abs(c.x)>1.10").replace("v.co+=n*.055","v.co+=n*.065").replace(".58,.64,.84,.90",".52,.58,.78,.84").replace(".58<ax<.90",".52<ax<.84").replace(".64<ax<.84",".58<ax<.78");exec(vt)
b3=bmesh.new();b3.from_mesh(D['trousers'].data);b3.verts.ensure_lookup_table();Wt=D['trousers'].matrix_world
bmesh.ops.delete(b3,geom=[v for v in b3.verts if (Wt@v.co).z>4.35],context='VERTS');b3.to_mesh(D['trousers'].data);b3.free()
# ---- face
for n in('head','eyelasshes','eyebrows'):bake(D[n],dict(eyeWide=-.24,browSad=-.22,browUp=.08,blink=.05))
NC=Vector((0,-.90,9.87))
def face(p):
    w=(1-sm(9.75,10.45,p.z))*sm(8.95,9.25,p.z);nk=1-sm(8.95,9.35,p.z);ck=math.exp(-((p.z-9.72)/.24)**2)*sm(.10,.34,abs(p.x));q=Vector((p.x*(1+.015*w+.105*ck)*(1-.14*nk),p.y-.035*ck,p.z+.045*(1-sm(9.2,9.7,p.z))*sm(8.95,9.2,p.z)))
    d=q-NC;r=d.length
    if r<.30:t=1-sm(.09,.30,r);q=NC+Vector((d.x*(1-.30*t),d.y*(1-.20*t)+.035*t,d.z*(1-.14*t)))
    d=q-Vector((0,-.86,9.625));r=math.hypot(d.x/.27,d.z/.15)   # fuller lips
    if r<1 and p.y<-.55:t=(1-r*r)**1.0;q=Vector((q.x*(1+.13*t),q.y-.030*t,9.625+d.z*(1+.42*t)))
    return q
for n in('head','teeth_upper','teeth_lower','tongue'):remap(D[n],face)
for n in('teeth_upper','teeth_lower'):remap(D[n],lambda p:p+Vector((0,.035,0)))
for n in('ear.L','ear.R'):
    c=sum((v.co for v in D[n].data.vertices),Vector())/len(D[n].data.vertices);remap(D[n],lambda p:c+(p-c)*.78+Vector((-.03*(1 if c.x>0 else -1),0,.02)))
bz=[(D['eyebrows'].matrix_world@v.co).z for v in D['eyebrows'].data.vertices];zb=sum(bz)/len(bz)
remap(D['eyebrows'],lambda p:Vector((p.x*.97,p.y-.02+.05*sm(.22,.56,abs(p.x)),zb+(p.z-zb)*.62+.012)))
def lash(p):
    t=sm(.36,.52,abs(p.x));return Vector((p.x+(.050*t)*(1 if p.x>0 else -1),p.y-.012,p.z+.055*t+.010))
remap(D['eyelasshes'],lash)
LIP=mat('lip_rose',(.42,.070,.075),.42);H.data.materials.append(LIP);li=len(H.data.materials)-1;me=H.data
mi=next(i for i,m in enumerate(me.materials) if m.name.startswith('mouth_inside'))
inn={v for p in me.polygons if p.material_index==mi for v in p.vertices};out_={v for p in me.polygons if p.material_index!=mi for v in p.vertices};ring=inn&out_
v2f={}
for p in me.polygons:
    for v in p.vertices:v2f.setdefault(v,[]).append(p)
for step in range(2):
    nx=set()
    for v in ring:
        for p in v2f[v]:
            if p.material_index in(mi,):continue
            p.material_index=li;nx|=set(p.vertices)
    ring=nx
TH=tree(H)
def fs_(x,z,o):h=TH.ray_cast(Vector((x,-4,z)),Vector((0,1,0)));return Vector((x,(h[0].y if h[0] else -.8)-o,z))
c=fs_(0,10.53,.010);vs=[c+Vector((0,-.012,0))]+[c+Vector((.027*math.cos(a*math.tau/20),.006,.027*math.sin(a*math.tau/20))) for a in range(20)];mk('bindi',vs,[(0,1+(a+1)%20,1+a) for a in range(20)],mat('bindi_red',(.34,.008,.015),.5),bone='DEF-spine.006',sub=0)
for sx in(1,-1):
    e=D['ear.L' if sx>0 else 'ear.R'];pts=[v.co for v in e.data.vertices];zl=min(p.z for p in pts);lb=min(pts,key=lambda p:p.z)
    for nm,r_,dz in(('stud',.048,.05),):
        vs=[];n_=10
        for i in range(n_+1):
            for a in range(14):
                f=math.pi*i/n_;vs.append(Vector((lb.x+sx*.03+r_*math.sin(f)*math.cos(a*math.tau/14),lb.y-.02+r_*math.sin(f)*math.sin(a*math.tau/14),zl+dz+r_*math.cos(f))))
        mk(f'ear{nm}{sx}',vs,[(i*14+a,(i+1)*14+a,(i+1)*14+(a+1)%14,i*14+(a+1)%14) for i in range(n_) for a in range(14)],GOLD,bone='DEF-spine.006',sub=0)
# ---- hair: centre parting, tied in a low bun with jasmine
HB=mat('hair_black2',(.012,.009,.009),.42);h_=part('hair: receding','the moustache');h0=h_[h_.index("hc=Vector"):h_.index("nu,nv=72,18")].replace("[62,64,70,56,24,-10,-10,-10,-30,-36]","[56,50,42,32,12,-2,10,2,-26,-34]");exec(h0);exec(h_[h_.index("nu,nv=72,18"):h_.index("vs=[];fs=[]\nfor c_ in range(17)")])
vs=[];fs=[];bun=Vector((0,.98,-.06))
for sx in(1,-1):
    for i in range(21):
        u0=i/20;ang=math.radians(56+ (158-56)*u0);d0=Vector((sx*.02,-math.cos(ang),math.sin(ang)));side=math.radians(float(np.interp(u0,[0,.3,1],[-2,14,40])));dm=Vector((sx*math.cos(side),-.42+.85*u0,math.sin(side)))
        pth=[]
        for j in range(15):
            u=j/14;d=d0*(1-u)**2+dm*2*u*(1-u)*1.25+bun*u*u;pth.append(sc(d,.070+.030*math.sin(u*math.pi)+.03*(1-u0)*math.sin(min(1,u*2)*math.pi)))
        clump(pth,.078,.036,tip=.7,root=.7)
for sx in(1,-1):   # nape and sides pulled up into the tie
    for i in range(15):
        az=math.radians(88+91*i/14);el=math.radians(low(math.degrees(az))+2);d0=Vector((sx*math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)));bd=bun.normalized()
        clump([sc(d0.lerp(bd,(j/12)),.050+.045*math.sin(min(1,j/12*1.1+.08)*math.pi*.75)) for j in range(13)],.070,.034,tip=.8,root=.35)
mk('hair_side',vs,fs,HB,bone='DEF-spine.006')
# ponytail: hair tie, then a full tapered tail that falls behind the shoulders
bc=sc(bun,.10);vs=[];fs=[]
spine=lambda u:bc+Vector((.05*math.sin(u*3.2),.10+.34*math.sin(min(1,u*1.25)*math.pi*.5)-.16*max(0,u-.55),.10*math.sin(min(1,u*4)*math.pi)-1.62*u**1.25))
for i in range(15):
    q=i*math.tau/15;r0=0 if i%5==0 else 1
    def pt_(u):
        R=float(np.interp(u,[0,.06,.22,.5,.8,1],[.07,.10,.175,.165,.10,.03]))*(.45 if i%3==0 else 1);return spine(u)+Vector((R*math.cos(q+.5*u),R*.72*math.sin(q+.5*u),0))
    clump([pt_(j/15) for j in range(16)],.085,.060,tip=.16,root=.8)
TL=mk('hair_tail',vs,fs,HB,bone='DEF-spine.006')
g6=TL.vertex_groups['DEF-spine.006'];g4=TL.vertex_groups.new(name='DEF-spine.003')
for v in TL.data.vertices:
    t=sm(0,1,(bc.z-.25-v.co.z)/1.0)*.75;g6.add([v.index],1-t,'REPLACE');g4.add([v.index],t,'REPLACE')
TIE=mat('hair_tie',(.55,.03,.09),.6);tc_=spine(.045)
tube('hair_tie',[tc_+Vector((.135*math.cos(a*math.tau/24),.02+.03*math.sin(a*math.tau/24),.125*math.sin(a*math.tau/24))) for a in range(24)],.045,TIE,True)
mk('hair_back',[bc+Vector((.01*i,0,0)) for i in range(3)],[(0,1,2)],HB,bone='DEF-spine.006',sub=0)
# ---- cat-eye spectacles
FR=mat('specs_wine',(.20,.012,.045),.22);GLD=bpy.data.materials['lens'];GX,GY,GZ=.318,-.985,10.335
def rim(sx,a):
    c_,s_=math.cos(a),math.sin(a);x=.262*math.copysign(abs(c_)**.86,c_);z=.190*math.copysign(abs(s_)**.90,s_);o_=max(0,c_);up=max(0,s_);z+=.085*(o_**1.6)*(up**.5 if up>0 else 0)+.035*o_*(1 if s_>-.2 else .3);x+=.035*o_*up
    return Vector((sx*(GX+x),GY+.13*max(0,c_)**1.5,GZ+z))
for sx in(1,-1):
    pr=[rim(sx,a*math.tau/48) for a in range(48)];tube(f'rim{sx}',pr,.019,FR,True);top_=[rim(sx,math.radians(d)) for d in range(8,173,8)];tube(f'rimtop{sx}',[p+Vector((0,-.004,.006)) for p in top_],.027,FR)
    o=mk(f'lens{sx}',pr,[tuple(range(48))],GLD,bone='DEF-spine.006',sub=0);o.visible_shadow=False
    e0=rim(sx,math.radians(35));ec=D['ear.L' if sx>0 else 'ear.R'].data.vertices;ex=sum(v.co.x for v in ec)/len(ec);ez=max(v.co.z for v in ec)
    tube(f'temple{sx}',[e0,e0+Vector((sx*.045,.06,0)),Vector((ex-sx*.01,-.42,(e0.z+ez)/2)),Vector((ex-sx*.02,.0,ez-.06)),Vector((ex-sx*.02,.14,ez-.15))],.017,FR)
tube('bridge',[Vector((x*.062,GY-.012*(1-x*x),GZ+.055+.022*(1-x*x))) for x in(-1,-.5,0,.5,1)],.019,FR)
# ---- helmet (green), fitted over the combed hair
hz=part('safety helmet','tea tumbler');hz=hz[hz.index("HEL=mat"):].replace("(.92,.52,.015)","(.02,.34,.12)").replace("p.z>10.80]","p.z>10.95]").replace("D['hair_back'])","D['hair_cap'])");exec(hz)
exec(part('steel-toe safety boots','clamp meter').replace("(.30,.155,.055)","(.16,.075,.045)").replace("(.80,.55,.06)","(.60,.58,.52)"))
# ---- walkie-talkie on the vest, clipboard in the hand
TV=tree(D['vest']);hh=TV.ray_cast(Vector((.68,-5,8.0)),Vector((0,1,0)));y0=hh[0].y if hh[0] else -.6
def bx(n,c,w,h,d,m,bev=.02):
    vs=[c+Vector((x*w/2,y*d/2,z*h/2)) for y in(-1,1) for x in(-1,1) for z in(-1,1)];o=mk(n,vs,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(1,3,7,5),(0,4,6,2)],m,wt=[P(.55,8.0)]*8,sub=0);b=o.modifiers.new('B','BEVEL');b.width=bev;b.segments=3
    for p in o.data.polygons:p.use_smooth=False
bx('walkie',Vector((.68,y0-.07,7.92)),.22,.44,.12,BK);bx('walkie_ant',Vector((.61,y0-.07,8.27)),.045,.34,.045,BK,.01);bx('walkie_grill',Vector((.68,y0-.135,7.98)),.15,.16,.01,mat('grill',(.10,.10,.11),.5),.003);bx('walkie_led',Vector((.74,y0-.135,8.10)),.03,.03,.012,LIM,.003)
mt=part('clamp meter');exec(mt[mt.index("def hb("):mt.index("mc=gc")]);gc=Vector((-4.62,.0,8.03))
BRD=mat('clip_board',(.26,.13,.055),.6);PAP=mat('paper',(.88,.88,.85),.8);LN=mat('paper_line',(.10,.22,.50),.7)
pc=gc+Vector((0,-.30,.05));hb('clip_brd',pc,1.02,1.36,.045,BRD,.02);hb('clip_pap',pc+Vector((0,.04,-.030)),.90,1.16,.012,PAP,.003);hb('clip_met',pc+Vector((0,-.62,-.045)),.36,.13,.05,MET,.015)
for i in range(6):hb(f'clip_l{i}',pc+Vector((-.03 if i%2 else .02,-.36+.15*i,-.038)),.66-.10*(i%3),.028,.006,LN if i!=2 else LIM,.001)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/toon/selvi.blend')
