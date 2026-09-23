"""Save the user-approved Sec61 teaching pair as library assets."""
from pathlib import Path
import bpy

project = Path(__file__).resolve().parents[1]
for view in ('2d', '3d'):
    target = project.parents[1]/f'assets/cell_components/translocon-{view}-0.1.0.blend'
    if target.exists():
        raise FileExistsError('Master already exists.')
    bpy.ops.wm.open_mainfile(filepath=str(project/f'blender/components/translocon-02/translocon-{view}-0.1.0.blend'))
    bpy.context.scene['review_status'] = 'VALIDATED'
    bpy.context.scene['validation_basis'] = 'User explicitly accepted the paired views: je valide, suivant.'
    bpy.context.scene['independent_scientific_review'] = 'Not performed.'
    bpy.ops.wm.save_as_mainfile(filepath=str(target), compress=True)
