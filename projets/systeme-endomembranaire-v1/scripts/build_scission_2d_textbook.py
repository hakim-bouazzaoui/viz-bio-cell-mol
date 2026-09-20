"""Render a frontal section of the static post-scission topology in Blender.

MODEL: two separated compartments. The section is a display convention.
Lipid dimensions and vesicle distance are schematic, not measured data.
"""
from pathlib import Path
from math import pi, sin, cos
import sys
import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_bud_textbook as base
from build_vesicle_textbook import PROJECT, material


def create_section(scene):
    heads = material('MAT_SECTION_HEADS_TEAL', outlined=True)
    tails_material = material('MAT_SECTION_TAILS_TEAL')
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=0.095)
    template = bpy.context.object
    sphere_vertices = [v.co.copy() for v in template.data.vertices]
    sphere_faces = [tuple(p.vertices) for p in template.data.polygons]
    bpy.data.objects.remove(template, do_unlink=True)
    total = 0
    for structure in ('VESICLE', 'DONOR'):
        collection = bpy.data.collections.new('COLL_' + structure + '_2D')
        scene.collection.children.link(collection)
        for side, label in [(1, 'CYTOSOLIC'), (-1, 'LUMINAL')]:
            vertices, faces = [], []
            tails = bpy.data.curves.new('MODEL_' + structure + '_' + label + '_TAILS', 'CURVE')
            tails.dimensions = '3D'
            tails.bevel_depth = 0.009
            tails.bevel_resolution = 2
            if structure == 'VESICLE':
                radius = 1.42 + side * 0.19
                count = round(2*pi*radius / 0.20)
                lipids = []
                for index in range(count):
                    angle = 2*pi*index/count
                    normal = Vector((cos(angle), 0, sin(angle)))
                    lipids.append((Vector((0, 0, 1.0)) + normal*radius, normal, Vector((-sin(angle), 0, cos(angle)))))
            else:
                lipids = [(Vector((-3.3+index*0.20, 0, -1.8+side*0.19)), Vector((0,0,1)), Vector((1,0,0))) for index in range(34)]
            for center, normal, tangent in lipids:
                offset = len(vertices)
                vertices.extend(tuple(center + v) for v in sphere_vertices)
                faces.extend(tuple(offset+i for i in face) for face in sphere_faces)
                for branch in (-1, 1):
                    spline = tails.splines.new('POLY')
                    spline.points.add(2)
                    for step, point in enumerate(spline.points):
                        coordinate = center - normal*side*(0.05+step*0.061) + tangent*branch*(0.027+0.004*step)
                        point.co = (*coordinate, 1)
                total += 1
            mesh = bpy.data.meshes.new('MODEL_' + structure + '_' + label + '_HEADS')
            mesh.from_pydata(vertices, [], faces)
            mesh.update()
            for face in mesh.polygons:
                face.use_smooth = True
            for suffix, data, mat in [('HEADS', mesh, heads), ('TAILS', tails, tails_material)]:
                obj = bpy.data.objects.new('MODEL_' + structure + '_' + label + '_' + suffix, data)
                collection.objects.link(obj)
                data.materials.append(mat)
                obj['classification'] = 'MODEL'
            collection.asset_mark()
    return total


def main():
    base.OUTPUT = PROJECT / 'blender/components/scission-2d-textbook-01'
    base.RENDERS = PROJECT / 'renders/components/scission-2d-textbook-01'
    base.create_bilayer = create_section
    base.main()
    scene = bpy.context.scene
    scene.name = 'SEM_POST_SCISSION_2D'
    scene['teaching_message'] = 'Vesicle and donor lumens are separate after scission.'
    scene['simplification'] = 'Frontal 2D section. Static endpoint, no scission mechanism or motion.'
    scene.camera.location = (0, -12, 0.3)
    scene.camera.rotation_euler = (Vector((0,0,0.3))-scene.camera.location).to_track_quat('-Z','Y').to_euler()
    scene.camera.data.ortho_scale = 7.8
    scene.render.resolution_x = 1500
    scene.render.resolution_y = 1100
    for transparent, name in [(False, 'scission-2d-white.png'), (True, 'scission-2d-transparent.png')]:
        scene.render.film_transparent = transparent
        scene.render.filepath = str(base.RENDERS / name)
        bpy.ops.render.render(write_still=True)
    scene.render.film_transparent = False
    bpy.ops.wm.save_as_mainfile(filepath=str(base.OUTPUT / 'scission-2d-textbook-0.1.0.blend'))


if __name__ == '__main__':
    main()
