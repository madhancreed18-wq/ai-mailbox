import sys,json,math,os
NORAJU=1;NOSEL=1
exec(open('/home/claude/toon/rsheet.py').read())
_s=open('/home/claude/toon/ssheet.py').read();exec(_s[_s.index("SIDE_="):_s.index("def helm")])
exec(open('/home/claude/toon/fsh.py').read().split("def legs")[1].join(['def legs','']).split("co=setup")[0]) if 0 else None
RIG={'R':rig}
def add(f):
    before=set(bpy.data.objects)
    with bpy.data.libraries.load(f,link=False) as (a,b):b.objects=list(a.objects)
    new=[o for o in bpy.data.objects if o not in before];r=next(o for o in new if o.type=='ARMATURE' and o.name.startswith('rig'));keep=[o for o in new if o.type=='MESH' and o.parent==r]
    for o in [r]+keep:s.collection.objects.link(o)
    for o in new:
        if o not in keep and o!=r:bpy.data.objects.remove(o)
    return r
for k,f in(('K','karthik-ppe'),('M','murugan'),('S','selvi')):RIG[k]=add(f'/home/claude/toon/{f}.blend')
KIDS={k:list(r.children) for k,r in RIG.items()};SC={'R':1.05,'K':1.,'M':.955,'S':.93}
def use(k):
    global rig,pb
    rig=RIG[k];pb=rig.pose.bones
for k in RIG:
    use(k)
    for S_ in 'LR':pb['upper_arm_parent.'+S_]['IK_FK']=1.0
    rig.scale=(SC[k],)*3
# ---- factory
K=6.6;RT='/home/claude/ai-mailbox/episodes/'
def imp(f,scale,loc,rz=0):
    b=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=RT+f);new=[o for o in bpy.data.objects if o not in b];e=bpy.data.objects.new('set_'+os.path.basename(f),None);s.collection.objects.link(e)
    for o in new:
        if o.parent is None:o.parent=e
    e.scale=(scale,)*3;e.location=loc;e.rotation_euler=(0,0,rz);bpy.context.view_layer.update();return e,new
def M_(n,c,r=.5,em=0):
    m=bpy.data.materials.new(n);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r
    if em:b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=em
    return m
def box_(n,c,d,m,bev=.05):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c);o=bpy.context.object;o.name=n;o.scale=d;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(m)
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=2
    return o
def cyl_(n,c,r,h,m,ax=None):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=c,vertices=28);o=bpy.context.object;o.name=n;o.data.materials.append(m)
    if ax=='y':o.rotation_euler[0]=math.pi/2
    return o
co=setup(540,960,6)
bpy.data.objects.remove(next(o for o in bpy.data.objects if o.type=='MESH' and o.name.startswith('Plane') and o.parent is None and len(o.data.vertices)==4))
LINE,L_=imp('31-modbus-rtu/assets-chatgpt/v4/factory-line.glb',K,(0,0,-.165))
def setm(nm,c,r=None,em=0):
    for m in bpy.data.materials:
        if m.name.startswith(nm):
            b=m.node_tree.nodes.get('Principled BSDF')
            if b:
                for l in list(b.inputs['Base Color'].links):m.node_tree.links.remove(l)
                b.inputs['Base Color'].default_value=(*c,1)
