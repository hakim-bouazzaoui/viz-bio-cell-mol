"""Build a curved lipid envelope from the approved lipid shapes.

This is a generic teaching model. Packing is procedural, not simulated.
The cap removal is an illustrative cutaway, not a membrane pore.
"""
import sys
import argparse
import json
from pathlib import Path
from math import pi
import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_membrane_shell import surface, MASTER, PROJECT
from build_biological_bilayer import configure_scene, add_studio
from build_phospholipid_bilayer import interface_socket

OUT = PROJECT / 'blender/components/lipid-envelope-01'
RENDERS = PROJECT / 'renders/components/lipid-envelope-01'


def envelope_group(lipids, outer_radius=2.0):
    group = bpy.data.node_groups.new('GN_LIPID_ENVELOPE', 'GeometryNodeTree')
    group.interface.new_socket(name='Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
    group.interface.new_socket(name='Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    interface_socket(group, 'Radius', 'NodeSocketFloat', outer_radius, 1.5, 10.0)
    nodes, links = group.nodes, group.links
    incoming = nodes.new('NodeGroupInput')
    outgoing = nodes.new('NodeGroupOutput')
    info = nodes.new('GeometryNodeCollectionInfo')
    info.inputs['Collection'].default_value = lipids
    info.inputs['Separate Children'].default_value = True
    info.inputs['Reset Children'].default_value = True
    join = nodes.new('GeometryNodeJoinGeometry')
    for inner in (False, True):
        radius = nodes.new('ShaderNodeMath')
        radius.operation = 'SUBTRACT'
        radius.inputs[1].default_value = 0.38 if inner else 0.0
        links.new(incoming.outputs['Radius'], radius.inputs[0])
        xyz = nodes.new('ShaderNodeCombineXYZ')
        for axis in ('X', 'Y', 'Z'):
            links.new(radius.outputs[0], xyz.inputs[axis])
        transform = nodes.new('GeometryNodeTransform')
        links.new(incoming.outputs['Geometry'], transform.inputs['Geometry'])
        links.new(xyz.outputs[0], transform.inputs['Scale'])
        points = nodes.new('GeometryNodeDistributePointsOnFaces')
        points.distribute_method = 'POISSON'
        points.inputs['Distance Min'].default_value = 0.073
        points.inputs['Density Max'].default_value = 1400
        points.inputs['Seed'].default_value = 137 if inner else 31
        links.new(transform.outputs[0], points.inputs['Mesh'])
        instances = nodes.new('GeometryNodeInstanceOnPoints')
        instances.inputs['Pick Instance'].default_value = True
        instances.inputs['Scale'].default_value = (0.22, 0.22, 0.22)
        links.new(points.outputs['Points'], instances.inputs['Points'])
        links.new(points.outputs['Rotation'], instances.inputs['Rotation'])
        links.new(info.outputs['Instances'], instances.inputs['Instance'])
        angle = nodes.new('FunctionNodeRandomValue')
        angle.data_type = 'FLOAT_VECTOR'
        flip = pi if inner else 0.0
        angle.inputs['Min'].default_value = (flip - 0.04, -0.04, -pi)
        angle.inputs['Max'].default_value = (flip + 0.04, 0.04, pi)
        rotate = nodes.new('GeometryNodeRotateInstances')
        rotate.inputs['Local Space'].default_value = True
        links.new(instances.outputs[0], rotate.inputs['Instances'])
        links.new(angle.outputs['Value'], rotate.inputs['Rotation'])
        links.new(rotate.outputs[0], join.inputs['Geometry'])
    links.new(join.outputs[0], outgoing.inputs['Geometry'])
    group.asset_mark()
    group.asset_data.description = 'Generic curved lipid bilayer. Append its controller and lipid dependencies.'
    return group


def main():
    global OUT, RENDERS
    parser = argparse.ArgumentParser()
    parser.add_argument('--run-id', default='lipid-envelope-01')
    parser.add_argument('--radius', type=float, default=2.0)
    args = parser.parse_args(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else [])
    if not args.run_id or any(c not in 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_' for c in args.run_id):
        raise ValueError('Invalid run ID.')
    if not 1.5 <= args.radius <= 10.0:
        raise ValueError('Radius must be between 1.5 and 10.')
    OUT = PROJECT / 'blender/components' / args.run_id
    RENDERS = PROJECT / 'renders/components' / args.run_id
    if OUT.exists() or RENDERS.exists():
        raise FileExistsError('Output directory already exists.')
    OUT.mkdir(parents=True)
    RENDERS.mkdir(parents=True)
    with bpy.data.libraries.load(str(MASTER), link=False) as (source, target):
        target.collections = ['COLL_LIPID_VARIANTS']
    lipids = target.collections[0]
    for obj in lipids.objects:
        obj.hide_render = True
    scene = configure_scene()
    scene.name = 'SEM_LIPID_ENVELOPE'
    scene['asset_id'] = 'GN_LIPID_ENVELOPE'
    scene['review_status'] = 'REVIEW_READY'
    scene['cutaway'] = 'ILLUSTRATION: removed cap reveals lumen; no biological pore.'
    scene['scale_note'] = 'Lipid size and membrane thickness are exaggerated for teaching.'
    models = bpy.data.collections.new('COLL_LIPID_ENVELOPE')
    studio = bpy.data.collections.new('COLL_STUDIO')
    scene.collection.children.link(models)
    scene.collection.children.link(studio)
    group = envelope_group(lipids, args.radius)
    objects = []
    for cut in (False, True):
        obj = surface('MODEL_LIPID_ENVELOPE_' + ('CUTAWAY' if cut else 'CLOSED'), models, cut)
        modifier = obj.modifiers.new('GN_LIPID_ENVELOPE', 'NODES')
        modifier.node_group = group
        obj.rotation_euler = Vector((-0.2, -1, 0.3)).to_track_quat('Z', 'Y').to_euler()
        obj['classification'] = 'MODEL'
        obj['review_status'] = 'REVIEW_READY'
        obj.asset_mark()
        objects.append(obj)
    camera = add_studio(scene, studio)
    studio_scale = args.radius / 2.0
    for light in studio.objects:
        if light.type == 'LIGHT':
            light.location *= studio_scale
            light.data.energy *= studio_scale ** 2
            light.data.size *= studio_scale
    camera.location = Vector((5, -9, 5)) * studio_scale
    camera.rotation_euler = (-camera.location).to_track_quat('-Z', 'Y').to_euler()
    camera.data.ortho_scale = 5.0 * studio_scale
    scene.render.resolution_x = 1600
    scene.render.resolution_y = 1600
    for index, name in enumerate(('closed', 'cutaway')):
        for j, obj in enumerate(objects):
            obj.hide_render = j != index
            obj.hide_set(j != index)
        scene.render.filepath = str(RENDERS / (name + '.png'))
        bpy.ops.render.render(write_still=True)
    assert not any(obj.type == 'FONT' for obj in scene.objects)
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT / 'gn_lipid_envelope-0.1.0.blend'))
    report = {'asset_id':'GN_LIPID_ENVELOPE','source':str(MASTER),'lipid_variants':len(lipids.objects),'text_objects':0,'review_status':'REVIEW_READY','simulation':False}
    report.update(outer_head_radius=args.radius, inner_head_radius=args.radius - 0.38, leaflet_separation=0.38, lipid_scale=0.22)
    (RENDERS / 'build-report.json').write_text(json.dumps(report, indent=2))
    print(json.dumps(report))


if __name__ == '__main__':
    main()
