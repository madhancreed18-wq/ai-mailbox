exec(open('/tmp/b37/stu.py').read())
def scrn(cx,cy,cz,w,h,tex,rz=0,rx=0,es=1.05,name=None):
    bpy.ops.mesh.primitive_plane_add(size=1,location=(cx,cy,cz),rotation=(math.pi/2+rx,0,rz));o=bpy.context.object;o.scale=(w,h,1);a=M('#020406',.12);t=a.node_tree;tx=t.nodes.new('ShaderNodeTexImage');tx.image=D.images.load(f'/tmp/b37/scr/{tex}.png');b=t.nodes['Principled BSDF'];t.links.new(tx.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=es;o.data.materials.append(a);o.name=name or 'scr_'+tex;return o
W1=M('#e4e8ec',.6);W2=M('#d3d9df',.55);FL=M('#dfe4e8',.22);BK=M('#15191d',.35);GM=M('#3a4249',.45);AL=M('#c6ccd1',.3,1);TE=M('#14a89a',.42);ORM=M('#f07a1c',.42);DSK=M('#f4f5f6',.35);WD=M('#cfd5da',.5);LED=M('#eaf6ff',.5,0,6);TLED=M('#21d3bd',.5,0,2.2)
# ---- shell ----
box(0,0,-.05,26,20,.1,FL,0);box(0,3.1,2.0,26,.1,4.0,W1,0)
for x in(-7.8,-5.2,-2.6,0,2.6,5.2,7.8):box(x,3.045,2.0,.012,.012,4.0,W2,0)
box(0,3.03,.08,26,.03,.16,GM,0)
# ---- CONTROL ROOM (x>0) ----
VX=3.15
box(VX,3.0,1.98,4.2,.12,1.75,BK,.01);box(VX,2.99,2.9,4.3,.16,.05,AL,.004);box(VX,2.96,1.06,4.2,.03,.02,TLED,0)
T_=[['mimic','trends','energy'],['l1','l2','l3']]
for r in range(2):
    for c in range(3):
        x=VX-1.38+c*1.38;z=2.4-r*.82;box(x,2.93,z,1.35,.04,.79,BK,.006);scrn(x,2.905,z,1.32,.745,T_[r][c],name=f'vw{r}{c}')
# desk
DY=.95
box(VX,DY,.74,4.0,.95,.04,DSK,.01)
for x in(-1.85,1.85):box(VX+x,DY,.36,.05,.85,.72,GM,.006)
box(VX,DY+.3,.42,3.66,.03,.55,WD,.004);box(VX,DY+.452,.5,3.7,.01,.015,TLED,0)
for k,(dx,tx,rz) in enumerate([(-1.35,'alarms',.3),(-.46,'mimic',.1),(.46,'l1',-.1),(1.35,'trends',-.3)]):
    x=VX+dx;y=DY+.14-abs(dx)*.1
    box(x,y+.03,.765,.24,.17,.012,GM,.004);box(x,y+.06,.92,.05,.03,.32,GM,.004)
    o=box(x,y,1.12,.82,.035,.49,BK,.008);o.rotation_euler[2]=rz;n=Vector((math.sin(rz),-math.cos(rz),0))*.019;scrn(x+n.x,y+n.y,1.12,.79,.455,tx,rz,name=f'mon{k}')
for x in(-.9,.9):
    box(VX+x,DY-.24,.772,.44,.14,.014,GM,.004)
    for i in range(14):
        for j in range(4):box(VX+x-.2+i*.0305,DY-.285+j*.03,.783,.026,.025,.008,M('#eef1f3',.5) if (i,j)==(0,0) else D.materials[-1],.0)
    box(VX+x+.32,DY-.24,.775,.06,.1,.02,GM,.008)
def chair(x,y,rz):
    e=D.objects.new('ch',None);sc.collection.objects.link(e);P=[]
    s=box(0,0,.47,.5,.5,.09,GM,.035);b=box(0,-.25,.83,.48,.07,.58,GM,.035);b.rotation_euler[0]=.14;P+=[s,b,box(0,-.24,.52,.07,.05,.3,BK,.01)]
    for sx in(-.28,.28):P+=[box(sx,-.02,.67,.05,.3,.035,BK,.012),box(sx,-.1,.57,.03,.04,.2,BK,.006)]
    bpy.ops.mesh.primitive_cylinder_add(radius=.028,depth=.34,location=(0,0,.27));bpy.context.object.data.materials.append(AL);P.append(bpy.context.object)
    for k in range(5):
        a=k*2*math.pi/5;o=box(.15*math.cos(a),.15*math.sin(a),.09,.31,.045,.03,AL,.01);o.rotation_euler[2]=a;P.append(o)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.032,location=(.29*math.cos(a),.29*math.sin(a),.034));bpy.context.object.data.materials.append(BK);P.append(bpy.context.object)
    for o in P:o.parent=e
    e.location=(x,y,0);e.rotation_euler[2]=rz