setm('Factory frosted window',(.010,.022,.060));setm('Factory painted wall',(.46,.52,.56));setm('Grey epoxy floor',(.20,.24,.27))
CX,CY=22.,-6.0
GREY=M_('ped',(.50,.53,.55),.45);DK=M_('ped_dark',(.05,.055,.06),.5);YE=M_('yel',(.92,.62,.02),.5);WT=M_('wht',(.85,.86,.86),.5)
PED=[box_('ped_post',(CX,CY+.1,2.5),(.9,.7,5),DK),box_('ped_foot',(CX,CY+.1,.12),(2.2,1.9,.24),DK),box_('ped_box',(CX,CY,5.85),(3.5,1.0,2.3),GREY,.08),box_('ped_plate',(CX,CY-.505,5.85),(3.2,.03,2.0),WT,.02)]
SB=34.
ST,_=imp('29-ispsoft-first-program/assets-chatgpt/pb-start.glb',SB,(CX-1.05,CY-.5,4.98));SP,_=imp('29-ispsoft-first-program/assets-chatgpt/pb-stop.glb',SB,(CX-.02,CY-.5,4.98))
box_('es_plate',(CX+1.05,CY-.53,5.65),(.98,.05,1.52),YE,.02)
def label(t,c,size,m):
    cu=bpy.data.curves.new('tx','FONT');cu.body=t;cu.size=size;cu.align_x='CENTER';cu.align_y='CENTER';cu.extrude=.004;o=bpy.data.objects.new('tx',cu);s.collection.objects.link(o);o.location=c;o.rotation_euler=(math.pi/2,0,0);cu.materials.append(m);return o
label('EMERGENCY',(CX+1.05,CY-.565,6.28),.118,DK);label('STOP',(CX+1.05,CY-.565,6.11),.15,DK);label('LINE 3',(CX-.5,CY-.53,6.70),.20,DK)
# E-stop mushroom: knob group that presses, twists and pops
ERED=M_('estop_red',(.60,.012,.010),.32);EK=bpy.data.objects.new('eknob',None);s.collection.objects.link(EK);EC=Vector((CX+1.05,CY-.55,5.45))
cyl_('es_ring',EC+Vector((0,-.03,0)),.33,.10,DK,'y')
def kn(o):o.location=o.location-EC;o.parent=EK
kn(cyl_('es_stem',EC+Vector((0,-.18,0)),.17,.36,M_('steel',(.5,.5,.52),.3),'y'));h_=cyl_('es_head',EC+Vector((0,-.44,0)),.37,.24,ERED,'y');b_=h_.modifiers.new('b','BEVEL');b_.width=.09;b_.segments=4;kn(h_)
for a in range(3):
    o=box_('es_arrow',EC+Vector((.20*math.cos(a*2.094),-.565,.20*math.sin(a*2.094))),(.16,.012,.045),WT,0);o.rotation_euler[1]=-a*2.094+1.57;kn(o)
EK.location=EC
# stack light
SX=CX+2.5;cyl_('stk_pole',(SX,CY+.3,4.2),.10,8.4,GREY);LAMP={}
for i,(n,c) in enumerate((('g',(.02,.75,.10)),('a',(.95,.45,.02)),('r',(.95,.02,.015)))):
    LAMP[n]=M_('lamp_'+n,c,.25,.02);cyl_('stk_'+n,(SX,CY+.3,8.65+.55*i),.27,.50,LAMP[n]);cyl_('stk_s'+n,(SX,CY+.3,8.38+.55*i),.29,.05,DK)
cyl_('stk_cap',(SX,CY+.3,10.06),.28,.08,DK)
pl=bpy.data.lights.new('beacon','POINT');pl.energy=0;pl.color=(1,.05,.03);pl.shadow_soft_size=.3;BE=bpy.data.objects.new('beacon',pl);s.collection.objects.link(BE);BE.location=(SX-.2,CY-.6,9.8)
# open PLC panel on a stand, trolley with the laptop
PX=33.6;PN,pn=imp('28-plc-control-panel/assets-chatgpt/panel.glb',K*1.25,(PX,-3.2,4.3));d_=next(o for o in pn if o.name=='door' or o.name.startswith('door.'));
for sx in(-1.9,1.9):box_('pst',(PX+sx,-3.0,2.2),(.3,.3,4.4),DK)
box_('tr_top',(0,0,0),(3.0,2.0,.14),GREY);TR=[bpy.context.object]
for x in(-1.35,1.35):
    for y in(-.85,.85):TR.append(box_('tr_leg',(x,y,-2.85),(.12,.12,5.6),DK,0))
