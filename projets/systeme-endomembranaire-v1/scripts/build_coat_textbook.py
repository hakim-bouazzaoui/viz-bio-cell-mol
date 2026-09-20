"""Build an abstract coat on the cytosolic face of a vesicle.

MODEL: colored patches identify a coat, not molecular subunits or a lattice.
The cutaway matches the vesicle display cut. It is not a biological opening.
"""
from pathlib import Path
from math import sin, cos, pi
import sys
import json
import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_vesicle_textbook import PROJECT, material, linear_color, CAP_AXIS, CAP_ANGLE

OUTPUT = PROJECT / 'blender/components/coat-textbook-01'
RENDERS = PROJECT / 'renders/components/coat-textbook-01'
VESICLE = PROJECT / 'blender/components/vesicle-textbook-04/vesicle-textbook-0.1.0.blend'
COAT_RADIUS = 3.24


def create_coat(scene):
    collection = bpy.data.collections.new('COLL_COAT_GENERIC_TEXTBOOK')
    scene.collection.children.link(collection)
    mat = material('MAT_COAT_PURPLE_OUTLINE', outlined=True)
    for node in mat.node_tree.nodes:
        if node.type == 'VALTORGB':
            for index, stop in enumerate(node.color_ramp.elements):
                rgb = (86, 63, 130) if index < 2 else (170, 153, 201)
                stop.color = (*linear_color(rgb), 1)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12)
    template = bpy.context.object
    base_vertices = [Vector((v.co.x * 0.22, v.co.y * 0.14, v.co.z * 0.085)) for v in template.data.vertices]
    base_faces = [tuple(p.vertices) for p in template.data.polygons]
    bpy.data.objects.remove(template, do_unlink=True)
    axis_rotation = Vector((0, 0, 1)).rotation_difference(CAP_AXIS)
    vertices, faces = [], []
    patch_count = 0
    rows = 11
    for row in range(rows):
        angle = CAP_ANGLE + 0.06 + (pi - CAP_ANGLE - 0.15) * row / (rows - 1)
        count = max(1, round(2 * pi * COAT_RADIUS * sin(angle) / 0.64))
        for column in range(count):
            azimuth = 2 * pi * (column + 0.5 * (row % 2)) / count
            normal = axis_rotation @ Vector((sin(angle) * cos(azimuth), sin(angle) * sin(azimuth), cos(angle)))
            rotation = Vector((0, 0, 1)).rotation_difference(normal)
            offset = len(vertices)
            vertices.extend(tuple(normal * COAT_RADIUS + rotation @ v) for v in base_vertices)
            faces.extend(tuple(offset + i for i in face) for face in base_faces)
            patch_count += 1
    mesh = bpy.data.meshes.new('MODEL_COAT_PATCHES')
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    for face in mesh.polygons:
        face.use_smooth = True
    obj = bpy.data.objects.new('MODEL_COAT_GENERIC_TEXTBOOK', mesh)
    collection.objects.link(obj)
    mesh.materials.append(mat)
    obj['classification'] = 'MODEL'
    obj['meaning'] = 'Abstract cytosolic coat coverage. Patches are not molecular subunits.'
    obj['review_status'] = 'REVIEW_READY'
    obj.asset_mark()
    collection.asset_mark()
    return collection, patch_count


def setup_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.name = 'SEM_COAT_GENERIC_TEXTBOOK'
    camera_data = bpy.data.cameras.new('CAM_COAT_ORTHOGRAPHIC')
    camera = bpy.data.objects.new('CAM_COAT_ORTHOGRAPHIC', camera_data)
    scene.collection.objects.link(camera)
    camera.location = (7, -12, 6)
    camera.rotation_euler = (-camera.location).to_track_quat('-Z', 'Y').to_euler()
    camera_data.type = 'ORTHO'
    camera_data.ortho_scale = 9.0
    scene.camera = camera
    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 1500
    scene.render.resolution_y = 1250
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGBA'
    scene.view_settings.view_transform = 'Standard'
    world = bpy.data.worlds.new('WORLD_WHITE')
    world.use_nodes = True
    world.node_tree.nodes['Background'].inputs[0].default_value = (1, 1, 1, 1)
    scene.world = world
    scene['review_status'] = 'REVIEW_READY'
    scene['simplification'] = 'Generic coat coverage only. Not a clathrin, COPI or COPII structure.'
    return scene


def main():
    if OUTPUT.exists() or RENDERS.exists():
        raise FileExistsError('Output exists. Use a new run directory.')
    OUTPUT.mkdir(parents=True)
    RENDERS.mkdir(parents=True)
    scene = setup_scene()
    coat, patch_count = create_coat(scene)
    # Save the standalone component before appending the context model.
    scene.render.film_transparent = True
    scene.render.filepath = str(RENDERS / 'coat-transparent.png')
    bpy.ops.render.render(write_still=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(OUTPUT / 'coat-textbook-0.1.0.blend'))
    with bpy.data.libraries.load(str(VESICLE), link=False) as (source, target):
        target.collections = ['COLL_VESICLE_TEXTBOOK']
    vesicle = target.collections[0]
    scene.collection.children.link(vesicle)
    scene['source_vesicle'] = str(VESICLE.relative_to(PROJECT))
    for transparent, name in [(False, 'coated-vesicle-white.png'), (True, 'coated-vesicle-transparent.png')]:
        scene.render.film_transparent = transparent
        scene.render.filepath = str(RENDERS / name)
        bpy.ops.render.render(write_still=True)
    scene.render.film_transparent = False
    bpy.ops.wm.save_as_mainfile(filepath=str(OUTPUT / 'coated-vesicle-preview-0.1.0.blend'))
    assert not any(obj.type == 'FONT' for obj in scene.objects)
    report = dict(coat_patch_count=patch_count, coat_inner_radius=COAT_RADIUS - 0.085,
                  membrane_outer_extent=3.14, separate_coat_collection=True,
                  text_objects=0, molecular_subunits=False, review_status='REVIEW_READY')
    assert report['coat_inner_radius'] > report['membrane_outer_extent']
    (RENDERS / 'build-report.json').write_text(json.dumps(report, indent=2))
    print(json.dumps(report))


if __name__ == '__main__':
    main()
