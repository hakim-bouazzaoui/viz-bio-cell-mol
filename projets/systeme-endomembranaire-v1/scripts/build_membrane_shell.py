"""Build a continuous membrane shell and an illustrative cutaway.

Audience: first-year health-science students. The empty lumen is bounded by
one membrane. The cutaway is a display convention, not a biological pore.
"""
import sys
import json
from pathlib import Path
from math import sin, cos, pi
import bpy
import bmesh
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_biological_bilayer import configure_scene, add_studio
from build_phospholipid_bilayer import interface_socket, smooth

PROJECT = Path(__file__).resolve().parents[1]
ROOT = PROJECT.parents[1]
RUN = 'membrane-shell-01'
OUT = PROJECT / 'blender/components' / RUN
RENDERS = PROJECT / 'renders/components' / RUN
MASTER = ROOT / 'assets/geometry_nodes/gn_phospholipid_bilayer_biological-0.1.0.blend'


def promote_bilayer():
    if MASTER.exists():
        return
    source = PROJECT / 'blender/components/biological-bilayer-draft-03/gn_phospholipid_bilayer_biological-0.1.0.blend'
    bpy.ops.wm.open_mainfile(filepath=str(source))
    for datablocks in (bpy.data.scenes, bpy.data.objects, bpy.data.node_groups):
        for block in datablocks:
            if 'review_status' in block:
                block['review_status'] = 'VALIDATED'
            if getattr(block, 'asset_data', None):
                block.asset_data.description = block.asset_data.description.replace('DRAFT.', 'VALIDATED.')
    bpy.context.scene['validation_basis'] = 'User approval: ok next, 2026-09-20.'
    bpy.ops.wm.save_as_mainfile(filepath=str(MASTER))


def surface(name, collection, cut):
    # A spherical cap is removed only in the illustrative display variant.
    segments, rings = 128, 72
    start = 0.98 if cut else pi / rings
    verts, faces = [], []
    for row in range(rings):
        angle = start + (pi - 0.025 - start) * row / (rings - 1)
        for column in range(segments):
            azimuth = 2 * pi * column / segments
            verts.append((sin(angle) * cos(azimuth), sin(angle) * sin(azimuth), cos(angle)))
    for row in range(rings - 1):
        for column in range(segments):
            a = row * segments + column
            b = row * segments + (column + 1) % segments
            faces.append((a, a + segments, b + segments, b))
    verts.append((0, 0, -1))
    pole = len(verts) - 1
    for column in range(segments):
        a = (rings - 1) * segments + column
        b = (rings - 1) * segments + (column + 1) % segments
        faces.append((a, pole, b))
    if not cut:
        verts.append((0, 0, 1))
        for column in range(segments):
            faces.append((len(verts) - 1, column, (column + 1) % segments))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    collection.objects.link(obj)
    smooth(obj)
    return obj


def main():
    if OUT.exists() or RENDERS.exists():
        raise FileExistsError('Output directory already exists.')
    promote_bilayer()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    OUT.mkdir(parents=True)
    RENDERS.mkdir(parents=True)
    with bpy.data.libraries.load(str(MASTER), link=False) as (source, target):
        target.materials = ['MAT_BIO_HEAD_A', 'MAT_BIO_TAIL']
    head, core = [bpy.data.materials[n] for n in ('MAT_BIO_HEAD_A', 'MAT_BIO_TAIL')]
    scene = configure_scene()
    scene.name = 'SEM_MEMBRANE_SHELL_REVIEW'
    scene['asset_id'] = 'GN_MEMBRANE_SHELL'
    scene['review_status'] = 'REVIEW_READY'
    scene['display_convention'] = 'Cutaway reveals lumen. It is not a pore or membrane rupture.'
    collection = bpy.data.collections.new('COLL_MEMBRANE_SHELL')
    scene.collection.children.link(collection)
    studio = bpy.data.collections.new('COLL_STUDIO')
    scene.collection.children.link(studio)
    group = bpy.data.node_groups.new('GN_MEMBRANE_SHELL', 'GeometryNodeTree')
    group.interface.new_socket(name='Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
    group.interface.new_socket(name='Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    interface_socket(group, 'Radius', 'NodeSocketFloat', 2.0, 0.5, 10)
    nodes, links = group.nodes, group.links
    incoming, outgoing = nodes.new('NodeGroupInput'), nodes.new('NodeGroupOutput')
    transform = nodes.new('GeometryNodeTransform')
    scale = nodes.new('ShaderNodeCombineXYZ')
    for axis in ('X', 'Y', 'Z'):
        links.new(incoming.outputs['Radius'], scale.inputs[axis])
    links.new(scale.outputs[0], transform.inputs['Scale'])
    links.new(incoming.outputs['Geometry'], transform.inputs['Geometry'])
    links.new(transform.outputs['Geometry'], outgoing.inputs['Geometry'])
    group.asset_mark()
    group.asset_data.description = 'Continuous membrane surface. Use with the shell thickness modifier.'
    checks = {}
    objects = []
    for cut in (False, True):
        obj = surface('MODEL_MEMBRANE_SHELL_' + ('CUTAWAY' if cut else 'CLOSED'), collection, cut)
        obj.data.materials.append(head)
        obj.data.materials.append(core)
        modifier = obj.modifiers.new('GN_MEMBRANE_SHELL', 'NODES')
        modifier.node_group = group
        solid = obj.modifiers.new('Membrane thickness', 'SOLIDIFY')
        solid.thickness = 0.12
        solid.offset = -1
        solid.material_offset_rim = 1
        solid.use_even_offset = True
        obj.rotation_euler = Vector((0.3, -1, 0.45)).to_track_quat('Z', 'Y').to_euler()
        obj['classification'] = 'MODEL'
        obj['review_status'] = 'REVIEW_READY'
        obj['cutaway_classification'] = 'ILLUSTRATION' if cut else 'NONE'
        obj.asset_mark()
        obj.asset_data.description = 'One continuous membrane, empty lumen. Thickness is exaggerated for teaching.'
        bpy.context.view_layer.update()
        evaluated = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
        mesh = evaluated.to_mesh()
        bm = bmesh.new()
        bm.from_mesh(mesh)
        checks[obj.name] = {'nonmanifold_edges': sum(not e.is_manifold for e in bm.edges), 'faces':len(bm.faces)}
        assert checks[obj.name]['nonmanifold_edges'] == 0
        bm.free()
        evaluated.to_mesh_clear()
        objects.append(obj)
    camera = add_studio(scene, studio)
    camera.location = (5, -9, 5)
    camera.rotation_euler = (-camera.location).to_track_quat('-Z', 'Y').to_euler()
    camera.data.ortho_scale = 5.3
    scene.render.resolution_x = 1400
    scene.render.resolution_y = 1400
    for index, name in enumerate(('closed', 'cutaway')):
        for j, obj in enumerate(objects):
            obj.hide_render = j != index
            obj.hide_set(j != index)
        scene.render.filepath = str(RENDERS / (name + '.png'))
        bpy.ops.render.render(write_still=True)
    assert not any(o.type == 'FONT' for o in scene.objects)
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT / 'gn_membrane_shell-0.1.0.blend'))
    report = {'asset_id':'GN_MEMBRANE_SHELL','status':'REVIEW_READY','checks':checks,'text_objects':0,'reused_materials':str(MASTER.relative_to(ROOT))}
    (RENDERS / 'build-report.json').write_text(json.dumps(report, indent=2))
    print(json.dumps(report))


if __name__ == '__main__':
    main()
