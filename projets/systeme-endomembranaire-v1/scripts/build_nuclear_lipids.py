"""Add explicit lipid symbols to the existing nuclear-envelope fragment.

Two leaflets follow each membrane mid-surface, including the pore rim.
Heads face aqueous spaces. Paired tails point toward the bilayer core.
This is a teaching MODEL, not a measured lipid composition or packing.
"""
from pathlib import Path
from math import pi,sin,cos,ceil
import sys
import json
import bpy
from mathutils import Vector

sys.path.insert(0,str(Path(__file__).resolve().parent))
from build_er_lobes_tutorial import shaded_material
from build_nuclear_envelope_section import flat_material

PROJECT = Path(__file__).resolve().parents[1]
SOURCE = PROJECT/'blender/components/nuclear-envelope-03'
OUT = PROJECT/'blender/components/nuclear-envelope-lipids-01'
RENDERS = PROJECT/'renders/components/nuclear-envelope-lipids-01'


def profile_samples():
    points = [Vector((3.2,.44)),Vector((1.12,.44))]
    points += [Vector((1.12-.38*sin(pi*i/256),.44*cos(pi*i/256))) for i in range(1,257)]
    points.append(Vector((3.2,-.44)))
    lengths = [0.0]
    for a,b in zip(points,points[1:]):
        lengths.append(lengths[-1]+(b-a).length)
    samples = []
    count = ceil(lengths[-1]/.105)
    segment = 0
    for index in range(count+1):
        distance = lengths[-1]*index/count
        while segment<len(points)-2 and lengths[segment+1]<distance:
            segment += 1
        fraction = (distance-lengths[segment])/(lengths[segment+1]-lengths[segment])
        point = points[segment].lerp(points[segment+1],fraction)
        tangent = (points[segment+1]-points[segment]).normalized()
        samples.append((point,tangent))
    return samples


def lipids(collection,flat,head_mat,tail_mat):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=.035)
    template = bpy.context.object
    sphere_vertices = [vertex.co.copy() for vertex in template.data.vertices]
    sphere_faces = [tuple(face.vertices) for face in template.data.polygons]
    bpy.data.objects.remove(template,do_unlink=True)
    vertices,faces = [],[]
    tails = bpy.data.curves.new('MODEL_LIPID_TAILS','CURVE')
    tails.dimensions = '3D'
    tails.bevel_depth = .009
    tails.bevel_resolution = 2
    count = 0
    for point,tangent2 in profile_samples():
        radius,z = point
        angles = [0,pi] if flat else [pi*i/max(1,ceil(pi*radius/.11)) for i in range(ceil(pi*radius/.11)+1)]
        for angle in angles:
            middle = Vector((radius*cos(angle),radius*sin(angle),z))
            tangent = Vector((tangent2.x*cos(angle),tangent2.x*sin(angle),tangent2.y))
            normal = Vector((-tangent2.y*cos(angle),-tangent2.y*sin(angle),tangent2.x))
            for leaflet in (-1,1):
                outward = normal*leaflet
                head = middle+outward*.105
                offset = len(vertices)
                vertices.extend(tuple(head+v) for v in sphere_vertices)
                faces.extend(tuple(offset+i for i in face) for face in sphere_faces)
                for side in (-1,1):
                    spline = tails.splines.new('POLY')
                    spline.points.add(3)
                    for index,(depth,bend) in enumerate(((.025,0),(.048,0),(.073,.008),(.095,.004))):
                        coordinate = head-outward*depth+tangent*(side*.013+bend*side)
                        spline.points[index].co = (*coordinate,1)
                count += 1
    mesh = bpy.data.meshes.new('MODEL_LIPID_HEADS_MESH')
    mesh.from_pydata(vertices,[],faces)
    for polygon in mesh.polygons:
        polygon.use_smooth = True
    for name,data,mat in [('MODEL_LIPID_HEADS',mesh,head_mat),('MODEL_LIPID_TAILS',tails,tail_mat)]:
        obj = bpy.data.objects.new(name,data)
        collection.objects.link(obj)
        data.materials.append(mat)
        obj['classification'] = 'MODEL'
    return count


def build(view):
    bpy.ops.wm.open_mainfile(filepath=str(SOURCE/f'nuclear-envelope-{view}-0.1.0.blend'))
    scene = bpy.context.scene
    # Keep the simpler validated representation intact in a hidden collection.
    old = bpy.data.collections['COLL_NUCLEAR_ENVELOPE_MEMBRANES']
    old.hide_render = True
    old.hide_viewport = True
    collection = bpy.data.collections.new('COLL_NUCLEAR_ENVELOPE_LIPIDS')
    scene.collection.children.link(collection)
    flat = view=='2d'
    head = flat_material('MAT_HYDROPHILIC_HEAD_2D',(70,146,156)) if flat else shaded_material('MAT_HYDROPHILIC_HEAD',(37,109,120),(155,208,214))
    tail = flat_material('MAT_HYDROPHOBIC_TAIL',(63,109,117))
    count = lipids(collection,flat,head,tail)
    # Shift only the abstract pore symbol inward to reveal the curved leaflets.
    for obj in bpy.data.collections['COLL_NUCLEAR_PORE_ABSTRACT'].objects:
        if obj.type=='MESH':
            for vertex in obj.data.vertices:
                r = (vertex.co.x**2+vertex.co.y**2)**.5
                if r>0:
                    vertex.co.x *= (r-.19)/r
                    vertex.co.y *= (r-.19)/r
        elif obj.type=='CURVE':
            for spline in obj.data.splines:
                for point in spline.points:
                    point.co.x += -.19 if point.co.x>0 else .19
    collection.asset_mark()
    scene['asset_id'] = 'MODEL_NUCLEAR_ENVELOPE_LIPIDS'
    scene['review_status'] = 'REVIEW_READY'
    scene['teaching_message'] = 'Two bilayers, each with two leaflets; hydrophilic heads face water and hydrophobic tails face the core.'
    scene['simplifications'] = 'Generic phospholipid symbols. Packing and proportions exaggerated. Cholesterol, lipid diversity, membrane proteins, lamina and FG barrier omitted. Purple pore sleeve remains an abstract symbol, not molecular data.'
    scene['topology'] = 'Leaflets follow the continuous membrane around the pore. The space between the two bilayers is aqueous perinuclear space, not hydrophobic membrane core.'
    scene['source'] = 'https://www.ncbi.nlm.nih.gov/books/NBK9898/ ; https://www.ncbi.nlm.nih.gov/books/NBK26932/'
    scene['lipid_symbols'] = count
    scene.render.resolution_x = 2200
    scene.render.resolution_y = 1400 if not flat else 950
    scene.camera.data.ortho_scale = 7.8
    scene.name = 'SEM_NUCLEAR_ENVELOPE_LIPIDS_'+view.upper()
    for transparent,suffix in [(False,'white'),(True,'transparent')]:
        scene.render.film_transparent = transparent
        scene.render.filepath = str(RENDERS/f'nuclear-lipids-{view}-{suffix}.png')
        bpy.ops.render.render(write_still=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT/f'nuclear-lipids-{view}-0.1.0.blend'),compress=True)
    return {'view':view,'lipid_symbols':count,'text_objects':sum(obj.type=='FONT' for obj in scene.objects)}


if __name__ == '__main__':
    if OUT.exists() or RENDERS.exists():
        raise FileExistsError('Draft already exists.')
    OUT.mkdir(parents=True)
    RENDERS.mkdir(parents=True)
    checks = [build(view) for view in ('2d','3d')]
    (RENDERS/'checks.json').write_text(json.dumps(checks,indent=2)+'\n')
