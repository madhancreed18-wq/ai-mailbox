"""EP37 original teaching models. Blender native metres, Z up, -Y front.
Exports glTF standard +Y up, +Z front. No manufacturer CAD."""
import bpy, math, json, struct, hashlib, sys
from pathlib import Path
from mathutils import Vector
from math import pi, sin, cos
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent if HERE.name=='source' else HERE/'ep37-assets'
for p in [ROOT,ROOT/'source',ROOT/'proof']:p.mkdir(exist_ok=True)
def mat(name,c,metal=0,rough=.42):
    m=bpy.data.materials.new(name);m.diffuse_color=(*c,1);m.use_nodes=True
    b=m.node_tree.nodes.get('Principled BSDF');b.inputs['Base Color'].default_value=(*c,1);b.inputs['Metallic'].default_value=metal;b.inputs['Roughness'].default_value=rough
    return m
def mvec(p):return Vector(p)*.001
def parent(o,p):
    o.parent=p;o.matrix_parent_inverse=p.matrix_world.inverted();return o
def empty(n,p=(0,0,0),g=None):
    o=bpy.data.objects.new(n,None);bpy.context.collection.objects.link(o);o.location=mvec(p);bpy.context.view_layer.update()
    if g:parent(o,g)
    return o
def finish(o,n,ma,g=None,bevel=0):
    o.name=n
    if ma:o.data.materials.append(ma)
    if bevel:
        q=o.modifiers.new('edge radius','BEVEL');q.width=bevel*.001;q.segments=2
        q=o.modifiers.new('weighted corner normals','WEIGHTED_NORMAL')
    if g:parent(o,g)
    return o
def box(n,p,d,ma,g=None,b=1):
    bpy.ops.mesh.primitive_cube_add(size=1,location=mvec(p));o=bpy.context.object;o.dimensions=mvec(d);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    return finish(o,n,ma,g,min(b,min(d)*.17))
def cyl(n,p,r,h,ma,g=None,axis=(0,0,1),N=40):
    bpy.ops.mesh.primitive_cylinder_add(vertices=N,radius=r*.001,depth=h*.001,location=mvec(p));o=bpy.context.object;o.rotation_euler=Vector(axis).to_track_quat('Z','Y').to_euler()
    for f in o.data.polygons:f.use_smooth=len(f.vertices)==4
    return finish(o,n,ma,g,min(.3,r*.06,h*.07))
def rod(n,a,b,r,ma,g=None):
    v=Vector(b)-Vector(a);return cyl(n,(Vector(a)+Vector(b))/2,r,v.length,ma,g,v)
def mesh(n,v,f,ma,g=None,origin=(0,0,0)):
    me=bpy.data.meshes.new(n);me.from_pydata([mvec(Vector(x)-Vector(origin)) for x in v],[],f);me.update();o=bpy.data.objects.new(n,me);bpy.context.collection.objects.link(o);o.location=mvec(origin);bpy.context.view_layer.update();return finish(o,n,ma,g)
def ring(n,c,ro,ri,h,ma,g=None,axis='z',a0=0,a1=2*pi,N=64):
    x,y,z=c;v=[]
    for r,d in [(ro,-h/2),(ro,h/2),(ri,-h/2),(ri,h/2)]:
        for i in range(N+1):
            t=a0+(a1-a0)*i/N;u,w=r*cos(t),r*sin(t)
            v.append((x+u,y+w,z+d) if axis=='z' else ((x+d,y+u,z+w) if axis=='x' else (x+u,y+d,z+w)))
    q=N+1;f=[]
    for i in range(N):
        j=i+1;f.extend([(i,j,q+j,q+i),(2*q+i,3*q+i,3*q+j,2*q+j),(i,2*q+i,2*q+j,j),(q+i,q+j,3*q+j,3*q+i)])
    if a1-a0<2*pi-.0001:f.extend([(0,q,3*q,2*q),(N,2*q+N,3*q+N,q+N)])
    obj=mesh(n,v,f,ma,g,c)
    for i,poly in enumerate(obj.data.polygons):poly.use_smooth=i<4*N and i%4 in (0,1)
    return obj
def label(n,s,p,size,g=None,ma=None):
    cu=bpy.data.curves.new(n,'FONT');cu.body=s;cu.align_x='CENTER';cu.align_y='CENTER';cu.size=size*.001;cu.extrude=.000015
    o=bpy.data.objects.new(n,cu);bpy.context.collection.objects.link(o);o.location=mvec(p);o.rotation_euler=(pi/2,0,0);bpy.context.view_layer.update();return finish(o,n,ma or ink,g)