chair(VX-.95,DY-.95,.35);chair(VX+1.0,DY-.9,-.25)
# server rack + plant pot
box(5.75,2.55,1.0,.62,.8,2.0,BK,.012)
for i in range(11):
    box(5.75,2.14,.25+i*.155,.52,.03,.13,GM,.004)
    for j in range(4):box(5.55+j*.035,2.122,.25+i*.155,.012,.006,.012,M(['#35e08a','#35e08a','#ffb020','#35e08a'][(i+j)%4],.4,0,5),0)
# ---- PLC CABINETS (x<0) ----
CB=M('#dde1e4',.42);IN=M('#eceff1',.5);DK=M('#22272b',.5);DU=M('#b4bac0',.55)
R='assets-chatgpt/';CAB={}
def cabinet(x,glbp,s,key):
    w,h,dp=.98,2.0,.42;y1=3.03;y0=y1-dp;zc=1.1
    box(x,y1-.01,zc,w,.02,h,CB,.004);box(x,y1-.035,zc,w-.1,.008,h-.12,IN,.002)
    for sx in(-1,1):box(x+sx*w/2,(y0+y1)/2,zc,.022,dp,h+.02,CB,.006)
    for sz in(-1,1):box(x,(y0+y1)/2,zc+sz*h/2,w,dp,.022,CB,.006)
    box(x,(y0+y1)/2,.05,w,dp-.04,.1,GM,.004);box(x,y0+.05,zc+h/2-.03,w*.8,.03,.018,LED,.004)
    yb=y1-.045
    for z in(1.62,1.05,.62):box(x,yb-.01,z,w-.16,.012,.055,AL,.001)
    for z in(1.9,1.33,.84,.38):
        box(x,yb-.045,z,w-.16,.085,.085,DU,.003)
        for i in range(19):box(x-.38+i*.042,yb-.045,z+.046,.014,.07,.012,DK,0)
    N,lo,hi=glb(glbp,x,1.62,yb-.012,s,key);CAB[key]=(N,lo,hi)
    # MCB row, isolator, PSU, terminals
    for i in range(6):
        xx=x-.36+i*.075;box(xx,yb-.06,1.05,.068,.1,.17,IN,.004);box(xx,yb-.118,1.05,.026,.03,.05,[DK,DK,DK,TE,DK,DK][i],.004)
    box(x+.2,yb-.07,1.05,.13,.12,.2,GM,.005);box(x+.2,yb-.134,1.1,.05,.004,.012,M('#35e08a',.4,0,5),0);box(x+.35,yb-.06,1.05,.1,.1,.17,DK,.005)
    bpy.ops.mesh.primitive_cylinder_add(radius=.03,depth=.05,location=(x+.35,yb-.13,1.05),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(M('#d92b2b',.4))
    for i in range(22):
        xx=x-.38+i*.034;box(xx,yb-.045,.62,.031,.07,.1,[M('#aab3ba',.5) if i==0 else D.materials[-1],0][0] if i%7 else TE,.002)
        if i%2==0:tube([(xx,yb-.06,.57),(xx,yb-.085,.5),(xx,yb-.06,.42)],.004,[DK,ORM,TE,DK][(i//2)%4])
    for i in range(8):
        xx=(x-.13+i*.034) if key=='a' else lo.x+(hi.x-lo.x)*(.12+.1*i);tube([(xx,yb-.09,lo.z+.015),(xx,yb-.12,lo.z-.05),(xx,yb-.05,1.37)],.0042,[DK,TE,DK,ORM][i%4])
    # open door, hinged left
    if key!='a':return
    ang=1.95;dw=w;o=box(0,0,zc,dw,.02,h,CB,.006);o.location=(x-w/2-.005-math.cos(ang-math.pi/2)*0+dw/2*math.cos(-ang),y0-dw/2*math.sin(ang),zc);o.rotation_euler[2]=-ang
X=(-4.75,-3.2,-1.65)
cabinet(X[0],'34-profinet/'+R+'pn-plc.glb',.30,'a');cabinet(X[1],'36-ethernet-ip/'+R+'eip-plc.glb',.30,'b');cabinet(X[2],'32-modbus-tcp/'+R+'plc-eth.glb',.30,'c')
# ---- cable tray linking both ----
CUR={}
box(0,2.78,3.12,13.5,.34,.01,AL,0)
for y in(2.61,2.95):box(0,y,3.16,13.5,.008,.09,AL,.001)
for x in range(-6,7,2):box(x,2.9,3.35,.03,.3,.4,AL,.002)
for i in range(5):tube([(-6.5,2.66+i*.05,3.14),(-2,2.67+i*.05,3.145),(2,2.66+i*.05,3.14),(6.5,2.67+i*.05,3.145)],.013,[TE,DK,TE,DK,TE][i])
LG=M('#9fb0b8',.45)
def line3(k,pts,R=.013,m=None):CUR[k]=(pts,R);tube(pts,R,m or LG)
for n,(k,x) in enumerate(zip('abc',X)):
    y=2.56;z=3.04-n*.05;ex=VX-2.02+n*.05-.16
    line3(k,[(x+.04,2.93,1.72),(x+.38,2.72,1.95),(x+.40,y+.1,2.35),(x+.42,y,z-.12),(x+.56,y,z),(x+1.2,y,z),(ex-.6,y,z),(ex-.13,y,z),(ex,y+.02,z-.13),(ex,2.72,2.5),(ex,2.86,1.6),(ex-.12+n*.03,2.88,1.17)])
    box(x+.42,y+.1,2.13,.05,.05,.05,GM,.006)
# gateway wall box
GX=-.30
box(GX,2.97,1.62,.62,.12,.66,CB,.01);box(GX,2.905,1.62,.54,.01,.58,IN,.003);box(GX,2.895,1.62,.5,.012,.05,AL,.001)
GN,glo,ghi=glb('38-opcua-mqtt/'+R+'edge-gateway.glb',GX,1.64,2.885,.36,'gw')
line3('cg',[(X[2]+.1,2.86,1.55),(X[2]+.42,2.55,1.5),(X[2]+.62,2.6,1.35),(GX-.5,2.78,1.28),(GX-.15,2.6,1.38),(GX-.078,2.67,1.625)],.011,TE)
line3('gs',[(GX+.078,2.67,1.625),(GX+.15,2.6,1.36),(GX+.5,2.8,1.2),(.35,2.84,1.02),(.655,2.86,.98)],.011,TE)
# network switch on the wall: every cable really lands here, then a raceway runs down to the server
box(.89,2.91,1.0,.46,.17,.32,GM,.012);box(.89,2.822,1.0,.42,.008,.28,BK,.004)
for i in range(8):
    xx=.89-.158+i*.045;box(xx,2.816,.96,.034,.008,.03,AL,.002);box(xx,2.811,.958,.024,.006,.02,BK,0)
    box(xx,2.816,1.0,.01,.006,.008,M(['#35e08a','#35e08a','#ffb020'][i%3],.4,0,5),0)
box(.89,2.816,1.09,.3,.006,.045,CB,.002)
for xx in(.85,.88,.91,.94):box(xx,2.88,1.175,.022,.03,.035,GM,.003)
box(.66,2.86,.98,.03,.03,.03,GM,.003)
box(.89,3.0,.42,.09,.06,.84,CB,.004)
# teal wall accent, plant
box(0,3.035,1.02,26,.02,.05,TE,0)
def pot(x,y,s=1):
    bpy.ops.mesh.primitive_cylinder_add(radius=.17*s,depth=.36*s,location=(x,y,.18*s));o=bpy.context.object;q=o.modifiers.new('b','BEVEL');q.width=.02;q.segments=3;o.data.materials.append(DSK);g=M('#3f8f5f',.55);import random;random.seed(3)
    for i in range(16):
        a=i*2.4;h=(.45+.35*random.random())*s;t=.35+.3*random.random();bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=14,ring_count=8,location=(x+math.cos(a)*h*t*.5,y+math.sin(a)*h*t*.5,.34*s+h*.55));o=bpy.context.object;o.scale=(.05*s,.012*s,h*.55);o.rotation_euler=(0,t*.75,a);o.data.materials.append(g);bpy.ops.object.shade_smooth()
pot(.2,2.6);pot(-5.75,2.65)
# ---- light ----
area((-5,-5,5.5),(-1,2.5,1.2),3,3,560,(1,.95,.88));area((6.5,-3.5,4.5),(3,2,1.2),2,3,230,(.86,.93,1));area((0,.6,4.6),(0,1.6,0),9,.5,190,(1,1,1))
W=D.worlds.new('w');sc.world=W;W.use_nodes=True;b=W.node_tree.nodes['Background'];b.inputs[0].default_value=(*hx('#dfe8f2'),1);b.inputs[1].default_value=.4
cam=D.cameras.new('c');co=D.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;cam.sensor_width=36
def look(p,t,ln,fs=None,foc=None):
    co.location=p;co.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();cam.lens=ln;cam.dof.use_dof=bool(fs);cam.dof.aperture_fstop=fs or 8;cam.dof.focus_distance=(Vector(foc or t)-Vector(p)).length
sc.render.engine='CYCLES';sc.cycles.samples=24;sc.cycles.use_denoising=True;sc.cycles.max_bounces=5;sc.cycles.caustics_reflective=False;sc.cycles.caustics_refractive=False;sc.cycles.sample_clamp_indirect=6;sc.render.use_persistent_data=True
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - High Contrast';sc.view_settings.exposure=.12
sc.render.resolution_x=1920;sc.render.resolution_y=1080;sc.render.image_settings.file_format='PNG'

import json,os,numpy as np
from bpy_extras.object_utils import world_to_camera_view as wc
sc.render.resolution_x=2304;sc.render.resolution_y=1296;RW,RH=2304,1296
def bez(pts,n=24):
    # same auto handles as blender: sample the evaluated curve instead
    u=D.curves.new('q','CURVE');u.dimensions='3D';sp=u.splines.new('BEZIER');sp.bezier_points.add(len(pts)-1);sp.resolution_u=n
    for p,b in zip(pts,sp.bezier_points):b.co=p;b.handle_left_type=b.handle_right_type='AUTO'
    o=D.objects.new('q',u);sc.collection.objects.link(o);bpy.context.view_layer.update();me=o.to_mesh();P=[v.co.copy() for v in me.vertices];o.to_mesh_clear();D.objects.remove(o);return P
def px(v):
    q=wc(sc,co,Vector(v));return (q.x*RW,(1-q.y)*RH,q.z)
def vis(v,eps=.05):
    dg=bpy.context.evaluated_depsgraph_get();o=co.location;d=Vector(v)-o;h=sc.ray_cast(dg,o,d.normalized(),distance=max(.01,d.length-eps));return not h[0]
def export(name,quads=(),curves=(),anch={},leds=(),render=True):
    bpy.context.view_layer.update();J={'anch':{},'cur':{},'quad':{},'led':[]}
    for k,v in anch.items():J['anch'][k]=px(v)
    for k in curves:
        pts,Rr=CUR[k];P=bez(pts);o=co.location
        J['cur'][k]=[(*px(p)[:2],int(vis(p,.03+Rr)),Rr*cam.lens/36*RW/max(.1,px(p)[2])) for p in P]
    for l in leds:J['led'].append((*px(l)[:2],int(vis(l,.03)),.006*cam.lens/36*RW/px(l)[2]))
    for n in quads:
        ob=D.objects[n];mw=ob.matrix_world;C=[mw@Vector(c) for c in((-.5,.5,0),(.5,.5,0),(.5,-.5,0),(-.5,-.5,0))];Q=[px(c) for c in C]
        if all(q[0]<0 or q[0]>RW or q[1]<0 or q[1]>RH or q[2]<0 for q in Q):continue
        J['quad'][n]=[q[:2] for q in Q];nx,ny=200,112;m=np.zeros((ny,nx),np.uint8)
        for j in range(ny):
            a=C[0].lerp(C[3],(j+.5)/ny);b_=C[1].lerp(C[2],(j+.5)/ny)
            for i in range(nx):
                if vis(a.lerp(b_,(i+.5)/nx),.02):m[j,i]=255
        Image.fromarray(m).save(f'/tmp/b37/pl/{name}_{n}.png')
    json.dump(J,open(f'/tmp/b37/pl/{name}.json','w'))
    fn=f'/tmp/b37/pl/{name}.png'
    if render and not os.path.exists(fn):
        t0=time.time();sc.render.filepath='/tmp/b37/pl/_tmp_'+name;bpy.ops.render.render(write_still=True);os.replace('/tmp/b37/pl/_tmp_'+name+'.png',fn);print('PLATE',name,round(time.time()-t0),flush=True)
