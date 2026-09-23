"""Render orthographic axis previews to select a textbook projection."""
from pathlib import Path
import bpy
from mathutils import Vector

PROJECT = Path(__file__).resolve().parents[1]
SOURCE = PROJECT/'blender/components/golgi-provided-01/golgi-provided-3d-0.1.0.blend'
OUT = PROJECT/'renders/components/golgi-provided-01/axis-previews'
OUT.mkdir(parents=True,exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=str(SOURCE))
scene = bpy.context.scene
collection = bpy.data.collections['COLL_GOLGI_PROVIDED_SOURCE']
points = [obj.matrix_world@Vector(p) for obj in collection.objects for p in obj.bound_box]
low = Vector([min(p[i] for p in points) for i in range(3)])
high = Vector([max(p[i] for p in points) for i in range(3)])
center = (low+high)/2
span = max(high-low)
scene.camera.data.ortho_scale = span*1.35
scene.render.resolution_x = 700
scene.render.resolution_y = 700
scene.render.resolution_percentage = 100
scene.cycles.samples = 12
scene.render.film_transparent = False
for name,direction in [('front',(0,-1,0)),('back',(0,1,0)),('right',(1,0,0)),
                       ('left',(-1,0,0)),('top',(0,0,1)),('bottom',(0,0,-1))]:
    scene.camera.location = center+Vector(direction)*span*3
    scene.camera.rotation_euler = (center-scene.camera.location).to_track_quat('-Z','Y').to_euler()
    scene.render.filepath = str(OUT/f'{name}.png')
    bpy.ops.render.render(write_still=True)
