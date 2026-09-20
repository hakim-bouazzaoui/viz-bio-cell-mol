"""Build a true 3D bilayer with a flat textbook material.

MODEL: generic vesicle for first-year health-science teaching.
ILLUSTRATION: the removed cap exposes the lumen; it is not a pore.
Packing and dimensions are schematic, not simulation data.
"""
from pathlib import Path
from math import sin, cos, pi, acos
import json
import bpy
from mathutils import Vector

PROJECT = Path(__file__).resolve().parents[1]
OUTPUT = PROJECT / 'blender/components/vesicle-textbook-04'
RENDERS = PROJECT / 'renders/components/vesicle-textbook-04'
OUTER_RADIUS = 3.0
INNER_RADIUS = 2.52
HEAD_RADIUS = 0.14
SPACING = 0.282
CAP_ANGLE = 1.40
CAP_AXIS = Vector((0.0, -1.0, 0.18)).normalized()


def linear_color(rgb):
    return tuple(((v / 255 + 0.055) / 1.055) ** 2.4 if v > 10 else v / 3294.6 for v in rgb)


def material(name, outlined=False):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    nodes.clear()
    out = nodes.new('ShaderNodeOutputMaterial')
    emission = nodes.new('ShaderNodeEmission')
    emission.inputs['Color'].default_value = (*linear_color((0, 112, 119)), 1)
    links.new(emission.outputs[0], out.inputs['Surface'])
    if outlined:
        geometry = nodes.new('ShaderNodeNewGeometry')
        dot = nodes.new('ShaderNodeVectorMath')
        dot.operation = 'DOT_PRODUCT'
        links.new(geometry.outputs['Normal'], dot.inputs[0])
        links.new(geometry.outputs['Incoming'], dot.inputs[1])
        absolute = nodes.new('ShaderNodeMath')
        absolute.operation = 'ABSOLUTE'
        links.new(dot.outputs['Value'], absolute.inputs[0])
        ramp = nodes.new('ShaderNodeValToRGB')
        ramp.color_ramp.elements.remove(ramp.color_ramp.elements[1])
        stops = [(0.0, (0, 109, 116)), (0.24, (0, 109, 116)),
                 (0.29, (181, 221, 224)), (1.0, (181, 221, 224))]
        for index, (position, rgb) in enumerate(stops):
            stop = ramp.color_ramp.elements[0] if index == 0 else ramp.color_ramp.elements.new(position)
            stop.position = position
            stop.color = (*linear_color(rgb), 1)
        links.new(absolute.outputs[0], ramp.inputs[0])
        links.new(ramp.outputs[0], emission.inputs['Color'])
    return mat


def build_leaflet(collection, inner, head_material, tail_material):
    radius = INNER_RADIUS if inner else OUTER_RADIUS
    direction = 1 if inner else -1
    label = 'INNER' if inner else 'OUTER'
    # Align latitude rows with the cut axis to obtain a clean bilayer rim.
    rotation = Vector((0, 0, 1)).rotation_difference(CAP_AXIS)
    rows = round((pi - CAP_ANGLE) * radius / (SPACING * 0.866))
    positions = []
    for row in range(rows + 1):
        theta = CAP_ANGLE + (pi - CAP_ANGLE - 0.035) * row / rows
        count = max(1, round(2 * pi * radius * sin(theta) / SPACING))
        for column in range(count):
            phi = 2 * pi * (column + 0.5 * (row % 2)) / count
            normal = rotation @ Vector((sin(theta) * cos(phi), sin(theta) * sin(phi), cos(theta)))
            tangent = rotation @ Vector((-sin(phi), cos(phi), 0))
            positions.append((normal, tangent))
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=HEAD_RADIUS)
    template = bpy.context.object
    base_vertices = [v.co.copy() for v in template.data.vertices]
    base_faces = [tuple(p.vertices) for p in template.data.polygons]
    bpy.data.objects.remove(template, do_unlink=True)
    vertices, faces = [], []
    tails = bpy.data.curves.new('MODEL_' + label + '_TAILS', 'CURVE')
    tails.dimensions = '3D'
    tails.bevel_depth = 0.011
    tails.bevel_resolution = 2
    for normal, tangent in positions:
        offset = len(vertices)
        center = normal * radius
        vertices.extend(tuple(center + v) for v in base_vertices)
        faces.extend(tuple(offset + i for i in face) for face in base_faces)
        for side in (-1, 1):
            spline = tails.splines.new('POLY')
            spline.points.add(3)
            for index, point in enumerate(spline.points):
                distance = 0.045 + index * 0.058
                bend = side * (0.035 + 0.008 * sin(index * 1.5))
                coordinate = center + normal * (direction * distance) + tangent * bend
                point.co = (*coordinate, 1)
    mesh = bpy.data.meshes.new('MODEL_' + label + '_HEADS')
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    for polygon in mesh.polygons:
        polygon.use_smooth = True
    for name, data, mat in [('HEADS', mesh, head_material), ('TAILS', tails, tail_material)]:
        obj = bpy.data.objects.new('MODEL_' + label + '_' + name, data)
        collection.objects.link(obj)
        data.materials.append(mat)
        obj['classification'] = 'MODEL'
        obj['lipid_count'] = len(positions)
    return len(positions)