TE=bpy.data.objects.new('trolley',None);s.collection.objects.link(TE)
for o in TR:o.parent=TE
LP,lp=imp('38-opcua-mqtt/assets-chatgpt/subscriber-devices.glb',K*1.35,(0,0,0))
for o in lp:
    r=o
    while r.parent and r.parent!=LP and not r.name.startswith('laptop'):r=r.parent
    if o.type=='MESH' and not o.name.startswith('laptop'):o.hide_render=True
# cartons on conveyor 3
CT=M_('carton',(.52,.33,.17),.85);TP=M_('ctape',(.72,.56,.34),.6);BX=[]
for i in range(6):
    o=box_(f'carton{i}',(0,0,0),(1.35,1.5,1.1),CT,.03);t=box_(f'ctape{i}',(0,0,.01),(1.37,.24,1.11),TP,0);t.parent=o;BX.append(o)
w_=s.world.node_tree.nodes['Background'];w_.inputs[0].default_value=(.74,.82,.95,1);w_.inputs[1].default_value=.62
k_=bpy.data.objects['k'];k_.data.energy=2.5;k_.data.color=(1,.96,.90);k_.rotation_euler=(.80,.0,-.50)
s.cycles.samples=int(os.environ.get('SP',4));s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.denoising_quality=os.environ.get('DQ','FAST');s.cycles.denoising_prefilter=os.environ.get('DP','FAST');s.render.use_simplify=True;s.render.simplify_subdivision_render=1;s.cycles.max_bounces=2;s.cycles.transparent_max_bounces=6;s.cycles.use_adaptive_sampling=False
# ---- faces and bodies
TL=json.load(open('/home/claude/ep1/tl.json'));ENV=TL['env']
_c=open('/home/claude/toon/clip.py').read();exec(_c[_c.index("def vis(p):"):_c.index("SEG=[")]);VK=('jawOpen','mouthWide','mouthPucker','mouthPress','upperLipUp','lowerLipDown')
SEGS={k:[] for k in 'RKMS'}
for p in TL['P']:
    ph=p['ph']
    for i,(t,x) in enumerate(ph):
        e=ph[i+1][0] if i+1<len(ph) else p['b'];SEGS[p['w']].append((t,e,dict(mouthPucker=.35,jawOpen=.18) if x=='sigh' else vis(x)))
def env(t):
    i=int(t*100);return max(ENV[max(0,i-2):i+3] or [0])
def lips_(w,t):
    t+=.03;r=dict.fromkeys(VK,0.);W=0
    for k in range(-8,9):
        x=t+k*.0095;g=math.exp(-.5*(k*.0095/.032)**2);W+=g
        for a,b,v in SEGS[w]:
            if a<=x<b:
                for q,z in v.items():r[q]+=g*z
    r={k:v/W for k,v in r.items()};a=min(1.15,.35+env(t)*4.2);r['jawOpen']*=a;r['mouthPress']*=1.0;return r
def ease(u):u=min(1,max(0,u));return u*u*u*(u*(6*u-15)+10)
def mix(keys,t,f):
    i=max([k for k in range(len(keys)) if keys[k][0]<=t] or [0]);a=keys[i]
    if i+1>=len(keys):return f(a[1],a[1],0)
    b=keys[i+1];return f(a[1],b[1],ease((t-a[0])/(b[0]-a[0])))
CAPS={}
def cap(k,name,fn):
    if (k,name) not in CAPS:
        use(k);reset();fn();CAPS[(k,name)]={b:tuple(x.copy() for x in pb[b].matrix_basis.decompose()) for b in BONES}
    return CAPS[(k,name)]
