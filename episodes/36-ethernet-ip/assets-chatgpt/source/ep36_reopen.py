"""Verify the nine self-contained native source files reopen successfully."""
import bpy,json
from pathlib import Path
R=Path(__file__).resolve().parent.parent
checks={}
for f in sorted((R/'source').glob('*.blend')):
 bpy.ops.wm.open_mainfile(filepath=str(f));o=bpy.data.objects.get(f.stem);checks[f.stem]={'root_present':bool(o),'mesh_count':sum(x.type=='MESH' for x in bpy.context.scene.objects),'external_images':[im.filepath for im in bpy.data.images if im.source=='FILE' and not im.packed_file],'scene_count':len(bpy.data.scenes)}
 checks[f.stem]['pass']=checks[f.stem]['root_present'] and checks[f.stem]['mesh_count']>0 and not checks[f.stem]['external_images']
 print(f.stem,checks[f.stem],flush=True)
(R/'source-reopen-qa.json').write_text(json.dumps(checks,indent=2))
assert len(checks)==9 and all(x['pass'] for x in checks.values())
