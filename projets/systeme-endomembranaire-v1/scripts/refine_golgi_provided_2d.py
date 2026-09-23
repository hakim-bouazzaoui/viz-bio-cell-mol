"""Render a flat textbook projection from the supplied 3D Golgi model."""
from pathlib import Path
from math import pi
import sys
import bpy
from mathutils import Vector

sys.path.insert(0,str(Path(__file__).resolve().parent))
from import_golgi_provided import OUT,RENDERS
from build_nuclear_envelope_section import flat_material
from import_er_provided import white_background

bpy.ops.wm.open_mainfile(filepath=str(OUT/'golgi-provided-3d-0.1.0.blend'))
scene = bpy.context.scene
collection = bpy.data.collections['COLL_GOLGI_PROVIDED_SOURCE']
body = bpy.data.objects['MODEL_SOURCE_GA']
vesicles = bpy.data.objects['MODEL_SOURCE_vesicles']
body.data.materials.clear()
body.data.materials.append(flat_material('MAT_GOLGI_2D',(62,143,154)))
vesicles.data.materials.clear()
vesicles.data.materials.append(flat_material('MAT_GOLGI_VESICLES_2D',(112,176,177)))
points = [obj.matrix_world@Vector(p) for obj in collection.objects for p in obj.bound_box]
low = Vector([min(p[i] for p in points) for i in range(3)])
high = Vector([max(p[i] for p in points) for i in range(3)])
center = (low+high)/2
span = max(high-low)
scene.camera.location = center+Vector((0,0,1))*span*3
scene.camera.rotation_euler = (0,0,pi/2)
scene.camera.data.ortho_scale = span*1.35
scene.render.resolution_x = 1800
scene.render.resolution_y = 1500
scene.render.resolution_percentage = 100
scene.render.film_transparent = True
scene.render.filepath = str(RENDERS/'golgi-provided-2d-transparent.png')
scene['view_type'] = 'Flat orthographic projection of the supplied 3D geometry, rotated for a conventional horizontal textbook layout. Not a literal histological section.'
scene['review_status'] = 'REVIEW_READY'
bpy.ops.render.render(write_still=True)
white_background(scene,RENDERS/'golgi-provided-2d-transparent.png',RENDERS/'golgi-provided-2d-white.png')
bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'golgi-provided-2d-0.1.0.blend'),compress=True)
