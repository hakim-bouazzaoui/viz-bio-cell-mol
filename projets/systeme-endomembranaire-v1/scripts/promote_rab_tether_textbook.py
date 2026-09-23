"""Save the user-approved Rab-effector views as compressed master assets."""
from pathlib import Path
import bpy

project = Path(__file__).resolve().parents[1]
targets = [project.parents[1] / f'assets/cell_components/rab-tether-{view}-0.1.0.blend' for view in ('2d', '3d')]
if any(target.exists() for target in targets):
    raise FileExistsError('A master already exists. Do not overwrite it.')
for view, target in zip(('2d', '3d'), targets):
    source = project / f'blender/components/rab-tether-textbook-02/rab-tether-{view}-0.1.0.blend'
    bpy.ops.wm.open_mainfile(filepath=str(source))
    scene = bpy.context.scene
    assert not any(obj.type == 'FONT' for obj in scene.objects)
    scene['review_status'] = 'VALIDATED'
    scene['validation_basis'] = 'User accepted both views: j valide.'
    scene['validation_date'] = '2026-09-20'
    collection = bpy.data.collections['COLL_RAB_EFFECTOR_GENERIC']
    collection['review_status'] = 'VALIDATED'
    bpy.ops.wm.save_as_mainfile(filepath=str(target), compress=True)
