"""Build a generic three-pass chain with green hydrophobic segments.

One chain has two termini and alternating luminal and cytosolic loops.
Helix turns and loops are schematic, not molecular structure data.
"""
import sys
from pathlib import Path
from math import pi, sin, cos
import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_single_pass_textbook as single

OUT = single.PROJECT / 'blender/components/multi-pass-textbook-01'
RENDERS = single.PROJECT / 'renders/components/multi-pass-textbook-01'
original_protein = single.protein


def build_chain(collection):
    points = single.bezier_points((-2.3,0,1.5),(-1.5,0,2.1),(-1.9,0,0.8),(-0.97,0,0.52))
    centers = (-1.1,0,1.1)
    for index, center in enumerate(centers):
        downward = index != 1
        for step in range(241):
            t = step/240
            # Reverse the angular progression for an upward chain traversal.
            angle = (1 if downward else -1)*6*pi*t
            height = 0.52-1.04*t if downward else -0.52+1.04*t
            points.append(Vector((center+0.13*cos(angle),0.13*sin(angle),height)))
        if index == 0:
            points.extend(single.bezier_points((-0.97,0,-0.52),(-0.97,0,-1.55),(0.13,0,-1.55),(0.13,0,-0.52)))
        elif index == 1:
            points.extend(single.bezier_points((0.13,0,0.52),(0.13,0,1.6),(1.23,0,1.6),(1.23,0,0.52)))
    points.extend(single.bezier_points((1.23,0,-0.52),(1.2,0,-1.5),(2.4,0,-0.8),(2.2,0,-1.6)))
    points.append(Vector((2.2,0,-1.6)))
    original_protein(collection,points_override=points)
    chain = bpy.data.objects['MODEL_SINGLE_PASS_CHAIN']
    chain.name = 'MODEL_MULTI_PASS_CHAIN'
    chain['hydrophobic_segment'] = 'Three green membrane spans. Color follows the course convention.'
    chain['topology'] = 'One continuous chain; three crossings; two termini on opposite sides.'


def main():
    if OUT.exists() or RENDERS.exists():
        raise FileExistsError('Output already exists.')
    OUT.mkdir(parents=True)
    RENDERS.mkdir(parents=True)
    single.OUT = OUT
    single.RENDERS = RENDERS
    single.SEGMENT_CENTERS = (-1.1,0,1.1)
    single.protein = build_chain
    for view in ('2d','3d'):
        single.build(view)
        scene = bpy.context.scene
        scene.name = 'SEM_MULTI_PASS_' + view.upper()
        scene['teaching_message'] = 'One continuous polypeptide crosses the membrane three times.'
        scene['review_status'] = 'REVIEW_READY'
        collection = bpy.data.collections['COLL_SINGLE_PASS_TEXTBOOK']
        collection.name = 'COLL_MULTI_PASS_TEXTBOOK'
        for transparent, suffix in [(False,'white'),(True,'transparent')]:
            scene.render.film_transparent = transparent
            scene.render.filepath = str(RENDERS / ('multi-pass-'+view+'-'+suffix+'.png'))
            bpy.ops.render.render(write_still=True)
        scene.render.film_transparent = False
        bpy.ops.wm.save_as_mainfile(filepath=str(OUT / ('multi-pass-'+view+'-0.1.0.blend')),compress=True)


if __name__ == '__main__':
    main()
