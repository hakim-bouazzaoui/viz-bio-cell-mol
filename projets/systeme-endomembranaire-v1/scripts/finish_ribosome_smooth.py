"""Remove residual pinches from the smoothed teaching surfaces."""
import sys
from pathlib import Path
import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from refine_ribosome import OUT, export

for view in ('3d', '2d'):
    bpy.ops.wm.open_mainfile(filepath=str(OUT/f'ribosome-smooth-{view}-0.2.0.blend'))
    for obj in bpy.data.collections['COLL_MODEL_RIBOSOME_80S'].objects:
        bpy.context.view_layer.objects.active = obj
        obj.modifiers.clear()
        modifier = obj.modifiers.new('Remove pinched surface topology', 'REMESH')
        modifier.mode = 'VOXEL'
        modifier.voxel_size = .05
        modifier.use_smooth_shade = True
        bpy.ops.object.modifier_apply(modifier=modifier.name)
        modifier = obj.modifiers.new('Round residual corners', 'SMOOTH')
        modifier.factor = 1.0
        modifier.iterations = 30
        bpy.ops.object.modifier_apply(modifier=modifier.name)
        modifier = obj.modifiers.new('Continuous smooth silhouette', 'SUBSURF')
        modifier.levels = 2
        modifier.render_levels = 2
        for polygon in obj.data.polygons:
            polygon.use_smooth = True
    export(bpy.context.scene, f'ribosome-smooth-{view}')