def term(n,p,g,tag,ma=None,sz=6,label_y=None):
    x,y,z=p;h=sz
    box(n+'_back',(x,y+1.8,z),(h,3,h),ma or gray,g,.5)
    for side in [-1,1]:
        box(n+'_side',(x+side*h*.43,y-.2,z),(h*.14,4,h),dark,g,.15)
        box(n+'_edge',(x,y-.2,z+side*h*.43),(h*.86,4,h*.14),dark,g,.15)
    cyl(n+'_screw',(x,y-.75,z),h*.27,.6,brass,g,(0,-1,0),20)
    box(n+'_slot',(x,y-1.1,z),(h*.37,.2,.4),dark,g,.04)
    o=empty(n,(x,y-2.2,z),g)
    label(n+'_label',tag,(x,y+1.30 if label_y is None else label_y,z+h*.8),h*.38,g,dark if n.startswith('t_') or n.startswith('strip_') else ink)
    return o
def rail(x,y,z,l,g,n='rail'):
    box(n+'_web',(x,y,z),(l,2,35),steel,g,.4)
    for s in [-1,1]:
        box(n+'_lip',(x,y-4,z+s*15),(l,8,4),steel,g,.5)
    for xx in range(int(x-l/2+15),int(x+l/2-10),35):box(n+'_slot',(xx,y-1.1,z),(13,.3,4),dark,g,.3)
def setup(n):
    global R,gray,front,dark,steel,brass,ink,blue,red,green,white,teal,black,orange
    bpy.ops.wm.read_factory_settings(use_empty=True)
    gray=mat('warm light gray housing',(.47,.52,.55));front=mat('blue graphite front',(.09,.14,.18));dark=mat('recess charcoal',(.025,.035,.045));steel=mat('satin stainless',(.54,.60,.64),.72,.30);brass=mat('brass contact',(.72,.43,.10),.75,.32);ink=mat('white legend',(.93,.95,.95));blue=mat('water / signal blue',(.025,.30,.66),.1,.26);red=mat('positive core',(.79,.055,.035));green=mat('status green',(.02,.65,.11));white=mat('ivory insulation',(.86,.87,.82));teal=mat('industrial teal',(.025,.33,.37));black=mat('rubber',(.02,.026,.029));orange=mat('meter amber',(.92,.26,.035))
    R=empty(n)
    bpy.context.scene.unit_settings.system='METRIC'
def tank():
    setup('water-tank-pump');cx=-540;z0=260;rr=470
    g=empty('tank_cut',(cx,0,z0),R)
    # 90-degree open front quadrant, 270-degree continuous shell and rim.
    ring('tank_shell_cut',(cx,0,1100),rr,rr-14,1680,steel,g,a0=-pi/4,a1=5*pi/4)
    ring('top_rim',(cx,0,1940),rr+15,rr-20,30,steel,g,a0=-pi/4,a1=5*pi/4)
    cyl('tank_bottom',(cx,0,250),rr,36,steel,R);ring('bottom_weld',(cx,0,277),rr+7,rr-14,16,steel,R)
    # Back roof beam supports radar mounting flange above free surface.
    box('radar_mount_beam',(cx,50,1945),(680,120,40),steel,R,6)
    cyl('radar_mount_flange',(cx,50,1980),75,30,steel,R);empty('a_tx',(cx,50,1995),R)
    for a in [pi/4,3*pi/4,5*pi/4,7*pi/4]:
        x=cx+360*cos(a);y=360*sin(a);box('tank_leg',(x,y,120),(65,65,240),steel,R,5);box('tank_foot',(x,y,10),(120,100,20),dark,R,3)
    # Water object geometry at bottom pivot; full height 1.66m, starting with 60% fill.
    v=[];f=[];N=72
    for h in [0,1660]:
        for i in range(N):
            a=2*pi*i/N;v.append((cx+(rr-21)*cos(a),(rr-21)*sin(a),268+h))
    for i in range(N):j=(i+1)%N;f.append((i,j,N+j,N+i))
    f.extend([tuple(reversed(range(N))),tuple(range(N,2*N))])
    water=mesh('water',v,f,blue,R,(cx,0,268));water.scale.z=.55
    for p in water.data.polygons:p.use_smooth=len(p.vertices)==4
    # Pump pedestal and continuous low outlet -> inlet, motor shaft aligned X.
    box('pump_skid',(695,0,27),(1040,510,54),dark,R,9)
    pump=empty('pump',(405,0,255),R);empty('a_pump',(405,0,255),pump)
    box('pump_foot',(405,0,115),(290,220,122),teal,pump,12)
    cyl('pump_volute',(405,0,255),145,200,teal,pump,(1,0,0),56)
    cyl('inlet_flange',(295,0,255),78,26,steel,pump,(1,0,0))
    rod('tank_outlet',(cx+rr-14,0,255),(282,0,255),47,steel,R)
    for x in [cx+rr+15,70,265]:cyl('outlet_union',(x,0,255),66,24,steel,R,(1,0,0))
    rod('discharge_riser',(405,0,365),(405,0,570),48,teal,pump)
    cyl('discharge_flange',(405,0,565),77,25,steel,pump)
    cyl('coupling_guard',(565,0,255),79,120,orange,pump,(1,0,0))
    box('motor_feet',(835,0,115),(300,260,122),teal,pump,8)
    cyl('motor',(835,0,255),129,315,teal,pump,(1,0,0))
    for i in range(12):cyl('motor_cooling_fin',(693+i*24,0,255),139,5,teal,pump,(1,0,0),40)
    cyl('motor_fan_cover',(1005,0,255),130,40,dark,pump,(1,0,0))
    box('motor_terminal_box',(835,0,412),(135,150,66),teal,pump,6)
    for a in range(8):
        y=116*cos(a*pi/4);z=255+116*sin(a*pi/4);cyl('volute_bolt',(301,y,z),9,11,brass,pump,(1,0,0),6)
    return ['tank_cut','water','a_tx','a_pump']
