"""Clean Blender reimport and explicit technical evidence (not manufacturer CAD certification)."""
import bpy,json,struct,math
from pathlib import Path
from mathutils import Vector
P=Path(__file__).resolve().parent.parent
report={}
for f in sorted(P.glob('*.glb')):
 b=f.read_bytes();magic,version,length=struct.unpack_from('<4sII',b);jl,jt=struct.unpack_from('<II',b,12);g=json.loads(b[20:20+jl]);checks={}
 checks['glb_v2']='PASS' if magic==b'glTF' and version==2 and length==len(b) else 'FAIL'
 checks['under_8_MB']='PASS' if len(b)<8000000 else 'FAIL'
 checks['embedded_resources']='PASS' if all('uri' not in x for x in g.get('buffers',[])+g.get('images',[])) else 'FAIL'
 bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
 bpy.ops.import_scene.gltf(filepath=str(f));bpy.context.view_layer.update()
 pts=[o.matrix_world@Vector(v) for o in bpy.context.scene.objects if o.type=='MESH' for v in o.bound_box]
 lo=[min(p[i] for p in pts) for i in range(3)];hi=[max(p[i] for p in pts) for i in range(3)]
 checks['clean_blender_reimport']='PASS'
 checks['nonzero_geometry']='PASS' if len(pts)>0 and all(hi[i]>lo[i] for i in range(3)) else 'FAIL'
 roots=[o for o in bpy.context.scene.objects if o.type=='EMPTY' and o.parent is None]
 checks['origin_zero']='PASS' if roots and all(o.location.length<1e-5 for o in roots) else 'FAIL'
 names=[o.name for o in bpy.context.scene.objects]
 if f.stem=='logo8':checks['separate_cover']='PASS' if 'cover' in names else 'FAIL'
 if f.stem=='s7-1500':checks['separate_flap']='PASS' if 'flap' in names else 'FAIL'
 report[f.name]={'checks':checks,'bytes':len(b),'mesh_count':sum(o.type=='MESH' for o in bpy.context.scene.objects),'triangles':sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in bpy.context.scene.objects if o.type=='MESH'),'rendered_bbox_WHD_m':[hi[0]-lo[0],hi[2]-lo[2],hi[1]-lo[1]],'body_mesh_WHD_m':[[round(v,6) for v in (o.dimensions.x,o.dimensions.z,o.dimensions.y)] for o in bpy.context.scene.objects if o.name.startswith('body')],'material_names':[m['name'] for m in g.get('materials',[])],'target_threejs_runtime':'NOT_CHECKED','exact_manufacturer_CAD_fidelity':'NOT_CHECKED'}
(P/'validation.json').write_text(json.dumps(report,indent=2))
print('VALIDATION',len(report),'assets',flush=True)
