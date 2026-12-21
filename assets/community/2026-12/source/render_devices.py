import bpy, math, random, os, sys
from mathutils import Vector
from math import pi
from pathlib import Path
SOURCE=Path(__file__).resolve().parent
REPO=Path(__file__).resolve().parents[4]
OUT=str(SOURCE/'render')
os.makedirs(OUT,exist_ok=True)
FONT=str(SOURCE/'Montserrat-ExtraBold.ttf')
GLB_PATHS={
 'energy-meter.glb':'episodes/31-modbus-rtu/assets-chatgpt/energy-meter.glb',
 'plc-modular.glb':'episodes/28-plc-control-panel/assets-chatgpt/plc-modular.glb',
 'vfd.glb':'episodes/28-plc-control-panel/assets-chatgpt/vfd.glb',
 'hmi-7in.glb':'episodes/31-modbus-rtu/assets-chatgpt/hmi-7in.glb',
}
bpy.ops.wm.read_factory_settings(use_empty=True)
font=bpy.data.fonts.load(FONT)
def mat(name, rgb, metal=0, rough=.38):
    m=bpy.data.materials.new(name);m.diffuse_color=(*rgb,1); m.use_nodes=True
    p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*rgb,1);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough;return m
white=mat('porcelain',(.79,.82,.82));gray=mat('cast aluminum',(.36,.40,.43),.65,.35); dark=mat('charcoal enclosure',(.045,.052,.058));black=mat('black nylon',(.012,.016,.019));steel=mat('zinc plated steel',(.52,.56,.57),.82,.25);brass=mat('brass',(.65,.42,.105),.84,.23); copper=mat('tin plated copper',(.75,.56,.19),.70,.24); blue=mat('blue insulation',(.012,.20,.57)); brown=mat('brown insulation',(.28,.083,.026));red=mat('red plastic',(.66,.015,.025));yellow=mat('yellow',(.87,.61,.035));green=mat('green terminal',(.035,.24,.125)); pale=mat('light gray',(.53,.60,.62));screen=mat('screen',(.014,.045,.06),.05,.17); lcd=mat('LCD',(.55,.66,.56),0,.42); ink=mat('dark printed ink',(.013,.018,.023));printwhite=mat('white printing',(.92,.94,.94));wiregray=mat('gray insulation',(.27,.31,.33));orange=mat('orange',(.9,.21,.025));groundmat=mat('ground',(1,1,1),0,.8)
def apply(o,m):o.data.materials.append(m);return o
def cube(name,loc,dims,m,b=.035):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=name;o.dimensions=dims;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);apply(o,m)
    if b:
        mod=o.modifiers.new('molded edge','BEVEL');mod.width=b;mod.segments=3
        mod=o.modifiers.new('weighted normals','WEIGHTED_NORMAL')
    return o
def cyl(name,loc,r,depth,m,verts=48,rot=None):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts,radius=r,depth=depth,location=loc);o=bpy.context.object;o.name=name
    if rot:o.rotation_euler=rot
    apply(o,m);be=o.modifiers.new('edge','BEVEL');be.width=min(.025,depth*.15,r*.1);be.segments=3;o.modifiers.new('normals','WEIGHTED_NORMAL');return o
def ring(name,loc,r,minor,m):
    bpy.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=minor,major_segments=48,minor_segments=12,location=loc);return apply(bpy.context.object,m)
def line(name,pts,m,r=.045):
    cu=bpy.data.curves.new(name,'CURVE');cu.dimensions='3D';cu.resolution_u=16;cu.bevel_depth=r;cu.bevel_resolution=4
    sp=cu.splines.new('BEZIER');sp.bezier_points.add(len(pts)-1)
    for p,co in zip(sp.bezier_points,pts):p.co=co;p.handle_left_type='AUTO';p.handle_right_type='AUTO'
    obj=bpy.data.objects.new(name,cu);bpy.context.collection.objects.link(obj);apply(obj,m);return obj
def txt(s,x,y,z,size,m=ink):
    cu=bpy.data.curves.new('typeset '+s,'FONT');cu.body=s;cu.font=font;cu.align_x='CENTER';cu.align_y='CENTER';cu.size=size;cu.extrude=0
    o=bpy.data.objects.new('typeset '+s,cu);bpy.context.collection.objects.link(o);o.location=(x,y,z);apply(o,m);return o
def screw(x,y,z,r=.12,m=steel):
    cyl('terminal screw', (x,y,z),r,.09,m);cube('screw slot',(x,y,z+.047),(r*1.45,.027,.012),black,.002)
