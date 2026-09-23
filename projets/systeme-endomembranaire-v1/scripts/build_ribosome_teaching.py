"""Build paired teaching views from the human 80S structure 4UG0.

The surface is a smoothed MODEL derived from DATA. Subunits retain their
experimental relative positions. The tRNA and ions are not displayed.
"""
from pathlib import Path
import hashlib
import importlib
import json
import sys
import bpy
import numpy as np
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_er_lobes_tutorial import shaded_material
from build_nuclear_envelope_section import flat_material

PROJECT = Path(__file__).resolve().parents[1]
SOURCE = PROJECT.parents[1] / 'data/reference/pdb/4UG0.cif'
OUT = PROJECT / 'blender/components/ribosome-01'
RENDERS = PROJECT / 'renders/components/ribosome-01'


def load_atoms():
    mn = importlib.import_module('bl_ext.user_default.molecularnodes')
    if not hasattr(bpy.context.scene, 'MNSession'):
        mn.register()
    from biotite.structure.io import pdbx
    reader = importlib.import_module('bl_ext.user_default.molecularnodes.entities.molecule.reader')
    file = pdbx.CIFFile.read(str(SOURCE))
    atoms = pdbx.get_structure(file, model=1, extra_fields=['label_entity_id'])
    entities = atoms.label_entity_id.astype(int)
    large = np.isin(entities, np.arange(1, 47))
    small = (entities == 47) | np.isin(entities, np.arange(49, 82))
    # Entity 48 is tRNA. Entities 82 and 83 are ions.
    origin = atoms.coord[large | small].mean(axis=0)
    vertical = atoms.coord[large].mean(axis=0) - atoms.coord[small].mean(axis=0)
    vertical /= np.linalg.norm(vertical)
    centered = atoms.coord[large | small] - origin
    planar = centered - np.outer(centered @ vertical, vertical)
    _, _, axes = np.linalg.svd(planar, full_matrices=False)
    horizontal = axes[0]
    depth = np.cross(vertical, horizontal)
    atoms.coord = (atoms.coord-origin) @ np.stack([horizontal, depth, vertical]).T
    atoms = reader.ReaderBase.set_standard_annotations(atoms)
    return mn, atoms, large, small


def build():
    if OUT.exists() and any(OUT.glob('*.blend')):
        raise FileExistsError('Draft already exists.')
    OUT.mkdir(parents=True, exist_ok=True)
    RENDERS.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    mn, atoms, large, small = load_atoms()
    models = bpy.data.collections.new('COLL_MODEL_RIBOSOME_80S')
    scene.collection.children.link(models)
    sources = bpy.data.collections.new('COLL_DATA_4UG0_MOLECULAR_NODES')
    scene.collection.children.link(sources)
    checks = {}
    meshes = []
    palette = {'60S': ((96,61,132),(191,157,220)), '40S': ((148,83,51),(231,176,123))}
    for name, mask in [('60S',large), ('40S',small)]:
        selected = atoms[mask]
        molecule = mn.Molecule(selected)
        molecule.create_object(name='DATA_4UG0_'+name)
        material = shaded_material('MAT_RIBOSOME_'+name, *palette[name])
        molecule.add_style(mn.StyleSurface(quality=1, scale_radius=1.5, probe_size=3.0,
                                          relaxation_steps=15, separate_by='Group ID', group_id=0),
                           color=None, material=material)
        source = molecule.object
        for owner in list(source.users_collection):
            owner.objects.unlink(source)
        sources.objects.link(source)
        bpy.context.view_layer.update()
        evaluated = source.evaluated_get(bpy.context.evaluated_depsgraph_get())
        mesh = bpy.data.meshes.new_from_object(evaluated)
        obj = bpy.data.objects.new('MODEL_RIBOSOME_'+name, mesh)
        models.objects.link(obj)
        if not mesh.vertices:
            raise ValueError('Molecular surface is empty.')
        # A coarse surface removes atom-scale corrugation at teaching scale.
        remesh = obj.modifiers.new('Teaching surface resolution', 'REMESH')
        remesh.mode = 'VOXEL'
        remesh.voxel_size = .035
        remesh.use_smooth_shade = True
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.modifier_apply(modifier=remesh.name)
        smooth = obj.modifiers.new('Teaching surface smoothing', 'SMOOTH')
        smooth.factor = 1.0
        smooth.iterations = 8
        bpy.ops.object.modifier_apply(modifier=smooth.name)
        obj.data.materials.clear()
        obj.data.materials.append(material)
        obj['classification'] = 'MODEL derived from PDB 4UG0 through Molecular Nodes'
        obj['subunit'] = name
        obj['source_atom_count'] = len(selected)
        obj['simplification'] = 'Smoothed surface; not a solvent-accessible surface measurement.'
        checks[name] = {'atoms':len(selected),'entities':sorted(set(selected.label_entity_id.tolist())),
                        'vertices':len(obj.data.vertices),'faces':len(obj.data.polygons)}
        meshes.append(obj)
        print('BUILT', name, checks[name], flush=True)
    sources.hide_render = True
    sources.hide_viewport = True
    models.asset_mark()
    scene['asset_id'] = 'MODEL_RIBOSOME_GENERIC'
    scene['review_status'] = 'REVIEW_READY'
    scene['audience'] = 'First-year health-science students'
    scene['teaching_message'] = 'The human cytosolic ribosome contains distinct 60S and 40S subunits.'
    scene['source'] = 'https://www.rcsb.org/structure/4UG0'
    scene['source_sha256'] = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    scene['simplifications'] = 'Smoothed subunit envelopes. RNA and proteins share the subunit color. tRNA and ions omitted. This is not an active translation or ER-docking model.'
    camera = bpy.data.cameras.new('CAM_RIBOSOME')
    cam = bpy.data.objects.new('CAM_RIBOSOME', camera)
    scene.collection.objects.link(cam)
    scene.camera = cam
    camera.type = 'ORTHO'
    camera.ortho_scale = 4.2
    scene.render.engine = 'CYCLES'
    scene.cycles.samples = 32
    scene.cycles.use_denoising = True
    scene.render.resolution_x = 1500
    scene.render.resolution_y = 1500
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGBA'
    scene.view_settings.view_transform = 'Standard'
    scene.world = bpy.data.worlds.new('WORLD_WHITE')
    scene.world.use_nodes = True
    scene.world.node_tree.nodes['Background'].inputs['Color'].default_value = (1,1,1,1)
    for view, location in [('3d',(1,-8,1.0)),('2d',(0,-8,0))]:
        cam.location = location
        cam.rotation_euler = (-cam.location).to_track_quat('-Z','Y').to_euler()
        if view == '2d':
            for obj in meshes:
                name = obj['subunit']
                obj.data.materials[0] = flat_material('MAT_FLAT_'+name, (168,126,197) if name=='60S' else (222,159,105))
        scene['view_type'] = 'Flat orthographic projection of the same surface, not a section' if view=='2d' else 'Orthographic volume view'
        for transparent, suffix in [(False,'white'),(True,'transparent')]:
            scene.render.film_transparent = transparent
            scene.render.filepath = str(RENDERS/f'ribosome-{view}-{suffix}.png')
            bpy.ops.render.render(write_still=True)
        bpy.ops.wm.save_as_mainfile(filepath=str(OUT/f'ribosome-{view}-0.1.0.blend'), compress=True)
    checks['text_objects'] = sum(obj.type=='FONT' for obj in scene.objects)
    checks['source_sha256'] = scene['source_sha256']
    (RENDERS/'checks.json').write_text(json.dumps(checks,indent=2)+'\n')


if __name__ == '__main__':
    build()
