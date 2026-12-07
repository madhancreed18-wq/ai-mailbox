"""Original educational Siemens-family assets. Blender 4.3; mm construction -> metres GLB.
Run /usr/bin/python3 build_assets.py --textures, then blender -b -t 4 -P build_assets.py.
No manufacturer logos, copied textures or external plugin dependencies.
"""
import os,sys,json,math
from pathlib import Path
HERE=Path(__file__).resolve().parent; OUT=HERE.parent
LABELS=['LOGO! 8','12/24RCE','S7-1200','CPU 1214C','S7-1200 G2','SM 1223','CM 1241','S7-1500','CPU 1515-2 PN','PM 190W','DI 32','DQ 32','ET 200SP','IM 155-6 PN','DI 8','DQ 8','S7-300','CPU 315-2 PN/DP','PS 307','SM 321','SM 322','S7-200 SMART','CPU SR40','KTP700 BASIC','SINAMICS V20','3RT2016','3RU2116','RUN / STOP','ERROR','MAINT','PROFINET','PROFIBUS','ESC','OK','F1','F2','F3','F4','F5','F6','F7','F8','START','STOP','MACHINE STATUS','RUNNING','50.00 Hz','24 V DC','L1  L2  L3','T1  T2  T3']
if '--textures' in sys.argv:
 from PIL import Image,ImageDraw,ImageFont
 (HERE/'textures').mkdir(exist_ok=True)
 font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
 for n,s in enumerate(LABELS):
  im=Image.new('RGBA',(1024,128),(0,0,0,0));d=ImageDraw.Draw(im);f=ImageFont.truetype(font,68)
  box=d.textbbox((0,0),s,font=f);tw=box[2]-box[0]
  if tw>990:f=ImageFont.truetype(font,int(68*990/tw))
  d.text((20,64),s,font=f,anchor='lm',fill=(230,239,240,255));im.save(HERE/'textures'/f'{n}.png')
 sys.exit(0)
import bpy
from mathutils import Vector
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
M={};T={};root=None;exported=[]
labels_collection=bpy.data.collections.new('printed_labels');bpy.context.scene.collection.children.link(labels_collection)
def mat(n,c,metal=0,emit=0):
 m=bpy.data.materials.new(n);m.diffuse_color=(*c,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=.65;p.inputs['Metallic'].default_value=metal
 if emit:p.inputs['Emission Color'].default_value=(*c,1);p.inputs['Emission Strength'].default_value=emit
 M[n]=m;return m
mat('anthracite',(.12,.15,.17));mat('petrol_grey',(.24,.30,.32));mat('light_grey',(.59,.65,.65));mat('black',(.014,.02,.023));mat('terminal',(.22,.25,.26));mat('silver',(.55,.61,.64),.75);mat('copper',(.65,.45,.16),.6);mat('teal',(.0,.48,.46));mat('led_run',(.2,.95,.12),emit=1.5);mat('led_error',(.9,.035,.02),emit=.4);mat('led_maint',(.95,.6,.02),emit=.3);mat('screen',(.11,.35,.34),emit=.2);mat('green',(.02,.45,.08));mat('purple',(.34,.05,.52));mat('red',(.72,.035,.025));mat('blue',(.05,.23,.6));mat('outline',(0,0,0))
def parent(o):
 if root:o.parent=root
 return o
def box(n,p,s,m='anthracite',bevel=.5):
 mesh=bpy.data.meshes.new(n);sx,sy,sz=[v/2 for v in s];mesh.from_pydata([(-sx,-sy,-sz),(sx,-sy,-sz),(sx,sy,-sz),(-sx,sy,-sz),(-sx,-sy,sz),(sx,-sy,sz),(sx,sy,sz),(-sx,sy,sz)],[],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]);mesh.update();o=bpy.data.objects.new(n,mesh);bpy.context.collection.objects.link(o);o.location=p;o.data.materials.append(M[m]);parent(o)
 if bevel:
  mod=o.modifiers.new('edge_radius','BEVEL');mod.width=bevel;mod.segments=2
  mod=o.modifiers.new('weighted_normals','WEIGHTED_NORMAL')
 return o
