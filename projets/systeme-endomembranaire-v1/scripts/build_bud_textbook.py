"""Build a section slab of a membrane bud before scission.

MODEL: a continuous bilayer with an open neck for first-year students.
ILLUSTRATION: the narrow section slab removes occluding membrane surfaces.
This static shape does not simulate membrane mechanics.
"""
from pathlib import Path
import sys
import json
import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_vesicle_textbook import PROJECT, material

OUTPUT = PROJECT / 'blender/components/bud-textbook-01'
RENDERS = PROJECT / 'renders/components/bud-textbook-01'
LIPID_DEPTHS = (0, 0.19, 0.38)


def profile_points():
    segments = [
        [(-3.5, -2), (-2.5, -2), (-0.60, -2.2), (-0.60, -1.5)],
        [(-0.60, -1.5), (-0.60, -1.12), (-1.55, -1.0), (-1.55, 0)],
        [(-1.55, 0), (-1.55, 0.86), (-0.86, 1.55), (0, 1.55)],
        [(0, 1.55), (0.86, 1.55), (1.55, 0.86), (1.55, 0)],
        [(1.55, 0), (1.55, -1.0), (0.60, -1.12), (0.60, -1.5)],
        [(0.60, -1.5), (0.60, -2.2), (2.5, -2), (3.5, -2)],
    ]
    dense = []
    for segment in segments:
        a, b, c, d = [Vector(p) for p in segment]
        for step in range(200):
            t = step / 200
            dense.append(a * (1-t)**3 + b * 3*t*(1-t)**2 + c * 3*t*t*(1-t) + d*t**3)
    dense.append(Vector(segments[-1][-1]))
    points = [dense[0]]
    length = 0
    for previous, current in zip(dense, dense[1:]):
        length += (current-previous).length
        if length >= 0.185:
            points.append(current)
            length = 0
    return points


def create_bilayer(scene):
    collection = bpy.data.collections.new('COLL_BUD_TEXTBOOK')
    scene.collection.children.link(collection)
    head_material = material('MAT_BUD_HEADS_TEAL', outlined=True)
    tail_material = material('MAT_BUD_TAILS_TEAL')
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=0.085)
    template = bpy.context.object
    base_vertices = [v.co.copy() for v in template.data.vertices]
    base_faces = [tuple(p.vertices) for p in template.data.polygons]
    bpy.data.objects.remove(template, do_unlink=True)
    path = profile_points()
    for side, label in [(1, 'CYTOSOLIC'), (-1, 'LUMINAL')]:
        vertices, faces = [], []
        curve = bpy.data.curves.new('MODEL_' + label + '_TAILS', 'CURVE')
        curve.dimensions = '3D'
        curve.bevel_depth = 0.009
        curve.bevel_resolution = 2
        count = 0
        for index, point in enumerate(path):
            tangent2 = (path[min(index+1, len(path)-1)] - path[max(0, index-1)]).normalized()
            normal = Vector((-tangent2.y, 0, tangent2.x))
            tangent = Vector((tangent2.x, 0, tangent2.y))
            for depth in LIPID_DEPTHS:
                center = Vector((point.x, depth, point.y)) + normal * (side * 0.19)
                offset = len(vertices)
                vertices.extend(tuple(center + v) for v in base_vertices)
                faces.extend(tuple(offset+i for i in face) for face in base_faces)
                for branch in (-1, 1):
                    spline = curve.splines.new('POLY')
                    spline.points.add(2)
                    for step, control in enumerate(spline.points):
                        p = center - normal * side * (0.05 + step * 0.062) + tangent * branch * (0.025 + step * 0.004)
                        control.co = (*p, 1)
                count += 1
        mesh = bpy.data.meshes.new('MODEL_' + label + '_HEADS')
        mesh.from_pydata(vertices, [], faces)
        mesh.update()
        for polygon in mesh.polygons:
            polygon.use_smooth = True
        for suffix, data, mat in [('HEADS', mesh, head_material), ('TAILS', curve, tail_material)]:
            obj = bpy.data.objects.new('MODEL_BUD_' + label + '_' + suffix, data)
            collection.objects.link(obj)
            data.materials.append(mat)
            obj['classification'] = 'MODEL'
            obj['lipid_count'] = count
    collection.asset_mark()
    collection.asset_data.description = 'Section slab of a continuous budding bilayer. Not a complete organelle.'
    return len(path) * len(LIPID_DEPTHS) * 2


def main():
    if OUTPUT.exists() or RENDERS.exists():
        raise FileExistsError('Output directory already exists.')
    OUTPUT.mkdir(parents=True)
    RENDERS.mkdir(parents=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.name = 'SEM_BUD_SECTION_TEXTBOOK'
    count = create_bilayer(scene)
    camera_data = bpy.data.cameras.new('CAM_BUD_ORTHOGRAPHIC')
    camera = bpy.data.objects.new('CAM_BUD_ORTHOGRAPHIC', camera_data)
    scene.collection.objects.link(camera)
    camera.location = (1.1, -12, 2.8)
    target = Vector((0, 0.2, -0.25))
    camera.rotation_euler = (target-camera.location).to_track_quat('-Z', 'Y').to_euler()
    camera_data.type = 'ORTHO'
    camera_data.ortho_scale = 8.4
    scene.camera = camera
    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 1600
    scene.render.resolution_y = 1050
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGBA'
    scene.view_settings.view_transform = 'Standard'
    world = bpy.data.worlds.new('WORLD_WHITE')
    world.use_nodes = True
    world.node_tree.nodes['Background'].inputs[0].default_value = (1, 1, 1, 1)
    scene.world = world
    scene['classification'] = 'MODEL'
    scene['review_status'] = 'REVIEW_READY'
    scene['teaching_message'] = 'The bud lumen remains connected to the donor lumen through the neck.'
    scene['simplification'] = 'A narrow 3D section slab, not the complete membrane surface. No dynamics.'
    for transparent, filename in [(False, 'bud-white.png'), (True, 'bud-transparent.png')]:
        scene.render.film_transparent = transparent
        scene.render.filepath = str(RENDERS / filename)
        bpy.ops.render.render(write_still=True)
    scene.render.film_transparent = False
    bpy.ops.wm.save_as_mainfile(filepath=str(OUTPUT / 'bud-textbook-0.1.0.blend'))
    assert not any(o.type == 'FONT' for o in scene.objects)
    (RENDERS / 'build-report.json').write_text(json.dumps(dict(lipid_count=count, tails_per_lipid=2, text_objects=0, review_status='REVIEW_READY'), indent=2))


if __name__ == '__main__':
    main()
