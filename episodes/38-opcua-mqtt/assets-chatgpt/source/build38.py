"""Original EP38 teaching props. All design dimensions in mm, exported glTF metres.
Front native -Y = glTF +Z; base native Z=0. Run Blender background.
"""
import bpy,bmesh,math,json,sys,struct,hashlib
from pathlib import Path
from mathutils import Vector as V
from math import pi,sin,cos
OUT=Path(__file__).resolve().parent.parent
M={};CACHE={};R=None;REQ={}
def mm(p):return V(p)*.001
def materials():
 global M
 M={}
 for n,c,metal,rough,em in [
 ('shell',(.25,.29,.32),.15,.38,0),('light',(.69,.74,.76),.1,.38,0),('white',(.88,.88,.82),.03,.36,0),
 ('bluegray',(.18,.34,.42),.18,.37,0),('dark',(.035,.055,.067),.08,.4,0),('black',(.014,.021,.027),.05,.46,0),
 ('metal',(.57,.64,.69),.8,.26,0),('gold',(.76,.47,.15),.7,.30,0),('copper',(.52,.21,.09),.7,.34,0),
 ('teal',(.02,.42,.48),.3,.32,0),('cyan',(.03,.65,.85),.1,.29,.6),('blue',(.055,.25,.58),.23,.36,0),
 ('green',(.025,.67,.26),.02,.34,.35),('red',(.85,.035,.04),.12,.3,.35),('amber',(.97,.48,.045),.15,.32,.35),
 ('quality',(.04,.68,.27),.05,.32,.22),('paper',(.91,.89,.78),.02,.55,0),('screen',(.035,.105,.15),.15,.25,.08),
 ('cream',(.84,.89,.88),.08,.42,0),('navy',(.065,.13,.23),.14,.34,0),('violet',(.28,.18,.61),.09,.35,0)]:
  m=bpy.data.materials.new(n);m.use_nodes=True;m.diffuse_color=(*c,1);p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough;p.inputs['Emission Color'].default_value=(*c,1);p.inputs['Emission Strength'].default_value=em;M[n]=m
def place(o,p,parent=None):
 o.parent=parent or R
 if o.parent:
  # parent world translation; design parents are untranslated rotations before construction.
  bpy.context.view_layer.update();o.location=o.parent.matrix_world.inverted()@mm(p)
 else:o.location=mm(p)
 return o
def empty(n,p=(0,0,0),parent=None,required=False):
 o=bpy.data.objects.new(n,None);bpy.context.collection.objects.link(o);place(o,p,parent);o.empty_display_size=.012
 if required:REQ[n]='anchor/group'
 return o
def mesh(n,vs,fs,ma,p=(0,0,0),parent=None,bev=0,smooth=False,cachekey=None):
 if cachekey and cachekey in CACHE:d=CACHE[cachekey]
 else:
  d=bpy.data.meshes.new(n+'_geo');d.from_pydata([mm(v) for v in vs],[],fs);d.update();d.materials.append(M[ma])
  bm=bmesh.new();bm.from_mesh(d)
  if bev:bmesh.ops.bevel(bm,geom=list(bm.edges),offset=bev*.001,segments=3,profile=.5,affect='EDGES',clamp_overlap=True)
  bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(d);bm.free();d.update()
  if smooth:
   for f in d.polygons:f.use_smooth=True
  if cachekey:CACHE[cachekey]=d
 o=bpy.data.objects.new(n,d);bpy.context.collection.objects.link(o);place(o,p,parent)
 return o
def box(n,p,d,ma,bev=1,parent=None,required=False,rot=None):
 a,b,c=[q/2 for q in d];vs=[(-a,-b,-c),(a,-b,-c),(a,b,-c),(-a,b,-c),(-a,-b,c),(a,-b,c),(a,b,c),(-a,b,c)];fs=[(0,3,2,1),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)]
 o=mesh(n,vs,fs,ma,p,parent,min(bev,min(d)*.24),False,('box',tuple(d),ma,bev))
 if rot:o.rotation_euler=rot
 if required:REQ[n]='mesh'
 # Texture-ready front planes: planar UV in native X/Z, front normal -Y.
 if n in ('screen','phone_screen','tablet_screen','laptop_screen') or n.startswith('tag_face_'):
  if not o.data.uv_layers: 
   uv=o.data.uv_layers.new(name='UVMap')
   for loop in o.data.loops:
    co=o.data.vertices[loop.vertex_index].co
    uv.data[loop.index].uv=(co.x/(d[0]*.001)+.5,co.z/(d[2]*.001)+.5)
 return o