def cyl(n,p,r,dep,m='silver',axis='Y',verts=12):
 vs=[]
 for q in [-dep/2,dep/2]:
  for i in range(verts):
   u=r*math.cos(i*2*math.pi/verts);v=r*math.sin(i*2*math.pi/verts);vs.append((u,q,v) if axis=='Y' else ((q,u,v) if axis=='X' else (u,v,q)))
 fs=[tuple(range(verts-1,-1,-1)),tuple(range(verts,verts*2))]+[(i,(i+1)%verts,(i+1)%verts+verts,i+verts) for i in range(verts)]
 mesh=bpy.data.meshes.new(n);mesh.from_pydata(vs,[],fs);mesh.update();o=bpy.data.objects.new(n,mesh);bpy.context.collection.objects.link(o);o.location=p;o.data.materials.append(M[m]);return parent(o)

def label(s,x,y,z,w,h=4):
 if s not in T:
  m=bpy.data.materials.new('label_'+s);m.use_nodes=True;nt=m.node_tree;p=nt.nodes.get('Principled BSDF');tex=nt.nodes.new('ShaderNodeTexImage');tex.image=bpy.data.images.load(str(HERE/'textures'/f'{LABELS.index(s)}.png'));tex.image.pack();nt.links.new(tex.outputs['Color'],p.inputs['Base Color']);nt.links.new(tex.outputs['Alpha'],p.inputs['Alpha']);p.inputs['Roughness'].default_value=1;m.surface_render_method='DITHERED';T[s]=m
 mesh=bpy.data.meshes.new('print');mesh.from_pydata([(x-w/2,y,z-h/2),(x+w/2,y,z-h/2),(x+w/2,y,z+h/2),(x-w/2,y,z+h/2)],[],[(0,1,2,3)]);mesh.uv_layers.new()
 for lp,uv in zip(mesh.uv_layers.active.data,[(0,0),(1,0),(1,1),(0,1)]):lp.uv=uv
 o=bpy.data.objects.new('printed_'+s,mesh);bpy.context.collection.objects.link(o);o.data.materials.append(T[s]);labels_collection.objects.link(o);return parent(o)
def screw(x,y,z,r=1.3):
 cyl('terminal_screw',(x,y,z),r,.5);box('screw_slot',(x,y-.3,z),(r*1.3,.15,.26),'black',.04)
def termrow(x,y,z,w,n=10):
 box('terminal_row',(x,y+3,z),(w,7,9),'terminal',.5)
 for i in range(n):
  a=x-w/2+(i+.5)*w/n;box('wire_entry',(a,y-.6,z-1),(max(1,w/n-1),1.5,3),'black',.2);screw(a,y-1,z+2,min(1.4,w/n*.21))
def leds(x,y,z,n=3,gap=4):
 for i in range(n):box('led_'+str(i),(x,y,z-i*gap),(1.7,1,1.2),'led_run' if i==0 or i>2 else ['led_run','led_error','led_maint'][i],.18)
def rj45(x,y,z,top=False):
 obs=[]
 obs.append(box('rj45_metal_shroud',(x,y,z),(14,3,12),'silver',.6));obs.append(box('rj45_recess',(x,y-1.7,z),(11.5,1,9.5),'black',.25));obs.append(box('rj45_key',(x,y-2.3,z+4),(5,1,3),'black',.1))
 for i in range(8):obs.append(box('rj45_contact',(x-3.5+i,y-2.4,z-2.8),(.35,.5,2),'copper',.03))
 for dx in [-5,5]:obs.append(box('led_link',(x+dx,y-2.4,z+3),(1.5,.5,1),'led_run',.1))
 if top:
  # rotate connector assembly from front-facing -Y to upwards +Z
  from mathutils import Matrix
  rot=Matrix.Rotation(-math.pi/2,4,'X');pivot=Vector((x,y,z))
  for o in obs:o.location=pivot+rot.to_3x3()@(o.location-pivot);o.rotation_euler.rotate(rot)
def vents(x,y,z,w,count=8):
 for i in range(count):box('vent',(x-w/2+(i+.5)*w/count,y,z),(max(.7,w/count*.46),8,.7),'black',.15)
def rail(w,h=35,z=45):
 box('profile_rail',(0,-2,z),(w,4,h),'silver',.3)
 for dz in [-h/2,h/2]:box('rail_lip',(0,-4,z+dz),(w,5,2),'silver',.2)
def shell(x,w,h,d,m='anthracite'):
 box('body',(x,-d/2,h/2),(w,d,h),m,1.2)
 vents(x,-d/2,h-.2,w-8,max(5,int(w/5)))
