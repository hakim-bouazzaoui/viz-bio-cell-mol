"""Build a generic single-pass polypeptide, not a named molecular structure.

One continuous chain crosses a bilayer once. Helix turns and dimensions
are schematic. Extramembrane curves do not assert folded domains.
"""
from pathlib import Path
from math import pi, sin, cos
import sys
import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_vesicle_textbook import PROJECT, material, linear_color

OUT = PROJECT / 'blender/components/single-pass-textbook-03'
RENDERS = PROJECT / 'renders/components/single-pass-textbook-03'
SEGMENT_CENTERS = (0,)
VOLUME_DEPTHS = tuple(i*0.22 for i in range(-4,5))
CUTAWAY_HALF_WIDTH = 0.55


def curve_object(name, points, radius, mat, collection):
    data = bpy.data.curves.new(name, 'CURVE')
    data.dimensions = '3D'
    data.bevel_depth = radius
    data.bevel_resolution = 4
    spline = data.splines.new('POLY')
    spline.points.add(len(points)-1)
    for point, coordinate in zip(spline.points, points):
        point.co = (*coordinate, 1)
    obj = bpy.data.objects.new(name, data)
    collection.objects.link(obj)
    data.materials.append(mat)
    return obj


def membrane(collection, volume):
    heads = material('MAT_MEMBRANE_TEAL', outlined=True)
    tails = material('MAT_LIPID_TAILS')
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=0.10)
    template = bpy.context.object
    base_vertices = [v.co.copy() for v in template.data.vertices]
    base_faces = [tuple(p.vertices) for p in template.data.polygons]
    bpy.data.objects.remove(template, do_unlink=True)
    vertices, faces = [], []
    depths = VOLUME_DEPTHS if volume else [0]
    for y in depths:
        for index in range(-14,15):
            x = index*0.22
            # Hide the front sector to reveal the protein, not to model a pore.
            if volume and any(abs(x-center) < CUTAWAY_HALF_WIDTH for center in SEGMENT_CENTERS) and y < 0.25:
                continue
            if any(abs(x-center) < 0.25 for center in SEGMENT_CENTERS) and abs(y) < 0.25:
                continue
            for side in (-1,1):
                center = Vector((x,y,side*0.35))
                offset = len(vertices)
                vertices.extend(tuple(center+v) for v in base_vertices)
                faces.extend(tuple(offset+i for i in face) for face in base_faces)
                for branch in (-1,1):
                    points = [(x+branch*(0.03+i*0.005),y,side*(0.30-i*0.09)) for i in range(4)]
                    curve_object('MODEL_LIPID_TAIL', points, 0.009, tails, collection)
    mesh = bpy.data.meshes.new('MODEL_MEMBRANE_HEADS')
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    for face in mesh.polygons:
        face.use_smooth = True
    obj = bpy.data.objects.new('MODEL_MEMBRANE_HEADS', mesh)
    collection.objects.link(obj)
    mesh.materials.append(heads)


def bezier_points(a,b,c,d,count=70):
    a,b,c,d = [Vector(p) for p in (a,b,c,d)]
    return [a*(1-t)**3+b*3*t*(1-t)**2+c*3*t*t*(1-t)+d*t**3 for t in [i/count for i in range(count)]]


