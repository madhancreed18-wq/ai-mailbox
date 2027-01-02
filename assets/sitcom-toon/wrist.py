import bpy,sys
from mathutils import Vector
for f in sys.argv[1:]:
    bpy.ops.wm.open_mainfile(filepath=f,use_scripts=False);o=bpy.data.objects['hands'];M=o.matrix_world;Mi=M.inverted();P=[M@v.co for v in o.data.vertices]
    lo=min(abs(p.x) for p in P);n=0
    for v,p in zip(o.data.vertices,P):
        t=min(1,max(0,(4.36-abs(p.x))/.12))
        if t:n+=1;k=1-.28*t;v.co=Mi@Vector((p.x,.27+(p.y-.27)*k,8.25+(p.z-8.25)*k))
    print('WRIST',f,lo,n);bpy.ops.wm.save_as_mainfile(filepath=f)
