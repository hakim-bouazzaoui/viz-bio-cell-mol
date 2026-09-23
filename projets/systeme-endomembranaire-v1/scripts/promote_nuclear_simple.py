"""Preserve the user-approved simplified nuclear-envelope component."""
from pathlib import Path
import bpy

project = Path(__file__).resolve().parents[1]
for view in ('2d','3d'):
    target = project.parents[1]/f'assets/cell_components/nuclear-envelope-simple-{view}-0.1.0.blend'
    if target.exists():
        raise FileExistsError('Master already exists.')
    bpy.ops.wm.open_mainfile(filepath=str(project/f'blender/components/nuclear-envelope-03/nuclear-envelope-{view}-0.1.0.blend'))
    bpy.context.scene['review_status'] = 'VALIDATED'
    bpy.context.scene['validation_basis'] = 'User requested retention of the simple schema and a separate detailed variant.'
    bpy.context.scene['representation_level'] = 'Membrane surfaces; individual lipid leaflets are not shown.'
    bpy.ops.wm.save_as_mainfile(filepath=str(target),compress=True)