def terminal(x,y,z=.25,w=.37,m=dark):
    cube('terminal shroud',(x,y,z),(w,.43,.27),m,.025);cyl('terminal cavity',(x,y,z+.14),w*.30,.015,black);screw(x,y,z+.16,w*.19)
def clear():
    bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def camera():
    cube('white seamless',(0,0,-.13),(200,200,.20),groundmat,0)
    sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=96;sc.cycles.use_denoising=False;sc.render.resolution_x=960;sc.render.resolution_y=520;sc.render.resolution_percentage=100
    sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGB';sc.world=bpy.data.worlds.new('white studio');sc.world.use_nodes=True;sc.world.node_tree.nodes.get('Background').inputs[0].default_value=(.88,.91,.95,1);sc.world.node_tree.nodes.get('Background').inputs[1].default_value=.48
    sc.view_settings.view_transform='AgX'
    bpy.ops.object.camera_add(location=(0,-1.35,14)); o=bpy.context.object;o.rotation_euler=(Vector((0,0,.28))-o.location).to_track_quat('-Z','Y').to_euler();o.data.type='ORTHO';o.data.ortho_scale=10.05;sc.camera=o
    for name,loc,power,size in [('key',(-5,-2,9),1450,7),('fill',(4,1,7),1100,6),('rim',(0,5,7),800,5)]:
        bpy.ops.object.light_add(type='AREA',location=loc);o=bpy.context.object;o.name=name;o.data.energy=power;o.data.shape='DISK';o.data.size=size;o.rotation_euler=(Vector((0,0,0))-o.location).to_track_quat('-Z','Y').to_euler()
    sc.render.film_transparent=False
    sc.render.threads_mode='FIXED';sc.render.threads=8
def rail(x,y,w):
    cube('DIN rail web',(x,y,.13),(w,.65,.11),steel,.035)
    for yy in [y-.32,y+.32]:cube('DIN rail flange',(x,yy,.21),(w,.08,.16),steel,.015)
    for i in range(max(1,int(w/.75))):cube('DIN mounting slot',(x-w/2+.35+i*.75,y,.196),(.31,.14,.012),dark,.035)
def generic_plc(x,y,w,h,style=0,io=True):
    # DIN base, molded enclosure, terminal rows, ports, vents, LED bank, logo-free
    m=[dark,pale,dark,white,wiregray][style%5]
    cube('PLC lower body',(x,y,.36),(w,h,.48),m,.085)
    cube('PLC front cover',(x,y,.68),(w*.94,h*.87,.22),m,.06)
    cube('I/O compartment',(x,y+h*.30,.82),(w*.92,h*.18,.12),black,.025)
    cube('I/O compartment',(x,y-h*.30,.82),(w*.92,h*.18,.12),black,.025)
    n=max(4,int(w/.19))
    for j in range(n):
        xx=x-w*.39+j*w*.78/(n-1)
        for yy in [y+h*.30,y-h*.30]:screw(xx,yy,.91,.052)
    cube('port recess',(x-w*.24,y-.05,.82),(w*.26,h*.22,.10),black,.02)
    cube('RJ45 metal shield',(x-w*.24,y-.05,.88),(w*.19,h*.13,.026),steel,.008)
    cube('RJ45 socket',(x-w*.24,y-.05,.90),(w*.145,h*.098,.017),black,.007)
    for i in range(5):
        cube('LED window',(x+w*.08+i*w*.075,y+h*.12,.815),(w*.045,.095,.028),green if i==0 else dark,.009)
    for j in range(5):
        cube('molded ventilation slot',(x+w*.27,y-h*.13+j*.045,.815),(w*.24,.018,.015),black,.003)
    if style%5 in (1,3):cube('accent fascia',(x,y+h*.204,.826),(w*.90,.065,.035),blue if style==1 else green,.006)
    if style==2:
        for xx in [x-w*.05,x+w*.26]:cube('module joint',(xx,y,.815),(.018,h*.5,.011),black,0)
def enclosure(x,y,w,h):
    cube('galvanized backplate',(x,y,.12),(w,h,.14),steel,.06)
    for xx in [x-w/2+.06,x+w/2-.06]:cube('cabinet side',(xx,y,.36),(.12,h,.60),gray,.025)
    for yy in [y-h/2+.06,y+h/2-.06]:cube('cabinet side',(x,yy,.36),(w,.12,.60),gray,.025)
    for xx in [x-w/2+.20,x+w/2-.20]:
        for yy in [y-h/2+.2,y+h/2-.2]:screw(xx,yy,.25,.09)
