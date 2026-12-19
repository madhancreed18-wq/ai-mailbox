from lib import *
P=dict(head=0.84,leg=1.16,arm_thick=0.78,hand=0.98,arm_len=1.06)
def ratio(a,p=P):
    s=lambda b,v: setattr(a.pose.bones[b],'scale',v)
    s('head',(p['head'],)*3)
    for sd in 'LR':
        s(f'thigh_{sd}',(1,p['leg'],1)); s(f'foot_{sd}',(1.2,1.2/p['leg'],1.2))
        s(f'upperarm_{sd}',(p['arm_thick'],p['arm_len'],p['arm_thick']))
        s(f'hand_{sd}',(p['hand']/p['arm_thick'],p['hand'],p['hand']/p['arm_thick']))
    a.pose.bones['root'].location=(0,(0.456)*(p['leg']-1),0)
def look(a,outline=-0.004):
    o=bpy.data.objects['figure_outline'];m=o.modifiers.new('thick','DISPLACE');m.strength=outline;m.mid_level=0
