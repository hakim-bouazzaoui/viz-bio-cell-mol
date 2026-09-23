"""Composite existing ER renders over white without rendering geometry again."""
from pathlib import Path
import sys
import bpy
sys.path.insert(0, str(Path(__file__).resolve().parent))
from import_er_provided import RENDERS, white_background

scene = bpy.context.scene
scene.render.image_settings.file_format = 'PNG'
scene.render.image_settings.color_mode = 'RGBA'
scene.view_settings.view_transform = 'Standard'
for view in ('2d','3d'):
    white_background(scene, RENDERS/f'er-provided-{view}-transparent.png',
                     RENDERS/f'er-provided-{view}-white.png')
