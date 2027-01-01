src=open('/tmp/bl/room2.py').read()
i=src.index("# ---- CONTROL ROOM");j=src.index("# ---- light ----")
exec(src[:i]+"CUR={}\nLG=M('#9fb0b8',.45)\ndef line3(k,pts,R=.013,m=None):CUR[k]=(pts,R);tube(pts,R,m or LG)\nR='assets-chatgpt/'\n"+src[j:])
A38='38-opcua-mqtt/'+R
for l in D.lights:l.energy*=.62
W.node_tree.nodes['Background'].inputs[1].default_value=.3;sc.view_settings.look='AgX - High Contrast';sc.view_settings.exposure=.12
area((-3.4,-1.2,2.9),(0,.8,1),1.0,1.0,70,(1,.93,.84));area((3.6,.2,2.2),(.6,.9,1.0),.4,1.6,40,(.75,.88,1))
def desk(x0,x1,y0=.1,y1=1.5,z=.75):
    box((x0+x1)/2,(y0+y1)/2,z-.02,x1-x0,y1-y0,.04,DSK,.012)
    for x in(x0+.08,x1-.08):box(x,(y0+y1)/2,(z-.04)/2,.06,y1-y0-.15,z-.04,GM,.006)
    box((x0+x1)/2,y0+.01,z-.045,x1-x0-.2,.012,.016,TLED,0)
def onz(k,x,y,z,h,rz=0,pre=None,keep=None):
    old=set(D.objects);bpy.ops.import_scene.gltf(filepath=E+A38+k+'.glb');N=[o for o in D.objects if o not in old]
    if keep:
        bpy.context.view_layer.update();kk=[o for o in N if any(o.name.startswith(q) for q in keep)]
        for o in kk:
            m=o.matrix_world.copy();o.parent=None;o.matrix_world=m
        for o in [o for o in N if o not in kk and not any(a in kk for a in [o.parent,(o.parent.parent if o.parent else None)])]:D.objects.remove(o)
        N=[o for o in D.objects if o not in old]
    e=D.objects.new('e',None);sc.collection.objects.link(e)
    for o in N:
        if o.parent is None:m=o.matrix_world.copy();o.parent=e;o.matrix_world=m
    lo,hi=bounds(N);s=h/(hi.z-lo.z);e.scale=(s,)*3;e.rotation_euler[2]=rz;lo,hi=bounds(N);e.location=(x-(lo.x+hi.x)/2,y-(lo.y+hi.y)/2,z-lo.z);lo,hi=bounds(N);return N,lo,hi