def cyl(n,p,r,h,ma,axis='Z',parent=None,required=False,seg=32):
 vs=[(r*cos(2*pi*i/seg),r*sin(2*pi*i/seg),z) for z in [-h/2,h/2] for i in range(seg)]
 if axis=='Y':vs=[(x,z,-y) for x,y,z in vs]
 if axis=='X':vs=[(z,y,-x) for x,y,z in vs]
 fs=[tuple(reversed(range(seg))),tuple(range(seg,2*seg))]+[(i,(i+1)%seg,(i+1)%seg+seg,i+seg) for i in range(seg)]
 o=mesh(n,vs,fs,ma,p,parent,0,False,('cyl',r,h,ma,axis,seg))
 for f in o.data.polygons:
  if len(f.vertices)==4:f.use_smooth=True
 if required:REQ[n]='mesh'
 return o
def ball(n,p,d,ma,parent=None,required=False):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,radius=1,location=(0,0,0));o=bpy.context.object;o.name=n
 for v in o.data.vertices:
  for i in range(3):v.co[i]*=d[i]*.0005
 o.data.materials.append(M[ma]);[setattr(f,'use_smooth',True) for f in o.data.polygons];place(o,p,parent)
 if required:REQ[n]='mesh'
 return o
def tube(n,points,r,ma,parent=None,required=False):
 # Closed swept ring mesh, smooth tubular path. Cap both ends.
 ps=[V(p) for p in points];vs=[];seg=10
 for i,p in enumerate(ps):
  t=(ps[min(i+1,len(ps)-1)]-ps[max(i-1,0)]).normalized();ref=V((0,1,0)) if abs(t.y)<.9 else V((0,0,1))
  u=t.cross(ref).normalized();v=t.cross(u).normalized()
  vs.extend(tuple(p+r*(u*cos(2*pi*j/seg)+v*sin(2*pi*j/seg))) for j in range(seg))
 fs=[tuple(reversed(range(seg))),tuple(range((len(ps)-1)*seg,len(ps)*seg))]
 fs += [(i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j) for i in range(len(ps)-1) for j in range(seg)]
 # center pivot at first point or explicit parent; p centroid useful root
 loc=ps[0];o=mesh(n,[tuple(V(q)-loc) for q in vs],fs,ma,loc,parent,0,True)
 if required:REQ[n]='mesh'
 return o
def rod(n,a,b,r,ma,parent=None):
 return tube(n,[a,b],r,ma,parent)
def screw(n,p,r=2,parent=None,axis='Y'):
 cyl(n,p,r,1.6,'metal',axis,parent,seg=16)
 if axis=='Y':box(n+'_slot',(p[0],p[1]-1.1,p[2]),(r*1.2,.5,.65),'dark',.1,parent)
def led(n,p,ma='green',parent=None,d=(3,2,3)):
 box(n,p,d,ma,.6,parent,required=n.startswith('led_'))
def port(n,x,y,z,parent,anchorname=None):
 # recessed dark mouth surrounded by four substantial stamped metal edges; y is front face.
 box(n+'_housing',(x,y+2.5,z),(18,8,16),'metal',1,parent)
 box(n+'_cavity',(x,y-1.8,z),(14.6,1.2,11),'black',.5,parent)
 for i in range(8):box(n+'_pin'+str(i),(x-5.5+i*1.55,y-2.55,z+3.0),(.65,.65,3.1),'gold',.15,parent)
 box(n+'_key',(x,y-2.5,z-4),(7,1.2,2.1),'dark',.25,parent)
 if anchorname:empty(anchorname,(x,y-3.1,z),parent,True)
def vents(n,x,y,z,w,count,parent=None):
 for i in range(count):box(n+str(i),(x-w/2+(i+.5)*w/count,y,z),(w/count*.54,1.0,8),'dark',.35,parent)
def label(n,x,y,z,w,h,parent=None):
 return box(n,(x,y,z),(w,1.1,h),'cream',.55,parent)
def din(n,x,y,z,w,parent=None):
 box(n+'_back',(x,y,z),(w,4,35),'metal',.6,parent)
 for s in [-1,1]:box(n+'_lip'+str(s),(x,y-4,z+s*16),(w,6,3),'metal',.6,parent)