def logo():
 w,h,d=71.5,90,60
 box('body',(0,-24,45),(w,48,h),'light_grey',1.2);box('body_front_bridge',(0,-54,44),(w,12,54),'light_grey',1);vents(0,-24,89.8,w-8,12)
 box('front_bezel',(0,-58,46),(65,4,55),'petrol_grey',1)
 box('display_recess',(0,-60.4,58),(47,2,23),'black',.7);box('lcd',(0,-61.5,58),(42,.7,18),'screen',.3);label('LOGO! 8',0,-62,60,34,5)
 for x,z in [(-22,37),(-22,29),(20,37),(20,29)]:box('key',(x,-61,z),(7,3,5),'light_grey',.6)
 for x,z in [(0,41),(-7,34),(7,34),(0,27)]:box('cursor_key',(x,-61,z),(6,3,5),'light_grey',.6)
 label('12/24RCE',0,-61,70,35,4)
 termrow(0,-57,82,64,10);termrow(0,-60,7,64,8)
 cover=box('cover',(0,-55,21),(66,3,8),'light_grey',.6);cover['hinge']='Rotate local X; simplified terminal cover; closed initial pose'
 from mathutils import Matrix
 cover.data.transform(Matrix.Translation((0,0,4)));cover.location.z=17
def compact(w=110,h=100,d=75,name='S7-1200',cpu='CPU 1214C',g2=False):
 shell(0,w,h,d)
 if g2:
  box('upper_cover',(0,-d+1,h*.83),(w-3,3,h*.30),'petrol_grey',.7);box('lower_cover',(0,-d+1,h*.13),(w-3,3,h*.24),'petrol_grey',.7)
  label(name,-3,-d-1,h*.89,w-12,6);label(cpu,-8,-d-1,h*.31,w*.6,4)
  box('expansion_board_cover',(w*.25,-d-.2,h*.51),(w*.26,2,h*.4),'terminal',.5)
  for j in range(2):
   for i in range(8):box('led_io',(w*(-.12+j*.11),-d-1,h*.64-i*3),(1,1,1),'led_run',.1)
  leds(-w*.36,-d-1,h*.65)
  rj45(-w*.28,-d*.52,h-2,True);rj45(-w*.02,-d*.52,h-2,True)
  termrow(w*.27,-d*.3,h-5,w*.35,6);termrow(0,-d*.35,5,w-12,16)
 else:
  box('upper_terminal_bezel',(0,-d+2,h-12),(w-4,6,22),'petrol_grey',.7);box('lower_terminal_bezel',(0,-d+2,12),(w-4,6,22),'petrol_grey',.7)
  termrow(0,-d-1,h-9,w-9,18);termrow(0,-d-1,9,w-9,16)
  box('cpu_label_panel',(0,-d+1,h*.53),(w-5,3,h*.44),'petrol_grey',.5);label(name,-10,-d-1,h*.66,w*.65,6);label(cpu,-10,-d-1,h*.56,w*.66,4)
  leds(w*.39,-d-1,h*.65)
  for k in range(10):box('led_io',(-w*.33+k*w*.064,-d-1,h*.39),(1.3,.8,1.1),'led_run',.1)
  rj45(-w*.30,-d-1,h*.27)
def module1200(x,w,labelname,d=75):
 shell(x,w,100,d);box('front_cover',(x,-d+1,50),(w-3,3,58),'petrol_grey',.6);label(labelname,x,-d-1,68,w-5,4)
 termrow(x,-d-1,90,w-5,max(4,int(w/4)));termrow(x,-d-1,10,w-5,max(4,int(w/4)));leds(x-w*.25,-d-1,57,6,4)
