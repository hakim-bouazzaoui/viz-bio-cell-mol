"""Show the separated membrane topology after scission, without dynamics.

Reuse the vesicle geometry. The donor membrane is resealed below it.
Display cutaways are not biological openings.
"""
from pathlib import Path
from math import pi, sin, cos
import sys
import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_bud_textbook as base
from build_vesicle_textbook import PROJECT, material


def create_components(scene):
    collection = bpy.data.collections.new('COLL_DONOR_RESEALED')
    scene.collection.children.link(collection)
    head_mat = material('MAT_DONOR_HEADS', outlined=True)
    tail_mat = material('MAT_DONOR_TAILS')
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=0.10)
    template = bpy.context.object
    vertex_template = [v.co.copy() for v in template.data.vertices]
    face_template = [tuple(p.vertices) for p in template.data.polygons]
    bpy.data.objects.remove(template, do_unlink=True)
    count = 0
    for side, label in [(1, 'CYTOSOLIC'), (-1, 'LUMINAL')]:
        vertices, faces = [], []
        tails = bpy.data.curves.new('MODEL_DONOR_' + label + '_TAILS', 'CURVE')
        tails.dimensions = '3D'
        tails.bevel_depth = 0.01
        tails.bevel_resolution = 2
        for row in range(18):
            radius = row * 0.20
            segments = max(1, round(radius * 1.22*pi / 0.215))
            for column in range(segments + 1 if row else 1):
                angle = -0.11*pi + 1.22*pi * column / segments
                center = Vector((radius*cos(angle), radius*sin(angle), -2 + side*0.19))
                offset = len(vertices)
                vertices.extend(tuple(center+v) for v in vertex_template)
                faces.extend(tuple(offset+i for i in face) for face in face_template)
                for branch in (-1, 1):
                    spline = tails.splines.new('POLY')
                    spline.points.add(2)
                    for step, point in enumerate(spline.points):
                        p = center + Vector((branch*(0.025+step*0.004), 0, -side*(0.045+0.064*step)))
                        point.co = (*p, 1)
                count += 1
        mesh = bpy.data.meshes.new('MODEL_DONOR_' + label + '_HEADS')
        mesh.from_pydata(vertices, [], faces)
        mesh.update()
        for polygon in mesh.polygons:
            polygon.use_smooth = True
        for suffix, data, mat in [('HEADS', mesh, head_mat), ('TAILS', tails, tail_mat)]:
            obj = bpy.data.objects.new('MODEL_DONOR_' + label + '_' + suffix, data)
            collection.objects.link(obj)
            data.materials.append(mat)
    collection.asset_mark()
    source = PROJECT / 'blender/components/vesicle-textbook-04/vesicle-textbook-0.1.0.blend'
    with bpy.data.libraries.load(str(source), link=False) as (available, selected):
        selected.collections = ['COLL_VESICLE_TEXTBOOK']
    vesicle = selected.collections[0]
    scene.collection.children.link(vesicle)
    for obj in vesicle.objects:
        obj.scale = (0.52,)*3
        obj.location = (0, 0, 1.45)
    scene['reused_vesicle'] = str(source.relative_to(PROJECT))
    scene['scale_convention'] = 'Vesicle display scale 0.52. Lipid scale is not preserved between components.'
    return count


def main():
    base.OUTPUT = PROJECT / 'blender/components/scission-textbook-02'
    base.RENDERS = PROJECT / 'renders/components/scission-textbook-02'
    base.create_bilayer = create_components
    base.main()
    scene = bpy.context.scene
    scene.name = 'SEM_POST_SCISSION_TEXTBOOK'
    scene['teaching_message'] = 'Vesicle and donor lumens are separate after scission.'
    scene['simplification'] = 'Static endpoint only. Both front cutaways are display conventions. No scission machinery or dynamics.'
    scene.camera.location = (3, -14, 4)
    scene.camera.rotation_euler = (Vector((0, 0.3, 0.2))-scene.camera.location).to_track_quat('-Z', 'Y').to_euler()
    scene.camera.data.ortho_scale = 9.4
    scene.render.resolution_y = 1250
    for transparent, filename in [(False, 'scission-white.png'), (True, 'scission-transparent.png')]:
        scene.render.film_transparent = transparent
        scene.render.filepath = str(base.RENDERS / filename)
        bpy.ops.render.render(write_still=True)
    scene.render.film_transparent = False
    bpy.ops.wm.save_as_mainfile(filepath=str(base.OUTPUT / 'scission-textbook-0.1.0.blend'))


if __name__ == '__main__':
    main()
