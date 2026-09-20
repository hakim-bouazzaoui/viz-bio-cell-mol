"""Assemble paired static post-fusion views from existing components.

MODEL: cargo is in the receiving lumen below a continuous membrane.
This endpoint does not simulate fusion, membrane relaxation or diffusion.
"""
from pathlib import Path
import bpy
from mathutils import Vector

PROJECT = Path(__file__).resolve().parents[1]
OUTPUT = PROJECT / 'blender/components/post-fusion-textbook-01'
RENDERS = PROJECT / 'renders/components/post-fusion-textbook-01'


def build_view(view):
    if view == '2d':
        source = PROJECT / 'blender/components/scission-2d-textbook-01/scission-2d-textbook-0.1.0.blend'
        hidden_collection = 'COLL_VESICLE_2D'
        membrane_height = -1.8
    else:
        source = PROJECT / 'blender/components/scission-textbook-02/scission-textbook-0.1.0.blend'
        hidden_collection = 'COLL_VESICLE_TEXTBOOK'
        membrane_height = -2.0
    bpy.ops.wm.open_mainfile(filepath=str(source))
    scene = bpy.context.scene
    # Only remove the vesicle from this new scene; keep the source unchanged.
    collection = bpy.data.collections.get(hidden_collection)
    if collection is None:
        raise ValueError('Expected vesicle collection is missing.')
    scene.collection.children.unlink(collection)
    cargo_source = PROJECT / 'blender/components/cargo-textbook-01/cargo-textbook-0.1.0.blend'
    with bpy.data.libraries.load(str(cargo_source), link=False) as (available, selected):
        selected.objects = ['MODEL_CARGO_SOLUBLE_TEXTBOOK']
    cargo = selected.objects[0]
    cargo_collection = bpy.data.collections.new('COLL_RECEIVING_LUMEN_CARGO')
    scene.collection.children.link(cargo_collection)
    cargo_collection.objects.link(cargo)
    cargo.scale = (0.23,)*3
    cargo.location = (0, -0.15, membrane_height-0.9)
    cargo['display_note'] = 'Static soluble cargo in receiving lumen. No trajectory is asserted.'
    target = Vector((0, 0, membrane_height-0.25))
    scene.camera.location = (0, -12, target.z) if view == '2d' else (3, -14, membrane_height+3.2)
    scene.camera.rotation_euler = (target-scene.camera.location).to_track_quat('-Z', 'Y').to_euler()
    scene.camera.data.ortho_scale = 8.0
    scene.render.resolution_x = 1500
    scene.render.resolution_y = 950
    scene.name = 'SEM_POST_FUSION_' + view.upper()
    scene['classification'] = 'MODEL'
    scene['review_status'] = 'REVIEW_READY'
    scene['teaching_message'] = 'The cargo is in the receiving lumen after full fusion.'
    scene['simplification'] = 'Static relaxed endpoint. The finite membrane patch is a display crop. Not a simulation.'
    scene['scale_convention'] = 'Schematic dimensions. Membrane area conservation is not quantified.'
    scene['source_membrane'] = str(source.relative_to(PROJECT))
    for transparent, suffix in [(False, 'white'), (True, 'transparent')]:
        scene.render.film_transparent = transparent
        scene.render.filepath = str(RENDERS / ('post-fusion-' + view + '-' + suffix + '.png'))
        bpy.ops.render.render(write_still=True)
    scene.render.film_transparent = False
    assert not any(obj.type == 'FONT' for obj in scene.objects)
    assert cargo.location.z + 0.3 < membrane_height - 0.19
    bpy.ops.wm.save_as_mainfile(filepath=str(OUTPUT / ('post-fusion-' + view + '-0.1.0.blend')))


def main():
    if OUTPUT.exists() or RENDERS.exists():
        raise FileExistsError('Output directory already exists.')
    OUTPUT.mkdir(parents=True)
    RENDERS.mkdir(parents=True)
    for view in ('2d', '3d'):
        build_view(view)


if __name__ == '__main__':
    main()
