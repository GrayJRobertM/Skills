"""Figura orgánica editable, geometría real. Ejecutar con Blender --background --python."""
import bpy,math,sys,json
from pathlib import Path
from mathutils import Vector
args=sys.argv[sys.argv.index('--')+1:]
output=Path(args[0]);output.mkdir(parents=True,exist_ok=False)
width_mm=24.0
height_mm=32.0
lobes=5
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=1)
obj=bpy.context.object;obj.name='Figura_organica_parametrica'
for vertex in obj.data.vertices:
 x,y,z=vertex.co
 theta=math.atan2(y,x)
 radius=(width_mm/2)*(1+0.10*math.cos(lobes*theta)*(1-z*z))
 vertex.co=(x*radius,y*radius,(z+1)*height_mm/2)
obj['width_nominal_mm']=width_mm;obj['height_mm']=height_mm;obj['lobes']=lobes
for polygon in obj.data.polygons:polygon.use_smooth=True
mat=bpy.data.materials.new('Azul');mat.diffuse_color=(0.07,0.37,0.58,1);obj.data.materials.append(mat)
bpy.context.scene.unit_settings.system='METRIC';bpy.context.scene.unit_settings.scale_length=0.001
bpy.ops.wm.stl_export(filepath=str(output/'figura.stl'),export_selected_objects=True,apply_modifiers=True)
bpy.ops.wm.obj_export(filepath=str(output/'figura.obj'),export_selected_objects=True)
scene=bpy.context.scene;scene.render.engine='CYCLES';scene.cycles.device='CPU';scene.cycles.samples=12
scene.cycles.use_denoising=False
scene.render.resolution_x=700;scene.render.resolution_y=700;scene.render.resolution_percentage=100
scene.world.color=(0.7,0.7,0.7)
bpy.ops.object.camera_add(location=(60,-70,55));camera=bpy.context.object
camera.rotation_euler=(Vector((0,0,height_mm/2))-camera.location).to_track_quat('-Z','Y').to_euler()
camera.data.type='ORTHO';camera.data.ortho_scale=48;scene.camera=camera
for location,power,size in [((25,-30,65),90000,40),((-40,0,40),50000,35)]:
 bpy.ops.object.light_add(type='AREA',location=location)
 light=bpy.context.object;light.data.energy=power;light.data.shape='DISK';light.data.size=size
 light.rotation_euler=(Vector((0,0,height_mm/2))-light.location).to_track_quat('-Z','Y').to_euler()
scene.render.image_settings.file_format='PNG';scene.render.filepath=str(output/'figura.png')
bpy.ops.wm.save_as_mainfile(filepath=str(output/'figura.blend'))
bpy.ops.render.render(write_still=True)
(output/'parameters.json').write_text(json.dumps({'width_nominal_mm':width_mm,'height_mm':height_mm,'lobes':lobes,'render':'Cycles CPU real geometry'},indent=2))
