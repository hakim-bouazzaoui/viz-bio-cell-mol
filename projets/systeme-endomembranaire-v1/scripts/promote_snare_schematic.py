"""Save the user-approved schematic SNARE views as master assets."""
from pathlib import Path
import bpy

project = Path(__file__).resolve().parents[1]
targets = [project.parents[1]/f'assets/cell_components/snare-schematic-{view}-0.1.0.blend' for view in ('2d','3d')]
if any(target.exists() for target in targets):
    raise FileExistsError('A master already exists. Do not overwrite it.')
for view,target in zip(('2d','3d'),targets):
    source = project/f'blender/components/snare-schematic-01/snare-schematic-{view}-0.1.0.blend'
    bpy.ops.wm.open_mainfile(filepath=str(source))
    scene = bpy.context.scene
    scene['review_status'] = 'VALIDATED'
    scene['validation_basis'] = 'User accepted both schematic views: ok je valide ca. suivant.'
    scene['validation_date'] = '2026-09-21'
    for name in ('COLL_SNARE_SEPARATE','COLL_SNARE_PAIRED'):
        bpy.data.collections[name]['review_status'] = 'VALIDATED'
    bpy.ops.wm.save_as_mainfile(filepath=str(target),compress=True)