def transmitter():
    setup('level-transmitter')
    # Unbranded top-mounted non-contact radar: flange base, neck, terminal housing cutaway face.
    cyl('process_flange',(0,0,9),70,18,steel,R);cyl('radar_neck',(0,0,35),26,34,steel,R)
    cyl('lower_housing',(0,0,67),53,36,teal,R);cyl('electronics_housing',(0,0,113),64,68,teal,R)
    cyl('lid',(0,0,151),66,12,steel,R)
    box('opened_terminal_recess',(0,-62,116),(100,10,50),dark,R,4)
    box('terminal_board',(0,-68,116),(89,4,38),gray,R,2)
    term('t_plus',(-21,-71,113),R,'+',red,13,-70.06)
    term('t_minus',(21,-71,113),R,'-',white,13,-70.06)
    label('tx_type','LEVEL  4-20 mA',(0,-71,88),5.4,R)
    cyl('gland_thread',(71,0,110),13,20,steel,R,(1,0,0),24)
    cyl('cable_gland',(85,0,110),16,18,black,R,(1,0,0),6);ring('gland_opening',(96,0,110),13,5,6,dark,R,axis='x')
    empty('a_cable',(99,0,110),R);empty('a_mount',(0,0,0),R)
    for a in range(8):cyl('flange_bolt',(55*cos(a*pi/4),55*sin(a*pi/4),22),5,8,brass,R,N=6)
    return ['t_plus','t_minus','a_cable','a_mount']