def setscreen(o,tex,name,off=.0015):
    """emissive plane in front of a glb screen mesh, keeping its orientation"""
    bpy.context.view_layer.update();mw=o.matrix_world;bb=[Vector(c) for c in o.bound_box];lo=Vector([min(c[i] for c in bb) for i in range(3)]);hi=Vector([max(c[i] for c in bb) for i in range(3)]);d=hi-lo;ax=min(range(3),key=lambda i:d[i]);c=(lo+hi)/2
    best=None
    for sg in(-1,1):
        q=c.copy();q[ax]+=sg*d[ax]/2;w=mw@q
        if best is None or w.y-abs(0)<best[0]:best=(w.y,q,sg)
    q=best[1];n=Vector((0,0,0));n[ax]=best[2];oth=[i for i in range(3) if i!=ax];M3=mw.to_3x3()
    up=max(oth,key=lambda i:abs((M3@Vector([1 if k==i else 0 for k in range(3)])).normalized().z));rt=[i for i in oth if i!=up][0]
    U=M3@Vector([d[up] if k==up else 0 for k in range(3)]);Rr=M3@Vector([d[rt] if k==rt else 0 for k in range(3)])
    if U.z<0:U=-U
    if Rr.x<0:Rr=-Rr
    nn=Rr.cross(U).normalized();C=mw@q+nn*off
    from mathutils import Matrix
    bpy.ops.mesh.primitive_plane_add(size=1);p=bpy.context.object;p.matrix_world=Matrix(((Rr.x,U.x,nn.x,C.x),(Rr.y,U.y,nn.y,C.y),(Rr.z,U.z,nn.z,C.z),(0,0,0,1)))
    a=M('#020406',.12);t=a.node_tree;tx=t.nodes.new('ShaderNodeTexImage');tx.image=D.images.load(f'/tmp/bl/scr/{tex}.png');b=t.nodes['Principled BSDF'];t.links.new(tx.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=1.05;p.data.materials.append(a);p.name=name;return p
def gateway(x,y,z=.75,h=.42,rz=.15):
    box(x,y+.02,z+.02,.5,.34,.04,GM,.01);return onz('edge-gateway',x,y,z+.04,h,rz)
def phone_(x,y,z,h,tex,name,rz):
    o=box(0,0,0,h*.49,.022,h,BK,.014);o.rotation_euler=(-.16,0,rz);o.location=(x,y,z+h/2*.99);s=scrn(0,0,0,h*.455,h*.945,tex,0,0,1.05,name);s.parent=o;s.location=(0,-.0125,0);box(x,y+.06,z+.012,.16,.16,.02,GM,.006);return o
def slab(x,y,z,w,h,tex,name,rz):
    o=box(0,0,0,w,.024,h,BK,.012);o.rotation_euler=(-.16,0,rz);o.location=(x,y,z+h/2);s=scrn(0,0,0,w*.95,h*.93,tex,0,0,1.05,name);s.parent=o;s.location=(0,-.0135,0);box(x,y+.08,z+.012,.3,.2,.02,GM,.006);return o
def laptop(x,y,z,w,tex,name,rz):
    e=D.objects.new('lp',None);sc.collection.objects.link(e);h=w*.62
    b=box(0,-.02,.012,w,w*.64,.022,AL,.008);k=box(0,.03,.0245,w*.9,w*.3,.003,GM,.001);t=box(0,-.17*w-.03,.0245,w*.3,w*.16,.002,M('#aeb5bb',.3),.001)
    l=box(0,0,0,w,.016,h,BK,.008);l.location=(0,w*.3+.09,h/2+.012);l.rotation_euler[0]=-.28;s=scrn(0,0,0,w*.95,h*.9,tex,0,0,1.05,name);s.parent=l;s.location=(0,-.0095,0)
    for o in(b,k,t,l):o.parent=e
    e.location=(x,y,z);e.rotation_euler[2]=rz;return e
def broker(x,y,z,w=.9,h=.84,tag='broker'):
    box(x,y,z+h/2,w,.42,h,GM,.02);yf=y-.21;box(x,yf-.006,z+h/2,w-.05,.014,h-.05,BK,.008)
    scrn(x,yf-.0145,z+h-.085,w-.12,.095,'brk_title',0,0,1.05,'bt_'+tag)
    for r in range(3):
        for c in range(2):
            xx=x+(c-.5)*(w*.5+.16);zz=z+h-.25-r*.185;box(xx,yf-.02,zz,.26,.03,.155,GM,.008);scrn(xx,yf-.036,zz,.24,.135,f'slot{r*2+c}',0,0,1.05,f'slot{r*2+c}_{tag}')
    for rr,mm in((.125,AL),(.105,ORM)):
        bpy.ops.mesh.primitive_torus_add(major_radius=rr,minor_radius=.008,location=(x,yf-.02,z+h-.435),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(mm);bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_cylinder_add(radius=.095,depth=.03,location=(x,yf-.02,z+h-.435),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(M('#2a1206',.4,0,0))
    bpy.ops.mesh.primitive_cylinder_add(radius=.06,depth=.035,location=(x,yf-.022,z+h-.435),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(M('#ff7a1a',.4,0,2.0))
    for i in range(14):box(x-w/2+.1+i*(w-.2)/13,yf-.016,z+.05,.02,.004,.035,GM,0)
    return Vector((x,yf-.05,z+h-.435))
SET=sys.argv[3] if len(sys.argv)>3 else 'mq'
OFFC={}
if SET=='mq':
    desk(-2.3,2.3);gateway(-1.65,.8);ctr=broker(-.1,.95,.75);phone_(.95,.55,.75,.40,'ph_topic','phone',-.1);slab(1.34,.75,.75,.42,.5,'tab_topic','tablet',-.15);laptop(1.88,.7,.75,.5,'lap_topic','laptop',-.25);pot(-2.9,2.5) if 'pot' in globals() else None
    line3('gb',[(-1.55,.62,1.0),(-1.45,.45,.9),(-1.2,.45,.775),(-.95,.55,.775),(-.62,.7,.79),(-.52,.74,.86)],.011,ORM)
    AN={'pub':(-1.65,.7,1.28),'pubc':(-1.65,.6,1.0),'brk':(-.1,.8,1.68),'core':tuple(ctr),'phone':(.95,.5,1.2),'tablet':(1.34,.7,1.31),'laptop':(1.88,.75,1.16),'phc':(.95,.5,.98),'tac':(1.34,.68,1.02),'lac':(1.88,.75,.98),**{f's{r*2+c}':(-.1+(c-.5)*.61,.70,1.34-r*.185) for r in range(3) for c in range(2)}}
    QD=['phone','tablet','laptop','bt_broker']+[f'slot{i}_broker' for i in range(6)];CV=['gb']
    S={'mq':((.14,-4.0,1.75),(.12,.8,1.1),40,None),'pub':((-1.25,-1.35,1.3),(-1.55,.8,1.02),40,5),'brk':((.12,-1.7,1.42),(-.08,.8,1.22),42,None),'subs':((1.15,-1.75,1.35),(1.42,.7,1.02),46,None),'phone':((.9,-.75,1.08),(.97,.55,.965),42,4),'lap':((1.72,-.75,1.25),(1.84,.7,.985),42,None),'pb':((-.95,-2.7,1.55),(-.82,.8,1.14),45,None)}
if SET=='cloud':
    desk(-2.3,2.3);gateway(-1.6,.8);onz('cloud-node',.0,.9,.75,1.05,0);phone_(1.5,.6,.75,.62,'phone','phone',-.15)
    line3('gc',[(-1.5,.62,1.0),(-1.4,.45,.9),(-1.15,.45,.775),(-.8,.55,.775),(-.5,.72,.79),(-.34,.84,.88)],.011,ORM)
    AN={'pub':(-1.6,.7,1.28),'pubc':(-1.6,.6,1.0),'cloud':(0,.8,1.87),'cc':(0,.5,1.2),'phone':(1.5,.5,1.42),'phc':(1.5,.5,1.06)};QD=['phone'];CV=['gc']
    S={'cl':((-.1,-4.0,1.8),(-.04,.8,1.2),42,None),'clph':((.95,-2.0,1.45),(1.0,.8,1.15),38,None)}
if SET=='two':
    desk(-2.3,2.3);gateway(-1.8,.8);gateway(-.95,.8);ctr=broker(1.1,.95,.75)
    line3('g1',[(-1.7,.62,1.0),(-1.62,.42,.9),(-1.4,.35,.775),(-.6,.32,.775),(.2,.45,.775),(.62,.7,.8),(.7,.74,.9)],.011,LG);line3('g2',[(-.85,.62,1.0),(-.76,.46,.9),(-.5,.5,.775),(0,.58,.775),(.5,.72,.79),(.68,.76,.84)],.011,LG)
    AN={'g1':(-1.8,.7,1.28),'g2':(-.95,.7,1.28),'g1c':(-1.8,.6,1.0),'g2c':(-.95,.6,1.0),'brk':(1.1,.8,1.68),'core':tuple(ctr)};QD=['bt_broker']+[f'slot{i}_broker' for i in range(6)];CV=['g1','g2']
    S={'two':((-.1,-4.0,1.75),(-.3,.8,1.1),41,None),'twoc':((-.9,-2.3,1.45),(-1.05,.8,1.05),40,None)}
if SET=='sym':
    desk(-2.3,2.3)
    V=sys.argv[4]
    if V.startswith('tree'):
        N,lo,hi=onz('opcua-tree',-.75,.8,.75,.95);OB={o.name:o for o in N}
        print(sorted(OB))
        # monitor at right
        box(1.25,.9,.765,.4,.3,.014,GM,.004);box(1.25,.95,.95,.07,.04,.36,GM,.004);o=box(1.25,.86,1.28,1.15,.04,.69,BK,.01);o.rotation_euler[2]=-.16;s=scrn(0,0,0,1.11,.635,'l1',0,0,1.05,'mon');s.parent=o;s.location=(0,-.0215,0)
        hide={'tree0':('node_temp','node_speed','node_motor','foot','lock','pen','speed_','motor','temp','branch','therm','key'),'tree':()}[V]
        for o in N:
            n=o.name.lower()
            if any(n.startswith(h) or h in n for h in hide):o.hide_render=True
        def cen(p):
            L=[o for o in N if o.name.startswith(p) and o.type=='MESH'];lo,hi=bounds(L);return ((lo.x+hi.x)/2,lo.y-.02,(lo.z+hi.z)/2),(hi.z-lo.z)
        AN={}
        for k,p in(('root','node_machine1'),('temp','node_temperature'),('speed','node_speed'),('motor','node_motor_status')):
            try:c,h=cen(p);AN[k]=c;AN[k+'T']=(c[0],c[1],c[2]+h*.5+.07);AN[k+'B']=(c[0],c[1],c[2]-h*.5-.05)
            except Exception as ex:print('MISS',k,ex)
        AN['mon']=(1.25,.8,1.72);AN['monc']=(1.25,.8,1.28);QD=['mon'];CV=[]
        S={V:((-.1,-3.1,1.7),(.27,.8,1.2),39,None)} if V=='tree0' else {'tree':((-.1,-3.1,1.7),(.27,.8,1.2),39,None),'node':((-.72,-1.75,1.35),(-.75,.8,1.12),40,None)}
        if V=='tree0':S={'tree0':S['tree0']}
    if V in('good','bad'):
        N,lo,hi=onz('datavalue-capsule',0,.8,.75,.62)
        if V=='bad':
            rd=M('#e23030',.4);wt=M('#ffffff',.4)
            for o in N:
                n=o.name.lower()
                if 'quality' in n and 'tick' not in n and o.type=='MESH':
                    for sl in o.material_slots:sl.material=rd
                if 'tick' in n:o.hide_render=True
            L=[o for o in N if 'quality' in o.name.lower() and 'tick' not in o.name.lower() and o.type=='MESH'];a,b=bounds(L);c=(a+b)/2
            for sg in(-1,1):q=box(c.x,a.y-.01-.002*sg,c.z,.30,.035,.055,wt,.01);q.rotation_euler[1]=sg*math.pi/4
        w=hi.x-lo.x;AN={'val':(lo.x+w*.17,.6,hi.z+.09),'qua':(lo.x+w*.5,.6,hi.z+.09),'tim':(lo.x+w*.83,.6,hi.z+.09)};QD=[];CV=[];S={V:((.15,-2.9,1.45),(0,.8,1.1),52,None)}
    if V=='sec':
        onz('security-kit',-.55,.8,.75,.62);laptop(1.15,.75,.75,.62,'unknown','unk',-.3)
        AN={'cert':(-1.0,.7,1.47),'pad':(-.33,.7,1.35),'unk':(1.15,.8,1.26),'unkc':(1.0,.6,1.0),'padc':(-.25,.6,1.0)};QD=['unk'];CV=[];S={'sec':((.1,-3.0,1.5),(.12,.8,1.08),46,None)}
if SET=='env':
    onz('message-envelope',0,0,0,1.0)
TT=sys.argv[2]
if SET!='env':
    for k,(p,t,ln,fs) in S.items():
        look(p,t,ln,fs)
        if TT=='test':sc.render.resolution_percentage=36;sc.cycles.samples=12;sc.render.filepath=f'/tmp/bl/pt-{k}.png';bpy.ops.render.render(write_still=True)
        else:export(k,QD,CV,AN)
