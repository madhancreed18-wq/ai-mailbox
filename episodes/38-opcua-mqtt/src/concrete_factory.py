import bpy,math,sys,time,random
from mathutils import Vector
from PIL import Image,ImageDraw,ImageFont
random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;D=bpy.data
F='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
def f(z,w=800):
    q=ImageFont.truetype(F,z);q.set_variation_by_axes([w]);return q
def hx(h):
    h=h.lstrip('#');v=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in v)
MC={}
def M(c,r=.5,m=0,es=0,coat=.0):
    k=(c,r,m,es)
    if k in MC:return MC[k]
    a=D.materials.new(str(k));a.use_nodes=True;b=a.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*hx(c),1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m;b.inputs['Coat Weight'].default_value=.25 if not m else 0;b.inputs['Coat Roughness'].default_value=.25
    if es:b.inputs['Emission Color'].default_value=(*hx(c),1);b.inputs['Emission Strength'].default_value=es
    MC[k]=a;return a
def NT(a):
    t=a.node_tree;return t,t.nodes['Principled BSDF']
def conc(name,c,rough=.75,sc_=1.0,bump=.35,wet=0):
    a=D.materials.new(name);a.use_nodes=True;t,b=NT(a);L=t.links.new;N=t.nodes.new;co=N('ShaderNodeTexCoord')
    def noise(s_,d=6,rg=.6):
        n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=s_*sc_;n.inputs['Detail'].default_value=d;n.inputs['Roughness'].default_value=rg;L(co.outputs['Object'],n.inputs['Vector']);return n.outputs[0]
    def ramp(i,p0,p1,c0,c1):
        q=N('ShaderNodeValToRGB');q.color_ramp.elements[0].position=p0;q.color_ramp.elements[1].position=p1;q.color_ramp.elements[0].color=(*c0,1);q.color_ramp.elements[1].color=(*c1,1);L(i,q.inputs[0]);return q.outputs[0]
    def mul(x,y,f=1):
        m=N('ShaderNodeMix');m.data_type='RGBA';m.blend_type='MULTIPLY';m.inputs[0].default_value=f;L(x,m.inputs[6]);L(y,m.inputs[7]);return m.outputs[2]
    k=hx(c);big=noise(.55,5);mid=noise(4,8,.7);fine=noise(38,4,.7)
    col=ramp(big,.32,.68,tuple(x*.74 for x in k),k);col=mul(col,ramp(mid,.3,.62,(.72,.71,.7),(1,1,1)));col=mul(col,ramp(fine,.3,.6,(.82,.82,.82),(1,1,1)))
    v=N('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=9*sc_;L(co.outputs['Object'],v.inputs['Vector']);pore=ramp(v.outputs['Distance'],.05,.085,(.35,.35,.35),(1,1,1));col=mul(col,pore,.75)
    if name=='cw':
        ge=N('ShaderNodeNewGeometry');sp=N('ShaderNodeSeparateXYZ');L(ge.outputs['Position'],sp.inputs[0]);ad0=N('ShaderNodeMath');ad0.operation='MULTIPLY_ADD';L(mid,ad0.inputs[0]);ad0.inputs[1].default_value=-.5;L(sp.outputs['Z'],ad0.inputs[2]);col=mul(col,ramp(ad0.outputs[0],.0,.5,(.5,.48,.44),(1,1,1)),.8)
    L(col,b.inputs['Base Color']);mr=N('ShaderNodeMapRange');mr.inputs['To Min'].default_value=rough-.33 if wet else rough-.1;mr.inputs['To Max'].default_value=rough+.12;mr.inputs['From Min'].default_value=.35;mr.inputs['From Max'].default_value=.65;L(big,mr.inputs[0]);L(mr.outputs[0],b.inputs['Roughness'])
    ad=N('ShaderNodeMath');ad.operation='ADD';L(mid,ad.inputs[0]);L(pore,ad.inputs[1]);bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.02;L(ad.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal']);return a
CF=conc('cf','#bfc0bc',.6,1,.3,1);CF2=conc('cf2','#cacbc6',.62,1,.3,1);CW=conc('cw','#d2d2cd',.82,.9,.45);CB=conc('cb','#dad8d2',.78,1.6,.35);CC=conc('cc','#f4f2ec',.85,1.2,.25);CS=conc('cs','#a9abaa',.75,2,.35)
def box(x,y,z,w,d,h,c,bev=.04,rz=0,**k):   # z = base
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z+h/2));o=bpy.context.object;o.scale=(w,d,h);bpy.ops.object.transform_apply(location=False,scale=True);o.rotation_euler[2]=rz
    if bev:
        q=o.modifiers.new('b','BEVEL');q.width=min(bev,min(w,d,h)*.48);q.segments=4;bpy.ops.object.shade_smooth_by_angle(angle=.9)
    o.data.materials.append(c if not isinstance(c,str) else M(c,**k));return o
