"""Refine only the 3D multipass view. Preserve the existing frontal view."""
import sys
from pathlib import Path
from math import sin, pi
import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_single_pass_textbook as single
from build_multi_pass_textbook import build_chain
from build_vesicle_textbook import linear_color

OUT = single.PROJECT / 'blender/components/multi-pass-textbook-02'
RENDERS = single.PROJECT / 'renders/components/multi-pass-textbook-02'


def main():
    if OUT.exists() or RENDERS.exists():
        raise FileExistsError('Output already exists.')
    OUT.mkdir(parents=True)
    RENDERS.mkdir(parents=True)
    single.OUT = OUT
    single.RENDERS = RENDERS
    single.VOLUME_DEPTHS = (-0.44,-0.22,0,0.22,0.44)
    single.CUTAWAY_HALF_WIDTH = 0.30
    single.SEGMENT_CENTERS = (-1.1,0,1.1)
    single.protein = build_chain
    single.build('3d')
    scene = bpy.context.scene
    scene.name = 'SEM_MULTI_PASS_VOLUME_REVISED'
    bpy.data.collections['COLL_SINGLE_PASS_TEXTBOOK'].name = 'COLL_MULTI_PASS_TEXTBOOK'
    chain = bpy.data.objects['MODEL_MULTI_PASS_CHAIN']
    for spline in chain.data.splines:
        for point in spline.points:
            x,y,z,w = point.co
            # Add shallow depth only outside the helices; keep connections fixed.
            if abs(z) > 0.52:
                amount = min(1.0,(abs(z)-0.52)/0.55)
                point.co.y += 0.24*amount*sin(1.8*x + (0 if z>0 else pi/2))
    for mat in chain.data.materials:
        for node in mat.node_tree.nodes:
            if node.type == 'VALTORGB':
                ramp = node.color_ramp
                green = 'HYDROPHOBIC' in mat.name
                ramp.elements[-1].color = (*linear_color((15,182,86) if green else (95,169,211)),1)
                ramp.elements[-2].color = (*linear_color((0,143,64) if green else (56,133,179)),1)
    scene.camera.location = (1.2,-12,3.5)
    scene.camera.rotation_euler = (-scene.camera.location).to_track_quat('-Z','Y').to_euler()
    scene['review_status'] = 'REVIEW_READY'
    scene['teaching_message'] = 'One chain crosses the membrane through three green hydrophobic segments.'
    scene['cutaway'] = 'Three narrow local front windows expose the helices. These are not pores.'
    scene['simplification'] = 'Generic topology. Shallow loop depth and soft material shading aid spatial reading, not structural precision.'
    assert len([s for s in chain.data.splines if s.material_index == 1]) == 3
    assert not any(o.type=='FONT' for o in scene.objects)
    for transparent,suffix in [(False,'white'),(True,'transparent')]:
        scene.render.film_transparent = transparent
        scene.render.filepath = str(RENDERS / ('multi-pass-3d-'+suffix+'.png'))
        bpy.ops.render.render(write_still=True)
    scene.render.film_transparent = False
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT / 'multi-pass-3d-0.1.1.blend'),compress=True)


if __name__=='__main__':
    main()
