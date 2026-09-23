"""Save all four user-approved ribosome views as editable library assets."""
from pathlib import Path
import json
import bpy

project = Path(__file__).resolve().parents[1]
library = project.parents[1] / 'assets/cell_components'
names = [f'ribosome-{kind}-{view}-0.2.0' for kind in ('smooth', 'molecular') for view in ('2d', '3d')]
for name in names:
    if (library / f'{name}.blend').exists():
        raise FileExistsError(f'Master already exists: {name}')
checks = []
for name in names:
    source = project / f'blender/components/ribosome-02/{name}.blend'
    bpy.ops.wm.open_mainfile(filepath=str(source))
    scene = bpy.context.scene
    scene['review_status'] = 'VALIDATED'
    scene['validation_basis'] = 'User explicitly requested storage of both smooth and molecular views in 2D and 3D.'
    scene['independent_scientific_review'] = 'Not performed.'
    if any(obj.type == 'FONT' for obj in scene.objects):
        raise ValueError('Production scene contains text.')
    target = library / f'{name}.blend'
    bpy.ops.wm.save_as_mainfile(filepath=str(target), compress=True)
    checks.append({'file': target.name, 'bytes': target.stat().st_size,
                   'objects': len(scene.objects), 'status': scene['review_status'],
                   'node_modifiers': sum(mod.type == 'NODES' for obj in scene.objects for mod in obj.modifiers)})
(project / 'renders/components/ribosome-02/library-checks.json').write_text(json.dumps(checks, indent=2)+'\n')