def cyl(x,y,z,R,h,c,rot=(0,0,0),bev=.02,**k):
    bpy.ops.mesh.primitive_cylinder_add(radius=R,depth=h,location=(x,y,z),rotation=rot,vertices=56);o=bpy.context.object
    if bev:
        q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=3;q.limit_method='ANGLE'
    bpy.ops.object.shade_smooth_by_angle(angle=.9);o.data.materials.append(c if not isinstance(c,str) else M(c,**k));return o
def sph(x,y,z,R,c,**k):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=R,location=(x,y,z),segments=40,ring_count=24);o=bpy.context.object;bpy.ops.object.shade_smooth();o.data.materials.append(c if not isinstance(c,str) else M(c,**k));return o
def tube(pts,R,c,**k):
    u=D.curves.new('c','CURVE');u.dimensions='3D';u.bevel_depth=R;u.bevel_resolution=6;u.use_fill_caps=True;s=u.splines.new('BEZIER');s.bezier_points.add(len(pts)-1)
    for p,b in zip(pts,s.bezier_points):b.co=p;b.handle_left_type=b.handle_right_type='AUTO'
    o=D.objects.new('t',u);sc.collection.objects.link(o);u.materials.append(M(c,**k));return o
def route(pts,R,c,rad=.3,**k):  # polyline with rounded corners
    P=[Vector(p) for p in pts];out=[P[0]]
    for a,b,e in zip(P,P[1:],P[2:]):
        q=min(rad,(a-b).length/2,(e-b).length/2);u=b+(a-b).normalized()*q;v=b+(e-b).normalized()*q
        for i in range(9):
            t=i/8;out.append(u*(1-t)**2+b*2*t*(1-t)+v*t*t)
    out.append(P[-1]);w=D.curves.new('r','CURVE');w.dimensions='3D';w.bevel_depth=R;w.bevel_resolution=6;w.use_fill_caps=True;s=w.splines.new('POLY');s.points.add(len(out)-1)
    for p,b in zip(out,s.points):b.co=(*p,1)
    o=D.objects.new('r',w);sc.collection.objects.link(o);w.materials.append(M(c,**k));return out