def duct(x,y,w,h,open=True):
    cube('slotted duct base',(x,y,.28),(w,h,.20),pale,.025)
    if open:
        for side in [-1,1]:
            n=int(h/.20) if h>w else int(w/.20)
            for i in range(n):
                if h>w: cube('duct finger',(x+side*w*.42,y-h/2+.1+i*.20,.46),(.12,.10,.39),pale,.02)
                else: cube('duct finger',(x-w/2+.1+i*.20,y+side*h*.42,.46),(.10,.12,.39),pale,.02)
    else:cube('duct lid',(x,y,.52),(w,h,.19),pale,.03)
def importer(filename,x,y,w,h,z=.1,hide=()):
    before=set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(REPO/GLB_PATHS[filename]));new=[o for o in bpy.data.objects if o not in before]
    # glTF front is +Z in original coordinate system; importer transforms it to -Y in Blender. rotate +90 about X.
    roots=[o for o in new if o.parent not in new]
    group=bpy.data.objects.new('reused '+filename,None);bpy.context.collection.objects.link(group)
    for o in roots:o.parent=group
    group.rotation_euler.x=-pi/2;bpy.context.view_layer.update()
    meshes=[o for o in new if o.type=='MESH']
    for o in meshes:
        if any(k in o.name.lower() for k in hide):o.hide_render=True
    pts=[o.matrix_world@Vector(c) for o in meshes for c in o.bound_box];lo=Vector(tuple(min(v[i] for v in pts) for i in range(3)));hi=Vector(tuple(max(v[i] for v in pts) for i in range(3)))
    scale=min(w/(hi.x-lo.x),h/(hi.y-lo.y));group.scale=(scale,)*3;bpy.context.view_layer.update()
    group.location=(x-(lo.x+hi.x)*scale/2,y-(lo.y+hi.y)*scale/2,z-lo.z*scale);bpy.context.view_layer.update()
    return group,new
def im01():
    enclosure(.30,.05,7.5,4.65);cube('black molded six-terminal block',(.30,.22,.40),(4.72,2.94,.50),dark,.16)
    for x in [-1.25,.30,1.85]:
        for y in [-.64,.87]:
            cyl('insulator boss',(x,y,.77),.38,.25,white)
            cyl('terminal threaded stud',(x,y,.99),.14,.50,brass)
    # Continuous copper link across all three upper studs; each nut clamps same bar.
    cube('ONE continuous star-link strip',(.30,.87,.96),(3.80,.43,.13),copper,.045)
    for x in [-1.25,.30,1.85]:
        for y in [-.64,.87]:
            cyl('flat washer',(x,y,1.055),.235,.075,steel)
            cyl('hex nut',(x,y,1.16),.20,.145,brass,6)
            cyl('visible threaded end',(x,y,1.27),.115,.10,steel)
            for d in range(3):ring('thread',(x,y,1.24+d*.025),.113,.009,steel)
    for x,s in zip([-1.25,.30,1.85],['W2','U2','V2']):txt(s,x,1.48,.71,.37,printwhite)
    for x,s in zip([-1.25,.30,1.85],['U1','V1','W1']):txt(s,x,-.02,.71,.37,printwhite)
    for i,(x,m) in enumerate(zip([-1.25,.30,1.85],[brown,black,wiregray])):
        start=x
        line('insulated supply conductor',[(start,-2.35,.47),(start,-1.75,.55),(x,-1.42,.80),(x,-.94,1.02),(x,-.79,1.02)],m,.085)
        cube('crimp ring tongue',(x,-.69,1.01),(.26,.43,.065),steel,.06)
        txt(['L1','L2','L3'][i],x+.40,-1.83,.37,.34,ink)
        cyl('cable-entry gland',(x,-2.17,.44),.22,.38,black,48,(pi/2,0,0))
    cube('supply label',(-2.74,.38,.71),(1.23,1.0,.075),white,.075)
    txt('415 V',-2.74,.58,.76,.36);txt('SUPPLY',-2.74,.17,.76,.27)
def im02():
    rail(0,0,9.4)
    generic_plc(-3.68,0,1.63,3.05,0)
    # compact light-gray PLC with a stepped cover and no logo
    generic_plc(-1.83,0,1.64,2.45,1)
    cube('hinged terminal cover',(-1.83,.76,1.02),(1.40,.46,.19),pale,.045)
    # authentic modular architecture from EP28, no brand marks
    importer('plc-modular.glb',0,0,1.74,3.10,.15)
    # small controller with LCD and navigation keys
    generic_plc(1.83,0,1.63,2.74,3)
    cube('small PLC display frame',(1.83,.12,1.02),(1.24,.65,.17),black,.04)
    cube('blank LCD',(1.83,.20,1.12),(1.04,.37,.028),lcd,.02)
    for x in [1.58,1.83,2.08]:cube('navigation button',(x,-.15,1.13),(.15,.12,.055),dark,.025)
    # taller brick-style device with two rows of terminals and removable green connectors
    generic_plc(3.68,0,1.63,3.35,4)
    for y in [-.99,.99]:
        cube('pluggable connector',(3.68,y,.99),(1.48,.40,.18),green,.02)
        for i in range(7):screw(3.08+i*.20,y,1.11,.06)
    cube('port cover',(3.7,.1,.97),(1.30,.64,.21),dark,.05)