def m1500(x,w=35,name='DI 32',cpu=False,pm=False):
 h=147;d=129
 if cpu:
  box('body_rear',(x,-52,h/2),(w,104,h),'petrol_grey',1);box('body_upper',(x,-116.5,85),(w,25,124),'petrol_grey',1)
 else:shell(x,w,h,d,'petrol_grey')
 box('side_rail',(x-w/2+1,-d/2,h/2),(2,d,h-4),'light_grey',.25)
 if cpu:
  flap=box('flap',(x,-d+1,76),(w-6,3,128),'anthracite',.6)
  from mathutils import Matrix
  flap.data.transform(Matrix.Translation((w/2-3,0,76)));flap.location=(x-w/2+3,-d+1,0)
  label('S7-1500',x,-d-1,129,w-8,6);label('CPU 1515-2 PN',x,-d-1,120,w-10,4)
  box('display_bezel',(x,-d-1,93),(w-14,2,39),'black',.6);box('display',(x,-d-2.2,93),(w-20,1,31),'screen',.3);label('RUNNING',x,-d-2.9,95,w-22,5)
  for dx,dz in [(0,15),(-10,6),(10,6),(0,-3),(-10,-12),(10,-12)]:box('display_key',(x+dx,-d-2,51+dz),(8,3,7),'light_grey',.7)
  label('ESC',x-10,-d-4,39,7,2.5);label('OK',x+10,-d-4,39,7,2.5);leds(x-w*.25,-d-1,141,3,3)
  # real interface is below/behind front cover; open flap to expose recessed sockets
  for dx in [-17,0,17]:rj45(x+dx,-d+7,11)
  # display and controls belong to hinged flap
  bpy.context.view_layer.update()
  for o in list(root.children):
   if o!=flap and (o.name.startswith(('display','printed_S7-1500','printed_CPU 1515','printed_RUNNING','printed_ESC','printed_OK'))):
    mw=o.matrix_world.copy();o.parent=flap;o.matrix_world=mw
  flap['hinge']='left edge of front panel; closed initial pose'
 else:
  box('front_connector_closed',(x,-d+1,62),(w-5,3,111),'anthracite',.7);label(name,x,-d-1,132,w-5,5)
  if pm:leds(x,-d-1,113,1);label('24 V DC',x,-d-1,91,w-7,4);termrow(x,-d,14,w-8,5)
  else:
   for j in range(16):box('led_io',(x-w*.25,-d-1,114-j*5.5),(1.2,.7,1),'led_run',.1)
  box('connector_latch',(x,-d-2,8),(w*.55,3,5),'light_grey',.5)
def station1500(io=False):
 if io:
  m1500(-18,35,'DI 32');m1500(18,35,'DQ 32');rail(90,35,74)
 else:
  m1500(-36.5,75,'PM 190W',pm=True);m1500(37,70,cpu=True);rail(165,35,74)
