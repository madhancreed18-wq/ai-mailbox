import bpy,sys,math,json,random
from mathutils import Vector
FPS=24;N=240
argv=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
ENGINE=argv[0] if argv else 'CYCLES'; F0=int(argv[1]) if len(argv)>1 else 1; F1=int(argv[2]) if len(argv)>2 else N
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene;sc.render.fps=FPS;sc.frame_start=1;sc.frame_end=N
D='/tmp/sb/'
def imp(f):
    before=set(bpy.data.objects);acts=set(bpy.data.actions)
    bpy.ops.import_scene.gltf(filepath=D+f)
    new=[o for o in bpy.data.objects if o not in before]
    return new,{a.name.split('.')[0]:a for a in bpy.data.actions if a not in acts}
imp('factory-floor.glb')
X,Z=-3.2,-0.86
CAMS=[]  # filled later
chars={}
for name,dx in (('karthik',-.27),('murugan',.27)):
    objs,acts=imp(name+'.glb')
    root=[o for o in objs if o.parent is None][0]
    holder=bpy.data.objects.new(name+'_place',None);sc.collection.objects.link(holder)
    holder.location=(X+dx,-Z,0);root.parent=holder
    for o in objs:
        if '_hold_tool' in o.name or '_tool_' in o.name: o.hide_render=True
    root=holder
    chars[name]=dict(objs=objs,acts=acts,root=root,map=json.load(open(D+'faces/'+name+'.json')))
# ---- animation via NLA
def seq(name,segs):
    c=chars[name]
    for o in c['objs']:
        ad=o.animation_data
        if not ad: continue
        for t in list(ad.nla_tracks): ad.nla_tracks.remove(t)
        ad.action=None
        ia=c['acts']['idle_breathe'];isl=ia.slots.get('OB'+o.name)
        if isl is not None:
            it=ad.nla_tracks.new();st=it.strips.new('idle',1,ia);st.action_slot=isl
            st.repeat=4;st.extrapolation='HOLD'
        tr=ad.nla_tracks.new()
        for (clip,start,hold) in segs:
            a=c['acts'][clip]; slot=a.slots.get('OB'+o.name)
            if slot is None: continue
            st=tr.strips.new(clip+str(start),int(start),a)
            try: st.action_slot=slot
            except Exception: pass
            length=st.action_frame_end-st.action_frame_start
            if hold: st.extrapolation='HOLD_FORWARD'
            else: st.extrapolation='NOTHING'
            st.blend_in=min(5,length/3)
s=lambda t:1+int(round(t*FPS))
seq('karthik',[('talk_gesture',s(0.2),False),('shock_jump',s(7.0),False)])
seq('murugan',[('arms_crossed',s(3.0),True)])
# ---- faces: per plane material copy + mapping node keyed
def face_setup(name):
    c=chars[name];m=c['map'];ctl={}
    for layer in ('eyes','brows','mouth'):
        ob=[o for o in c['objs'] if o.name==name+'_face_'+layer][0]
        mat=ob.data.materials[0].copy();ob.data.materials[0]=mat
        nt=mat.node_tree;tex=[n for n in nt.nodes if n.type=='TEX_IMAGE'][0];tex.interpolation='Closest'
        uv=nt.nodes.new('ShaderNodeUVMap');mp=nt.nodes.new('ShaderNodeMapping')
        for l in list(tex.inputs['Vector'].links): nt.links.remove(l)
        nt.links.new(uv.outputs[0],mp.inputs[0]);nt.links.new(mp.outputs[0],tex.inputs['Vector'])
        default=m['defaults'][layer];d=m['states'][layer][default]['uv_rect_blender']
        ctl[layer]=(mp,d)
    c['ctl']=ctl
def face(name,frame,layer,state):
    c=chars[name];mp,d=c['ctl'][layer];r=c['map']['states'][layer][state]['uv_rect_blender']
    mp.inputs['Location'].default_value=(r[0]-d[0],r[1]-d[1],0)
    mp.inputs['Location'].keyframe_insert('default_value',frame=frame)
for n in chars: face_setup(n)
def setexpr(n,f,e,b,mo):
    face(n,f,'eyes',e);face(n,f,'brows',b);face(n,f,'mouth',mo)
def talk(n,t0,t1,shapes=('A','E','rest','O','A','M','E','rest')):
    f=s(t0);i=0
    while f<s(t1):
        face(n,f,'mouth',shapes[i%len(shapes)]);f+=3+(i%2);i+=1
    face(n,s(t1),'mouth','smile' if n=='karthik' else 'rest')
setexpr('karthik',1,'open','raised','smile');setexpr('murugan',1,'half','neutral','rest')
talk('karthik',0.3,3.0)
setexpr('karthik',s(3.1),'happy','raised','smile')
setexpr('murugan',s(3.4),'half','angry','rest');talk('murugan',3.6,6.4,('M','O','rest','E','A','rest'))
setexpr('murugan',s(6.5),'half','raised','rest')
setexpr('karthik',s(6.9),'wide','raised','O');setexpr('karthik',s(7.25),'wide','worried','shout')
for n,bl in (('karthik',[2.2,5.0]),('murugan',[1.4,6.8,8.9])):
    for t in bl:
        pass
