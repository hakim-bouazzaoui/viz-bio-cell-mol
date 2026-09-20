"""Revolve the accepted bud profile into a hollow 3D membrane.

MODEL: continuous donor membrane and bud before scission.
ILLUSTRATION: an angular sector is hidden to expose the neck and lumen.
"""
import sys
from pathlib import Path
from math import pi, sin, cos
import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_bud_textbook as section
from build_vesicle_textbook import material, linear_color, PROJECT


def build_volume(scene):
    collection = bpy.data.collections.new('COLL_BUD_VOLUME_TEXTBOOK')
    scene.collection.children.link(collection)
    outer_mat = material('MAT_BUD_VOLUME_OUTER', outlined=True)
    inner_mat = outer_mat.copy()
    inner_mat.name = 'MAT_BUD_VOLUME_INNER'
    for node in inner_mat.node_tree.nodes:
        if node.type == 'VALTORGB':
            for index, stop in enumerate(node.color_ramp.elements):
                rgb = (85, 149, 155) if index < 2 else (155, 204, 208)
                stop.color = (*linear_color(rgb), 1)
    tail_mat = material('MAT_BUD_VOLUME_TAILS')
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=0.10)
    template = bpy.context.object
    head_vertices = [v.co.copy() for v in template.data.vertices]
    head_faces = [tuple(p.vertices) for p in template.data.polygons]
    bpy.data.objects.remove(template, do_unlink=True)
    profile = [point for point in section.profile_points() if point.x < -0.07]
    # Stop at the top on the left half of the accepted cross-section.
    top_index = max(range(len(profile)), key=lambda i: profile[i].y)
    profile = profile[:top_index+1]
    profile.append(Vector((0, 1.55)))
    total = 0
    for side, label, mat in [(1, 'CYTOSOLIC', outer_mat), (-1, 'LUMINAL', inner_mat)]:
        vertices, faces = [], []
        tails = bpy.data.curves.new('MODEL_BUD_VOLUME_' + label + '_TAILS', 'CURVE')
        tails.dimensions = '3D'
        tails.bevel_depth = 0.01
        tails.bevel_resolution = 2
        count = 0
        for index, point in enumerate(profile):
            tangent2 = (profile[min(index+1, len(profile)-1)] - profile[max(index-1, 0)]).normalized()
            radius = max(0, -point.x + side * 0.19 * tangent2.y)
            height = point.y + side * 0.19 * tangent2.x
            segments = max(1, round(radius * pi * 1.22 / 0.215))
            for column in range(segments + 1 if segments > 1 else 1):
                angle = -0.11*pi + 1.22*pi * column / segments
                normal = Vector((tangent2.y*cos(angle), tangent2.y*sin(angle), tangent2.x))
                across = Vector((-sin(angle), cos(angle), 0))
                center = Vector((radius*cos(angle), radius*sin(angle), height))
                offset = len(vertices)
                vertices.extend(tuple(center+v) for v in head_vertices)
                faces.extend(tuple(offset+i for i in face) for face in head_faces)
                for branch in (-1, 1):
                    spline = tails.splines.new('POLY')
                    spline.points.add(2)
                    for step, control in enumerate(spline.points):
                        p = center - normal*side*(0.045+step*0.064) + across*branch*(0.025+step*0.004)
                        control.co = (*p, 1)
                count += 1
        mesh = bpy.data.meshes.new('MODEL_BUD_VOLUME_' + label + '_HEADS')
        mesh.from_pydata(vertices, [], faces)
        mesh.update()
        for polygon in mesh.polygons:
            polygon.use_smooth = True
        for suffix, data, surface in [('HEADS', mesh, mat), ('TAILS', tails, tail_mat)]:
            obj = bpy.data.objects.new('MODEL_BUD_VOLUME_' + label + '_' + suffix, data)
            collection.objects.link(obj)
            data.materials.append(surface)
            obj['classification'] = 'MODEL'
            obj['lipid_count'] = count
        total += count
    collection.asset_mark()
    collection.asset_data.description = 'Continuous 3D membrane bud with an illustrative sector cutaway.'
    return total


def main():
    section.OUTPUT = PROJECT / 'blender/components/bud-volume-textbook-01'
    section.RENDERS = PROJECT / 'renders/components/bud-volume-textbook-01'
    section.create_bilayer = build_volume
    # Reuse the accepted profile, material builder and export setup.
    section.main()
    scene = bpy.context.scene
    scene.name = 'SEM_BUD_VOLUME_TEXTBOOK'
    scene['simplification'] = 'Surface of revolution of the accepted profile. Front sector hidden, not a biological pore.'
    scene.camera.location = (4.8, -12, 5.5)
    scene.camera.rotation_euler = (Vector((0, 0.3, -0.4))-scene.camera.location).to_track_quat('-Z', 'Y').to_euler()
    scene.camera.data.ortho_scale = 8.8
    scene.render.resolution_y = 1250
    for transparent, filename in [(False, 'bud-white.png'), (True, 'bud-transparent.png')]:
        scene.render.film_transparent = transparent
        scene.render.filepath = str(section.RENDERS / filename)
        bpy.ops.render.render(write_still=True)
    scene.render.film_transparent = False
    bpy.ops.wm.save_as_mainfile(filepath=str(section.OUTPUT / 'bud-textbook-0.1.0.blend'))


if __name__ == '__main__':
    main()