def im03():
    group,objs=importer('energy-meter.glb',-2.80,.35,2.4,3.52,.14,hide=('ink','led_comm'))
    generic_plc(2.2,.38,3.75,2.80,2)
    for x,s in [(1.55,'A'),(2.08,'B')]:
        terminal(x,-1.0,.67,.42,green);txt(s,x,-.75,.98,.28,printwhite)
    anchors={o.name[:3]:o.matrix_world.translation.copy() for o in objs if o.name.startswith(('t_A','t_B'))}
    a=anchors['t_A'];b=anchors['t_B']
    for pt,col,tx,yy in [(a,blue,1.55,-2.13),(b,wiregray,2.08,-1.81)]:
        x,y,z=pt
        line('RS485 differential wire',[(x,y,z+.12),(x,y-.30,z+.12),(x,y-.85,z+.10),(x,yy,.45),(-1.3,yy,.32),(.35,yy,.32),(tx,yy+.25,.45),(tx,-1.14,.91)],col,.055)
    txt('RS-485',-.15,-1.22,.08,.36)
def im04():
    enclosure(0,0,8.7,4.85);rail(0,1.2,7.85);rail(0,-.62,7.85)
    generic_plc(-1.8,1.15,2.6,1.52,0)
    for i in range(6):
        x=.18+i*.63;cube('breaker',(x,1.22,.56),(.57,1.18,.63),white,.05);cube('breaker toggle',(x,1.15,.92),(.32,.36,.11),black,.05);screw(x,.81,.91,.09);screw(x,1.61,.91,.09)
    duct(-3.82,0,.57,4.25,True);duct(3.82,0,.57,4.25,True);duct(0,.15,7.05,.50,True)
    for j in range(16):terminal(-3.15+j*.42,-1.27,.45,.38,gray)
    random.seed(44)
    colors=[blue,brown,red,black,wiregray,yellow,orange]
    for i in range(31):
        x1=random.uniform(-2.8,3.1);x2=random.uniform(-3.15,3.15);y1=random.choice([.75,1.54]);y2=-1.27
        pts=[(x1,y1,.98),(x1+random.uniform(-.4,.4),random.uniform(-.65,.1),.92),(random.uniform(-3.4,3.4),random.uniform(-1.0,.6),random.uniform(.45,.8)),(x2+random.uniform(-.7,.7),-1.85,.70),(x2,y2,.74)]
        line('untidy insulated conductor',pts,colors[i%len(colors)],.043)
    for i in range(7):
        x=-3+i*.88;line('slack wiring',[(x,-1.25,.78),(x+.60,-1.79,.43),(x-.20,-2.05,.41),(x-.45,-1.60,.71)],colors[(i+2)%len(colors)],.052)
