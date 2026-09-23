"""Assemble paired static views before contact, without docking machinery."""
from pathlib import Path
import bpy
from mathutils import Vector

PROJECT = Path(__file__).resolve().parents[1]
OUT = PROJECT / 'blender/components/approach-textbook-01'
RENDERS = PROJECT / 'renders/components/approach-textbook-01'


def main():
    if OUT.exists():
        raise FileExistsError('Output already exists.')
    OUT.mkdir(parents=True)
    RENDERS.mkdir(parents=True)
    for view in ('2d', '3d'):
        relative = 'scission-2d-textbook-01/scission-2d-textbook-0.1.0.blend' if view == '2d' else 'scission-textbook-02/scission-textbook-0.1.0.blend'
        bpy.ops.wm.open_mainfile(filepath=str(PROJECT / 'blender/components' / relative))
        scene = bpy.context.scene
        collection = bpy.data.collections['COLL_VESICLE_2D' if view == '2d' else 'COLL_VESICLE_TEXTBOOK']
        for obj in collection.objects:
            obj.location.z -= 0.50 if view == '2d' else 0.4
        cargo_source = PROJECT / 'blender/components/cargo-textbook-01/cargo-textbook-0.1.0.blend'
        with bpy.data.libraries.load(str(cargo_source), link=False) as (available, selected):
            selected.objects = ['MODEL_CARGO_SOLUBLE_TEXTBOOK']
        cargo = selected.objects[0]
        scene.collection.objects.link(cargo)
        cargo.scale = (0.23,)*3
        cargo.location = (0, -0.08, 0.5 if view == '2d' else 1.05)
        target = Vector((0,0,-0.3 if view == '2d' else 0.0))
        scene.camera.location = (0,-12,target.z) if view == '2d' else (2,-14,1.8)
        scene.camera.rotation_euler = (target-scene.camera.location).to_track_quat('-Z','Y').to_euler()
        scene.camera.data.ortho_scale = 8.4
        scene.render.resolution_x = 1500
        scene.render.resolution_y = 1150
        scene['review_status'] = 'REVIEW_READY'
        scene['teaching_message'] = 'Cargo remains enclosed before fusion. The two membranes are separate.'
        scene['simplification'] = 'Static approach only, not docking. No SNAREs, tethers, motion or binding are shown.'
        scene.name = 'SEM_APPROACH_' + view.upper()
        for transparent, suffix in [(False,'white'),(True,'transparent')]:
            scene.render.film_transparent = transparent
            scene.render.filepath = str(RENDERS / ('approach-'+view+'-'+suffix+'.png'))
            bpy.ops.render.render(write_still=True)
        scene.render.film_transparent = False
        bpy.ops.wm.save_as_mainfile(filepath=str(OUT / ('approach-'+view+'-0.1.0.blend')), compress=True)


if __name__ == '__main__':
    main()
