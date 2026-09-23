"""Build paired SNARE teaching views with a data-derived four-helix core.

The rigid core comes from 1SFC. Membranes, linkers and anchors are models.
The assembled scene is not an experimental trans-SNARE intermediate.
"""
from pathlib import Path
from math import sin, cos, pi, sqrt
import hashlib
import importlib
import json
import sys
import bpy
import bmesh
import numpy as np
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_rab_tether_textbook import color_material, tube

PROJECT = Path(__file__).resolve().parents[1]
ROOT = PROJECT.parents[1]
OUT = PROJECT / 'blender/components/snare-textbook-03'
RENDERS = PROJECT / 'renders/components/snare-textbook-03'
SOURCE = ROOT / 'data/reference/pdb/1SFC.pdb'
SCALE = 0.026


def load_structure():
    expected = 'e85e8ca8bfd30415355c63a9707fef7ae0a7a8c7cc85d95abbd6a08a65e653f2'
    if hashlib.sha256(SOURCE.read_bytes()).hexdigest() != expected:
        raise ValueError('PDB checksum differs from the reviewed reference.')
    mn = importlib.import_module('bl_ext.user_default.molecularnodes')
    from biotite.structure.io import pdb
    reader = importlib.import_module('bl_ext.user_default.molecularnodes.entities.molecule.reader')
    pdb_module = importlib.import_module('bl_ext.user_default.molecularnodes.entities.molecule.pdb')
    pdb_file = pdb.PDBFile.read(str(SOURCE))
    array = pdb.get_structure(pdb_file, model=1, include_bonds=False)
    array.set_annotation('sec_struct', pdb_module._get_sec_struct(pdb_file, array))
    array = reader.ReaderBase.set_standard_annotations(array)
    array = array[np.isin(array.chain_id, list('ABCD')) & ~array.hetero]
    ca = array[array.atom_name == 'CA']
    starts, ends = [], []
    for chain in 'ABCD':
        coordinates = ca.coord[ca.chain_id == chain]
        starts.append(coordinates[:5].mean(axis=0))
        ends.append(coordinates[-5:].mean(axis=0))
    axis = np.mean(ends,axis=0) - np.mean(starts,axis=0)
    axis /= np.linalg.norm(axis)
    transverse = np.cross(axis, np.array([0.,0.,1.]))
    transverse /= np.linalg.norm(transverse)
    vertical = np.cross(axis, transverse)
    basis = np.stack([axis, transverse, vertical])
    # One rigid transform preserves all relative atomic positions.
    coordinates = (array.coord - ca.coord.mean(axis=0)) @ basis.T
    angle = 0.7
    rotation = np.array([[1,0,0],[0,cos(angle),-sin(angle)],[0,sin(angle),cos(angle)]])
    array.coord = coordinates @ rotation.T
    return mn, array


def core(collection, mn, array, materials):
    endpoints = {}
    translation = Vector((-.45,-.20,-1.08))
    for chain in 'ABCD':
        selected = array[array.chain_id == chain]
        molecule = mn.Molecule(selected)
        molecule.create_object(name='DATA_SNARE_1SFC_CHAIN_'+chain)
        molecule.add_style(mn.StyleCartoon(quality=3, peptide_width=2.0, peptide_thickness=0.7, peptide_loop_radius=0.45), color=None, material=materials[chain])
        obj = molecule.object
        obj.scale = (SCALE/0.01,)*3
        obj.location = translation
        for owner in list(obj.users_collection):
            owner.objects.unlink(obj)
        collection.objects.link(obj)
        obj['classification'] = 'DATA'
        obj['source'] = 'PDB 1SFC, chain '+chain
        obj['transform'] = 'Rigid rotation and uniform display scale only.'
        ca = selected.coord[selected.atom_name == 'CA']
        endpoints[chain] = [Vector(point*SCALE)+translation for point in (ca[0],ca[-1])]
    return endpoints