def rail_parts(n,x,y,z,parent=None):
 # breaker bank, terminal blocks and row of colored wires
 for i in range(3):
  xx=x-18+i*18;box(n+'_breaker'+str(i),(xx,y,z),(17,43,72),'white',1.2,parent)
  box(n+'_toggle'+str(i),(xx,y-23,z+3),(10,7,12),'dark',1,parent)
  cyl(n+'_toplug'+str(i),(xx,y-24,z+26),3.5,1.8,'metal','Y',parent)
 for i in range(10):
  xx=x+48+i*9
  box(n+'_term'+str(i),(xx,y+3,z-9),(8,34,38),'light' if i<8 else 'amber',1,parent)
  screw(n+'_terminal_screw'+str(i),(xx,y-15,z-1),2.2,parent)
def duct(n,x,y,z,w,h,parent=None):
 box(n,(x,y,z),(w,24,h),'shell',1.8,parent)
 if w>h:
  for i in range(int(w//12)):box(n+'_slot'+str(i),(x-w/2+6+i*12,y-12.6,z),(4,1,12),'dark',.45,parent)
 else:
  for i in range(int(h//12)):box(n+'_slot'+str(i),(x,y-12.6,z-h/2+6+i*12),(10,1,4),'dark',.45,parent)
def plc_panel(letter,cx,style):
 p=empty('plc_'+letter,(cx,0,0),required=True)
 box(letter+'_backplate',(cx,0,300),(520,14,600),'light',6,p)
 for s in [-1,1]:
  box(letter+'_edge'+str(s),(cx+s*248,-5,300),(12,18,574),'metal',2,p)
  screw(letter+'_mount'+str(s),(cx+s*236,-8,570),4,p)
  screw(letter+'_mount_low'+str(s),(cx+s*236,-8,30),4,p)
 duct(letter+'_topduct',cx,-28,551,450,44,p);duct(letter+'_middileduct',cx,-28,266,450,34,p)
 duct(letter+'_sideL',cx-216,-28,410,32,240,p);duct(letter+'_sideR',cx+216,-28,410,32,240,p)
 din(letter+'_rail1',cx,-16,407,400,p);din(letter+'_rail2',cx,-16,145,400,p)
 rail_parts(letter+'_lower',cx-95,-46,143,p)
 # PLC family silhouettes are intentionally distinct and not copies of actual vendor models.
 if style==0:
  box(letter+'_cpu',(cx-40,-75,407),(188,104,154),'shell',5,p)
  box(letter+'_face',(cx-40,-129,407),(177,5,140),'light',3,p)
  box(letter+'_io_cover',(cx-40,-134,365),(166,7,25),'dark',2,p)
  for i in range(3):box(letter+'_extension'+str(i),(cx+72+i*37,-69,407),(35,93,151),'shell',2,p)
  for i in range(3):vents(letter+'_modulevent'+str(i),cx+72+i*37,-117.1,444,26,4,p)
  px=cx-73;py=-132;z=416
  label(letter+'_cpu_label',cx-48,-132.5,462,122,14,p)
 elif style==1:
  box(letter+'_rack',(cx,-35,407),(350,36,163),'metal',3,p)
  for i,w in enumerate([64,52,46,46,46,46]):
   xx=cx-145+[0,59,109,157,205,253][i]
   box(letter+'_module'+str(i),(xx,-75,407),(w,103,160),'bluegray',3,p)
   box(letter+'_module_face'+str(i),(xx,-128,407),(w-6,5,142),'dark',2,p)
   box(letter+'_header'+str(i),(xx,-131.5,462),(w-8,3,23),'light',1,p)
   for k in range(4):led('led_'+letter+'_'+str(i)+'_'+str(k),(xx-9+(k%2)*8,-132.5,433-(k//2)*7),'green' if k<2 else 'amber',p,(4,1.5,3))
   vents(letter+'_vent'+str(i),xx,-131.2,365,w-12,4,p)
  px=cx-86;py=-132;z=401
 else:
  for i,w in enumerate([44,82,38,38,38,38,38]):
   xx=cx-157+[0,64,128,168,208,248,288][i]
   box(letter+'_slim'+str(i),(xx,-60,407),(w,76,147),'white',2,p)
   box(letter+'_topcap'+str(i),(xx,-78,477),(w-3,38,10),'shell',1,p)
   box(letter+'_bottomcap'+str(i),(xx,-78,337),(w-3,38,10),'shell',1,p)
   box(letter+'_stripe'+str(i),(xx,-99.1,436),(w-8,2,16),'blue',.8,p)
   for j in range(3):led('led_'+letter+'_'+str(i)+'_'+str(j),(xx-6+j*6,-101.1,415),'green',p,(3,1.2,3))
  px=cx-93;py=-101.5;z=387
 port(letter+'_rj45',px,py,z,p,'a_eth_'+letter)
 for k in range(3):led('led_'+letter+'_status'+str(k),(px+15+k*9,py-1.8,z+23),'green' if k<2 else 'amber',p,(4,2,4))
 for i in range(5):
  xx=cx+48+i*12
  tube(letter+'_fieldwire'+str(i),[(xx,-52,337),(xx,-52,313),(xx,-43,297),(xx,-42,283)],1.7,'blue' if i%2 else 'dark',p)
def mixed():
 for i,style in enumerate([0,1,2]):plc_panel('abc'[i],(i-1)*590,style)
def monitor(n,x,y,z,w,h,parent=None,screenname='screen'):
 box(n+'_body',(x,y,z),(w,32,h),'dark',9,parent)
 box(screenname,(x,y-17.4,z+3),(w-28,2.6,h-30),'screen',3,parent,True)
 # no solid GUI overlay: separate screen is editable. Tiny hardware indicator outside view.
 led('led_'+n+'_power',(x+w/2-12,y-17,z-h/2+8),'green',parent,(3,2,3))
def scada():
 box('desk_top',(0,0,735),(1120,650,36),'light',12)
 for x in [-475,475]:
  for y in [-250,250]:box('desk_leg_'+str(x)+'_'+str(y),(x,y,357),(48,48,714),'shell',4)
  box('desk_crossbar_'+str(x),(x,0,140),(40,500,40),'shell',3)
 monitor('industrial_monitor',0,90,1035,590,350)
 box('monitor_stem',(0,105,824),(80,64,158),'shell',5)
 box('monitor_base',(0,85,764),(260,210,20),'dark',5)
 box('keyboard_shell',(-45,-154,763),(450,156,22),'dark',6)
 for row in range(5):
  for col in range(15):
   if row==4 and 4<=col<=9:continue
   box('key_%d_%d'%(row,col),(-243+col*28,-209+row*26,777),(24,22,4),'light',1.5)
 box('spacebar',(-45,-105,777),(164,22,4),'light',1.5)
 ball('mouse',(258,-170,777),(76,115,46),'dark')
 box('ipc_case',(360,132,903),(170,240,264),'shell',6)
 box('ipc_face',(360,9,903),(156,5,246),'dark',3)
 vents('ipc_vent',360,5.8,964,125,10)
 led('led_ipc_power',(318,5.2,817),'green',d=(7,2,7))
def server_core():
 # Cut-away wall frame leaves actual visible PCB and internal module; no fake xray overlay.
 box('chassis_back',(0,31,100),(178,6,184),'shell',3)
 box('chassis_left',(-85,0,100),(8,56,184),'light',2)
 box('chassis_floor',(0,0,4),(178,68,8),'light',2)
 box('chassis_top',(0,0,196),(178,68,8),'light',2)
 box('chassis_right_edge',(85,16.25,100),(8,23.5,184),'light',2)
 box('pcb',(0,21,100),(150,5,176),'teal',2)
 for i in range(5):
  box('chip_'+str(i),(-43+i*20,13,48),(13,10,20),'black',1.4)
  rod('trace_'+str(i),(-43+i*20,17,65),(-43+i*20,17,100),.65,'gold')
 box('module_socket',(0,9,119),(88,22,82),'dark',3)
 box('opcua_core',(0,-9,119),(74,22,65),'teal',5,required=True)
 box('core_lumen',(0,-21,119),(52,2.5,43),'cyan',4)
 # stacked chip fins + contact pins, visible on cut edge
 for i in range(6):box('core_heatfin_'+str(i),(-27+i*11,-23,119),(3.3,3,37),'metal',.5)
 port('ua_port',0,-32,26,R,'a_port')
 for i in range(3):led('led_core_'+str(i),(60,-13,174-i*9),'green',d=(5,2,5))
def lockicon(n,x,y,z,scale,parent=None,shackle=''):
 b=box(n,(x,y,z),(45*scale,22*scale,34*scale),'gold',4*scale,parent,required=n in ['lock_readonly','padlock'])
 pts=[(x-13*scale,y,z+12*scale),(x-13*scale,y,z+29*scale)]
 pts += [(x+13*scale*cos(pi-i*pi/12),y,z+(29+13*sin(pi-i*pi/12))*scale) for i in range(1,13)]
 pts += [(x+13*scale,y,z+12*scale)]
 tube(shackle or n+'_shackle',pts,4*scale,'metal',b,required=bool(shackle))
 cyl(n+'_keyhole',(x,y-12*scale,z),3.5*scale,2*scale,'dark','Y',b,seg=24)
 return b
def tree():
 # 3D tree with upper trunk, actual T branch and child stems.
 root=box('node_machine1',(0,0,254),(152,58,50),'blue',12,required=True)
 rod('trunk',(0,0,229),(0,0,177),6,'metal')
 rod('branch',(-171,0,177),(171,0,177),6,'metal')
 for i,(name,x,ma) in enumerate([('node_temperature',-171,'teal'),('node_speed',0,'cyan'),('node_motor_status',171,'bluegray')]):
  rod(name+'_stem',(x,0,177),(x,0,117),5,'metal')
  b=box(name,(x,0,84),(145,54,66),ma,14,required=True)
  # icons front left enough room for labels overlay
  if i==0:
   cyl('thermo_bulb',(x-41,-29,71),10,3,'white','Y',b)
   box('thermo_tube',(x-41,-29,88),(8,3,29),'white',2,b)
   lockicon('lock_readonly',x+34,-33,68,.51,b)
  elif i==1:
   cyl('speed_dial',(x-38,-29,83),19,3,'white','Y',b)
   rod('speed_pointer',(x-38,-32,83),(x-30,-32,94),2,'dark',b)
   pen=box('pen_writable',(x+38,-35,83),(11,10,48),'gold',2,b,True, (0,-.58,0))
   # tip child with world orientation avoided; one sculpted tip via world separate near pencil
   ball('pen_tip',(x+51,-35,63),(7,7,11),'dark',pen)
  else:
   cyl('motor_icon',(x-35,-30,84),18,5,'white','Y',b);cyl('motor_axle',(x-35,-34,84),7,3,'dark','Y',b)
   led('led_motor_running',(x+37,-31,84),'green',b,(18,5,18))
 # feet provide visible freestanding composition; slender stem not fake board.
 for x in [-171,0,171]:box('foot_'+str(x),(x,0,17),(100,72,34),'shell',8);rod('footstem_'+str(x),(x,0,34),(x,0,51),5,'metal')
def capsule():
 for i,(n,x,ma) in enumerate([('cmp_value',-112,'blue'),('cmp_quality',0,'quality'),('cmp_time',112,'navy')]):
  b=box(n,(x,0,58),(104,86,116),ma,18,required=True)
  if i==0:
   for j,h in enumerate([28,50,39]):box('value_bar'+str(j),(x-27+j*27,-44,39+h/2),(16,5,h),'white',2,b)
  elif i==1:
   # white check stays unchanged when material goes red; neutral face may be overlayed.
   rod('quality_tick1',(x-25,-45,56),(x-8,-45,39),5,'white',b);rod('quality_tick2',(x-8,-45,39),(x+25,-45,75),5,'white',b)
  else:
   cyl('clock_face',(x,-44,58),36,5,'cream','Y',b)
   for j in range(12):
    ang=j*2*pi/12;box('time_mark'+str(j),(x+28*sin(ang),-47,58+28*cos(ang)),(2.4,1.1,5),'navy',.3,b,rot=(0,ang,0))
   # pivot at true clock center, hands are separate meshes with local origin at center.
   for nn,length,ang in [('hand_h',16,-.75),('hand_m',25,1.2)]:
    vs=[(-2.4,-.6,0),(2.4,-.6,0),(2.4,-.6,length),(-2.4,-.6,length),(-2.4,.6,0),(2.4,.6,0),(2.4,.6,length),(-2.4,.6,length)]
    o=mesh(nn,vs,[(0,3,2,1),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],'dark',(x,-48.3 if nn=='hand_h' else -50,58),b,.5);o.rotation_euler.y=ang;REQ[nn]='mesh'
   cyl('clock_pin',(x,-51.4,58),3.4,2,'gold','Y',b)
 for x in [-56,56]:box('capsule_joint_'+str(x),(x,0,58),(8,66,82),'metal',2)
def security():
 cert=box('cert',(-94,7,92),(122,12,182),'paper',5,required=True)
 box('cert_border',(-94,.3,92),(111,1,169),'gold',3,cert)
 box('cert_inner',(-94,-.6,92),(104,1,161),'paper',2,cert)
 for i,w in enumerate([72,84,65,80]):box('cert_rule_'+str(i),(-94,-1.7,150-i*17),(w,1.4,3.5),'bluegray',.6,cert)
 cyl('cert_seal',(-94,-3,41),20,4,'gold','Y',cert)
 cyl('cert_seal_center',(-94,-5.7,41),13,1.3,'amber','Y',cert)
 for s in [-1,1]:box('seal_ribbon'+str(s),(-94+s*10,-2.5,21),(10,2,20),'red',.3,cert,rot=(0,s*.2,0))
 lockicon('padlock',34,-9,41,1.8,R,'padlock_shackle')
 key=empty('key',(130,-11,15),required=True)
 # ring as swept open path whose ends meet under a shaft; no duplicate end face.
 # Closed torus in X/Z with no end caps or coincident seams.
 vs=[((21+5.5*cos(j*2*pi/12))*cos(i*2*pi/48),5.5*sin(j*2*pi/12),(21+5.5*cos(j*2*pi/12))*sin(i*2*pi/48)) for i in range(48) for j in range(12)]
 fs=[(i*12+j,((i+1)%48)*12+j,((i+1)%48)*12+(j+1)%12,i*12+(j+1)%12) for i in range(48) for j in range(12)]
 mesh('key_ring',vs,fs,'gold',(130,-11,37),key,0,True)
 box('key_shaft',(130,-11,89),(12,11,66),'gold',2,key)
 for i,w in enumerate([26,19]):box('key_tooth'+str(i),(130+w/2-3,-11,113-i*16),(w,8,11),'gold',1.5,key)
def gateway():
 box('gateway_chassis',(0,0,66),(124,96,132),'shell',4)
 box('gateway_face',(0,-49,66),(116,4,125),'dark',2)
 for i in range(11):box('heatfin_'+str(i),(-51+i*10.2,6,135),(5.5,80,6),'metal',1.2)
 for s in [-1,1]:
  box('endcap'+str(s),(s*62,0,66),(3.6,91,125),'bluegray',2)
  screw('front_screw'+str(s),(s*51,-52,119),2.7)
 box('face_header',(0,-52,106),(71,2.2,18),'cream',1.4)
 port('lan',-29,-53,53,R,'a_lan');port('wan',29,-53,53,R,'a_wan')
 for n,x,ma in [('led_pwr',-35,'green'),('led_lan',0,'cyan'),('led_wan',35,'amber')]:led(n,(x,-52.8,84),ma,d=(5,2,5))
 for i in range(4):box('dc_terminal'+str(i),(-35+i*9,-52,25),(7.6,7,12),'green' if i%2==0 else 'dark',.8)
 box('din_clip',(0,51,62),(78,9,38),'metal',2)
def broker():
 box('hub_body',(0,0,157),(324,142,314),'navy',13)
 box('hub_face',(0,-72,157),(310,4,299),'shell',8)
 # Six slots, independent detachable front cassettes; central dispatch hardware visibly distinct.
 for i in range(6):
  x=-97 if i<3 else 97;z=239-(i%3)*75
  b=box('slot_'+str(i),(x,-83,z),(103,28,56),'bluegray',5,required=True)
  box('slot_mouth_'+str(i),(x,-98,z),(84,2,34),'dark',3,b)
  box('slot_insert_'+str(i),(x-4,-100,z),(66,3,18),'cyan',2,b)
  led('led_slot_'+str(i),(x+40,-100,z),'green',b,(5,2,5))
  rod('slot_path_'+str(i),(x/2,-77,z),(math.copysign(32,x),-77,z),2.4,'teal')
 core=box('core',(0,-92,164),(65,39,114),'teal',9,required=True)
 cyl('dispatch_ring',(0,-113,164),26,5,'metal','Y',core)
 cyl('dispatch_lens',(0,-116.5,164),21,3,'cyan','Y',core)
 for x in [-135,135]:box('rack_foot_'+str(x),(x,0,7),(42,100,14),'dark',3)
 for i in range(8):box('topvent_'+str(i),(-99+28*i,0,314),(13,77,1.6),'dark',.5)
def tags():
 for i,(x,w,ma) in enumerate([(-160,136,'blue'),(-16,126,'teal'),(139,160,'bluegray')]):
  b=box('seg_'+str(i+1),(x,0,48),(w,36,96),ma,13,required=True)
  # flat clearer edit surface; blank; children preserve transform.
  box('tag_face_'+str(i+1),(x,-19,48),(w-26,2,62),'cream',7,b)
  cyl('tag_eyelet_'+str(i+1),(x-w/2+9,-20,48),3.8,2,'metal','Y',b)
 for i,x in enumerate([-88,55]):rod('topic_separator_'+str(i),(x-6,-3,17),(x+6,-3,78),4,'metal')
def envelope():
 env=box('env',(0,0,81),(224,34,162),'cream',10,required=True)
 # Embossed diagonal folds, visible from front; no overlapping coplanar faces.
 for x in [-98,98]:rod('fold_'+str(x),(x,-18,148),(0,-18,61),2.9,'bluegray',env);rod('bottom_fold_'+str(x),(x,-18,16),(0,-18,61),2.6,'bluegray',env)
 rod('flap_ridge',(-98,-20,148),(98,-20,148),2.7,'bluegray',env)
 flag=box('retain_flag',(78,5,153),(33,12,54),'amber',4,required=True)
 box('flag_tail',(78,5,123),(10,12,14),'amber',1.6,flag)
 tick=empty('ack_tick',(77,-29,30),required=True)
 cyl('ack_medal',(77,-27,30),26,13,'green','Y',tick)
 rod('ack_short',(63,-35,30),(73,-35,20),4,'white',tick);rod('ack_long',(73,-35,20),(91,-35,42),4,'white',tick)
def devices():
 # separate reusable standalone devices, same scale as real objects.
 phone=empty('phone',(-260,0,0),required=True)
 box('phone_shell',(-260,0,83),(79,13,166),'navy',9,phone)
 box('phone_screen',(-260,-7.3,83),(69,2.4,150),'screen',6,phone,True)
 box('phone_speaker',(-260,-8.7,158),(14,1.1,2.4),'black',.6,phone)
 tablet=empty('tablet',(-101,0,0),required=True)
 box('tablet_shell',(-101,0,102),(186,12,204),'dark',8,tablet)
 box('tablet_screen',(-101,-6.8,102),(172,2,187),'screen',5,tablet,True)
 laptop=empty('laptop',(158,0,0),required=True)
 box('laptop_base',(158,-48,7),(298,210,14),'shell',5,laptop)
 box('laptop_keys_recess',(158,-44,15),(271,103,2),'dark',3,laptop)
 for i in range(5):
  for j in range(14):box('laptop_key_%d_%d'%(i,j),(33+j*19,-85+i*19,17),(16,16,3),'light',.8,laptop)
 box('trackpad',(158,-123,15.3),(101,40,1.5),'bluegray',2,laptop)
 box('laptop_display',(158,57,105),(298,14,187),'navy',6,laptop)
 box('laptop_screen',(158,49,105),(280,2,166),'screen',4,laptop,True)
def cloud():
 box('cloud_rack',(0,4,103),(198,135,206),'navy',8)
 for i in range(4):
  z=35+i*43
  box('cloud_server_'+str(i),(0,-67,z),(182,11,34),'bluegray',4)
  for j in range(3):led('led_cloud_'+str(i)+'_'+str(j),(-73+j*10,-74,z),'green' if j!=2 else 'cyan',d=(5,1.7,4))
  box('server_slot_'+str(i),(34,-74,z),(84,2,8),'black',1)
 # cloud silhouette formed from a single union-like smooth stylized volume of overlapping puffs.
 for i,(x,z,d) in enumerate([(-73,227,110),(-23,265,132),(41,256,115),(88,227,90)]):ball('cloud_puff_'+str(i),(x,2,z),(d,86,d*.85),'cream')
 box('cloud_lower',(0,2,218),(230,78,48),'cream',20)
 rod('antenna',(88,44,204),(88,44,314),3.4,'metal')
 ball('antenna_tip',(88,44,314),(9,9,9),'cyan')
def will():
 b=box('beacon_base',(-105,0,14),(100,100,28),'dark',6)
 cyl('beacon_mount',(-105,0,34),36,15,'metal')
 beacon=cyl('beacon',(-105,0,72),34,63,'red',required=True)
 ball('beacon_dome',(-105,0,103),(68,68,28),'red',beacon)
 for i in range(14):
  a=i*2*pi/14;rod('beacon_rib'+str(i),(-105+34.3*cos(a),34.3*sin(a),46),(-105+34.3*cos(a),34.3*sin(a),98),.75,'amber',beacon)
 # open C links with opposing broken ends. Distinct mesh pivots; no intersection.
 for n,x,sgn in [('chain_l',26,1),('chain_r',130,-1)]:
  if sgn==1:angles=[math.radians(a) for a in range(47,314,7)]
  else:angles=[math.radians(a) for a in range(-133,134,7)]
  pts=[(x+46*cos(a),0,54+33*sin(a)) for a in angles]
  tube(n,pts,8,'metal',required=True)
 # warning sparks separated around the gap
 for i,(a,b) in enumerate([((70,-5,96),(84,-5,111)),((86,-6,75),(105,-6,83)),((83,-6,40),(100,-6,25))]):rod('break_spark'+str(i),a,b,2.7,'amber')
MODELS=[('mixed-plc-line',mixed),('scada-station',scada),('opcua-server-core',server_core),('opcua-tree',tree),('datavalue-capsule',capsule),('security-kit',security),('edge-gateway',gateway),('mqtt-broker-hub',broker),('topic-address-tags',tags),('message-envelope',envelope),('subscriber-devices',devices),('cloud-node',cloud),('will-alert',will)]
def bounding():
 bpy.context.view_layer.update()
 pts=[o.matrix_world@V(q) for o in bpy.context.scene.objects if o.type=='MESH' for q in o.bound_box]
 return V(tuple(min(p[i] for p in pts) for i in range(3))),V(tuple(max(p[i] for p in pts) for i in range(3)))
def gl(v):return [round(v.x,6),round(v.z,6),round(-v.y,6)]
def setup(n):
 global R,REQ,CACHE
 bpy.ops.wm.read_factory_settings(use_empty=True);REQ={};CACHE={};R=None;materials();R=empty(n+'_root');bpy.context.scene.unit_settings.system='METRIC'
def export(n):
 lo,hi=bounding();shift=V((-(lo.x+hi.x)/2,-(lo.y+hi.y)/2,-lo.z))
 # root remains identity, translate its immediate children instead.
 for o in R.children:o.location+=shift
 lo,hi=bounding(); assert abs(lo.z)<1e-6 and abs(lo.x+hi.x)<1e-6 and abs(lo.y+hi.y)<1e-6
 nodes={k:{'kind':v,'translation_world_gltf_m':gl(bpy.data.objects[k].matrix_world.translation),'parent':bpy.data.objects[k].parent.name if bpy.data.objects[k].parent else None} for k,v in REQ.items()}
 # Export every scene mesh and node; the authored root remains at base-centre.
 path=OUT/(n+'.glb')
 bpy.ops.export_scene.gltf(filepath=str(path),export_format='GLB',export_yup=True,export_apply=True,export_materials='EXPORT',export_cameras=False,export_lights=False)
 sz=path.stat().st_size;assert sz<8_000_000
 return {'file':path.name,'bytes':sz,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'dimensions_gltf_m':gl(hi-lo)[:2]+[round(hi.y-lo.y,6)],'bounds_gltf_m':{'min':[round(lo.x,6),round(lo.z,6),round(-hi.y,6)],'max':[round(hi.x,6),round(hi.z,6),round(-lo.y,6)]},'root':R.name,'required_nodes':nodes}
if __name__=='__main__':
 selected=set(sys.argv[sys.argv.index('--')+1:]) if '--' in sys.argv else set()
 old={x['file']:x for x in json.loads((OUT/'manifest.json').read_text())['assets']} if selected else {}
 a=[]
 for n,fn in MODELS:
  if selected and n not in selected:a.append(old[n+'.glb']);continue
  setup(n);fn();a.append(export(n));print('BUILT',n,a[-1]['bytes'],flush=True)
 (OUT/'manifest.json').write_text(json.dumps({'episode':'38 OPC UA & MQTT','units':'metres; glTF Y up, +Z toward front, root base centre','style':'Original generic industrial PBR and dimensional teaching props; no vendor marks or text textures','assets':a},indent=2)+'\n')
