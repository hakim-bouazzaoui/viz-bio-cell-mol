"""Save the enlarged envelope accepted by the user as a reusable master."""
from pathlib import Path
import bpy

project = Path(__file__).resolve().parents[1]
destination = project.parents[1] / 'assets/geometry_nodes/gn_lipid_envelope-0.1.0.blend'
source = project / 'blender/components/lipid-envelope-02/gn_lipid_envelope-0.1.0.blend'
if destination.exists():
    raise FileExistsError('The validated master already exists.')
bpy.ops.wm.open_mainfile(filepath=str(source))
scene = bpy.context.scene
assert not any(obj.type == 'FONT' for obj in scene.objects)
group = bpy.data.node_groups['GN_LIPID_ENVELOPE']
assert group.asset_data
assert len(bpy.data.collections['COLL_LIPID_VARIANTS'].objects) == 3
radius = next(socket for socket in group.interface.items_tree if socket.name == 'Radius')
assert abs(radius.default_value - 3.5) < 0.0001
for block in [scene, group, *bpy.data.collections, *bpy.data.objects]:
    if block == scene or block == group or 'review_status' in block:
        block['review_status'] = 'VALIDATED'
        block['review_date'] = '2026-09-20'
scene['validation_basis'] = 'User: mais c bien comme composanr de base je valide'
scene['validation_scope'] = 'Generic enlarged lipid envelope teaching component, closed and cutaway views.'
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath=str(destination))
bpy.ops.wm.open_mainfile(filepath=str(destination))
assert bpy.context.scene['review_status'] == 'VALIDATED'
assert bpy.data.node_groups['GN_LIPID_ENVELOPE'].asset_data
assert all(not library.filepath for library in bpy.data.libraries)
print('Validated master saved and reopened: ' + str(destination))
