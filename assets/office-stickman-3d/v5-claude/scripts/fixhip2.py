import bpy,sys,math
from mathutils import Vector,Matrix,Quaternion
args=sys.argv[sys.argv.index('--')+1:]
src,dst=args[0],args[1];P=[float(x) for x in args[2].split(',')]
T0=Vector(P[0:3]);POLE=Vector(P[3:6]);HD=Vector(P[6:9]).normalized()
bpy.ops.wm.open_mainfile(filepath=src)
a=bpy.data.objects['OfficeRig'];s=bpy.context.scene;B=a.data.bones
def place(pb,head,direction,normal_hint=None):
    R0=pb.bone.matrix_local.to_3x3();d0=R0.col[1].normalized()
    q=d0.rotation_difference(direction.normalized());R=q.to_matrix()@R0
    if normal_hint is not None:
        # twist about direction so that bone -Z (palm side) aligns with hint
        dirn=direction.normalized();cur=-(R.col[2]);h=normal_hint-dirn*normal_hint.dot(dirn)
        c=cur-dirn*cur.dot(dirn)
        if h.length>1e-6 and c.length>1e-6:
            ang=c.normalized().angle(h.normalized());sgn=1 if dirn.dot(c.cross(h))>0 else -1
            R=Quaternion(dirn,sgn*ang).to_matrix()@R
    M=R.to_4x4();M.translation=head;pb.matrix=M;bpy.context.view_layer.update()
def solve(sd,f):
    sg=1 if sd=='L' else -1
    ua=a.pose.bones[f'upperarm_{sd}'];fa=a.pose.bones[f'forearm_{sd}'];hd=a.pose.bones[f'hand_{sd}']
    S=ua.head.copy();L1=B[f'upperarm_{sd}'].length*ua.scale.y;L2=B[f'forearm_{sd}'].length
    T=Vector((sg*T0.x,T0.y,T0.z));pole=Vector((sg*POLE.x,POLE.y,POLE.z))
    d=T-S;D=min(d.length,L1+L2-1e-4);u=d.normalized()
    x=(L1*L1-L2*L2+D*D)/(2*D);h=math.sqrt(max(0,L1*L1-x*x))
    pv=pole-S;pv=(pv-u*pv.dot(u)).normalized()
    E=S+u*x+pv*h
    place(ua,S,E-S);place(fa,E,(S+u*D)-E)
    hdir=Vector((-sg*HD.x,HD.y,HD.z));place(hd,fa.tail.copy(),hdir,Vector((-sg,0,0)) if sd else None)
    for pb in (ua,fa,hd):
        pb.rotation_mode='QUATERNION';pb.keyframe_insert('rotation_quaternion',frame=f)
JOBS={'hands_on_hips':'LR','point_right':'R'}
for actn,sides in JOBS.items():
    act=bpy.data.actions[actn];a.animation_data.action=act
    try: a.animation_data.action_slot=act.slots[0]
    except: pass
    f0,f1=[int(v) for v in act.frame_range]
    for f in list(range(f0,f1+1,3))+[f1]:
        s.frame_set(f)
        for sd in sides: solve(sd,f)
    for sd in sides:
        for fn in ('index','middle','ring','pinky'):
            for j,ang in ((1,-75),(2,-85),(3,-65)):
                b=a.pose.bones[f'{fn}{j}_{sd}'];b.rotation_mode='QUATERNION'
                for f in (f0,f1): s.frame_set(f);b.rotation_quaternion=Quaternion((1,0,0),math.radians(ang));b.keyframe_insert('rotation_quaternion',frame=f)
bpy.ops.wm.save_as_mainfile(filepath=dst)
print('ok')