def plc():
    setup('s7-1200-ai')
    # DIN rail behind both modules, native 140 x 100 approximate CPU + 45mm AI.
    rail(0,47,50,192,R);cpu=empty('cpu',(-25,0,0),R);ai=empty('sm1231',(57,0,0),R)
    for n,x,w,g in [('cpu',-25,112,cpu),('ai',57,45,ai)]:
        box(n+'_shell',(x,0,50),(w,83,100),gray,g,3);box(n+'_face',(x,-43,50),(w-4,5,95),front,g,2)
        box(n+'_header',(x,-47,90),(w-6,3,12),teal,g,1)
        for i in range(8):box(n+'_vent',(x-w/2+5+(w-10)*(i+.5)/8,0,100.12),(max(1.2,w/12),45,.4),dark,g,.2)
        box(n+'_rail_seat',(x,43,50),(w-10,7,36),gray,g,.5)
    label('cpu_model','CPU  1200',(-25,-49,91),5.3,cpu)
    label('cpu_desc','DC / DC / DC',(-25,-47,80),3.8,cpu)
    for i in range(12):
        x=-75+i*9.1;term('cpu_input_'+str(i),(x,-47,66),cpu,str(i),gray,6.5)
        term('cpu_output_'+str(i),(x,-47,12),cpu,str(i),gray,6.5)
    box('ethernet_recess',(-57,-48,38),(18,4,15),dark,cpu,1.3)
    box('ethernet_shroud',(-57,-51,38),(15,1,12),steel,cpu,.5)
    box('ethernet_opening',(-57,-52,38),(12,1,9),dark,cpu,.45)
    for i in range(8):box('ethernet_contact',(-62+i*1.45,-52.7,41),(0.8,.7,2),brass,cpu,.1)
    for name,col,x in [('led_run',(0.04,.75,.12),-33),('led_diag',(.9,.07,.035),-15)]:
        mm=mat(name,col);box(name,(x,-47,50),(4.5,1.5,4.5),mm,cpu,.4);label(name+'_label','RUN' if name=='led_run' else 'DIAG',(x,-48,57),2.7,cpu)
    label('ai_model','AI 4 x 13', (57,-49,91),4.3,ai)
    label('ai_x10','X10',(46,-47,80),3,ai);label('ai_x11','X11',(68,-47,80),3,ai)
    tags1=['L+','M','FE','0+','0-','1+','1-'];tags2=['NC','NC','NC','2+','2-','3+','3-']
    for i in range(7):
        z=69-i*9
        s1={0:'a_24v',1:'a_24v_m',3:'a_ai0_plus',4:'a_ai0_minus'}.get(i,'x10_pin_'+str(i+1))
        term(s1,(46,-47,z),ai,tags1[i],gray,6)
        if i>=3:term('x11_pin_'+str(i+1),(68,-47,z),ai,tags2[i],gray,6)
        else:label('x11_nc_'+str(i),'NC',(68,-48,z),2.7,ai)
    label('ai_range','0/4-20 mA',(57,-48,6),3.5,ai)
    empty('a_mount',(0,50,0),R)
    return ['a_ai0_plus','a_ai0_minus','a_24v','a_24v_m','led_run','led_diag','rail_web','a_mount']
def panel():
    setup('panel-4-20')
    # cabinet 520x350x650, open door left, backplate at y=129
    box('panel_back',(0,170,325),(520,12,650),gray,R,4)
    for s in [-1,1]:
        box('panel_side',(s*254,0,325),(12,340,650),gray,R,4);box('panel_top_bottom',(0,0,325+s*319),(520,340,12),gray,R,4)
    box('mount_plate',(0,140,325),(472,12,596),steel,R,3)
    door=empty('panel_door',(-260,-170,325),R)
    # 100 degree open door extends left, hinges at left edge
    box('door_leaf',(-495,-190,325),(470,15,640),gray,door,5)
    box('door_inner_gasket',(-495,-199,325),(450,6,615),dark,door,4)
    box('door_inner_plate',(-495,-203,325),(436,5,600),gray,door,4)
    for z in [110,540]:cyl('hinge',(-260,-170,z),9,44,steel,R)
    box('door_handle',(-710,-211,325),(18,12,90),dark,door,3)
    rail(0,130,440,430,R,'panel_plc_rail')
    # PLC root placement expects its a_mount (back/bottom) aligned to rail and center.
    empty('a_plc',(-78,78,390),R)
    psu=empty('psu',(158,70,390),R)
    box('psu_housing',(158,70,440),(95,103,105),gray,psu,3);box('psu_face',(158,17,440),(89,4,99),front,psu,2)
    label('psu_title','24 V DC',(158,13,469),10,psu)
    label('psu_output','OUTPUT',(158,13,443),5,psu)
    term('a_psu_plus',(138,13,427),psu,'+',red,11);term('a_psu_minus',(178,13,427),psu,'-',white,11)
    box('psu_led',(158,13,487),(5,1.5,5),green,psu,.4)
    psu.location.x-=.025 # leave space to the right-hand cable duct
    rail(0,130,170,430,R,'panel_terminal_rail')
    for i in range(16):
        x=-185+i*24;box('terminal_block',(x,104,170),(19,45,34),gray,R,1);term('strip_'+str(i),(x,81,170),R,str(i+1),gray,10)
    for x in [-211,211]:
        box('vertical_duct',(x,100,325),(32,68,525),front,R,3)
        for z in range(82,572,21):box('duct_slot',(x,64,z),(22,2,6),dark,R,.5)
    box('horizontal_duct',(0,100,280),(392,68,52),front,R,3)
    for x in range(-180,181,20):box('horizontal_slot',(x,64,282),(7,2,38),dark,R,.4)
    box('gland_plate',(0,-8,16),(325,230,15),steel,R,3)
    for x in [-120,-40,40,120]:cyl('cable_gland',(x,-10,32),18,18,black,R,N=6)
    return ['a_plc','a_psu_plus','a_psu_minus','panel_door']
