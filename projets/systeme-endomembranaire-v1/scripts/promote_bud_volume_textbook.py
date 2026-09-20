"""Preserve the volume bud accepted by the user."""
from pathlib import Path
import bpy

project = Path(__file__).resolve().parents[1]
target = project.parents[1] / 'assets/cell_components/bud-volume-textbook-0.1.0.blend'
if target.exists():
    raise FileExistsError('Master already exists.')
bpy.ops.wm.open_mainfile(filepath=str(project / 'blender/components/bud-volume-textbook-01/bud-textbook-0.1.0.blend'))
bpy.context.scene['review_status'] = 'VALIDATED'
bpy.context.scene['validation_basis'] = 'User accepted the displayed volume version: bien. next.'
bpy.ops.wm.save_as_mainfile(filepath=str(target))
