"""Build an abstract soluble cargo, not a molecular structure.

The shape identifies cargo in transport diagrams. It encodes no domains,
sequence, oligomeric state or experimentally determined conformation.
"""
from pathlib import Path
import sys
from math import sin, cos, atan2
import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_vesicle_textbook import material, linear_color, PROJECT


def main():
    output = PROJECT / 'blender/components/cargo-textbook-01'
    renders = PROJECT / 'renders/components/cargo-textbook-01'
    if output.exists():
        raise FileExistsError('Output directory already exists.')
    output.mkdir(parents=True)
    renders.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.name = 'SEM_CARGO_TEXTBOOK'
    collection = bpy.data.collections.new('COLL_CARGO_SOLUBLE_TEXTBOOK')
    scene.collection.children.link(collection)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=40)
    cargo = bpy.context.object
    cargo.name = 'MODEL_CARGO_SOLUBLE_TEXTBOOK'
    for owner in list(cargo.users_collection):
        owner.objects.unlink(cargo)
    collection.objects.link(cargo)
    # A low-frequency deformation makes a neutral, non-structural symbol.
    for vertex in cargo.data.vertices:
        p = vertex.co.copy()
        azimuth = atan2(p.y, p.x)
        factor = 1 + 0.09 * cos(3 * azimuth) * (1 - p.z * p.z) + 0.05 * sin(4 * p.z)
        vertex.co = (p.x * factor, p.y * factor * 0.85, p.z * factor * 1.08)
    for face in cargo.data.polygons:
        face.use_smooth = True
    mat = material('MAT_CARGO_BLUE_OUTLINE', outlined=True)
    for node in mat.node_tree.nodes:
        if node.type == 'VALTORGB':
            for index, stop in enumerate(node.color_ramp.elements):
                rgb = (26, 86, 127) if index < 2 else (85, 160, 206)
                stop.color = (*linear_color(rgb), 1)
    cargo.data.materials.append(mat)
    cargo['classification'] = 'MODEL'
    cargo['meaning'] = 'Abstract soluble cargo; no molecular conformation is asserted.'
    cargo['review_status'] = 'REVIEW_READY'
    cargo.asset_mark()
    collection.asset_mark()
    camera_data = bpy.data.cameras.new('CAM_CARGO_ORTHOGRAPHIC')
    camera = bpy.data.objects.new('CAM_CARGO_ORTHOGRAPHIC', camera_data)
    scene.collection.objects.link(camera)
    camera.location = (3, -7, 3)
    camera.rotation_euler = (-camera.location).to_track_quat('-Z', 'Y').to_euler()
    camera_data.type = 'ORTHO'
    camera_data.ortho_scale = 3.8
    scene.camera = camera
    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 1000
    scene.render.resolution_y = 1000
    scene.render.resolution_percentage = 100
    scene.view_settings.view_transform = 'Standard'
    world = bpy.data.worlds.new('WORLD_WHITE')
    world.use_nodes = True
    world.node_tree.nodes['Background'].inputs[0].default_value = (1, 1, 1, 1)
    scene.world = world
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGBA'
    for transparent, filename in [(False, 'cargo-white.png'), (True, 'cargo-transparent.png')]:
        scene.render.film_transparent = transparent
        scene.render.filepath = str(renders / filename)
        bpy.ops.render.render(write_still=True)
    scene.render.film_transparent = False
    bpy.ops.wm.save_as_mainfile(filepath=str(output / 'cargo-textbook-0.1.0.blend'))


if __name__ == '__main__':
    main()