def cable():
    setup('loop-cable')
    # Length 300 mm, nominal 8mm OD; center region reveals foil/drain/twist.
    for x in [-108,108]:ring('jacket',(x,0,4),4,3.55,84,black,R,'x')
    for x in [-63,63]:ring('foil',(x,0,4),3.45,3.30,30,steel,R,'x')
    def curved(n,pts,r,m):
        cu=bpy.data.curves.new(n,'CURVE');cu.dimensions='3D';cu.bevel_depth=r*.001;cu.bevel_resolution=2;su=cu.splines.new('POLY');su.points.add(len(pts)-1)
        for p,v in zip(su.points,pts):p.co=(*mvec(v),1)
        ob=bpy.data.objects.new(n,cu);bpy.context.collection.objects.link(ob);finish(ob,n,m,R)
    for name,col,phase in [('core_positive',red,0),('core_negative',white,pi)]:
        pts=[(x,1.4*cos(x*2*pi/23+phase),4+1.4*sin(x*2*pi/23+phase)) for x in range(-150,151)]
        curved(name,pts,1.12,col)
    rod('drain_wire',(-150,0,1.0),(150,0,1.0),.48,brass,R)
    for x in [-48,48]:ring('foil_lip',(x,0,4),3.75,3.3,3,steel,R,'x')
    return ['core_positive','core_negative','drain_wire']
def meter():
    setup('multimeter')
    box('protective_boot',(0,0,95),(88,40,190),orange,R,9)
    box('body',(0,-4,95),(78,36,178),dark,R,7)
    box('display_bezel',(0,-23,151),(65,6,39),front,R,4)
    box('display',(0,-26.5,151),(56,1.8,29),mat('LCD blank pale green',(.42,.56,.39),.05,.32),R,2)
    label('unit','mA',(23,-27.6,140),5,R,dark)
    label('meter_title','DIGITAL METER',(0,-23,180),5,R,ink)
    cyl('range_selector',(0,-23,88),22,8,gray,R,(0,-1,0))
    box('selector_pointer',(0,-28,98),(6,2,13),ink,R,1)
    for s,x,z in [('OFF',0,117),('V',29,98),('mA',-29,98),('A',0,56),('Ω',29,72)]:label('scale_'+s,s,(x,-23,z),5,R)
    for x,tag,col in [(-25,'COM',black),(0,'mA',red),(25,'V',red)]:
        ring('meter_socket',(x,-25,27),8,4.2,7,col,R,'y')
        label('socket_'+tag,tag,(x,-23,43),5,R)
    label('meter_note','CURRENT IN SERIES',(0,-23,10),4.3,R)
    return ['display']
BUILD={'water-tank-pump':tank,'level-transmitter':transmitter,'s7-1200-ai':plc,'panel-4-20':panel,'loop-cable':cable,'multimeter':meter}
def bounds():
    bpy.context.view_layer.update();pts=[o.matrix_world@Vector(v) for o in bpy.context.scene.objects if o.type=='MESH' for v in o.bound_box]
    return Vector(tuple(min(p[i] for p in pts) for i in range(3))),Vector(tuple(max(p[i] for p in pts) for i in range(3)))
def render(n,tag,offset,target=None,frame=None):
    sc=bpy.context.scene;lo,hi=bounds();center=(lo+hi)/2 if target is None else Vector(target);direction=Vector(offset).normalized()
    camd=bpy.data.cameras.new('camera');cam=bpy.data.objects.new('camera',camd);sc.collection.objects.link(cam);sc.camera=cam
    cam.location=center+direction*max((hi-lo).length*3,.5);cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler();camd.type='ORTHO';camd.clip_end=100
    rot=cam.rotation_euler.to_matrix().inverted();corners=[rot@(Vector((x,y,z))-center) for x in [lo.x,hi.x] for y in [lo.y,hi.y] for z in [lo.z,hi.z]]
    camd.ortho_scale=frame or max(max(abs(p.x) for p in corners)*2,max(abs(p.y) for p in corners)*2*16/9)*1.12
    sc.render.engine='BLENDER_WORKBENCH';sh=sc.display.shading;sh.light='STUDIO';sh.studiolight_rotate_z=.4;sh.color_type='MATERIAL';sh.show_shadows=False;sh.show_cavity=True;sh.cavity_type='BOTH';sh.background_type='VIEWPORT';sh.background_color=(.95,.95,.95);sh.show_specular_highlight=True
    if sc.world is None:sc.world=bpy.data.worlds.new('light studio world')
    sc.world.color=(.81,.81,.81)
    sc.render.resolution_x=1920;sc.render.resolution_y=1080;sc.render.resolution_percentage=100;sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=85
    sc.render.filepath=str(ROOT/'proof'/f'{n}-{tag}.jpg');bpy.ops.render.render(write_still=True);bpy.data.objects.remove(cam,do_unlink=True)