def im05():
    # horizontal sensor barrel, sensing face at right, steel target nearby.
    cx=-2.7; cy=1.10; z=.70
    cyl('threaded sensing barrel',(cx,cy,z),.39,2.15,steel,64,(0,pi/2,0))
    for i in range(25):
        o=ring('thread',(cx-1.00+i*.08,cy,z),.394,.014,gray);o.rotation_euler.y=pi/2
    for x in [-3.15,-2.50]:cyl('hex jam nut',(x,cy,z),.57,.27,steel,6,(0,pi/2,0))
    cyl('active face',(-1.59,cy,z),.39,.10,blue,64,(0,pi/2,0))
    cube('metal target',(-1.32,cy,.52),(.24,1.70,1.04),gray,.035)
    cyl('cable socket',(-3.91,cy,z),.28,.32,black,48,(0,pi/2,0))
    line('sensor outer cable',[(-4.07,cy,.70),(-4.43,.8,.60),(-4.32,.20,.46),(-3.85,-.34,.43)],black,.14)
    # intact insulation, connector at split, test-point terminals.
    for m,y1,label in [(brown,-.52,'+24 V'),(black,-1.15,'SIGNAL'),(blue,-1.80,'0 V')]:
        line(label,[(-3.85,-.34,.43),(-3.58,y1,.40),(-2.92,y1,.40),(-2.23,y1,.40)],m,.083)
        terminal(-2.10,y1,.23,.48,gray);txt(label,-3.03,y1+.25,.12,.31)
    # DMM with blank display and two lead sockets
    cube('multimeter shock boot',(2.16,.03,.38),(2.45,4.23,.60),yellow,.24)
    cube('multimeter molded face',(2.16,.03,.75),(2.22,3.97,.22),dark,.14)
    cube('display frame',(2.16,1.24,.88),(1.70,.94,.09),black,.06);cube('LCD glass',(2.16,1.24,.94),(1.52,.76,.035),lcd,.04);txt('?',2.16,1.24,.985,.73)
    txt('V DC',2.16,.56,.89,.23,printwhite)
    txt('PNP NO',-2.72,2.03,.09,.31)
    cyl('rotary selector',(2.16,-.14,.91),.59,.18,black);cube('selector ridge',(2.16,-.14,1.02),(.18,.86,.14),wiregray,.06)
    for x,col in [(1.57,black),(2.74,red)]:cyl('meter socket',(x,-1.40,.90),.16,.08,col);cyl('jack',(x,-1.40,.95),.075,.035,black)
    txt('COM',1.57,-1.68,.889,.18,printwhite);txt('V',2.74,-1.68,.889,.18,printwhite)
    # endpoint probes laid side by side, metal tip touching black / blue terminal screws
    for y,col,jx,k in [(-1.15,red,2.74,1),(-1.80,black,1.57,0)]:
        line('meter lead',[(jx,-1.40,.98),(jx-.32,-2.12,.48),(.5,-2.26+.20*k,.25),(-.48,y-.07,.29),(-.80,y,.40)],col,.055)
        cube('probe insulated handle',(-1.24,y,.42),(.86,.20,.20),col,.07)
        cube('probe metal tip',(-1.84,y,.46),(.43,.060,.055),steel,.016)
def im06():
    enclosure(0,0,8.6,4.5);rail(0,.68,7.80)
    importer('plc-modular.glb',-2.15,.45,3.2,2.05,.25)
    importer('vfd.glb',.62,.37,1.48,2.65,.22)
    importer('hmi-7in.glb',2.65,.5,2.25,1.6,.22)
    duct(0,-1.51,7.8,.58,False)
    for x,m in [(-3.20,blue),(-2.7,brown),(-1.9,wiregray),(-1.50,black),(.15,brown),(.65,black),(1.05,wiregray),(2.63,blue)]:
        line('organized wires',[(x,-.20,.74),(x,-.80,.44),(x,-1.46,.35)],m,.046)
def im07():
    # red NC push button + rear NC block (front with rear block exposed in detached operator)
    cyl('red stop cap',(-3.3,1.20,.50),.63,.35,red);cyl('black bezel',(-3.3,1.20,.25),.75,.25,black)
    cube('operator mounting stem',(-3.3,.56,.40),(.45,.55,.36),black,.04)
    cube('contact block',(-3.3,-.08,.40),(1.42,1.50,.63),dark,.10)
    cube('NC block marking',(-3.3,.02,.746),(.85,.55,.06),red,.035);txt('NC',-3.3,.02,.79,.33,printwhite)
    for x,s in [(-3.68,'11'),(-2.92,'12')]:terminal(x,-.52,.74,.50,gray);txt(s,x,-.29,.99,.25,printwhite)
    generic_plc(-.55,.75,2.42,2.33,1)
    terminal(-.78,-.63,.70,.5,green);terminal(.04,-.63,.70,.5,green)
    txt('X1',-.78,-.39,1.04,.31,ink);txt('COM',.04,-.39,1.04,.30,ink)
    line('output from NC block terminal 12',[(-2.92,-.52,1.0),(-2.92,-1.30,.45),(-1.78,-1.55,.35),(-.78,-1.25,.45),(-.78,-.63,.97)],blue,.065)
    line('supply to contact NC terminal 11',[(-3.68,-.52,1),(-3.68,-1.35,.45),(-4.19,-1.80,.32)],brown,.065)
    txt('+24 V',-3.77,-2.07,.12,.34)
    line('PLC common',[(.04,-.63,.97),(.04,-1.45,.35),(.49,-1.95,.32)],blue,.065)
    txt('0 V',.49,-2.16,.12,.34)
    # Ladder is composed separately in 2D to preserve exact neutral question.
for n in [int(i) for i in sys.argv[sys.argv.index('--')+1:]] if '--' in sys.argv else range(1,8):
    clear();globals()['im%02d'%n]();camera()
    bpy.context.scene.render.filepath=os.path.join(OUT,'%02d.png'%n);bpy.ops.render.render(write_still=True)