LAG={'upper':0,'shoul':0,'chest':0,'forea':.04,'hand_':.08,'thumb':.09,'f_ind':.07,'f_mid':.09,'f_rin':.10,'f_pin':.12,'head':-.05,'neck':-.03}
PHASE={'R':.3,'K':1.1,'M':2.0,'S':2.9}
def act(k,t,body,face,blinks,lively=1.):
    use(k)
    for b in BONES:
        tt=t-LAG.get(b[:5],0)
        A,B,u=mix(body,tt,lambda a,b_,u:(a,b_,u));A,B=CAPS[(k,A)][b],CAPS[(k,B)][b]
        pb[b].matrix_basis=Matrix.LocRotScale(A[0].lerp(B[0],u),A[1].slerp(B[1],u),A[2].lerp(B[2],u))
    up();L=lips_(k,t);ph=PHASE[k];tk=min(1,sum(env(t+d) for d in(-.06,0,.06))*2.2) if any(a<=t<b for a,b,_ in SEGS[k]) else 0
    rot('chest',x=.9*math.sin(t*2.2+ph));rot('head',x=.8*math.sin(t*1.9+ph)+lively*2.6*tk*math.sin(t*10.5),y=lively*1.3*math.sin(t*2.6+ph)*(.4+tk),z=lively*1.6*math.sin(t*1.6+ph)*(.4+tk))
    al=[q for q in pb['head'].keys() if isinstance(pb['head'][q],float)];v=mix(face,t,lambda a,b,u:{q:a.get(q,0)*(1-u)+b.get(q,0)*u for q in al})
    talk=min(1,L['jawOpen']*2+L['mouthPucker']+L['mouthPress'])
    for q in('mouthSmile','mouthFrown','mouthWide'):v[q]*=1-.5*talk
    v['jawOpen']*=1-talk
    for q,z in L.items():v[q]+=z
    bl=max([0]+[min(1,1.35*max(0,1-abs(t-c)/(.085 if t<c else .13))) for c in blinks])
    for q in('eyeWide','squint'):v[q]*=1-bl
    v['blink']=max(v['blink'],bl)
    for q in al:pb['head'][q]=float(min(1,max(0,v[q])))
def prop(k,names):
    for o in KIDS[k]:
        for p in('tea_','meter_','phone_','clip_'):
            if o.name.startswith(p):o.hide_render=p not in names
def visible(ks):
    for k in RIG:
        for o in KIDS[k]:o.hide_render=k not in ks
def place(k,x,y,rz):RIG[k].location=(x,y,0);RIG[k].rotation_euler=(0,0,math.radians(rz))
def trolley(x,y,rz,on=True):
    TE.location=(x,y,5.62);TE.rotation_euler=(0,0,rz);LP.location=Vector((x,y,5.70))+Matrix.Rotation(rz,3,'Z')@Vector((-.154*K*1.35,.0,0));LP.rotation_euler=(0,0,rz)
    for o in TR:o.hide_render=not on
    for o in lp:
        if o.name.startswith('laptop') and o.type=='MESH':o.hide_render=not on
BASE={}
def em(m,v):
    bc=m.node_tree.nodes['Principled BSDF'].inputs['Base Color'];b0=BASE.setdefault(m.name,tuple(bc.default_value));on=min(1,v);bc.default_value=tuple(c*(.16+.84*on) for c in b0[:3])+(1,)
    m.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=b0;m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=v
T_POP,T_RUN=18.75,19.75
def world_(t):
    # stopped: red beacon pulses. running: green steady
    if t<T_RUN:
        p=max(0,math.sin((t%0.9)/.9*math.pi*2));em(LAMP['r'],.15+5*p);em(LAMP['g'],.02);pl.energy=900*p
    else:em(LAMP['r'],.02);em(LAMP['g'],4);pl.energy=0
    u=ease((t-T_POP+.05)/.12) if t>=T_POP-.05 else 0;EK.location=EC+Vector((0,.20*(1-u),0));tw=ease((t-(T_POP-.45))/.45)*(1-ease((t-T_POP)/.25));EK.rotation_euler=(0,math.radians(50*tw),0)
    ST.location=(CX-1.05,CY-.5+.0,4.98)
    run=max(0,t-T_RUN);d=1.9*max(0,run-.25*(1-math.exp(-run*4)))
    for i,o in enumerate(BX):o.location=(24.6+(i*2.6+d+.6)%15.6,0,7.25);o.hide_render=o.location.x>33.2;o.children[0].hide_render=o.hide_render

for k in KIDS:
    for o in KIDS[k]:o.hide_viewport=True
for o in L_+pn+lp:
    if o.type=='MESH':o.hide_viewport=True