def main():
    if OUTPUT.exists():
        raise FileExistsError('Output directory already exists. Use a new version.')
    OUTPUT.mkdir(parents=True)
    RENDERS.mkdir(parents=True, exist_ok=True)
    # This script runs in a separate background process, not the user's scene.
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.name = 'SEM_VESICLE_TEXTBOOK'
    collection = bpy.data.collections.new('COLL_VESICLE_TEXTBOOK')
    scene.collection.children.link(collection)
    heads = material('MAT_HEADS_TEAL_OUTLINE', outlined=True)
    tails = material('MAT_TAILS_TEAL')
    inner_heads = heads.copy()
    inner_heads.name = 'MAT_INNER_HEADS_LOW_CONTRAST'
    for node in inner_heads.node_tree.nodes:
        if node.type == 'VALTORGB':
            for index, stop in enumerate(node.color_ramp.elements):
                rgb = (85, 149, 155) if index < 2 else (155, 204, 208)
                stop.color = (*linear_color(rgb), 1)
    counts = {label: build_leaflet(collection, inner, inner_heads if inner else heads, tails)
              for label, inner in [('outer', False), ('inner', True)]}
    collection.asset_mark()
    collection.asset_data.description = 'Generic 3D vesicle cutaway. One bilayer. Human review pending.'
    camera_data = bpy.data.cameras.new('CAM_ORTHOGRAPHIC')
    camera = bpy.data.objects.new('CAM_ORTHOGRAPHIC', camera_data)
    scene.collection.objects.link(camera)
    camera.location = (7, -12, 6)
    camera.rotation_euler = (-camera.location).to_track_quat('-Z', 'Y').to_euler()
    camera_data.type = 'ORTHO'
    camera_data.ortho_scale = 8.4
    scene.camera = camera
    world = bpy.data.worlds.new('WORLD_WHITE')
    world.use_nodes = True
    world.node_tree.nodes['Background'].inputs[0].default_value = (1, 1, 1, 1)
    scene.world = world
    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 1500
    scene.render.resolution_y = 1250
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGBA'
    scene.view_settings.view_transform = 'Standard'
    scene.render.film_transparent = False
    scene['classification'] = 'MODEL'
    scene['review_status'] = 'REVIEW_READY'
    scene['cutaway'] = 'ILLUSTRATION: cap removed to reveal lumen, not a biological pore.'
    scene['simplification'] = 'Schematic lipid packing and dimensions. No simulation. No molecular structure data.'
    scene['style_reference'] = 'illustrations/vesicle-01/vesicule-en-coupe.png'
    for path in [PROJECT / 'illustrations/vesicle-01/vesicule-en-coupe.png']:
        reference = bpy.data.images.load(str(path), check_existing=True)
        reference.pack()
        reference.use_fake_user = True
    bpy.ops.wm.save_as_mainfile(filepath=str(OUTPUT / 'vesicle-textbook-0.1.0.blend'))
    scene.render.filepath = str(RENDERS / 'vesicle-white.png')
    bpy.ops.render.render(write_still=True)
    scene.render.film_transparent = True
    scene.render.filepath = str(RENDERS / 'vesicle-transparent.png')
    bpy.ops.render.render(write_still=True)
    scene.render.film_transparent = False
    bpy.ops.wm.save_as_mainfile(filepath=str(OUTPUT / 'vesicle-textbook-0.1.0.blend'))
    report = dict(lipid_counts=counts, tails_per_lipid=2, outer_radius=OUTER_RADIUS,
                  inner_radius=INNER_RADIUS, head_radius=HEAD_RADIUS,
                  text_objects=sum(o.type == 'FONT' for o in scene.objects),
                  engine=scene.render.engine, review_status='REVIEW_READY')
    (RENDERS / 'build-report.json').write_text(json.dumps(report, indent=2))
    print(json.dumps(report))


if __name__ == '__main__':
    main()
