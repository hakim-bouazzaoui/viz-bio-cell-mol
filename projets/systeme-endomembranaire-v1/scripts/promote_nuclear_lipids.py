"""Save the user-approved detailed nuclear-envelope pair as library assets."""
from pathlib import Path
import bpy

project = Path(__file__).resolve().parents[1]
for view in ('2d', '3d'):
    target = project.parents[1] / f'assets/cell_components/nuclear-envelope-lipids-{view}-0.1.0.blend'
    if target.exists():
        raise FileExistsError('Master already exists.')
    source = project / f'blender/components/nuclear-envelope-lipids-01/nuclear-lipids-{view}-0.1.0.blend'
    bpy.ops.wm.open_mainfile(filepath=str(source))
    bpy.context.scene['review_status'] = 'VALIDATED'
    bpy.context.scene['validation_basis'] = 'User approved the pair and requested storage of all four nuclear-envelope views.'
    bpy.context.scene['independent_scientific_review'] = 'Not performed.'
    bpy.ops.wm.save_as_mainfile(filepath=str(target), compress=True)
