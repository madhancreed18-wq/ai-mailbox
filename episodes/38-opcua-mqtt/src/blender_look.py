import bpy,math,sys,time
from mathutils import Vector
A='/home/claude/madhancreed18-wq/ai-mailbox/episodes/38-opcua-mqtt/assets-chatgpt/'
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene;D=bpy.data
def mat(n,c,r=.5,m=0,noise=None,bump=0,scale=8,em=None,es=0):
    M=D.materials.new(n);M.use_nodes=True;t=M.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    if em:b.inputs['Emission Color'].default_value=(*em,1);b.inputs['Emission Strength'].default_value=es
    if noise:
        co=t.nodes.new('ShaderNodeTexCoord');no=t.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=scale;no.inputs['Detail'].default_value=8;t.links.new(co.outputs['Object'],no.inputs['Vector'])
        cr=t.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.3;cr.color_ramp.elements[1].position=.7;cr.color_ramp.elements[0].color=(*[x*noise for x in c],1);cr.color_ramp.elements[1].color=(*c,1)
        t.links.new(no.outputs[0],cr.inputs[0]);t.links.new(cr.outputs[0],b.inputs['Base Color'])
        mr=t.nodes.new('ShaderNodeMapRange');mr.inputs['To Min'].default_value=r*.6;mr.inputs['To Max'].default_value=min(1,r*1.4);t.links.new(no.outputs[0],mr.inputs[0]);t.links.new(mr.outputs[0],b.inputs['Roughness'])
        if bump:
            bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.01;t.links.new(no.outputs[0],bp.inputs['Height']);t.links.new(bp.outputs[0],b.inputs['Normal'])
    return M
def box(n,loc,size,M,bev=.004):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=n;o.scale=size;bpy.ops.object.transform_apply(location=False,scale=True)
    if bev:
        q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=3
    o.data.materials.append(M);return o
def cyl(loc,r,h,M,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=loc,rotation=rot,vertices=48);o=bpy.context.object;o.data.materials.append(M);bpy.ops.object.shade_smooth_by_angle();return o
def tube(pts,r,M):
    c=D.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=5;s=c.splines.new('BEZIER');s.bezier_points.add(len(pts)-1)
    for p,b in zip(pts,s.bezier_points):b.co=p;b.handle_left_type=b.handle_right_type='AUTO'
    o=D.objects.new('tube',c);sc.collection.objects.link(o);c.materials.append(M);return o
def glb(f,loc,s=1,rz=0,keep=None):
    old=set(D.objects);bpy.ops.import_scene.gltf(filepath=A+f+'.glb');new=[o for o in D.objects if o not in old]
    e=D.objects.new(f,None);sc.collection.objects.link(e)
    for o in new:
        if o.parent is None:o.parent=e
        if o.type=='MESH':
            if max(o.dimensions)>.02:
                q=o.modifiers.new('b','BEVEL');q.width=.0012;q.segments=2;q.limit_method='ANGLE'
    e.location=loc;e.scale=(s,)*3;e.rotation_euler[2]=rz;return e,new
def area(loc,to,size,pw,col=(1,1,1),sy=None):
    l=D.lights.new('a','AREA');l.energy=pw;l.size=size;l.color=col
    if sy:l.shape='RECTANGLE';l.size_y=sy
    o=D.objects.new('a',l);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o);return o
conc=mat('conc',(.33,.34,.35),.35,0,.55,.15,3);wallm=mat('wall',(.62,.66,.68),.8,0,.85,.25,5)
steel=mat('steel',(.72,.74,.75),.38,.0,.92,.05,40);dark=mat('dark',(.03,.035,.04),.45);yel=mat('yel',(.9,.55,.02),.45,0,.7,0,12);galv=mat('galv',(.62,.64,.66),.32,1,.8,.05,25);blue=mat('blue',(.05,.2,.42),.4,0,.8,0,15)
box('floor',(0,-2,-.05),(14,10,.1),conc,0);box('wall',(0,.75,1.9),(14,.1,3.9),wallm,0)
box('stripe',(0,-.55,.001),(14,.07,.004),yel,0)
box('skirt',(0,.69,.45),(14,.01,.9),mat('sk',(.12,.25,.33),.6,0,.85,.1,6),0)
# cabinets with open fronts
E,N=glb('mixed_plc_line'.replace('_','-'),(0,.5,1.0),1.9,0)
bpy.context.view_layer.update()
import collections
def bounds(pref):
    P=[o.matrix_world@Vector(c) for o in N if o.type=='MESH' and o.name.startswith(pref) for c in o.bound_box];return [min(p[i] for p in P) for i in range(3)],[max(p[i] for p in P) for i in range(3)]
for p in 'abc':
    lo,hi=bounds(p+'_');m=.06;x0,x1=lo[0]-m,hi[0]+m;z0,z1=lo[2]-m,hi[2]+m;y0=lo[1]-.07;y1=.7;t=.018;cx=(x0+x1)/2;cz=(z0+z1)/2;cy=(y0+y1)/2
    print(p,lo,hi)
    box('back',(cx,hi[1]+.01,cz),(x1-x0,.006,z1-z0),galv,0)
    for X in(x0,x1):box('s',(X,cy,cz),(t,y1-y0,z1-z0+t),steel)
    for Z in(z0,z1):box('t',(cx,cy,Z),(x1-x0,y1-y0,t),steel)
    w=x1-x0
    l=area((cx,y0+.03,z1-.03),(cx,hi[1],cz),w*.7,2.2,(1,.9,.76),.03)
    for i in range(4):
        x=cx-.14+i*.09;cyl((x,cy,z0-.03),.022,.05,dark);tube([(x,cy,z0-.03),(x,cy,z0-.3),(x+.01,cy+.03,.35),(x,cy+.06,.06)],.012,[dark,blue,dark,mat('gr',(.03,.35,.2),.5)][i])