# blinks (eyes only, restore after)
def blink(n,t,back):
    face(n,s(t),'eyes','blink');face(n,s(t)+3,'eyes',back)
blink('karthik',1.6,'open');blink('karthik',4.6,'happy');blink('murugan',1.1,'half');blink('murugan',7.9,'half')
for a in bpy.data.actions:
    for fc in getattr(a,'fcurves',[]):
        if 'Location' in fc.data_path or 'default_value' in fc.data_path:
            for k in fc.keyframe_points: k.interpolation='CONSTANT'
def const_all():
    for m in bpy.data.materials:
        ad=m.node_tree.animation_data if m.node_tree else None
        if ad and ad.action:
            a=ad.action
            chans=[]
            try:
                for lay in a.layers:
                    for strip in lay.strips:
                        for cb in strip.channelbags: chans+=list(cb.fcurves)
            except Exception: chans=list(getattr(a,'fcurves',[]))
            for fc in chans:
                for k in fc.keyframe_points: k.interpolation='CONSTANT'
const_all()
# yaw toward camera (+8 deg toward partner) using shot-1 camera position
camA=Vector((X,-Z-1.9,1.0))
for n,inward in (('karthik',-8),('murugan',8)):
    r=chars[n]['root'];v=camA-r.location
    yaw=math.atan2(v.x,-v.y)  # glTF front +Z == blender -Y
    r.rotation_mode='XYZ';r.rotation_euler[2]=yaw+math.radians(inward)*-1
# ---- camera shots
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam'));sc.collection.objects.link(cam);sc.camera=cam
cd=cam.data;cd.dof.use_dof=True;cd.dof.aperture_fstop=2.4
def key(f,loc,look,lens,focus):
    cam.location=loc;d=Vector(look)-Vector(loc);cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    cd.lens=lens;cd.dof.focus_distance=focus
    for p in ('location','rotation_euler'): cam.keyframe_insert(p,frame=f)
    cd.keyframe_insert('lens',frame=f);cd.dof.keyframe_insert('focus_distance',frame=f)
kx=X-.27;mx=X+.27;Y0=-Z
# shot1 two-shot push-in 0-3.4
key(1,(X,Y0-2.05,1.05),(X,Y0,0.98),30,2.0);key(s(3.4)-1,(X,Y0-1.55,1.02),(X,Y0,0.98),30,1.55)
# shot2 close on Murugan 3.4-6.9 slight push
key(s(3.4),(mx-.30,Y0-1.25,1.0),(mx,Y0,0.98),26,1.25);key(s(6.9)-1,(mx-.26,Y0-1.08,.98),(mx,Y0,0.98),26,1.1)
# shot3 low-angle close on Karthik shock 6.9-10
key(s(6.9),(kx+.22,Y0-1.05,.78),(kx,Y0,1.12),24,1.05);key(N,(kx+.18,Y0-.95,.80),(kx,Y0,1.20),24,.97)
# hard cuts: make camera keys constant between shots by duplicating & setting interpolation per shot
ad=cam.animation_data.action
def fcs(a):
    out=[]
    try:
        for lay in a.layers:
            for strip in lay.strips:
                for cb in strip.channelbags: out+=list(cb.fcurves)
    except Exception: out=list(getattr(a,'fcurves',[]))
    return out
for a in [cam.animation_data.action,cd.animation_data.action]:
    for fc in fcs(a):
        for k in fc.keyframe_points:
            k.interpolation='BEZIER'; k.easing='EASE_IN_OUT'
        # end-of-shot keys jump: set interpolation of key at shot end to CONSTANT
        for k in fc.keyframe_points:
            if int(k.co.x) in (s(3.4)-1,s(6.9)-1): k.interpolation='CONSTANT'
# shake on shock
for f in range(s(7.2),s(7.9)):
    pass
# ---- lights / world / render
def light(t,loc,e,col,size,aim):
    l=bpy.data.lights.new(t,'AREA');l.energy=e;l.color=col;l.size=size;o=bpy.data.objects.new(t,l);sc.collection.objects.link(o);o.location=loc
    o.rotation_euler=(Vector(aim)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
aim=(X,Y0,1.1)
light('key',(X-1.6,Y0-2.4,2.6),420,(1,.92,.8),2.5,aim);light('fill',(X+2.2,Y0-2,1.6),170,(.82,.9,1),3,aim);light('rim',(X+.5,Y0+1.5,2.4),220,(1,.86,.7),1.5,aim)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=(.55,.6,.65,1);bg.inputs[1].default_value=.35
sc.render.engine='BLENDER_EEVEE' if ENGINE=='EEVEE' else 'CYCLES'
if ENGINE!='EEVEE':
    sc.cycles.device='CPU';sc.cycles.samples=5;sc.cycles.use_denoising=True;sc.cycles.max_bounces=4;sc.cycles.use_adaptive_sampling=True
sc.render.resolution_x=486;sc.render.resolution_y=864
sc.view_settings.view_transform='Standard';sc.view_settings.exposure=-0.15
sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=92
sc.render.filepath='/tmp/vid/f/'
sc.frame_start=F0;sc.frame_end=F1
bpy.ops.render.render(animation=True)
print('RENDERED',F0,F1)
