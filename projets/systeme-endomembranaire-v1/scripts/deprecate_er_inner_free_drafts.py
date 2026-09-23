"""Mark superseded ER files as deprecated without changing their geometry."""
from pathlib import Path
import bpy

project = Path(__file__).resolve().parents[1]
root = project.parents[1]
targets = []
for view in ('2d','3d'):
    targets.extend([root/f'assets/cell_components/er-provided-{view}-0.1.1.blend',
        project/f'blender/components/er-provided-02/er-provided-{view}-0.1.1.blend'])
targets.append(project/'blender/components/er-conventional-section-01/er-conventional-section-2d-0.1.0.blend')
for target in targets:
    bpy.ops.wm.open_mainfile(filepath=str(target))
    scene = bpy.context.scene
    scene['review_status'] = 'DEPRECATED'
    scene['deprecation_reason'] = 'Inner cisterna must not be designated ribosome-free based only on nuclear proximity. Use MODEL_ER_PROVIDED 0.1.2 or conventional-section-02.'
    for collection in bpy.data.collections:
        if 'review_status' in collection:
            collection['review_status'] = 'DEPRECATED'
    bpy.ops.wm.save_as_mainfile(filepath=str(target),compress=True)
