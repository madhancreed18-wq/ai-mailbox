"""Original EP37 steam-boiler teaching props. All design dimensions in mm, exported glTF metres.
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
 ('boiler_white',(.76,.80,.81),.35,.32,0),('cast',(.12,.19,.23),.32,.39,0),('insulation',(.68,.68,.59),.12,.52,0),('hot',(.36,.17,.085),.5,.4,.15),('jacket',(.032,.041,.049),.04,.44,0),('flame_outer',(1,.31,.02),.0,.39,2),('flame_inner',(1,.83,.16),.0,.34,3),('steam',(.84,.89,.94),0,.65,0),('shell',(.25,.29,.32),.15,.38,0),('light',(.69,.74,.76),.1,.38,0),('white',(.88,.88,.82),.03,.36,0),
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
# Annular sections are solid-walled, open-bore and watertight meshes.
def ring(n,p,ro,ri,h,ma,axis='Z',parent=None,seg=48):
 vs=[]
 for z,r in [(-h/2,ro),(h/2,ro),(-h/2,ri),(h/2,ri)]:
  for i in range(seg):
   x,y=r*cos(2*pi*i/seg),r*sin(2*pi*i/seg)
   vs.append((x,y,z) if axis=='Z' else (x,z,-y) if axis=='Y' else (z,y,-x))
 fs=[]
 for i in range(seg):
  j=(i+1)%seg
  fs.extend([(i,j,seg+j,seg+i),(2*seg+i,3*seg+i,3*seg+j,2*seg+j),(i,2*seg+i,2*seg+j,j),(seg+i,seg+j,3*seg+j,3*seg+i)])
 o=mesh(n,vs,fs,ma,p,parent,0,False,('ring',ro,ri,h,ma,axis,seg))
 for i,f in enumerate(o.data.polygons):f.use_smooth=i%4<2
 return o
def pipe(n,pts,r,ma='metal',p=None):return tube(n,pts,r,ma,p)
def flange(n,p,r,ri,h,axis='Z',parent=None,bolts=8):
 ring(n,p,r,ri,h,'metal',axis,parent,seg=48)
 for i in range(bolts):
  a=2*pi*i/bolts;u=(r+ri)/2*cos(a);v=(r+ri)/2*sin(a)
  q=(p[0]+u,p[1]+v,p[2]+h*.5+4) if axis=='Z' else (p[0]+u,p[1]-h*.5-4,p[2]+v) if axis=='Y' else (p[0]+h*.5+4,p[1]+u,p[2]+v)
  cyl(n+'_hex_'+str(i),q,max(2,(r-ri)*.19),8,'metal',axis,parent,seg=6)
def handwheel(n,p,r,parent=None,axis='Z'):
 ring(n,p,r,r*.76,r*.22,'red',axis,parent)
 for i in range(3):
  a=i*2*pi/3
  q=(p[0]+r*.81*cos(a),p[1]+r*.81*sin(a),p[2]) if axis=='Z' else (p[0]+r*.81*cos(a),p[1],p[2]+r*.81*sin(a))
  rod(n+'_spoke'+str(i),p,q,r*.075,'red',parent)
 cyl(n+'_hub',p,r*.21,r*.28,'metal',axis,parent,seg=16)
def valve(n,p,axis='Z',r=65,parent=None):
 x,y,z=p;g=empty(n,p,parent)
 ball(n+'_body',p,(2*r,2*r,2*r),'cast',g)
 for s in [-1,1]:
  q=(x,y,z+s*r*.90) if axis=='Z' else (x,y+s*r*.90,z) if axis=='Y' else (x+s*r*.90,y,z)
  flange(n+'_flange'+str(s),q,r*1.10,r*.51,r*.23,axis,g,6)
 # side/through valve handwheel located over the body; vertical valve bonnet offset horizontally
 if axis=='Z':
  cyl(n+'_bonnet',(x,y-r*.77,z),r*.5,r*.9,'cast','Y',g)
  cyl(n+'_stem',(x,y-r*1.45,z),r*.13,r*.82,'metal','Y',g)
  handwheel(n+'_wheel',(x,y-r*1.87,z),r*.95,g,'Y')
 else:
  cyl(n+'_bonnet',(x,y,z+r*.76),r*.5,r*.85,'cast','Z',g)
  cyl(n+'_stem',(x,y,z+r*1.4),r*.13,r*.8,'metal','Z',g)
  handwheel(n+'_wheel',(x,y,z+r*1.8),r*.92,g)
 return g
def gland(n,p,r=8,axis='X',parent=None):
 # hollow central entry, two compression nuts plus sleeve
 x,y,z=p
 def offset(t):return (x+t,y,z) if axis=='X' else (x,y+t,z) if axis=='Y' else (x,y,z+t)
 cyl(n+'_hex',offset(0),r*1.32,r*.85,'metal',axis,parent,seg=6)
 ring(n+'_socket',offset(r*.72),r,r*.54,r*.70,'dark',axis,parent,seg=24)
def textmesh(n,txt,p,size,parent=None,ma='dark'):
 cu=bpy.data.curves.new(n,'FONT');cu.body=txt;cu.align_x='CENTER';cu.align_y='CENTER';cu.size=size*.001;cu.extrude=.00008;cu.resolution_u=4
 o=bpy.data.objects.new(n,cu);bpy.context.collection.objects.link(o);place(o,p,parent);o.rotation_euler=(pi/2,0,0);cu.materials.append(M[ma]);bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.convert(target='MESH');o.select_set(False)
 # Font tessellation can contain zero-area triangles along glyph outlines.
 bm=bmesh.new();bm.from_mesh(o.data)
 bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=1e-8)
 bmesh.ops.dissolve_degenerate(bm,edges=list(bm.edges),dist=1e-8)
 bmesh.ops.dissolve_limit(bm,angle_limit=.0005,verts=list(bm.verts),edges=list(bm.edges),use_dissolve_boundaries=False)
 bmesh.ops.triangulate(bm,faces=list(bm.faces),quad_method='BEAUTY',ngon_method='BEAUTY')
 bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(o.data);bm.free();o.data.update()
 return o

# Compact industrial dot-matrix legends: each printed cell is a closed, non-overlapping
# micro-solid. No text curve tessellation, no logo, no zero-area font triangles.
FONT={
 'A':['01110','10001','10001','11111','10001','10001','10001'],
 'C':['01111','10000','10000','10000','10000','10000','01111'],
 'E':['11111','10000','10000','11110','10000','10000','11111'],
 'I':['111','010','010','010','010','010','111'],
 'L':['10000','10000','10000','10000','10000','10000','11111'],
 'M':['10001','11011','10101','10101','10001','10001','10001'],
 'm':['00000','00000','11010','10101','10101','10101','10101'],
 'N':['10001','11001','10101','10011','10001','10001','10001'],
 'O':['01110','10001','10001','10001','10001','10001','01110'],
 'P':['11110','10001','10001','11110','10000','10000','10000'],
 'R':['11110','10001','10001','11110','10100','10010','10001'],
 'S':['01111','10000','10000','01110','00001','00001','11110'],
 'T':['11111','00100','00100','00100','00100','00100','00100'],
 'U':['10001','10001','10001','10001','10001','10001','01110'],
 'V':['10001','10001','10001','10001','10001','01010','00100'],
 'Y':['10001','10001','01010','00100','00100','00100','00100'],
 '0':['01110','10001','10011','10101','11001','10001','01110'],
 '1':['010','110','010','010','010','010','111'],
 '2':['01110','10001','00001','00010','00100','01000','11111'],
 '4':['00010','00110','01010','10010','11111','00010','00010'],
 '+':['00000','00100','00100','11111','00100','00100','00000'],
 '-':['00000','00000','00000','11111','00000','00000','00000'],
 ' ':['000','000','000','000','000','000','000'],
}
def dotlegend(n,txt,p,height,parent=None,ma='dark'):
 txt=txt.replace('−','-').replace('–','-')
 gly=[FONT[c] for c in txt];u=height/7
 width=(sum(len(g[0])+1 for g in gly)-1)*u
 xx=-width/2;vs=[];fs=[];a=u*.46;b=.075
 for g in gly:
  for row,line in enumerate(g):
   for col,bit in enumerate(line):
    if bit!='1':continue
    x=xx+col*u+u*.5;z=(3-row)*u;k=len(vs)
    vs += [(x-a,-b,z-a),(x+a,-b,z-a),(x+a,b,z-a),(x-a,b,z-a),(x-a,-b,z+a),(x+a,-b,z+a),(x+a,b,z+a),(x-a,b,z+a)]
    fs += [tuple(k+j for j in f) for f in [(0,3,2,1),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)]]
  xx+=(len(g[0])+1)*u
 return mesh(n,vs,fs,ma,p,parent)

def terminal(n,x,y,z,parent,accent,caption=None,w=15,legend_ma="dark"):
 # Actual front entry bore, recessed metallic throat and clamp screw above it.
 g=empty(n,(x,y+1.0,z),parent,True)
 box(n+'_block_back',(x,y+7,z+4),(w,10,23),'dark',1.0,g)
 for dx in [-w/2+2,w/2-2]:box(n+'_block_wall',(x+dx,y+1.3,z+4),(4,4.6,23),'dark',.55,g)
 box(n+'_block_top',(x,y+1.3,z+9),(w-8,4.6,8),'dark',.45,g)
 box(n+'_block_bottom',(x,y+1.3,z-6),(w-8,4.6,3),'dark',.45,g)
 cyl(n+'_bore_bottom',(x,y+3.4,z),3.5,.7,'gold','Y',g,seg=24)
 ring(n+'_mouth',(x,y+.6,z),5.0,3.25,4,'metal','Y',g,seg=24)
 cyl(n+'_clamp',(x,y-1.0,z+8),3.6,2.2,'metal','Y',g,seg=20)
 box(n+'_slot',(x,y-2.3,z+8),(4.7,.65,.78),'dark',.10,g)
 box(n+'_color',(x,y-1.2,z-8),(w-3,1.4,3),accent,.4,g)
 if caption:
  ht=4.5 if len(caption)>4 else 5.0
  plate_w=max(w,min(22,(len(caption)*4.2+2)))
  box(n+'_legend_plate',(x,y+2.5,z+18.9),(plate_w,9,6.7),'cast' if legend_ma=='white' else 'cream',.45,g)
  dotlegend(n+'_legend',caption,(x,y-2.07,z+18.9),ht,g,legend_ma)
 return g
def pressure_gauge(x,y,z):
 g=empty('pressure_gauge',(x,y,z),required=True)
 cyl('gauge_back',(x,y+13,z),74,48,'cast','Y',g,seg=64)
 ring('gauge_bezel',(x,y-15,z),77,65,12,'metal','Y',g,seg=64)
 cyl('gauge_face',(x,y-15.5,z),64.5,1.4,'paper','Y',g,seg=64)
 # 0–20 bar, 270 degree physical travel. Tick marks at every bar.
 for i in range(21):
  a=math.radians(225-i*13.5);rr=54 if i%5==0 else 57.5
  u=cos(a);v=sin(a);p=(x+rr*u,y-17,z+rr*v)
  box('dial_tick_'+str(i),p,(10 if i%5==0 else 4.5,1.1,1.7),'dark',.15,g,rot=(0,-a,0))
  if i%5==0:textmesh('dial_number_'+str(i),str(i),(x+42*u,y-17.9,z+42*v),9,g)
 textmesh('dial_unit','bar',(x,y-18.0,z-22),8,g)
 needle=empty('gauge_needle',(x,y-19.6,z),g,True)
 # center pivot; initial 10 bar (up), rotation about native Y.
 box('needle_pointer',(x,y-19.6,z+23),(2.7,1.9,49),'red',.25,needle)
 box('needle_tail',(x,y-19.6,z-7),(5,2.4,14),'red',.5,needle)
 cyl('needle_hub',(x,y-22,z),6,3,'metal','Y',needle,seg=24)
 cyl('gauge_stem',(x,y,z-94),14,38,'gold','Z',g,seg=16)
 return g
def boiler():
 z=1080
 # 4 m horizontal shell incl. rear flange, burner and skid.
 base=empty('skid_base')
 for y in [-660,660]:
  box('skid_web',(0,y,75),(3930,120,150),'cast',7,base)
  for zz in [12,138]:box('skid_flange',(0,y,zz),(3940,200,24),'metal',3,base)
 for x in [-1560,-700,700,1530]:
  box('crossmember',(x,0,75),(118,1420,130),'cast',5,base)
 for x in [-1070,880]:
  for y in [-510,510]:
   box('saddle_leg',(x,y,269),(290,285,255),'cast',10)
   box('saddle_foot',(x,y,159),(365,338,27),'metal',4)
  ring('saddle_strap',(x,0,z),928,866,225,'cast','X',seg=72)
 shell=empty('shell_cladding',(0,0,z),required=True)
 ring('insulated_shell',(0,0,z),901,835,2910,'boiler_white','X',shell,96)
 for x in [-1400,-720,0,720,1400]:
  ring('cladding_band',(x,0,z),908,901,23,'metal','X',shell,96)
 # layered end flanges and door removable as one separate group
 for x in [-1473,1473]:ring('shell_end_rim',(x,0,z),921,823,42,'metal','X',shell,96)
 door=empty('front_door',(1496,0,z),required=True)
 cyl('refractory_door',(1503,0,z),891,92,'cast','X',door,seg=96)
 cyl('front_plate',(1561,0,z),842,27,'boiler_white','X',door,seg=96)
 rear=empty('rear_door',(-1496,0,z),required=True)
 cyl('rear_plate',(-1518,0,z),888,95,'cast','X',rear,seg=96)
 for i in range(28):
  a=2*pi*i/28;y=859*cos(a);zz=z+859*sin(a)
  cyl('door_bolt_'+str(i),(1576,y,zz),15,25,'metal','X',door,seg=6)
  cyl('rear_bolt_'+str(i),(-1579,y,zz),15,22,'metal','X',rear,seg=6)
 for zz in [z-420,z+420]:
  box('hinge_leaf',(1518,903,zz),(148,68,136),'cast',8,door)
  cyl('hinge_pin',(1570,937,zz),24,160,'metal','Z',door)
 # actual internal fire-tube passages with open bores for removable-shell view
 intern=empty('fire_tube_bundle',(0,0,z),required=True)
 ring('furnace_tube',(0,0,830),309,271,2890,'hot','X',intern,64)
 for zz in [1220,1360,1500,1640]:
  for yy in [-490,-350,-210,-70,70,210,350,490]:
   if yy*yy+(zz-z)**2>755**2:continue
   ring('return_firetube',(0,yy,zz),47,38,2870,'metal','X',intern,24)
 # taper flame lies within the furnace; an independent animation group
 f=empty('flame',(1250,0,830),required=True)
 for i,(xx,rr) in enumerate([(1280,145),(1080,175),(870,150),(660,105),(430,40)]):
  ball('flame_lobe_'+str(i),(xx,0,830),(340,rr*2,rr*2),'flame_outer',f)
 ball('flame_core',(1130,0,830),(660,145,145),'flame_inner',f)
 # front-mounted burner assembly over lower furnace
 burner=empty('burner',(1600,0,830),required=True)
 flange('burner_mount',(1595,0,830),234,135,36,'X',burner,8)
 cyl('burner_throat',(1662,0,830),160,130,'metal','X',burner,seg=64)
 cyl('blower_volute',(1790,35,830),220,155,'teal','X',burner,seg=64)
 box('blower_outlet',(1752,145,737),(160,160,122),'teal',17,burner)
 cyl('blower_side_cap',(1875,35,830),176,22,'metal','X',burner,seg=48)
 cyl('blower_motor',(1813,-253,830),104,144,'cast','Y',burner,seg=48)
 for i in range(8):ring('motor_cooling_fin',(1813,-310+i*17,830),117,101,7,'metal','Y',burner,32)
 cyl('motor_fan_cap',(1813,-330,830),109,22,'cast','Y',burner,seg=40)
 for i in range(8):
  a=2*pi*i/8;rod('motor_guard',(1813,-343,830),(1813+85*cos(a),-343,830+85*sin(a)),3,'metal',burner)
 box('burner_junction',(1790,-255,965),(122,111,83),'dark',9,burner)
 gland('burner_gland',(1790,-313,965),18,'Y',burner)
 ring('burner_gland_entry',(1790,-326,965),18,10,14,'dark','Y',burner)
 empty('a_burner',(1790,-333,965),burner,True)
 # rigid gas train, physical attachment to inlet and an upstream flange
 pipe('gas_train',[(1780,210,760),(1780,400,760),(1700,470,760),(1530,470,760)],38,'metal',burner)
 valve('gas_shutoff',(1780,350,760),'Y',50,burner)
 flange('gas_inlet',(1510,470,760),76,35,22,'X',burner,6)
 # Steam nozzle on top and crown stop valve
 pipe('steam_riser',[(-230,0,1935),(-230,0,2225)],84)
 flange('steam_nozzle',(-230,0,1985),136,83,32,'Z',R,8)
 valve('crown_valve',(-230,0,2200),'Z',110)
 pipe('steam_main',[(-230,0,2270),(-230,0,2430),(-285,0,2485),(-620,0,2485)],78)
 flange('steam_main_outlet',(-640,0,2485),130,74,30,'X',R,8)
 # Independent safety-valve branch, discharge rises from outlet.
 sv=empty('safety_valve',(-1000,0,2020),required=True)
 cyl('safety_nozzle',(-1000,0,1998),65,120,'metal','Z',sv)
 flange('safety_connection',(-1000,0,2041),92,49,24,'Z',sv,6)
 ball('safety_body',(-1000,0,2110),(155,164,165),'gold',sv)
 cyl('safety_spring_bonnet',(-1000,0,2240),61,200,'cast','Z',sv)
 cyl('safety_cap',(-1000,0,2344),70,33,'metal','Z',sv,seg=8)
 rod('safety_test_lever',(-1000,0,2372),(-1150,0,2390),13,'metal',sv)
 pipe('safety_discharge',[(-1000,-65,2110),(-1000,-210,2110),(-1000,-260,2160),(-1000,-260,2340)],53,'metal',sv)
 flange('safety_discharge_exit',(-1000,-260,2344),76,45,19,'Z',sv,6)
 plume=empty('steam_plume',(-1000,-260,2356),required=True)
 for i in range(5):
  rr=45+i*19;ball('steam_puff'+str(i),(-1000-i*22,-260-i*12,2380+i*77),(rr*2,rr*1.7,118),'steam',plume)
 # Pressure independent branches; gauge and high-limit switch on visible front side.
 pipe('instrument_manifold',[(1040,-330,1900),(1040,-500,2020),(1040,-770,2020)],23)
 valve('instrument_isolation',(1040,-625,2020),'Y',32)
 # a_ptx is at the small manifold connection, connect siphon here.
 ring('ptx_takeoff_socket',(1040,-786,2020),32,18,26,'gold','Y',seg=32)
 empty('a_ptx',(1040,-798,2020),required=True)
 pipe('gauge_line',[(1250,-360,1900),(1250,-635,1900),(1250,-800,1835),(1250,-800,1810)],14)
 pressure_gauge(1250,-800,1908)
 ps=empty('high_pressure_switch',(600,-650,2040),required=True)
 pipe('switch_impulse',[(600,-245,1950),(600,-530,1990),(600,-650,1990)],17,'metal',ps)
 box('pressure_switch_case',(600,-650,2100),(150,117,180),'cast',10,ps)
 box('pressure_switch_cover',(600,-710,2100),(136,9,164),'boiler_white',5,ps)
 for xx in [550,650]:
  for zz in [2040,2160]:screw('switch_cover_screw',(xx,-716,zz),5,ps)
 cyl('switch_reset',(600,-720,2120),20,12,'red','Y',ps)
 gland('switch_gland',(680,-650,2100),11,'X',ps)
 empty('a_cable_exit',(700,-650,2100),ps,True)
 # boiler sight glass on near side (glass simulated solid clear-blue, protected)
 pipe('sight_top_tap',[(1110,-625,1680),(1110,-980,1680),(1110,-980,1605)],21)
 pipe('sight_bottom_tap',[(1110,-625,520),(1110,-980,520),(1110,-980,600)],21)
 valve('sight_top_stop',(1110,-980,1570),'Z',40)
 valve('sight_bottom_stop',(1110,-980,655),'Z',40)
 cyl('sight_glass',(1110,-980,1112),22,813,'cream','Z',seg=32)
 cyl('water_column',(1110,-1003,870),15,320,'blue','Z',seg=32)
 for xx in [1067,1153]:rod('glass_guard',(xx,-1002,685),(xx,-1002,1535),7,'metal')
 for zz in [705,1518]:ring('glass_collar',(1110,-980,zz),34,22,25,'gold','Z',seg=32)
 # Feed line attaches low side and terminates in flange.
 pipe('feedwater_line',[(-1000,-570,510),(-1000,-990,510),(-1060,-1050,510),(-1410,-1050,510)],43)
 valve('feedwater_stop',(-1200,-1050,510),'X',62)
 flange('feedwater_inlet',(-1440,-1050,510),81,42,23,'X',R,6)
def tx_process(parent,modern=True):
 # Isolation valve at pipeline bottom, stainless pigtail siphon (real loop).
 flange('process_connection',(0,0,13),19,8,18,'Z',parent,6)
 valve('isolation_valve',(0,0,40),'Z',16,parent)
 pts=[(0,0,48),(0,0,75)]
 # clockwise 360-degree loop, with non-coincident exit displaced in depth
 for i in range(33):
  a=math.radians(-90-360*i/32)
  pts.append((-14+33*cos(a),i*.80,123+33*sin(a)))
 pts += [(-38,26,99),(-54,26,125),(-54,26,157),(-34,24,176),(0,14,191)]
 pipe('pigtail_siphon',pts,6,'metal',parent)
 cyl('process_hex',(0,14,202),15,23,'metal','Z',parent,seg=6)
def tx_two():
 tx_process(R)
 g=empty('transmitter_housing',(0,14,266))
 cyl('housing_back',(0,30,266),63,58,'teal','Y',g,seg=64)
 ring('housing_terminal_rim',(0,-7,266),62,52,21,'cast','Y',g,seg=64)
 cyl('terminal_backplate',(0,1,266),51.5,3,'light','Y',g,seg=64)
 for i in range(12):
  a=2*pi*i/12;box('housing_rib',(60*cos(a),22,266+60*sin(a)),(7,32,7),'teal',1.2,g)
 # threaded cover parked next to cavity; close by translating native X -139 mm.
 cv=empty('cover',(139,-12,266),required=True)
 cyl('cover_disk',(139,-31,266),66,12,'teal','Y',cv,seg=64)
 ring('cover_thread',(139,-14,266),66,62.5,20,'metal','Y',cv,seg=64)
 ring('cover_grip',(139,-27,266),68,64,8,'cast','Y',cv,seg=64)
 for i in range(24):
  a=i*2*pi/24;box('cover_grip_lug',(139+67*cos(a),-23,266+67*sin(a)),(6,16,6),'cast',1,cv)
 terminal('t_plus',-16,-12,260,g,'red','+')
 terminal('t_minus',16,-12,260,g,'dark','−')
 gland('signal_gland',(-66,17,250),9,'X',g)
 # gland faces left: flip ring location by using an additional real socket on left side.
 ring('gland_left_entry',(-78,17,250),9,5,8,'dark','X',g)
 empty('a_cable',(-82,17,250),g,True)
 cyl('tx_neck',(0,14,214),24,16,'metal','Z',g,seg=6)
def tx_rect(kind):
 # deliberately distinct sizes and housings; all are illustrative devices.
 if kind=='voltage':w,h,d,ma=111,90,62,'bluegray';names=['v_plus','signal_out','v_minus'];caps=['+','OUT','0V'];z=119
 elif kind=='three':w,h,d,ma=90,72,53,'teal';names=['v_plus','signal_out','v_minus'];caps=['+','I OUT','0V'];z=109
 else:w,h,d,ma=164,100,78,'light';names=['supply_1','supply_2','out_plus','out_minus'];caps=['SUP 1','SUP 2','OUT +','OUT −'];z=134
 cyl('process_thread',(0,0,15),13,30,'metal','Z',seg=32)
 cyl('process_hex',(0,0,34),20,19,'metal','Z',seg=6)
 cyl('sensing_neck',(0,0,61),17,36,'metal','Z',seg=32)
 g=empty('terminal_compartment',(0,0,z))
 box('housing',(0,d*.07,z),(w,d,h),ma,5,g)
 y=-d*.49
 # wall frame and cavity: the terminal backplate is inset.
 box('cavity_back',(0,y+2,z),(w-12,4,h-13),'cast',2,g)
 for x in [-w/2+3,w/2-3]:box('cavity_side',(x,y-5,z),(6,16,h-7),ma,1.4,g)
 for zz in [z-h/2+3,z+h/2-3]:box('cavity_edge',(0,y-5,zz),(w-9,16,6),ma,1.4,g)
 for x in [-w/2+9,w/2-9]:
  for zz in [z-h/2+10,z+h/2-10]:screw('case_screw',(x,y-13.3,zz),2.7,g)
 xs=[-27,0,27] if kind=='voltage' else [-23,0,23] if kind=='three' else [-53,-22,22,53]
 colors=['red','amber','blue'] if kind!='four' else ['red','blue','amber','dark']
 for name,cap,x,color in zip(names,caps,xs,colors):terminal(name,x,y-10,z-7,g,color,cap,17 if kind!='four' else 21,'white')
 if kind=='four':
  box('supply_output_divider',(0,y-9,z),(5,17,h-20),'light',1.0,g)
  for x in [-42,42]:
   gland('compartment_gland',(x,0,z-h/2-7),10,'Z',g)
   ring('bottom_entry',(x,0,z-h/2-16),10,5.4,7,'dark','Z',g)
 else:
  gland('signal_gland',(w/2+4,3,z-15),8,'X',g)
 if kind=='voltage':
  # age communicated by heavy lid flange, large hex fasteners and desaturated housing.
  for xx in [-w/2+18,w/2-18]:box('cast_reinforcing_rib',(xx,d/2+1,z),(7,6,h-12),'cast',1.2,g)
  label('old_nameplate',0,y-13.5,z+h/2-12,52,8,g)
  dotlegend('voltage_type_legend','0-10 V',(0,y-14.3,z+h/2-12),5.5,g)
 elif kind=='three':
  label('current_type_plate',0,y-13.5,z+h/2-9,57,8,g)
  dotlegend('current_type_legend','4-20 mA',(0,y-14.3,z+h/2-9),5.5,g)
  for i in range(4):box('compact_housing_rib',(0,d/2+4,z-20+i*12),(w-12,7,4),'teal',1,g)
 else:
  label('supply_group',-40,y-13.6,z+h/2-12,45,8,g);label('output_group',40,y-13.6,z+h/2-12,45,8,g)
  dotlegend('supply_type_legend','SUPPLY',(-40,y-14.4,z+h/2-12),5.5,g);dotlegend('output_type_legend','OUTPUT',(40,y-14.4,z+h/2-12),5.5,g)
def cable():
 # insulated steam pipe, bare 0.48 m centre, two selectable cable lanes.
 z=210
 ring('steel_steam_pipe',(0,0,z),79,70,1330,'metal','X',seg=72)
 for x in [-453,453]:
  ring('insulation_fill',(x,0,z),136,79,424,'insulation','X',seg=72)
  ring('insulation_jacket',(x,0,z),139,136,424,'boiler_white','X',seg=72)
  for xx in [x-190,x+190]:ring('jacket_band',(xx,0,z),142,139,18,'metal','X',seg=72)
 ring('bare_hot_section',(0,0,z),80,79,482,'hot','X',seg=72)
 for x in [-668,668]:flange('pipe_end',(x,0,z),119,70,16,'X',R,8)
 for x in [-520,520]:
  box('pipe_foot',(x,0,17),(164,240,34),'cast',4);box('pipe_support',(x,0,67),(90,160,72),'cast',5)
 for melted,y in [(False,-181),(True,-311)]:
  name='cable_melted' if melted else 'cable_ok';g=empty(name,(0,y,148),required=True)
  # each end has junction-box & proper compression gland entry; route approaches hot exposed section.
  for x,s in [(-570,1),(570,-1)]:
   box(name+'_junction',(x,y,110),(144,107,138),'light',7,g)
   box(name+'_lid',(x,y-58,110),(126,10,118),'shell',4,g)
   for xx in [x-46,x+46]:
    for zz in [65,155]:screw(name+'_box_screw',(xx,y-64,zz),3.2,g)
   gx=x+s*76
   cyl(name+'_gland_hex',(gx,y,145),19,15,'metal','X',g,seg=6)
   ring(name+'_entry',(gx+s*13,y,145),15,9,16,'dark','X',g)
  straight=[(-493,y,145),(-445,y,145),(-326,y,150),(-206,y+63,167),(-100,y+86,173),(0,y+90,176),(100,y+86,173),(206,y+63,167),(326,y,150),(445,y,145),(493,y,145)]
  if not melted:pipe(name+'_jacket',straight,9,'jacket',g)
  else:
   # Split jacket with sagging, flattened softened lips; both conductors physically severed.
   pipe('melt_left_jacket',straight[:4]+[(-113,y+78,164),(-72,y+84,153)],9,'jacket',g)
   pipe('melt_right_jacket',[(75,y+84,153),(113,y+78,164)]+straight[7:],9,'jacket',g)
   ball('soft_left_jacket',(-70,y+84,152),(34,20,13),'jacket',g)
   ball('soft_right_jacket',(74,y+84,152),(35,21,13),'jacket',g)
   for i,(mat,off) in enumerate([('red',-4),('blue',4)]):
    # exposed insulation starts inside jacket; copper belongs to conductor, only broken ends free.
    pipe('left_core_'+str(i),[(-83,y+84,153+off),(-52,y+90,147+off),(-31,y+92,140+off)],2.5,mat,g)
    pipe('left_copper_'+str(i),[(-31,y+92,140+off),(-15-i*7,y+94,137+off)],1.2,'copper',g)
    pipe('right_core_'+str(i),[(85,y+84,153+off),(51,y+90,148+off),(31,y+92,142+off)],2.5,mat,g)
    pipe('right_copper_'+str(i),[(31,y+92,142+off),(14+i*7,y+94,139+off)],1.2,'copper',g)
def active_ai():
 # Separate active-loop supply input module, deliberately not a passive card with a renamed PSU terminal.
 box('cpu_case',(-40,0,65),(84,84,130),'shell',3)
 box('cpu_fascia',(-40,-44,66),(78,7,119),'light',2)
 label('cpu_nameplate',-40,-48.5,111,60,10)
 for i in range(6):led('cpu_status',(-64+i*8,-49,94),'green' if i<3 else 'amber',d=(4,2,4))
 port('cpu_eth',-48,-48,61,R)
 box('cpu_lower_cover',(-40,-48,22),(72,7,27),'dark',2)
 g=empty('active_ai_module',(48,0,65),required=True)
 box('ai_case',(48,0,65),(84,84,130),'shell',3,g)
 box('ai_fascia',(48,-44,65),(78,7,120),'light',2,g)
 box('active_nameplate',(48,-48,111),(73,3,16),'bluegray',1,g)
 dotlegend('active_legend','ACTIVE AI',(48,-50,111),7,g,'white')
 for x,n,c,col in [(24,'loop_24v','LOOP +','red'),(48,'ai_plus','AI +','amber'),(72,'ai_minus','AI −','blue')]:
  terminal(n,x,-54,62,g,col,c,18)
 box('active_terminal_guard',(48,-51,38),(73,9,9),'dark',1,g)
 for i in range(7):box('top_vent',(20+i*9,0,131),(4,36,2),'dark',.3,g)
 led('loop_status',(25,-50,95),'green',g,(5,2,4))
 led('channel_status',(40,-50,95),'green',g,(5,2,4))
 label('ai_lower_plate',48,-48.5,17,66,13,g)
MODELS=[('steam-boiler',boiler),('pressure-tx-4-20',tx_two),('pressure-tx-0-10v',lambda:tx_rect('voltage')),('tx-3wire-4-20',lambda:tx_rect('three')),('tx-4wire-4-20',lambda:tx_rect('four')),('hot-pipe-cable',cable),('generic-plc-ai-active',active_ai)]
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
 prior=OUT/'manifest.json'
 old={a['file']:a for a in json.loads(prior.read_text())['assets']} if selected and prior.exists() else {}
 a=[]
 for n,fn in MODELS:
  if selected and n not in selected and n+'.glb' in old:a.append(old[n+'.glb']);continue
  setup(n);fn();a.append(export(n));print('BUILT',n,a[-1]['bytes'],flush=True)
 prior.write_text(json.dumps({'episode':'37 — 4–20 mA / boiler','units':'metres; glTF Y-up; +Z front; root base centre for new models','assets':a},indent=2)+'\n')
