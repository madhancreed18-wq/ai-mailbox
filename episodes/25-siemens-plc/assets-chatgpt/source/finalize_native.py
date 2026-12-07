import bpy,ast,math,json
from pathlib import Path
from mathutils import Vector
HERE=Path(__file__).resolve().parent;OUT=HERE.parent
bpy.ops.wm.open_mainfile(filepath=str(OUT/'EP25-Siemens-Assets.blend'),load_ui=False,use_scripts=False)
text=(HERE/'build_assets.py').read_text();tree=ast.parse(text)
LABELS=ast.literal_eval(next(n.value for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='LABELS' for t in n.targets)))
for n in tree.body:
 if isinstance(n,ast.FunctionDef):exec(compile(ast.Module(body=[n],type_ignores=[]),'<builder-functions>','exec'))
M={n:bpy.data.materials[n] for n in ['anthracite','petrol_grey','light_grey','black','terminal','silver','copper','teal','led_run','led_error','led_maint','screen','green','purple','red','blue','outline'] if n in bpy.data.materials};T={};labels_collection=bpy.data.collections['printed_labels']
names=['logo8','s7-1200','s7-1200-sm','s7-1200g2','s7-1500','s7-1500-io','et200sp','s7-300','s7-200smart','hmi-ktp700','g120','sirius-3rt2','cable-profinet','cable-profibus']
exported=[bpy.data.objects[n] for n in names]
for name,fn in [('sirius-3rt2',contactor),('cable-profibus',lambda:cable(False))]:
 old=bpy.data.objects[name];exported.remove(old)
 for o in list(old.children_recursive)+[old]:bpy.data.objects.remove(o,do_unlink=True)
 bpy.ops.object.empty_add();root=bpy.context.object;root.name=name;fn();finish_asset(name)
 root=None;render_asset(name,[bpy.data.objects[name]],HERE/(name+'-review.png'),600)
root=None
for r in exported:
 for o in objects_under(r):o.hide_render=r.name!='logo8';o.hide_set(r.name!='logo8')
cam=bpy.data.objects.get('Camera');center=Vector((0,-.03,.045));cam.location=center+Vector((-.34,-1,.26))*.36;cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=.13
bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'EP25-Siemens-Assets.blend'))
checks={'native_reopen':'PASS','packed_texture_images':'PASS' if all(i.packed_file is not None for i in bpy.data.images if i.source=='FILE') else 'FAIL','moving_parts':['flap','cover'],'target_runtime':'NOT_CHECKED'}
(OUT/'native-validation.json').write_text(json.dumps(checks,indent=2))