def transmembrane_helix(collection, name, start, end, mat):
    direction = (end-start).normalized()
    side = Vector((0,1,0))
    across = direction.cross(side).normalized()
    coordinates = []
    for index in range(121):
        t = index/120
        envelope = min(1,t*12,(1-t)*12)
        point = start.lerp(end,t) + .045*envelope*(side*cos(t*6*pi)+across*sin(t*6*pi))
        coordinates.append(point)
    curve = bpy.data.curves.new(name,'CURVE')
    curve.dimensions = '3D'
    curve.bevel_depth = .035
    curve.bevel_resolution = 3
    spline = curve.splines.new('POLY')
    spline.points.add(len(coordinates)-1)
    for point, coordinate in zip(spline.points,coordinates):
        point.co = (*coordinate,1)
    obj = bpy.data.objects.new(name,curve)
    collection.objects.link(obj)
    curve.materials.append(mat)
    obj['classification'] = 'MODEL'
    obj['meaning'] = 'Schematic hydrophobic membrane-spanning segment; not in 1SFC.'


def local_cutaway(collection, predicate):
    """Remove complete lipid heads and tails in a local display window."""
    removed = 0
    for obj in collection.objects:
        if obj.type == 'MESH' and 'HEAD' in obj.name:
            mesh = bmesh.new()
            mesh.from_mesh(obj.data)
            for vertex in mesh.verts:
                vertex.tag = False
            selected = []
            for seed in mesh.verts:
                if seed.tag:
                    continue
                seed.tag = True
                pending, component = [seed], []
                while pending:
                    vertex = pending.pop()
                    component.append(vertex)
                    for edge in vertex.link_edges:
                        neighbor = edge.other_vert(vertex)
                        if not neighbor.tag:
                            neighbor.tag = True
                            pending.append(neighbor)
                center = sum((v.co for v in component),Vector())/len(component)
                if predicate(obj.matrix_world @ center):
                    selected.extend(component)
                    removed += 1
            bmesh.ops.delete(mesh,geom=selected,context='VERTS')
            mesh.to_mesh(obj.data)
            mesh.free()
        elif obj.type == 'CURVE' and 'TAIL' in obj.name:
            for spline in list(obj.data.splines):
                center = sum((Vector(p.co[:3]) for p in spline.points),Vector())/len(spline.points)
                if predicate(obj.matrix_world @ center):
                    obj.data.splines.remove(spline)
    return removed


