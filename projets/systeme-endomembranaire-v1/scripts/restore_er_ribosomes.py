"""Restore the original ribosome distribution after scientific review.

Preserve previous files as archives. Replace active catalog references.
Original version 0.1.0 renders remain valid because geometry is restored.
"""
from pathlib import Path
import shutil
import bpy

project = Path(__file__).resolve().parents[1]
root = project.parents[1]
out = project/'blender/components/er-provided-03'
renders = project/'renders/components/er-provided-03'
targets = [root/f'assets/cell_components/er-provided-{view}-0.1.2.blend' for view in ('2d','3d')]
if out.exists() or renders.exists() or any(path.exists() for path in targets):
    raise FileExistsError('Corrected version already exists.')
out.mkdir(parents=True)
renders.mkdir(parents=True)
for view,target in zip(('2d','3d'),targets):
    source = project/f'blender/components/er-provided-01/er-provided-{view}-0.1.0.blend'
    bpy.ops.wm.open_mainfile(filepath=str(source))
    scene = bpy.context.scene
    scene['review_status'] = 'REVIEW_READY'
    scene['scientific_correction'] = 'Restore inner-cisterna ribosomes. Nuclear proximity is not an ER exit-site criterion.'
    scene['source_review'] = 'NCBI Bookshelf NBK26841, NBK9838 and NBK26932, reviewed 2026-09-21.'
    scene['supersedes'] = 'Version 0.1.1: incorrect ribosome-free inner cisterna.'
    scene['publication_status'] = 'LOCAL_ONLY_PENDING_LICENSE'
    bpy.ops.wm.save_as_mainfile(filepath=str(out/f'er-provided-{view}-0.1.2.blend'),compress=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(target),compress=True)
    for suffix in ('white','transparent'):
        name = f'er-provided-{view}-{suffix}.png'
        shutil.copy2(project/'renders/components/er-provided-01'/name,renders/name)
