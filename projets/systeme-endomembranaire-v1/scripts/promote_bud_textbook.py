"""Preserve the section bud explicitly accepted by the user."""
from pathlib import Path
import bpy

project = Path(__file__).resolve().parents[1]
target = project.parents[1] / 'assets/cell_components/bud-section-textbook-0.1.0.blend'
if target.exists():
    raise FileExistsError('Master already exists.')
bpy.ops.wm.open_mainfile(filepath=str(project / 'blender/components/bud-textbook-01/bud-textbook-0.1.0.blend'))
bpy.context.scene['review_status'] = 'VALIDATED'
bpy.context.scene['validation_basis'] = 'User explicitly said: ok, je valide.'
bpy.ops.wm.save_as_mainfile(filepath=str(target))