def gltf_info(path,required):
    b=path.read_bytes();length,typ=struct.unpack_from('<II',b,12);j=json.loads(b[20:20+length]);nodes={v.get('name',''):{k:v[k] for k in ('translation','rotation','scale','mesh','children') if k in v} for v in j['nodes']}
    return {'sha256':hashlib.sha256(b).hexdigest(),'size_bytes':len(b),'nodes':nodes,'missing_required_nodes':[k for k in required if k not in nodes],'glb_header_ok':b[:4]==b'glTF' and struct.unpack_from('<I',b,8)[0]==len(b)}
def main():
    manifest={'episode':'37-analog-4-20ma','coordinate_system':{'units':'metres','up':'+Y','front':'+Z','origin':'bottom centre of mesh bounds'},'assets':{}}
    selected=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else list(BUILD)
    if len(selected)<len(BUILD) and (ROOT/'manifest.json').exists():manifest=json.loads((ROOT/'manifest.json').read_text())
    for n in selected:
        fn=BUILD[n]
        required=fn();# convert fonts and curves to exportable mesh
        for obj in list(bpy.context.scene.objects):
            if obj.type in ('FONT','CURVE'):
                bpy.ops.object.select_all(action='DESELECT');obj.select_set(True);bpy.context.view_layer.objects.active=obj;bpy.ops.object.convert(target='MESH')
        lo,hi=bounds();delta=Vector((-(lo.x+hi.x)/2,-(lo.y+hi.y)/2,-lo.z));R.location+=delta;bpy.context.view_layer.update();lo,hi=bounds()
        bpy.context.preferences.filepaths.save_version=0
        bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'source'/f'{n}.blend'),compress=True)
        path=ROOT/(n+'.glb');bpy.ops.export_scene.gltf(filepath=str(path),export_format='GLB',export_yup=True,export_apply=True,export_animations=False,export_cameras=False,export_lights=False)
        meta=gltf_info(path,required);meta.update(file=path.name,source='source/'+n+'.blend',dimensions_m=[round(hi.x-lo.x,6),round(hi.z-lo.z,6),round(hi.y-lo.y,6)],required_nodes=required,anchors={o.name:[round(o.matrix_world.translation.x,6),round(o.matrix_world.translation.z,6),round(-o.matrix_world.translation.y,6)] for o in bpy.context.scene.objects if o.name.startswith('a_') or o.name in ['t_plus','t_minus']})
        # Reimport the final export BEFORE actual proof rendering.
        bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=str(path))
        meta['reimport_missing']=[k for k in required if bpy.data.objects.get(k) is None];meta['reimport']=not meta['reimport_missing']
        render(n,'front',(0,-1,.04));render(n,'threequarter',(-.38,-1,.25) if n=='panel-4-20' else (.72,-1,.5))
        close={'s7-1200-ai':('a_ai0_plus',.11),'level-transmitter':('t_plus',.15),'panel-4-20':('a_psu_plus',.20),'multimeter':('display',.105),'loop-cable':('drain_wire',.115),'water-tank-pump':('a_pump',1.15)}
        anchor,frame=close[n];p=bpy.data.objects[anchor].matrix_world.translation.copy()
        if n=='s7-1200-ai':p.z+=.008;p.x+=.01;frame=.155
        if n=='level-transmitter':p.x+=.021
        if n=='panel-4-20':p.x+=.02;p.z+=.01
        render(n,'detail',(.1,-1,.12),p,frame)
        meta['proofs']=['proof/'+n+'-'+tag+'.jpg' for tag in ['front','threequarter','detail']]
        manifest['assets'][n]=meta
        (ROOT/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
        print('DONE',n,meta['size_bytes'],meta['missing_required_nodes'],meta['reimport_missing'],flush=True)
if __name__=='__main__':main()
