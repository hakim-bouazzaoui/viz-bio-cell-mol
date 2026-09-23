"""Build an AQP1 teaching view with Molecular Nodes in the MCP session.

Use one experimental subunit to show membrane-spanning helices. The native
tetramer and unresolved residues are omitted. The membrane is a teaching model.
"""
import sys
import json
import hashlib
import importlib
from pathlib import Path
from math import pi
import bpy
import numpy as np
from mathutils import Vector

PROJECT = Path(__file__).resolve().parents[1]
ROOT = PROJECT.parents[1]
sys.path.insert(0, str(PROJECT / 'scripts'))
from build_phospholipid_bilayer import material
from build_biological_bilayer import configure_scene, add_studio

OUT = PROJECT / 'blender/components/aqp1-teaching-02'
RENDERS = PROJECT / 'renders/components/aqp1-teaching-02'


def main():
    if OUT.exists() or RENDERS.exists():
        raise FileExistsError('Output directory already exists.')
    OUT.mkdir(parents=True)
    RENDERS.mkdir(parents=True)
    source = Path('/private/tmp/aqp1-opm-1fqy.pdb')
    lines = source.read_text().splitlines()
    selected = []
    seen = set()
    for line in lines:
        if line.startswith(('HEADER', 'TITLE', 'HELIX', 'SHEET')) and line not in seen:
            selected.append(line)
            seen.add(line)
        elif line.startswith('ATOM') and line[21] == 'A':
            selected.append(line)
    selected.append('END')
    selection_file = RENDERS / '1fqy-opm-chain-A.pdb'
    selection_file.write_text('\n'.join(selected) + '\n')
    scene = configure_scene()
    scene.name = 'SEM_AQP1_TEACHING'
    scene['asset_id'] = 'DATA_AQP1_1FQY'
    scene['review_status'] = 'REVIEW_READY'
    scene['pedagogical_objective'] = 'Recognize membrane-spanning helices and connecting loops in one real multipass protein.'
    scene['limitations'] = 'One subunit of a native tetramer; unresolved regions omitted. Membrane is schematic and cut away for visibility.'
    mn = importlib.import_module('bl_ext.user_default.molecularnodes')
    from biotite.structure.io import pdb
    reader_module = importlib.import_module('bl_ext.user_default.molecularnodes.entities.molecule.reader')
    pdb_module = importlib.import_module('bl_ext.user_default.molecularnodes.entities.molecule.pdb')
    pdb_file = pdb.PDBFile.read(str(selection_file))
    array = pdb.get_structure(pdb_file, model=1, include_bonds=False)
    array.set_annotation('sec_struct', pdb_module._get_sec_struct(pdb_file, array))
    array = reader_module.ReaderBase.set_standard_annotations(array)
    molecule = mn.Molecule(array)
    molecule.create_object(name='DATA_AQP1_1FQY_CHAIN_A')
    obj = molecule.object
    protein_material = material('MAT_AQP1_TEACHING', '#386888', 0.48)
    molecule.add_style(mn.StyleCartoon(quality=3, peptide_width=2.0, peptide_thickness=0.65, peptide_loop_radius=0.4), color=None, material=protein_material)
    # Molecular Nodes uses 0.01 Blender units per angstrom. Scale uniformly.
    obj.scale = (5, 5, 5)
    coordinates = np.array([vertex.co[:] for vertex in obj.data.vertices])
    center = (coordinates.min(axis=0) + coordinates.max(axis=0)) / 2
    obj.location = (-center[0] * 5, -center[1] * 5, 0)
    obj['classification'] = 'DATA'
    obj['pdb_id'] = '1FQY'
    obj['chain'] = 'A'
    obj['orientation_source'] = 'OPM 1fqy.pdb; bilayer core boundaries at z +/-14.2 angstroms.'
    obj['review_status'] = 'REVIEW_READY'
    obj.asset_mark()
    obj.asset_data.description = 'AQP1 chain A, PDB 1FQY, OPM orientation. Molecular Nodes cartoon. Native tetramer omitted.'
    context = bpy.data.collections.new('COLL_MEMBRANE_TEACHING_CONTEXT')
    scene.collection.children.link(context)
    master = ROOT / 'assets/geometry_nodes/gn_phospholipid_bilayer_biological-0.1.0.blend'
    with bpy.data.libraries.load(str(master), link=False) as (source_data, target):
        target.collections = ['COLL_LIPID_VARIANTS']
    lipids = list(target.collections[0].objects)
    # A narrow section leaves the protein visible. The gap is a display cutaway.
    half_width = (coordinates[:, 0].max() - coordinates[:, 0].min()) * 2.5
    for side in (-1, 1):
        for column in range(8):
            for leaflet in (-1, 1):
                lipid = bpy.data.objects.new('MODEL_CONTEXT_LIPID', lipids[column % 3].data)
                context.objects.link(lipid)
                lipid.location = (side * (half_width + 0.32 + column * 0.34), 0.25, leaflet * 0.90)
                lipid.rotation_euler = (pi if leaflet == -1 else 0, 0, column * 1.7)
                lipid['classification'] = 'MODEL'
    studio = bpy.data.collections.new('COLL_AQP1_STUDIO')
    scene.collection.children.link(studio)
    camera = add_studio(scene, studio)
    camera.location = (0, -12, 0.65)
    camera.rotation_euler = (Vector((0, 0, 0)) - camera.location).to_track_quat('-Z', 'Y').to_euler()
    scene.render.resolution_x = 2000
    scene.render.resolution_y = 1200
    for isolated in (False, True):
        context.hide_render = isolated
        camera.data.ortho_scale = 6.0 if isolated else 8.4
        scene.render.filepath = str(RENDERS / ('protein.png' if isolated else 'teaching-section.png'))
        bpy.ops.render.render(write_still=True)
    context.hide_render = False
    camera.data.ortho_scale = 8.4
    world_nodes = scene.world.node_tree.nodes
    world_links = scene.world.node_tree.links
    output = next(node for node in world_nodes if node.type == 'OUTPUT_WORLD')
    illumination = output.inputs['Surface'].links[0].from_socket
    background = world_nodes.new('ShaderNodeBackground')
    background.inputs['Color'].default_value = (0.93, 0.93, 0.91, 1)
    background.inputs['Strength'].default_value = 1
    ray = world_nodes.new('ShaderNodeLightPath')
    mix = world_nodes.new('ShaderNodeMixShader')
    world_links.new(ray.outputs['Is Camera Ray'], mix.inputs[0])
    world_links.new(illumination, mix.inputs[1])
    world_links.new(background.outputs[0], mix.inputs[2])
    world_links.new(mix.outputs[0], output.inputs['Surface'])
    scene.render.film_transparent = False
    scene.render.filepath = str(RENDERS / 'teaching-light.png')
    bpy.ops.render.render(write_still=True)
    scene.render.film_transparent = True
    assert not any(o.type == 'FONT' for o in scene.objects)
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT / 'data_aqp1_1fqy-0.1.0.blend'))
    report = {'asset_id':'DATA_AQP1_1FQY','pdb':'1FQY','chain':'A','atoms':len(obj.data.vertices),'method':'Molecular Nodes StyleCartoon via Blender MCP','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'angstrom_to_blender':0.05,'core_half_thickness_angstrom':14.2,'review_status':'REVIEW_READY','text_objects':0}
    (RENDERS / 'build-report.json').write_text(json.dumps(report, indent=2))
    return report


if __name__ == '__main__':
    result = main()
