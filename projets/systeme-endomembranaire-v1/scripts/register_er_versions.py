"""Register three approved teaching views and one untouched source reference."""
from pathlib import Path
import bpy

project = Path(__file__).resolve().parents[1]
assets = project.parents[1]/'assets/cell_components'
for view in ('2d','3d'):
    path = assets/f'er-provided-{view}-0.1.2.blend'
    bpy.ops.wm.open_mainfile(filepath=str(path))
    bpy.context.scene['review_status'] = 'VALIDATED'
    bpy.context.scene['validation_basis'] = 'User accepted corrected versions and requested storage: ok enregistre ces differentes versions.'
    bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True)
target = assets/'er-conventional-section-2d-0.1.0.blend'
if target.exists():
    raise FileExistsError('Section master already exists.')
bpy.ops.wm.open_mainfile(filepath=str(project/'blender/components/er-conventional-section-02/er-conventional-section-2d-0.1.0.blend'))
bpy.context.scene['review_status'] = 'VALIDATED'
bpy.context.scene['validation_basis'] = 'User accepted the conventional section and requested storage.'
bpy.ops.wm.save_as_mainfile(filepath=str(target),compress=True)
# The fourth file is retained as a source reference, not a teaching master.
target = assets/'er-source-reference-0.1.0.blend'
if target.exists():
    raise FileExistsError('Source reference already exists.')
bpy.ops.wm.open_mainfile(filepath=str(project/'blender/components/er-provided-01/er-original-import.blend'))
bpy.context.scene['review_status'] = 'SOURCE_REFERENCE'
bpy.context.scene['publication_status'] = 'LOCAL_ONLY_PENDING_LICENSE'
bpy.ops.wm.save_as_mainfile(filepath=str(target),compress=True)
