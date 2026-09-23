"""Build paired static views of a fusion pore using accepted topology.

The connected topology is shared with the bud model. This is intentional:
geometry alone does not encode the direction of membrane remodeling.
No hemifusion, SNARE action, cargo trajectory or kinetics are asserted.
"""
from pathlib import Path
import sys
import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_bud_textbook as section
from build_vesicle_textbook import PROJECT

OUTPUT = PROJECT / 'blender/components/fusion-pore-textbook-01'
RENDERS = PROJECT / 'renders/components/fusion-pore-textbook-01'
ROOT = PROJECT.parents[1]


def add_cargo(scene):
    source = PROJECT / 'blender/components/cargo-textbook-01/cargo-textbook-0.1.0.blend'
    with bpy.data.libraries.load(str(source), link=False) as (available, selected):
        selected.objects = ['MODEL_CARGO_SOLUBLE_TEXTBOOK']
    cargo = selected.objects[0]
    collection = bpy.data.collections.new('COLL_SOLUBLE_CARGO_CONTEXT')
    scene.collection.children.link(collection)
    collection.objects.link(cargo)
    cargo.scale = (0.23,)*3
    cargo.location = (0, -0.08, 0.15)
    cargo['display_note'] = 'Static soluble cargo in the vesicle lumen; no trajectory or flux is shown.'


def export_view(view):
    scene = bpy.context.scene
    scene.name = 'SEM_FUSION_PORE_' + view.upper()
    scene['classification'] = 'MODEL'
    scene['review_status'] = 'REVIEW_READY'
    scene['teaching_message'] = 'The open fusion pore connects the vesicle lumen to the receiving compartment.'
    scene['simplification'] = 'Static pore topology only. Not a simulation or a molecular fusion mechanism.'
    scene['reuse_basis'] = 'Accepted bud topology reused intentionally. Geometry does not encode event direction.'
    add_cargo(scene)
    target = Vector((0, 0.2, -0.5))
    scene.camera.location = (0, -12, -0.5) if view == '2d' else (4.8, -12, 5.5)
    scene.camera.rotation_euler = (target-scene.camera.location).to_track_quat('-Z', 'Y').to_euler()
    scene.camera.data.ortho_scale = 8.8
    scene.render.resolution_x = 1500
    scene.render.resolution_y = 1200
    for transparent, suffix in [(False, 'white'), (True, 'transparent')]:
        scene.render.film_transparent = transparent
        scene.render.filepath = str(RENDERS / ('fusion-' + view + '-' + suffix + '.png'))
        bpy.ops.render.render(write_still=True)
    scene.render.film_transparent = False
    bpy.ops.wm.save_as_mainfile(filepath=str(OUTPUT / ('fusion-pore-' + view + '-0.1.0.blend')))


def main():
    if OUTPUT.exists() or RENDERS.exists():
        raise FileExistsError('Output directory already exists.')
    # Reuse the section builder with one depth row for the frontal view.
    section.OUTPUT = OUTPUT
    section.RENDERS = RENDERS
    section.LIPID_DEPTHS = (0,)
    section.main()
    export_view('2d')
    source = ROOT / 'assets/cell_components/bud-volume-textbook-0.1.0.blend'
    bpy.ops.wm.open_mainfile(filepath=str(source))
    export_view('3d')


if __name__ == '__main__':
    main()