# cable tray
for z in(2.62,):
    box('tr',(0,.45,z),(14,.28,.008),galv,0);box('tr',(0,.31,z+.04),(14,.006,.09),galv,0);box('tr',(0,.59,z+.04),(14,.006,.09),galv,0)
    for i in range(7):tube([(-7,.36+i*.034,z+.022),(-2,.365+i*.034,z+.026),(3,.355+i*.034,z+.022),(7,.36+i*.034,z+.024)],.013,[dark,dark,blue,dark,yel,dark,blue][i])
# conduit pipes, e-stop box
for i in range(3):cyl((2.55+i*.1,.66,1.9),.022,3.6,galv)
S_,SN=glb('scada-station',(1.9,-.55,0),1,-.5)
from PIL import Image,ImageDraw,ImageFont
F='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
def f(z,w=700):
    q=ImageFont.truetype(F,z);q.set_variation_by_axes([w]);return q
im=Image.new('RGB',(1280,760),(10,18,32));d=ImageDraw.Draw(im);d.rectangle((0,0,1280,90),fill=(20,36,62));d.text((40,45),'SCADA  |  LINE 1',font=f(44),fill='white',anchor='lm')
for k,(n,v,c) in enumerate([('SIEMENS','72.4 °C',(74,222,128)),('MITSUBISHI','1500 rpm',(74,222,128)),('DELTA','RUNNING',(74,222,128))]):
    y=125+k*205;d.rounded_rectangle((40,y,1240,y+180),18,fill=(24,42,70));d.text((80,y+90),n,font=f(46),fill=(170,190,215),anchor='lm');d.text((1200,y+90),v,font=f(76,800),fill=c,anchor='rm')
im.save('/tmp/bl/scr.png')
so=[o for o in SN if o.name.startswith('screen')][0]
bpy.context.view_layer.update();P=[so.matrix_world@Vector(c) for c in so.bound_box];print('SCR',[tuple(round(x,3) for x in p) for p in P],[len(l.data) for l in so.data.uv_layers])
M=D.materials.new('scr');M.use_nodes=True;t=M.node_tree;b=t.nodes['Principled BSDF'];tx=t.nodes.new('ShaderNodeTexImage');tx.image=D.images.load('/tmp/bl/scr.png');t.links.new(tx.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=1.1;b.inputs['Base Color'].default_value=(0,0,0,1);b.inputs['Roughness'].default_value=.15
so.data.materials.clear();so.data.materials.append(M)
def flow(p0,p1,h,col,us):
    g=mat('g',(0,0,0),.5,0,em=col,es=9);a,b=Vector(p0),Vector(p1);m=(a+b)/2+Vector((0,-.25,h));B=lambda u:a*(1-u)**2+m*2*u*(1-u)+b*u*u
    for u in us:
        for k in range(14):
            v=u-k*.007
            if v<0:continue
            bpy.ops.mesh.primitive_uv_sphere_add(radius=.024*(1-k/15),location=B(v),segments=20,ring_count=12);o=bpy.context.object;o.data.materials.append(g);bpy.ops.object.shade_smooth()
T=(1.75,-.5,1.25)
flow((-1.1,.3,1.75),T,.55,(.0,.75,.6),(.3,.62,.92));flow((0,.3,1.75),T,.4,(.0,.75,.6),(.25,.7));flow((1.1,.3,1.75),T,.25,(.0,.75,.6),(.5,))
cam=D.cameras.new('c');cam.lens=33;cam.dof.use_dof=True;cam.dof.aperture_fstop=2.2;co=D.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
def look(p,t,f=None):co.location=p;co.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();cam.dof.focus_distance=(Vector(f or t)-Vector(p)).length
area((-2.5,-2.5,3.6),(0,.4,1.2),1.6,150,(1,.86,.7));area((3,-3,3.2),(.8,0,1),1.5,80,(.6,.8,1));area((0,-.9,3.7),(0,-.4,0),4,28,(1,1,1),.4)
W=D.worlds.new('w');sc.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(.55,.65,.78,1);W.node_tree.nodes['Background'].inputs[1].default_value=.25
sc.render.engine='CYCLES';sc.cycles.samples=int(sys.argv[2]) if len(sys.argv)>2 else 48;sc.cycles.use_denoising=True;sc.cycles.max_bounces=5;sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.05
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.render.use_persistent_data=True
sc.render.resolution_x=1920;sc.render.resolution_y=1080;sc.render.image_settings.file_format='JPEG'
SH={'hero':((-.9,-3.55,1.5),(.35,.3,1.28)),'close':((-.75,-.7,1.62),(.12,.45,1.66))}
for k,(p,t) in SH.items():
    look(p,t);sc.render.filepath=f'/tmp/bl/{k}.jpg';t0=time.time();bpy.ops.render.render(write_still=True);print('TIME',k,round(time.time()-t0,1),flush=True)
