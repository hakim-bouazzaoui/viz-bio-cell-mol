"""Save accepted post-fusion views as compressed Blender master assets."""
from pathlib import Path
import bpy

project = Path(__file__).resolve().parents[1]
for view in ('2d','3d'):
    target = project.parents[1] / ('assets/cell_components/post-fusion-'+view+'-0.1.0.blend')
    if target.exists():
        raise FileExistsError('Master already exists.')
    source = project / ('blender/components/post-fusion-textbook-01/post-fusion-'+view+'-0.1.0.blend')
    bpy.ops.wm.open_mainfile(filepath=str(source))
    bpy.context.scene['review_status'] = 'VALIDATED'
    bpy.context.scene['validation_basis'] = 'User accepted paired views: ok continue.'
    bpy.ops.wm.save_as_mainfile(filepath=str(target), compress=True)
