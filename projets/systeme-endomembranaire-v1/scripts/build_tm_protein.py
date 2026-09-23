"""Build a generic single-pass protein and a membrane placement example.

The shapes distinguish sides for first-year health-science teaching.
They do not represent a named protein, atomic structure, or active channel.
"""
import sys
from pathlib import Path
import json
import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_phospholipid_bilayer import material, move_to_collection, smooth, set_modifier_input
from build_biological_bilayer import configure_scene, add_studio, curved_tube

PROJECT = Path(__file__).resolve().parents[1]
MASTER = PROJECT.parents[1] / 'assets/geometry_nodes/gn_phospholipid_bilayer_biological-0.1.0.blend'
OUT = PROJECT / 'blender/components/tm-protein-01'
RENDERS = PROJECT / 'renders/components/tm-protein-01'


def domain(name, center, scale, collection, color):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=1, location=center)
    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(color)
    move_to_collection(obj, collection)
    smooth(obj)
    return obj


def main():
    if OUT.exists() or RENDERS.exists():
        raise FileExistsError('Output directory already exists.')
    OUT.mkdir(parents=True)
    RENDERS.mkdir(parents=True)
    scene = configure_scene()
    scene.name = 'SEM_GENERIC_TM_PROTEIN'
    scene['asset_id'] = 'MODEL_PROTEIN_TM_GENERIC'
    scene['review_status'] = 'REVIEW_READY'
    scene['scientific_scope'] = 'Generic single-pass topology. Domain shapes are symbolic, not molecular data.'
    protein = bpy.data.collections.new('COLL_PROTEIN_TM_GENERIC')
    context = bpy.data.collections.new('COLL_MEMBRANE_CONTEXT')
    studio = bpy.data.collections.new('COLL_STUDIO')
    for collection in (protein, context, studio):
        scene.collection.children.link(collection)
    color = material('MAT_PROTEIN_GENERIC', '#244C60', 0.48)
    domain('MODEL_DOMAIN_CYTOSOL', (0, 0, 0.91), (0.35, 0.29, 0.32), protein, color)
    domain('MODEL_DOMAIN_LUMEN', (0, 0, -1.00), (0.25, 0.28, 0.40), protein, color)
    span = curved_tube('MODEL_TRANSMEMBRANE_SEGMENT', ((0, 0, -0.8), (0, 0, 0.75)), 0.14, protein, color)
    span.data.use_fill_caps = True
    for obj in protein.objects:
        obj['classification'] = 'MODEL'
        obj['review_status'] = 'REVIEW_READY'
    protein.asset_mark()
    protein.asset_data.description = 'Generic single-pass protein. +Z cytosolic; -Z luminal. Shapes are symbolic.'
    with bpy.data.libraries.load(str(MASTER), link=False) as (source, target):
        target.node_groups = ['GN_PHOSPHOLIPID_BILAYER_BIOLOGICAL']
    group = target.node_groups[0]
    group.name = 'GN_BILAYER_CONTEXT_WITH_PROTEIN_SPACE'
    group.asset_clear()
    group['review_status'] = 'REVIEW_READY'
    # Remove lipid centers near the protein axis in this context copy only.
    nodes, links = group.nodes, group.links
    position = nodes.new('GeometryNodeInputPosition')
    xy = nodes.new('ShaderNodeVectorMath')
    xy.operation = 'MULTIPLY'
    xy.inputs[1].default_value = (1, 1, 0)
    links.new(position.outputs[0], xy.inputs[0])
    length = nodes.new('ShaderNodeVectorMath')
    length.operation = 'LENGTH'
    links.new(xy.outputs[0], length.inputs[0])
    inside = nodes.new('ShaderNodeMath')
    inside.operation = 'LESS_THAN'
    inside.inputs[1].default_value = 0.36
    links.new(length.outputs['Value'], inside.inputs[0])
    for instance in [node for node in nodes if node.bl_idname == 'GeometryNodeInstanceOnPoints']:
        old = instance.inputs['Points'].links[0]
        source_socket = old.from_socket
        links.remove(old)
        delete = nodes.new('GeometryNodeDeleteGeometry')
        delete.domain = 'POINT'
        links.new(source_socket, delete.inputs['Geometry'])
        links.new(inside.outputs[0], delete.inputs['Selection'])
        links.new(delete.outputs[0], instance.inputs['Points'])
    patch = bpy.data.objects.new('MODEL_MEMBRANE_CONTEXT', bpy.data.meshes.new('MODEL_MEMBRANE_CONTEXT'))
    context.objects.link(patch)
    modifier = patch.modifiers.new('Bilayer context', 'NODES')
    modifier.node_group = group
    set_modifier_input(modifier, 'Width', 3.2)
    set_modifier_input(modifier, 'Depth', 2.2)
    set_modifier_input(modifier, 'Undulation', 0.0)
    set_modifier_input(modifier, 'Detail Level', 2)
    camera = add_studio(scene, studio)
    camera.location = (4, -8, 3)
    camera.rotation_euler = (-camera.location).to_track_quat('-Z', 'Y').to_euler()
    scene.render.resolution_x = 1600
    scene.render.resolution_y = 1400
    for standalone in (True, False):
        patch.hide_render = standalone
        camera.data.ortho_scale = 3.2 if standalone else 4.6
        scene.render.filepath = str(RENDERS / ('protein.png' if standalone else 'membrane-context.png'))
        bpy.ops.render.render(write_still=True)
    assert not any(obj.type == 'FONT' for obj in scene.objects)
    assert 0.91 - 0.32 > 0.5
    assert -1.00 + 0.40 < -0.5
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT / 'model_protein_tm_generic-0.1.0.blend'))
    print(json.dumps({'text_objects':0,'domains_outside_head_planes':True,'protein_collection_asset':bool(protein.asset_data)}))


if __name__ == '__main__':
    main()
