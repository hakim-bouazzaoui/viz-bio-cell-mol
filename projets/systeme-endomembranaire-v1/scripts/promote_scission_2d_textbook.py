"""Preserve the accepted frontal post-scission view."""
from pathlib import Path
import bpy

project = Path(__file__).resolve().parents[1]
target = project.parents[1] / 'assets/cell_components/scission-2d-textbook-0.1.0.blend'
if target.exists():
    raise FileExistsError('Master already exists.')
bpy.ops.wm.open_mainfile(filepath=str(project / 'blender/components/scission-2d-textbook-01/scission-2d-textbook-0.1.0.blend'))
bpy.context.scene['review_status'] = 'VALIDATED'
bpy.context.scene['validation_basis'] = 'User accepted the displayed 2D version: ok next.'
bpy.ops.wm.save_as_mainfile(filepath=str(target))