def protein(collection, points_override=None):
    mat = material('MAT_PROTEIN_BLUE', outlined=True)
    for node in mat.node_tree.nodes:
        if node.type == 'VALTORGB':
            for index, stop in enumerate(node.color_ramp.elements):
                stop.color = (*linear_color((26,86,127) if index<2 else (85,160,206)),1)
    upper = [((-1.65,0,1.8),(-1.0,0,1.3),(-1.3,0,2.1),(-0.65,0,1.8)),
             ((-0.65,0,1.8),(0.1,0,1.5),(-0.65,0,0.9),(0.13,0,0.52))]
    points = []
    for segment in upper:
        points.extend(bezier_points(*segment))
    for index in range(241):
        t = index/240
        angle = 6*pi*t
        points.append(Vector((0.13*cos(angle),0.13*sin(angle),0.52-1.04*t)))
    lower = [((0.13,0,-0.52),(0.3,0,-0.9),(1.6,0,-0.6),(1.45,0,-1.2)),
             ((1.45,0,-1.2),(1.3,0,-1.7),(0.4,0,-1.1),(0.45,0,-1.7)),
             ((0.45,0,-1.7),(0.5,0,-2.0),(1.3,0,-1.8),(1.5,0,-2.0))]
    for segment in lower:
        points.extend(bezier_points(*segment))
    points.append(Vector(lower[-1][-1]))
    if points_override is not None:
        points = points_override
    obj = curve_object('MODEL_SINGLE_PASS_CHAIN',points,0.047,mat,collection)
    hydrophobic = mat.copy()
    hydrophobic.name = 'MAT_HYDROPHOBIC_TM_GREEN'
    for node in hydrophobic.node_tree.nodes:
        if node.type == 'VALTORGB':
            for index, stop in enumerate(node.color_ramp.elements):
                rgb = (0, 100, 62) if index < 2 else (0, 177, 80)
                stop.color = (*linear_color(rgb), 1)
    obj.data.materials.append(hydrophobic)
    # Split at the interfaces while retaining shared endpoints and continuity.
    expanded = [points[0]]
    for previous, current in zip(points, points[1:]):
        crossings = []
        for boundary in (0.35, -0.35):
            if (previous.z-boundary)*(current.z-boundary) < 0:
                fraction = (boundary-previous.z)/(current.z-previous.z)
                crossings.append((fraction, previous.lerp(current, fraction)))
        expanded.extend(point for fraction, point in sorted(crossings, key=lambda item:item[0]))
        expanded.append(current)
    groups = []
    for previous, current in zip(expanded, expanded[1:]):
        material_index = int(abs((previous.z+current.z)*0.5) <= 0.350001)
        if not groups or groups[-1][0] != material_index:
            groups.append((material_index, [previous, current]))
        else:
            groups[-1][1].append(current)
    obj.data.splines.clear()
    for material_index, coordinates in groups:
        spline = obj.data.splines.new('POLY')
        spline.points.add(len(coordinates)-1)
        spline.material_index = material_index
        for point, coordinate in zip(spline.points, coordinates):
            point.co = (*coordinate, 1)
    obj['hydrophobic_segment'] = 'Green segment spans the bilayer. Color follows course PDF page 31.'
    obj['classification'] = 'MODEL'
    obj['simplification'] = 'Generic topology. No named protein, atomic data or folded domain is asserted.'
    obj.asset_mark()


def build(view):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    collection = bpy.data.collections.new('COLL_SINGLE_PASS_TEXTBOOK')
    scene.collection.children.link(collection)
    membrane(collection,view=='3d')
    protein(collection)
    collection.asset_mark()
    camera_data = bpy.data.cameras.new('CAM_SINGLE_PASS_ORTHOGRAPHIC')
    camera = bpy.data.objects.new('CAM_SINGLE_PASS_ORTHOGRAPHIC',camera_data)
    scene.collection.objects.link(camera)
    camera.location = (0,-12,0) if view=='2d' else (2.0,-12,3.5)
    camera.rotation_euler = (-camera.location).to_track_quat('-Z','Y').to_euler()
    camera_data.type = 'ORTHO'
    camera_data.ortho_scale = 7.4
    scene.camera = camera
    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 1500
    scene.render.resolution_y = 1100
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGBA'
    scene.view_settings.view_transform = 'Standard'
    world = bpy.data.worlds.new('WORLD_WHITE')
    world.use_nodes = True
    world.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1)
    scene.world = world
    scene['review_status']='REVIEW_READY'
    scene['teaching_message']='One continuous polypeptide crosses the bilayer once.'
    scene['simplification']='Generic schematic topology, not structural data. No insertion process is shown.'
    for transparent,suffix in [(False,'white'),(True,'transparent')]:
        scene.render.film_transparent=transparent
        scene.render.filepath=str(RENDERS / ('single-pass-'+view+'-'+suffix+'.png'))
        bpy.ops.render.render(write_still=True)
    scene.render.film_transparent=False
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT / ('single-pass-'+view+'-0.1.0.blend')),compress=True)


if __name__=='__main__':
    if OUT.exists():
        raise FileExistsError('Output already exists.')
    OUT.mkdir(parents=True)
    RENDERS.mkdir(parents=True)
    for view in ('2d','3d'):
        build(view)
