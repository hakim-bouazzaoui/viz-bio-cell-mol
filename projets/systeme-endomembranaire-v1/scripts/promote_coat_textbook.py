"""Preserve the coat accepted by the user as a local master asset."""
from pathlib import Path
import bpy

PROJECT = Path(__file__).resolve().parents[1]
ROOT = PROJECT.parents[1]
source = PROJECT / 'blender/components/coat-textbook-01/coat-textbook-0.1.0.blend'
target = ROOT / 'assets/cell_components/coat-textbook-0.1.0.blend'
if target.exists():
    raise FileExistsError('Master already exists. Do not overwrite it.')
bpy.ops.wm.open_mainfile(filepath=str(source))
scene = bpy.context.scene
scene['review_status'] = 'VALIDATED'
scene['validation_basis'] = 'User accepted the displayed generic coat: ok, suivant.'
for obj in scene.objects:
    if obj.name.startswith('MODEL_COAT_'):
        obj['review_status'] = 'VALIDATED'
target.parent.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=str(target))
