import bpy,sys,math
from mathutils import Quaternion,Euler
args=sys.argv[sys.argv.index('--')+1:];src,dst=args[0],args[1]
bpy.ops.wm.open_mainfile(filepath=src)
a=bpy.data.objects['OfficeRig'];s=bpy.context.scene
D=math.radians
def E(x=0,y=0,z=0): return Euler((D(x),D(y),D(z)),'XYZ').to_quaternion()
for act in bpy.data.actions:
    a.animation_data.action=act
    try: a.animation_data.action_slot=act.slots[0]
    except: pass
    f0,f1=[int(v) for v in act.frame_range]
    for f in list(range(f0,f1+1,3))+[f1]:
        s.frame_set(f)
        for sd,sg in (('L',1),('R',-1)):
            fa=a.pose.bones[f'forearm_{sd}'];d=(fa.tail-fa.head).normalized()
            hang=max(0,min(1,(-d.z-0.6)/0.15))
            if hang<=0: continue
            tgt={f'hand_{sd}':E(14,sg*58,0),f'thumb1_{sd}':E(-14,0,sg*-12),f'thumb2_{sd}':E(-8)}
            for fn,k in (('index',0.7),('middle',0.85),('ring',1.0),('pinky',1.15)):
                tgt[f'{fn}1_{sd}']=E(-8*k);tgt[f'{fn}2_{sd}']=E(-14*k);tgt[f'{fn}3_{sd}']=E(-10*k)
            for b,q in tgt.items():
                pb=a.pose.bones[b];
                if pb.rotation_mode!='QUATERNION':
                    cq=pb.rotation_euler.to_quaternion();pb.rotation_mode='QUATERNION'
                else: cq=pb.rotation_quaternion.copy()
                pb.rotation_quaternion=cq.slerp(q,hang);pb.keyframe_insert('rotation_quaternion',frame=f)
bpy.ops.wm.save_as_mainfile(filepath=dst);print('ok')