def et200():
 # IM 50mm, four 15mm I/O slices on BaseUnits, server 7mm; assembly rail illustrative length
 shell(-34.5,50,117,74,'light_grey');box('im_face',(-34.5,-73,67),(46,3,90),'petrol_grey',.6);label('ET 200SP',-34.5,-75,103,44,5);label('IM 155-6 PN',-34.5,-75,94,44,4);leds(-53,-75,83)
 rj45(-45,-76,27);rj45(-25,-76,27)
 for j in range(4):
  x=-1+j*15;shell(x,14.7,117,58,'light_grey');box('io_slice',(x,-59,80),(13,3,73),'anthracite',.4);box('colour_code',(x,-61,111),(12,1,5),'teal' if j<2 else 'red',.1);label('DI 8' if j<2 else 'DQ 8',x,-61,103,12,3);leds(x-4,-61,94,8,4)
  for k in range(8):box('spring_terminal',(x+(-3 if k%2==0 else 3),-60,42-(k//2)*9),(3,3,5),'terminal',.3);box('release_button',(x+(-3 if k%2==0 else 3),-62,45-(k//2)*9),(2,1,2),'light_grey',.2)
 shell(55.5,7,117,58,'petrol_grey');rail(136,35,55)
def dp(x,y,z,plug=False,dp_tail=True):
 box('dp_shield',(x,y,z),(19,3,10),'silver',1.5);box('dp_socket',(x,y-2,z),(14,1,7),'black',1)
 for i in range(9):cyl('dp_contact',(x-5+(i%5)*2.5,y-3,z+(-1.5 if i<5 else 1.5)),.45,1,'copper',verts=8)
 for dx in [-12,12]:screw(x+dx,y,z,1.3)
 if plug:box('profibus_connector',(x,y-12,z),(30,20,18),'purple',1.8);screw(x-11,y-23,z);screw(x+11,y-23,z);cable_curve([(x,y-19,z-7),(x,y-23,z-23),(x+15,y-25,z-32)],'purple',2.8) if dp_tail else None
def oldrack():
 rail(205,35,62)
 specs=[(-65,60,120,'PS 307'),(-14,40,130,'CPU 315-2 PN/DP'),(27,40,120,'SM 321'),(68,40,120,'SM 322')]
 for x,w,d,s in specs:
  shell(x,w,125,d,'light_grey');box('front_label',(x,-d+1,101),(w-4,3,43),'petrol_grey',.6);label('S7-300',x,-d-1,115,w-6,5);label(s,x,-d-1,106,w-6,3.5);leds(x-w*.32,-d-1,95,5,4)
  if s.startswith('CPU'):
   box('mode_switch',(x+7,-d-1,77),(6,3,12),'black',.4);box('run_switch',(x+7,-d-3,79),(4,2,5),'light_grey',.4);dp(x,-d-1,54,True);rj45(x,-d-1,20)
  else:box('closed_front_connector',(x,-d,42),(w-7,4,67),'petrol_grey',.7)
def cable_curve(pts,m,r=2.8):
 cu=bpy.data.curves.new('cable','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=3;sp=cu.splines.new('BEZIER');sp.bezier_points.add(len(pts)-1)
 for a,p in zip(sp.bezier_points,pts):a.co=p;a.handle_left_type='AUTO';a.handle_right_type='AUTO'
 o=bpy.data.objects.new(m+'_cable',cu);bpy.context.collection.objects.link(o);o.data.materials.append(M[m]);return parent(o)
def cable(profi=True):
 color='green' if profi else 'purple';cable_curve([(-65,-15,20),(-40,-20,18),(0,-45,8),(40,-20,18),(65,-15,20)],color)
 for x in [-65,65]:
  if profi:box('RJ45_plug',(x,-15,26),(13,22,12),'silver',1);box('strain_relief',(x,-15,17),(12,20,9),'green',1);box('locking_tab',(x,-27,29),(5,3,10),'light_grey',.4)
  else:dp(x,-15,27,True,False)
def hmi():
 shell(0,214,158,39,'anthracite');box('bezel',(0,-38,79),(212,3,156),'petrol_grey',3);box('glass',(0,-40,88),(168,2,102),'black',1.5);box('screen',(0,-41.2,88),(158,.7,89),'screen',.5);label('MACHINE STATUS',0,-42,121,130,9)
 box('start_button',(-41,-42,79),(59,1,24),'green',2);box('stop_button',(41,-42,79),(59,1,24),'red',2);label('START',-41,-43,79,50,8);label('STOP',41,-43,79,50,8);label('RUNNING',0,-42,49,95,7);label('KTP700 BASIC',0,-41,145,100,5)
 for i in range(8):box('function_key',(-85+i*24.3,-40,17),(19,3,11),'terminal',1);label('F'+str(i+1),-85+i*24.3,-42,17,15,5)
def drive():
 shell(0,90,150,145.5,'light_grey');box('front_cover',(0,-144,79),(86,3,142),'anthracite',1);label('SINAMICS V20',0,-146,132,75,7);box('bop',(0,-147,98),(65,5,42),'petrol_grey',1);box('lcd',(0,-150,109),(52,1,15),'screen',.5);label('50.00 Hz',0,-151,109,48,7)
 for x in [-23,-8,8,23]:box('panel_key',(x,-151,86),(11,3,10),'green' if x==-23 else ('red' if x==-8 else 'light_grey'),1)
 for i in range(9):box('front_vent',(0,-147,58-i*4),(66,2,1.5),'black',.3)
 termrow(0,-130,7,70,6)
def contactor():
 # S00 assembly illustration: contactor envelope verified, relay extension illustrative pending variant drawing
 shell(0,45,58,73,'anthracite');termrow(0,-74,52,42,3);termrow(0,-74,5,42,3);box('contactor_front',(0,-72,29),(39,3,27),'light_grey',.8);label('3RT2016',0,-74,35,37,4);box('actuator',(0,-75,24),(13,5,10),'black',.6)
 box('overload_body',(0,-37,-23),(45,70,45),'anthracite',1);box('overload_face',(0,-74,-22),(42,4,36),'petrol_grey',.8);label('3RU2116',0,-77,-11,38,4);cyl('current_dial',(-10,-78,-24),6,3,'blue');box('reset',(11,-78,-22),(10,5,8),'blue',.6);box('test',(11,-78,-33),(8,4,5),'red',.6);termrow(0,-77,-42,42,3)
 # shift entire assembly so origin is bottom of complete combined device
 for o in list(root.children):o.location.z+=47
BUILD=[('logo8',logo),('s7-1200',compact),('s7-1200-sm',lambda:(module1200(-90,30,'CM 1241'),module1200(70,70,'SM 1223'))),('s7-1200g2',lambda:compact(80,125,100,'S7-1200 G2','CPU 1214C',True)),('s7-1500',station1500),('s7-1500-io',lambda:station1500(True)),('et200sp',et200),('s7-300',oldrack),('s7-200smart',lambda:compact(125,100,81,'S7-200 SMART','CPU SR40')),('hmi-ktp700',hmi),('g120',drive),('sirius-3rt2',contactor),('cable-profinet',cable),('cable-profibus',lambda:cable(False))]
def objects_under(r):return [r]+list(r.children_recursive)
def finish_asset(n):
 import bmesh
 for ob in root.children_recursive:
  if ob.type=='MESH':
   bm=bmesh.new();bm.from_mesh(ob.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(ob.data);bm.free()
 # apply construction-unit scale to actual meshes/transforms, retain native editable hierarchy
 bpy.ops.object.select_all(action='DESELECT')
 for o in objects_under(root):o.select_set(True)
 bpy.context.view_layer.objects.active=root;root.scale=(.001,)*3
 bpy.ops.export_scene.gltf(filepath=str(OUT/(n+'.glb')),export_format='GLB',use_selection=True,export_yup=True,export_apply=True,export_materials='EXPORT',export_extras=True)
 exported.append(root)
def render_asset(n,roots,path,res=2000):
 for r in exported:
  for o in objects_under(r):o.hide_render=r not in roots
 bpy.context.view_layer.update();pts=[]
 for r in roots:
  for o in r.children_recursive:
   if o.type in {'MESH','CURVE'}:pts.extend([o.matrix_world@Vector(c) for c in o.bound_box])
 lo=Vector(tuple(min(p[i] for p in pts) for i in range(3)));hi=Vector(tuple(max(p[i] for p in pts) for i in range(3)));center=(lo+hi)/2;extent=hi-lo
 cam=bpy.data.objects.get('Camera')
 if not cam:
  bpy.ops.object.camera_add();cam=bpy.context.object;cam.name='Camera'
 cam.location=center+Vector((-.34,-1,.26))*max(extent)*4;cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.type='ORTHO';cam.data.ortho_scale=max(extent.x,extent.z*1.15,extent.y*.65)*1.44;bpy.context.scene.camera=cam
 sc=bpy.context.scene;sc.render.resolution_x=res;sc.render.resolution_y=res;sc.render.resolution_percentage=100;sc.render.filepath=str(path);sc.render.film_transparent=True;sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA';bpy.ops.render.render(write_still=True)
sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=8;sc.cycles.use_denoising=False;sc.world.color=(.6,.6,.6);sc.view_settings.view_transform='Standard';sc.render.use_freestyle=True;sc.render.line_thickness=1.0
vl=sc.view_layers[0];ls=vl.freestyle_settings.linesets[0];ls.linestyle.color=(.008,.01,.012);ls.linestyle.thickness=5.5;ls.select_silhouette=True;ls.select_crease=True;ls.select_border=True;ls.select_by_collection=True;ls.collection=labels_collection;ls.collection_negation='EXCLUSIVE'
for loc,power,size in [((-1,-2,3),100,2),((2,-1,1),60,2),((0,2,2),75,2)]:
 bpy.ops.object.light_add(type='AREA',location=loc);l=bpy.context.object;l.data.energy=power;l.data.shape='DISK';l.data.size=size;l.rotation_euler=(-l.location).to_track_quat('-Z','Y').to_euler()
for n,fn in BUILD:
 bpy.ops.object.empty_add();root=bpy.context.object;root.name=n;root['description']='Original educational approximation; see manifest for verified envelope versus illustrative detail';fn();finish_asset(n)
 root.hide_render=True
 print('EXPORTED',n,flush=True)
root=None
bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'EP25-Siemens-Assets.blend'))
for n in ['logo8','s7-1200','s7-1500','et200sp','s7-300']:
 roots=[bpy.data.objects[n]]
 if n=='s7-1500':
  io=bpy.data.objects['s7-1500-io'];io.location.x=.111;roots.append(io)
 render_asset(n,roots,OUT/('thumb-'+n+'.png'))
 if n=='s7-1500':io.location.x=0
# contact sheet individual small evidence views for every exported asset
sc.render.use_freestyle=False
for r in exported:render_asset(r.name,[r],HERE/(r.name+'-review.png'),600)
for r in exported:
 r.hide_render=r.name!='logo8'
 for o in objects_under(r):o.hide_set(r.name!='logo8');o.hide_render=r.name!='logo8'
cam=bpy.data.objects.get('Camera');center=Vector((0,-.03,.045));cam.location=center+Vector((-.34,-1,.26))*.36;cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=.13
bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'EP25-Siemens-Assets.blend'))
print('BUILD COMPLETE',flush=True)