def build(view, mn, array):
    source = ROOT / f'assets/cell_components/rab-tether-{view}-0.1.0.blend'
    bpy.ops.wm.open_mainfile(filepath=str(source))
    scene = bpy.context.scene
    # Hide prior machinery in this copy. Preserve the accepted master.
    bpy.data.collections['COLL_RAB_EFFECTOR_GENERIC'].hide_render = True
    bpy.data.collections['COLL_RAB_EFFECTOR_GENERIC'].hide_viewport = True
    bpy.data.objects['MODEL_CARGO_SOLUBLE_TEXTBOOK'].hide_render = True
    data = bpy.data.collections.new('COLL_DATA_SNARE_CORE')
    models = bpy.data.collections.new('COLL_MODEL_SNARE_LINKERS_ANCHORS')
    scene.collection.children.link(data)
    scene.collection.children.link(models)
    blue = color_material('MAT_V_SNARE_BLUE',(26,86,127),(85,160,206))
    red = color_material('MAT_T_SNARE_CORAL',(138,54,47),(214,108,92))
    rose = color_material('MAT_SNAP25_ROSE',(149,73,88),(225,153,168))
    green = color_material('MAT_TM_HYDROPHOBIC_GREEN',(0,119,63),(15,182,86))
    ends = core(data,mn,array,{'A':blue,'B':red,'C':rose,'D':rose})
    flat = view == '2d'
    radius, center = (1.61,1.15) if flat else (1.56,1.05)
    x, y = 1.12,-.20
    normal = Vector((x,y,-sqrt(radius*radius-x*x-y*y))).normalized()
    vesicle_cyt = Vector((0,0,center))+radius*normal
    vesicle_lumen = vesicle_cyt-normal*(.38 if flat else .25)
    target_cyt = Vector((1.4,-.20,-1.61 if flat else -1.81))
    target_lumen = target_cyt-Vector((0,0,.38))
    tube(models,'MODEL_V_SNARE_C_TERMINAL_LINKER',[ends['A'][1],(1.30,-.20,-.60),vesicle_cyt],.036,blue)
    tube(models,'MODEL_SYNTAXIN_C_TERMINAL_LINKER',[ends['B'][1],(1.38,-.20,-1.35),target_cyt],.036,red)
    transmembrane_helix(models,'MODEL_V_SNARE_TM',vesicle_cyt,vesicle_lumen,green)
    transmembrane_helix(models,'MODEL_SYNTAXIN_TM',target_cyt,target_lumen,green)
    bpy.context.view_layer.update()
    middle = (vesicle_cyt+vesicle_lumen)*.5
    tangent = Vector((-normal.z,0,normal.x)).normalized()
    vesicle_window = lambda p: abs((p-middle).dot(tangent)) < .19 and abs(p.z-middle.z) < .44 and p.y < .08 and p.y > -.8
    target_window = lambda p: abs(p.x-target_cyt.x) < .20 and p.y < -.02
    vesicle_collection = bpy.data.collections['COLL_VESICLE_2D' if flat else 'COLL_VESICLE_TEXTBOOK']
    target_collection = bpy.data.collections['COLL_DONOR_2D' if flat else 'COLL_DONOR_RESEALED']
    scene['cutaway_heads_removed'] = 0
    if not flat:
        scene['cutaway_heads_removed'] = local_cutaway(vesicle_collection,vesicle_window)+local_cutaway(target_collection,target_window)
    scene['anchor_cutaways'] = 'Local display windows expose the green spans. They are not pores.'
    # SNAP-25 contributes two helices from one chain. Its missing loop is a model.
    loop_z = target_cyt.z+.19
    tube(models,'MODEL_SNAP25_INTERHELICAL_LOOP',[ends['C'][1],(.90,-.35,loop_z),(-.65,-.35,loop_z),(-2.0,-.25,-1.40),ends['D'][0]],.024,rose)
    for side in (-1,1):
        tube(models,'MODEL_SNAP25_LIPID_ANCHOR_'+str(side),[(-.65,-.35,loop_z),(-.65+side*.045,-.35,target_cyt.z),(-.65+side*.055,-.35,target_cyt.z-.10)],.018,green)
    data.asset_mark()
    models.asset_mark()
    scene.name = 'SEM_SNARE_PAIR_'+view.upper()
    scene['asset_id'] = 'MODEL_SNARE_PAIR_GENERIC'
    scene['review_status'] = 'REVIEW_READY'
    scene['teaching_message'] = 'SNARE pairing links separate membranes before fusion.'
    scene['classification'] = 'DATA core in MODEL context; not a measured trans intermediate.'
    scene['source'] = 'https://www.rcsb.org/structure/1SFC'
    scene['simplification'] = 'Neuronal example. Rigid core from 1SFC; membrane positions and missing linkers are schematic. Regulatory domains and machinery omitted.'
    scene['source_sha256'] = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    target = Vector((0,0,-.72))
    scene.camera.location = (0,-14,-.72) if flat else (1.1,-15,.95)
    scene.camera.rotation_euler = (target-scene.camera.location).to_track_quat('-Z','Y').to_euler()
    scene.camera.data.ortho_scale = 6.4
    scene.render.resolution_x = 1800
    scene.render.resolution_y = 1100
    scene.camera.data.dof.use_dof = False
    assert len(data.objects) == 4
    assert not any(obj.type == 'FONT' for obj in scene.objects)
    for transparent,suffix in [(False,'white'),(True,'transparent')]:
        scene.render.film_transparent = transparent
        scene.render.filepath = str(RENDERS/f'snare-{view}-{suffix}.png')
        bpy.ops.render.render(write_still=True)
    scene.render.film_transparent = False
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT/f'snare-{view}-0.1.0.blend'),compress=True)
    return {'view':view,'data_chains':list('ABCD'),'transmembrane_segments':2,'text_objects':0}


if __name__ == '__main__':
    if OUT.exists() or RENDERS.exists():
        raise FileExistsError('Output already exists.')
    mn, array = load_structure()
    OUT.mkdir(parents=True)
    RENDERS.mkdir(parents=True)
    reports = [build(view,mn,array) for view in ('2d','3d')]
    (RENDERS/'checks.json').write_text(json.dumps(reports,indent=2)+'\n')
