"""Expose the depth of the Golgi cutaway without altering its geometry."""
from pathlib import Path
import sys
import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_golgi_teaching import OUT, RENDERS
from import_er_provided import white_background

bpy.ops.wm.open_mainfile(filepath=str(OUT/'golgi-3d-0.1.0.blend'))
scene = bpy.context.scene
scene.camera.location = (7,-12,7)
scene.camera.rotation_euler = (Vector((0,.3,-.05))-scene.camera.location).to_track_quat('-Z','Y').to_euler()
scene.camera.data.ortho_scale = 8.2
scene.render.filepath = str(RENDERS/'golgi-3d-transparent.png')
bpy.ops.render.render(write_still=True)
white_background(scene,RENDERS/'golgi-3d-transparent.png',RENDERS/'golgi-3d-white.png')
bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'golgi-3d-0.1.0.blend'),compress=True)
