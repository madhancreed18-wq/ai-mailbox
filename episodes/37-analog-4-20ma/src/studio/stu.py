import bpy,math,sys,time
from mathutils import Vector
from PIL import Image,ImageDraw,ImageFont
E='/home/claude/madhancreed18-wq/ai-mailbox/episodes/'
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;D=bpy.data
def hx(h):
    v=[int(h[i:i+2],16)/255 for i in(1,3,5)];return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in v)
def M(c,r=.5,m=0,es=0):
    a=D.materials.new('m');a.use_nodes=True;b=a.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*hx(c),1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    if es:b.inputs['Emission Color'].default_value=(*hx(c),1);b.inputs['Emission Strength'].default_value=es
    return a
def box(x,y,z,w,d,h,m,bev=.002):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=bpy.context.object;o.scale=(w,d,h);bpy.ops.object.transform_apply(location=False,scale=True)
    if bev:q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=3
    o.data.materials.append(m);return o
def tube(pts,R,m):
    u=D.curves.new('c','CURVE');u.dimensions='3D';u.bevel_depth=R;u.bevel_resolution=6;s=u.splines.new('BEZIER');s.bezier_points.add(len(pts)-1)
    for p,b in zip(pts,s.bezier_points):b.co=p;b.handle_left_type=b.handle_right_type='AUTO'
    o=D.objects.new('t',u);sc.collection.objects.link(o);u.materials.append(m);return o
def bounds(N):
    bpy.context.view_layer.update();P=[o.matrix_world@Vector(c) for o in N if o.type=='MESH' for c in o.bound_box];return Vector([min(p[i] for p in P) for i in range(3)]),Vector([max(p[i] for p in P) for i in range(3)])
def glb(path,cx,cz,back,h=None,name=''):
    old=set(D.objects);bpy.ops.import_scene.gltf(filepath=E+path);N=[o for o in D.objects if o not in old];e=D.objects.new('e',None);sc.collection.objects.link(e)
    for o in N:
        if o.parent is None:o.parent=e
    lo,hi=bounds(N);k=h/(hi.z-lo.z) if h else 1;e.scale=(k,)*3;lo,hi=bounds(N);e.location=(cx-(lo.x+hi.x)/2,back-hi.y,cz-(lo.z+hi.z)/2);lo,hi=bounds(N);print(name,[round(x,3) for x in(*lo,*hi)]);return N,lo,hi
def area(loc,to,sx,sy,pw,col):
    l=D.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=pw;l.color=col;o=D.objects.new('a',l);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
def port(N,pat):
    L=[o for o in N if pat in o.name.lower()];return [(o.name,tuple(round(x,3) for x in o.matrix_world.translation)) for o in L]