def screen(loc,w,h,rot,img,es=1.3):
    bpy.ops.mesh.primitive_plane_add(size=1,location=loc,rotation=rot);o=bpy.context.object;o.scale=(w,h,1);a=D.materials.new('s');a.use_nodes=True;t=a.node_tree;b=t.nodes['Principled BSDF'];p=f'/tmp/bl/s{len(D.materials)}.png';img.save(p);x=t.nodes.new('ShaderNodeTexImage');x.image=D.images.load(p);t.links.new(x.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=es;b.inputs['Base Color'].default_value=(0,0,0,1);b.inputs['Roughness'].default_value=.25;o.data.materials.append(a);return o
H=math.pi/2
TEAL,OR,NAVY,CREAM='#00b59d','#ff6200','#1d3557','#f5efe3'
# ---- concrete island ----
box(0,0,-.6,15,9.4,.6,CS,.05)
for i in range(5):
    for j in range(3):box(-5.84+i*2.92,-3.0+j*3.0,0,2.895,2.975,.06,CF if (i+j)%2 else CF2,.012)
for i in range(5):box(-5.84+i*2.92,4.45,0,2.895,.26,3.3,CW,.015)
for i in range(3):box(-7.2,-3.0+i*3.0,0,.26,2.975,3.3,CW,.015)
for i in range(5):
    for sx in(-.95,.95):
        for z in(.75,2.55):cyl(-5.84+i*2.92+sx,4.315,z,.05,.03,'#2a2c2e',rot=(H,0,0),bev=0)
for i in range(3):
    for sx in(-.95,.95):
        for z in(.75,2.55):cyl(-7.065,-3+i*3+sx,z,.05,.03,'#2a2c2e',rot=(0,H,0),bev=0)
# safety line + hazard stripes
for y in(-3.5,-4.38):box(0,y,.06,13.6,.09,.006,'#e9a800',0,r=.7)
for x in(-3.45,3.75):box(x,4.27,1.95,1.25,.06,.7,'#2b2f33',.02);box(x,4.235,2.0,1.13,.03,.6,'#ffe2b0',.01,es=1.6)
# pipes + cable tray on the wall
for z,c in((3.0,'#9aa3aa'),(2.86,'#b5532c')):tube([(-7,4.2,z),(0,4.2,z),(7,4.2,z)],.05,c,m=.8,r=.35)
# wall fan
cyl(.25,4.25,2.2,.56,.16,'#33383d',rot=(H,0,0),m=.6);cyl(.25,4.18,2.2,.48,.08,'#111417',rot=(H,0,0))
FAN=[];
for k in range(5):
    o=box(0,0,0,.17,.03,.4,'#aab2b8',.01,m=.8,r=.3);FAN.append((o,k*2*math.pi/5))
cyl(.25,4.08,2.2,.09,.1,'#e07b18',rot=(H,0,0))
# AGV carrying a box
AG=D.objects.new('agv',None);sc.collection.objects.link(AG)
for o in(box(0,0,.16,1.35,.8,.3,'#e07b18',.05,r=.45),box(0,0,.46,1.2,.7,.05,'#2b2f33',.02),box(-.1,0,.51,.7,.55,.5,'#b98250',.02,r=.9),box(-.1,0,1.011,.1,.56,.008,'#d9c9a8',0),box(.69,0,.24,.03,.6,.07,'#ffffff',.01,es=5),cyl(.52,.24,.6,.05,.16,'#ffb000',es=4)):o.parent=AG
for a in(-.42,.42):
    for b in(-.36,.36):cyl(a,b,.18,.12,.1,'#15181a',rot=(H,0,0)).parent=AG
def plc(x,y,body,front,acc,n=4,white=False):
    """chunky cabinet with big toy PLC on the front"""
    box(x,y,.06,1.5,.75,2.35,body,.1);box(x,y-.39,.32,1.28,.06,1.9,CREAM,.05)
    box(x,y-.5,1.12,1.14,.2,.85,front,.05)
    for i in range(n):
        xx=x-.42+i*.28;box(xx,y-.62,1.17,.25,.08,.74,acc if i==0 else front,.03)
        for j in range(3):sph(xx-.06+(j%2)*.12,y-.67,1.78-(j//2)*.1,.026,'#3ddc84' if (i+j)%3 else '#ffc53d',es=3)
        box(xx,y-.665,1.25,.17,.02,.22,'#20303f',.01)
    for i in range(6):box(x-.42+i*.17,y-.47,.5,.13,.12,.3,['#ffffff','#ffffff','#ffb703','#ffffff','#90be6d','#ffffff'][i],.02)
    cyl(x+.5,y,2.5,.07,.14,'#55606b');[cyl(x+.5,y,2.62+k*.15,.085,.14,c,es=e) for k,(c,e) in enumerate([('#3ddc84',2.2),('#ffc53d',.15),('#ef476f',.15)])]
X=[-5.2,-1.6,2.0]
plc(X[0],3.5,'#c9cdcd','#9fb3bd',TEAL);plc(X[1],3.5,'#3b4f5e','#2b4a63','#a8dadc');plc(X[2],3.5,'#ffffff','#eef3f6','#2f80ed')
# ---- machine 1: conveyor with boxes ----
def conveyor(x,y,l):
    box(x,y,.5,l,.75,.16,NAVY,.06)
    for i in range(int(l/.24)):cyl(x-l/2+.14+i*.24,y,.68,.055,.68,'#c9d3da',rot=(H,0,0),bev=.01,m=.6,r=.3)
    for sx in(-1,1):
        for sy in(-1,1):box(x+sx*(l/2-.25),y+sy*.28,.06,.12,.12,.46,'#ffb703',.02)
        box(x,y+sx*.41,.6,l,.07,.16,'#ffb703',.02)
conveyor(-5.2,1.35,2.9);BX=[]
for i,c in enumerate(['#d9a066','#e0ac74','#d49a5f']):
    BX.append((box(0,1.35,.74,.5,.5,.42,c,.03),box(0,1.35,1.155,.1,.505,.012,CREAM,0)))
# ---- machine 2: robot arm ----
RB={}
def robot(x,y):
    cyl(x,y,.16,.55,.22,NAVY,bev=.05);cyl(x,y,.5,.36,.5,'#d9600f',bev=.07)
    for n,rr in(('u',.2),('v',.16),('w',.1)):RB[n]=cyl(0,0,0,rr,1,'#e06a14',bev=0)
    for n,rr in(('a',.3),('b',.27),('c',.2)):RB[n]=cyl(0,0,0,rr,rr*1.9,NAVY,rot=(H,0,0),bev=.04)
    RB['g']=box(0,0,0,.34,.24,.14,NAVY,.03);RB['f1']=box(0,0,0,.06,.18,.3,'#c9d3da',.02);RB['f2']=box(0,0,0,.06,.18,.3,'#c9d3da',.02);RB['p']=box(0,0,0,.24,.24,.3,TEAL,.03)
robot(-1.9,1.35);box(-.75,.95,.06,.9,.8,.62,'#59656d',.03);box(-.75,.95,.68,1.0,.9,.07,CREAM,.02)
# ---- machine 3: tank + motor + pipe ----
cyl(2.0,1.45,1.15,.62,1.5,'#c3c9cd',bev=.14,m=.95,r=.26);cyl(2.0,1.45,1.0,.632,.4,'#2f80ed',bev=.01);cyl(2.0,1.45,1.95,.2,.2,NAVY)
cyl(2.0,1.45,2.2,.17,.34,'#ffb703',bev=.05)
for a in(0,2.1,4.2):cyl(2+.42*math.cos(a),1.45+.42*math.sin(a),.25,.06,.42,NAVY)
route([(2.0,1.45,.4),(2.95,1.45,.4),(2.95,1.45,1.0)],.085,'#8fa3b0',m=.5,r=.3);cyl(2.95,1.45,.25,.24,.36,'#2f80ed',bev=.05)
# gauge
cyl(2.0,.79,1.5,.2,.07,CREAM,rot=(H,0,0));box(2.04,.745,1.5,.03,.02,.14,'#ef476f',0)
# ---- SCADA control desk ----
im=Image.new('RGB',(1200,700),(13,24,42));d=ImageDraw.Draw(im);d.rectangle((0,0,1200,110),fill=(18,184,166));d.text((45,55),'SCADA',font=f(66),fill='white',anchor='lm')
for k,(n,v) in enumerate([('LINE 1','72.4°'),('LINE 2','1500'),('LINE 3','ON')]):
    x=40+k*385;d.rounded_rectangle((x,150,x+355,400),26,fill=(29,53,87));d.text((x+177,205),n,font=f(46),fill=(168,218,220),anchor='mm');d.text((x+177,315),v,font=f(100),fill=(74,222,128),anchor='mm')
pts=[(60+i*36,590-60*math.sin(i*.55)-30*math.sin(i*1.3)) for i in range(31)];d.line(pts,fill=(255,183,3),width=12,joint='curve')
DX,DY=-4.9,-2.1;rz=.0
box(DX,DY,.95,3.0,1.15,.12,'#ffffff',.05)
for s in(-1,1):box(DX+s*1.3,DY,.06,.14,.95,.9,NAVY,.03)
box(DX,DY+.3,1.1,.7,.35,.05,NAVY,.02);box(DX,DY+.38,1.1,.16,.1,.4,NAVY,.02);box(DX,DY+.3,1.4,2.3,.12,1.4,NAVY,.07);screen((DX,DY+.232,2.1),2.14,1.25,(H,0,0),im)
box(DX-.1,DY-.25,1.07,1.1,.34,.05,'#dfe7ec',.02)
for i in range(11):
    for j in range(3):box(DX-.58+i*.096,DY-.35+j*.1,1.12,.075,.075,.025,'#ffffff',.008)
box(DX+.75,DY-.25,1.07,.15,.23,.06,NAVY,.03)
cyl(DX+1.2,DY-.1,1.17,.09,.2,'#ef476f')
# ---- edge gateway on plinth (hero) ----
GX,GY=.9,-1.5
cyl(GX,GY,.16,.95,.24,CB,bev=.02);cyl(GX,GY,.29,.82,.04,TEAL,es=1.2,bev=.01)
box(GX,GY,.34,1.25,.8,1.05,NAVY,.1);box(GX,GY-.4,.5,1.02,.05,.74,'#274c77',.04)
for i in range(7):box(GX-.48+i*.16,GY,1.36,.07,.7,.1,'#3b4f5e',.02)
for i,c in enumerate([TEAL,OR]):
    box(GX-.25+i*.5,GY-.44,.6,.34,.05,.28,'#dfe7ec',.02);box(GX-.25+i*.5,GY-.468,.64,.25,.02,.18,'#101820',0);sph(GX-.25+i*.5,GY-.44,1.06,.05,c,es=6)
for s in(-1,1):cyl(GX+s*.48,GY+.3,1.75,.035,.75,CREAM);sph(GX+s*.48,GY+.3,2.14,.07,OR,es=1.5)
# ---- cloud + broker ----
CX,CY,CZ=5.3,1.4,3.25
for x,y,z,r in[(0,0,0,.95),(-.95,0,-.2,.68),(.98,0,-.18,.72),(-.45,.1,.5,.66),(.5,.05,.45,.72),(-1.5,0,-.42,.42),(1.55,0,-.4,.45),(.1,-.35,-.3,.62),(-.65,-.3,-.42,.5),(.75,-.32,-.4,.52)]:sph(CX+x,CY+y,CZ+z,r,CC)
cyl(CX,CY,.16,1.15,.24,CB,bev=.02);cyl(CX,CY,.29,1.0,.04,OR,es=1.0,bev=.01)
box(CX,CY,.34,1.45,1.0,2.0,'#274c77',.1)
for i in range(4):
    box(CX,CY-.5,.5+i*.44,1.24,.06,.34,'#3d6a94',.04)
    for j in range(4):sph(CX-.47+j*.12,CY-.54,.67+i*.44,.033,['#3ddc84',OR,'#3ddc84','#3ddc84'][(i+j)%4],es=4)
    box(CX+.28,CY-.53,.62+i*.44,.5,.03,.09,'#16324f',.01)
# ---- phone ----
im=Image.new('RGB',(560,1120),(13,24,42));d=ImageDraw.Draw(im);d.text((280,120),'MY PLANT',font=f(64),fill='white',anchor='mm')
for k,(n,v,c) in enumerate([('LINE 1','72.4°',(18,184,166)),('LINE 2','1500',(47,128,237)),('LINE 3','ON',(255,122,26))]):
    y=210+k*290;d.rounded_rectangle((40,y,520,y+255),40,fill=c);d.text((280,y+62),n,font=f(46),fill='white',anchor='mm');d.text((280,y+165),v,font=f(112),fill='white',anchor='mm')
PX,PY=6.1,-2.45
cyl(PX,PY,.16,.95,.24,CB,bev=.02);box(PX,PY+.05,.3,1.25,.2,2.45,'#111827',.16,rz=-.12);screen((PX-.012,PY-.053,1.525),1.1,2.2,(H,0,-.12),im,1.2)
# ---- data roads on the floor ----
r0=route([(X[0],3.0,.1),(X[0]+1.1,2.55,.1),(X[0]+1.75,2.2,.1),(X[0]+1.75,-.1,.1),(GX-.35,-.1,.1),(GX-.35,GY+.5,.1)],.06,TEAL,es=1.3)
r1=route([(X[1],3.0,.1),(X[1]+1.55,2.5,.1),(X[1]+1.9,.2,.1),(GX,.2,.1),(GX,GY+.5,.1)],.06,TEAL,es=1.3)
r2=route([(X[2],3.0,.1),(X[2]-1.0,2.5,.1),(X[2]-.95,.4,.1),(GX+.35,.4,.1),(GX+.35,GY+.5,.1)],.06,TEAL,es=1.3)
r3=route([(GX-.9,GY-.1,.1),(-1.2,-1.6,.1),(-1.2,-2.1,.1),(DX+1.6,-2.1,.1)],.06,TEAL,es=1.3)
r4=route([(GX+.9,GY,.1),(3.5,GY,.1),(3.5,.6,.1),(CX-.7,.6,.1)],.06,OR,es=1.3)
r5=route([(CX+.3,CY-1.0,.1),(CX+.3,-1.0,.1),(PX,-1.0,.1),(PX,PY+.9,.1)],.06,OR,es=1.3)
PK=[]
for q in(r0,r1,r2,r3,r4,r5):route([(p.x,p.y,.035) for p in q],.12,'#24282b',rad=.01,m=.7,r=.4)
def packs(r,n,c,sp=1.9):
    L=[0]
    for a,b in zip(r,r[1:]):L.append(L[-1]+(b-a).length)
    for k in range(n):
        o=box(0,0,0,.3,.3,.3,c,.05,es=1.0);l=D.lights.new('p','POINT');l.energy=14;l.color=hx(c);l.shadow_soft_size=.1;q=D.objects.new('p',l);sc.collection.objects.link(q);PK.append((o,q,r,L,k/n,sp))
packs(r0,4,TEAL);packs(r1,3,TEAL);packs(r2,3,TEAL);packs(r3,2,TEAL);packs(r4,4,OR);packs(r5,2,OR,1.5)
def at(r,L,q):
    i=max(k for k in range(len(L)-1) if L[k]<=q);return r[i].lerp(r[i+1],(q-L[i])/max(1e-6,L[i+1]-L[i]))
def sign(x,y,txt,c,w):
    box(x,y,.06,w,.3,.95,CB,.02);box(x,y-.15,.14,w-.16,.03,.79,'#1a2127',.015,r=.5);box(x,y-.17,.24,w-.4,.02,.05,c,0,es=1.6)
    u=D.curves.new('t','FONT');u.body=txt;u.size=.42;u.extrude=.02;u.align_x='CENTER';u.align_y='CENTER';u.font=D.fonts.load('/tmp/bl/mb.ttf');o=D.objects.new('t',u);o.location=(x,y-.18,.62);o.rotation_euler=(H,0,0);u.materials.append(M(c,es=1.6));sc.collection.objects.link(o)
sign(-1.15,-.62,'OPC UA','#00c9ae',1.95);sign(2.75,-2.35,'MQTT','#ff5a00',1.6)
# plants
for x,y in((-6.5,-.2),(3.35,3.75),(6.6,3.7),(-6.5,-3.8)):
    cyl(x,y,.25,.2,.38,'#e07a5f',bev=.03)
    for a in range(7):
        o=sph(x+.13*math.cos(a*.9),y+.13*math.sin(a*.9),.68+.05*(a%3),.15,'#52b788' if a%2 else '#40916c',r=.8);o.scale=(.55,.55,1.7);o.rotation_euler=(.55*math.sin(a*.9)*-1,.55*math.cos(a*.9),0)
# ---- light / camera ----
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.5));bpy.context.object.data.materials.append(M('#b9c6cf',.9))
s=D.lights.new('s','SUN');s.energy=3.6;s.angle=.05;s.color=(1,.82,.6);o=D.objects.new('s',s);o.rotation_euler=(.85,.42,.3);sc.collection.objects.link(o)
W=D.worlds.new('w');sc.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(*hx('#c4dcf0'),1);W.node_tree.nodes['Background'].inputs[1].default_value=.55
cam=D.cameras.new('c');co=D.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;cam.lens=85;cam.clip_end=300
def look(p,t,fs=None):
    co.location=p;co.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();cam.dof.use_dof=bool(fs);cam.dof.focus_distance=(Vector(t)-Vector(p)).length;cam.dof.aperture_fstop=fs or 8

CAM=[(0,(3.2,-10.5,4.8),(.9,-1.3,.9),55),(1.5,(2.6,-9.4,4.4),(.75,-1.25,.95),55),(3.0,(-.6,-10.5,6.4),(-2.2,1.2,1.0),45),(4.2,(1.2,-12.5,7.0),(-.4,.3,.9),45),(5.7,(3.2,-10.5,5.4),(4.4,.5,1.75),44),(6.9,(5.2,-11.6,4.4),(5.5,-2.0,1.5),50),(8.1,(5.4,-12.0,4.7),(5.3,-1.9,1.55),50),(9.5,(6.5,-31,20.5),(.1,-.1,.85),72)]
def cams(t):
    i=max(k for k in range(len(CAM)-1) if CAM[k][0]<=t);a,b=CAM[i],CAM[i+1];p0=CAM[max(0,i-1)];p3=CAM[min(len(CAM)-1,i+2)];u=(t-a[0])/(b[0]-a[0]);A=lambda q:list(q[1])+list(q[2])+[q[3]]
    P0,P1,P2,P3=map(A,(p0,a,b,p3));T0,T1,T2,T3=p0[0],a[0],b[0],p3[0];h=b[0]-a[0];o=[]
    for x0,x1,x2,x3 in zip(P0,P1,P2,P3):
        m1=(x2-x0)/(T2-T0)*h if i>0 else 0;m2=(x3-x1)/(T3-T1)*h if i<len(CAM)-2 else 0
        o.append((2*u**3-3*u*u+1)*x1+(u**3-2*u*u+u)*m1+(-2*u**3+3*u*u)*x2+(u**3-u*u)*m2)
    return o
def sm(x):x=max(0,min(1,x));return x*x*(3-2*x)
def pose(t):
    c=cams(t);cam.lens=c[6];k=Vector(c[:3])-Vector(c[3:6]);d=k.length*.0035;look((c[0]+d*(math.sin(t*1.1)+.3*math.sin(t*4.7)),c[1],c[2]+d*(math.sin(t*.9+1)+.25*math.sin(t*5.3+2))),c[3:6],1.1)
    for o,l,r,L,ph,sp in PK:
        u=(ph+t*sp/L[-1])%1;p=at(r,L,u*L[-1]);k=sm(min(u,1-u)/.06);o.scale=(max(.01,k),)*3;o.location=(p.x,p.y,.36+.05*math.sin(t*7+ph*9));l.location=(p.x,p.y,.85);l.data.energy=14*k
    for i,(b,tp) in enumerate(BX):
        x=-6.35+((i*.8+t*.6)%2.4);b.location.x=x;tp.location.x=x
    for o,a in FAN:
        g=a+t*9;o.location=(.25+.24*math.sin(g),4.1,2.2+.24*math.cos(g));o.rotation_euler=(0,g,0)
    AG.location=(-7.2+((t*1.15+1.6)%13.5),-3.94,0)
    for n,a in MC.items():
        if n[0]=='#3ddc84' and n[3]==3:a.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=5 if int(t*6)%2 else .6
        if n[0]=='#ffc53d' and n[3]==3:a.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=5 if int(t*5+1)%3 else .4
        if n[0]=='#ffb000':a.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=9 if int(t*4)%2 else .3
    q=(t/2.6+.45)%1;sw=sm(q/.3) if q<.5 else 1-sm((q-.5)/.3);dn=max(0,1-abs(q-.0)/.12,1-abs(q-.45)/.1,1-abs(q-1)/.12);hold=.45<q
    x,y=-1.9,1.35;tx=x+1.05-1.9*(1-sw) if 0 else x+1.1-.0;ang=-.35-1.5*(1-sw);R=1.12;d=Vector((x+R*math.cos(ang),y+R*math.sin(ang),1.72-.3*dn));a=Vector((x,y,.95));dr=Vector((math.cos(ang),math.sin(ang),0));b=a+Vector((0,0,1.05))-dr*.35;c=Vector((d.x,d.y,d.z+.7))-dr*.25
    for n,p,e in(('u',a,b),('v',b,c),('w',c,d)):
        o=RB[n];v=e-p;o.location=(p+e)/2;o.rotation_euler=v.to_track_quat('Z','Y').to_euler();o.scale=(1,1,v.length)
    for n,p in zip('abc',(a,b,c)):RB[n].location=p;RB[n].rotation_euler=(H,0,ang)
    RB['g'].location=(d.x,d.y,d.z-.07)
    for n,sg in(('f1',-1),('f2',1)):RB[n].location=(d.x+sg*.13,d.y,d.z-.27)
    RB['p'].location=(d.x,d.y,d.z-.5);RB['p'].hide_render=.52<q<.98
sc.render.engine='CYCLES';sc.cycles.samples=int(sys.argv[3]);sc.cycles.use_denoising=True;sc.cycles.max_bounces=5;sc.cycles.adaptive_threshold=.05;sc.render.use_persistent_data=True
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - High Contrast';sc.view_settings.exposure=.45
sc.render.resolution_x=1280;sc.render.resolution_y=720;sc.render.resolution_percentage=int(sys.argv[2]);sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=93

sc.cycles.seed=3;sc.cycles.caustics_reflective=False;sc.cycles.caustics_refractive=False;sc.cycles.sample_clamp_indirect=6
ng=D.node_groups.new('Lens','CompositorNodeTree');ng.interface.new_socket('Image',in_out='OUTPUT',socket_type='NodeSocketColor');rl=ng.nodes.new('CompositorNodeRLayers');rl.scene=sc;gl=ng.nodes.new('CompositorNodeGlare');ou=ng.nodes.new('NodeGroupOutput')
for k_,v_ in(('Type','Bloom'),('Threshold',1.6),('Strength',.3),('Size',.5)):gl.inputs[k_].default_value=v_
ng.links.new(rl.outputs['Image'],gl.inputs['Image']);ng.links.new(gl.outputs['Image'],ou.inputs[0]);sc.compositing_node_group=ng;sc.render.use_compositing=True
import os
a=sys.argv[4:]
FR=[round(float(x)*24) for x in a[1:]] if a[0]=='t' else range(int(a[1]),int(a[2]),int(a[3]))
for n in FR:
    fn=f'/tmp/bl/fc/{n:04d}.png' if a[0]=='f' else f'/tmp/bl/c{n}.jpg'
    if a[0]=='f' and os.path.exists(fn):continue
    pose(n/24);sc.render.image_settings.file_format='PNG' if a[0]=='f' else 'JPEG';sc.render.filepath='/tmp/bl/tmpc' if a[0]=='f' else fn;t0=time.time();bpy.ops.render.render(write_still=True)
    if a[0]=='f':os.replace('/tmp/bl/tmpc.png',fn)
    print('TIME',n,round(time.time()-t0,1),flush=True)
