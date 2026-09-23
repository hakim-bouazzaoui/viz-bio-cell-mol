"""Create a paired schematic Golgi stack with distinct cisternal lumens.

MODEL: five curved cisternae and separate cis/trans tubular networks.
No molecular structure, measured geometry, or transport simulation is used.
"""
from pathlib import Path
from math import sin, cos, pi
import sys
import bpy
import bmesh
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_er_lobes_tutorial import shaded_material
from build_nuclear_envelope_section import flat_material
from build_rab_tether_textbook import tube
from import_er_provided import white_background

PROJECT = Path(__file__).resolve().parents[1]
OUT = PROJECT/'blender/components/golgi-01'
RENDERS = PROJECT/'renders/components/golgi-01'
WIDTHS = [2.55,2.8,2.9,2.7,2.4]
COLORS = [(78,158,180),(65,153,167),(53,146,148),(44,137,131),(37,126,116)]


def position(layer, latitude, longitude):
    radial = cos(latitude)
    x = WIDTHS[layer]*radial*cos(longitude)
    y = 1.3*radial*sin(longitude)
    arch = .36*(1-(x/WIDTHS[layer])**2)-.07*(y/1.3)**2
    z = 1.1-layer*.56+arch+.13*sin(latitude)*(1+.9*radial**10)
    return (x,y,z)


def section_profile(layer):
    points = []
    for i in range(160):
        angle = 2*pi*i/160
        x = WIDTHS[layer]*cos(angle)
        arch = .36*(1-(x/WIDTHS[layer])**2)
        z = 1.1-layer*.56+arch+.13*sin(angle)*(1+.9*abs(cos(angle))**10)
        points.append((x,0,z))
    return points


def cisterna(collection, layer, flat):
    rgb = COLORS[layer]
    pale = tuple(round(c*.18+255*.82) for c in rgb)
    if flat:
        profile = section_profile(layer)
        curve = bpy.data.curves.new(f'MODEL_CISTERNA_{layer+1}_LUMEN','CURVE')
        curve.dimensions = '2D'
        curve.fill_mode = 'BOTH'
        spline = curve.splines.new('POLY')
        spline.points.add(len(profile)-1)
        spline.use_cyclic_u = True
        for point,(x,y,z) in zip(spline.points,profile):
            point.co = (x,z,0,1)
        obj = bpy.data.objects.new(curve.name,curve)
        collection.objects.link(obj)
        obj.rotation_euler.x = pi/2
        curve.materials.append(flat_material('MAT_LUMEN_'+str(layer),pale))
        border = tube(collection,f'MODEL_CISTERNA_{layer+1}_MEMBRANE',profile+[profile[0]],.035,
                      flat_material('MAT_MEMBRANE_'+str(layer),rgb))
        border.location.y = -.045
    else:
        latitudes, angles = 48,96
        vertices = [position(layer,-pi/2+pi*i/latitudes,pi*j/angles)
                    for i in range(latitudes+1) for j in range(angles+1)]
        faces = []
        for i in range(latitudes):
            for j in range(angles):
                a = i*(angles+1)+j
                faces.append((a,a+1,a+angles+2,a+angles+1))
        mesh = bpy.data.meshes.new(f'MODEL_CISTERNA_{layer+1}_MEMBRANE_MESH')
        mesh.from_pydata(vertices,[],faces)
        edit = bmesh.new()
        edit.from_mesh(mesh)
        bmesh.ops.remove_doubles(edit,verts=list(edit.verts),dist=.0001)
        bmesh.ops.recalc_face_normals(edit,faces=list(edit.faces))
        edit.to_mesh(mesh)
        edit.free()
        obj = bpy.data.objects.new(f'MODEL_CISTERNA_{layer+1}_CUTAWAY',mesh)
        collection.objects.link(obj)
        dark = tuple(int(c*.7) for c in rgb)
        light = tuple(int(c*.68+255*.32) for c in rgb)
        mesh.materials.append(shaded_material('MAT_GOLGI_'+str(layer),dark,light))
        mesh.materials.append(flat_material('MAT_LUMEN_'+str(layer),pale))
        mesh.materials.append(flat_material('MAT_CUT_EDGE_'+str(layer),rgb))
        for face in mesh.polygons:
            face.use_smooth = True
        solid = obj.modifiers.new('Membrane shell with open display cut','SOLIDIFY')
        solid.thickness = .035
        solid.offset = -1
        solid.material_offset = 1
        solid.material_offset_rim = 2
    collection['region'] = 'cis' if layer==0 else ('trans' if layer==4 else 'medial')
    collection['classification'] = 'MODEL'
    collection.asset_mark()


def network(scene, flat, trans):
    name = 'TGN' if trans else 'CGN'
    collection = bpy.data.collections.new('COLL_MODEL_'+name)
    scene.collection.children.link(collection)
    z = -1.96 if trans else 2.16
    rgb = (37,126,116) if trans else (78,158,180)
    paths = [
        [(-2.3,0,z),(-1.5,0,z+.17),(-.4,0,z+.3),(.7,0,z+.3),(1.8,0,z+.08),(2.35,0,z-.08)],
        [(-1.5,0,z+.17),(-1.2,.35,z-.18),(-.5,.5,z-.29),(.15,.4,z-.16),(.7,0,z+.3)],
        [(.7,0,z+.3),(1.3,.38,z-.25),(2.05,.3,z-.36),(2.35,0,z-.08)],
    ]
    if trans:
        paths += [[(-1.2,.35,z-.18),(-1.7,.6,z-.46),(-2.45,.6,z-.42)],
                  [(.15,.4,z-.16),(.1,.5,z-.55),(.7,.6,z-.62)],
                  [(2.05,.3,z-.36),(2.65,.55,z-.48),(2.9,.7,z-.33)]]
    material = flat_material('MAT_'+name,rgb) if flat else shaded_material('MAT_'+name,tuple(int(c*.65) for c in rgb),tuple(int(c*.75+255*.25) for c in rgb))
    for i,path in enumerate(paths):
        coordinates = [(x,0 if flat else y,z) for x,y,z in path]
        obj = tube(collection,f'MODEL_{name}_TUBULE_{i}',coordinates,.095 if trans else .08,material)
        obj.data.use_fill_caps = True
    # Fused branch junctions avoid the appearance of independent crossing tubes.
    bpy.ops.object.select_all(action='DESELECT')
    for obj in collection.objects:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = list(collection.objects)[0]
    bpy.ops.object.convert(target='MESH')
    bpy.ops.object.join()
    obj = bpy.context.object
    obj.name = 'MODEL_'+name+'_NETWORK'
    modifier = obj.modifiers.new('Continuous tubular junctions','REMESH')
    modifier.mode = 'VOXEL'
    modifier.voxel_size = .028
    modifier.use_smooth_shade = True
    bpy.ops.object.modifier_apply(modifier=modifier.name)
    modifier = obj.modifiers.new('Soft tubular contours','SMOOTH')
    modifier.factor = .8
    modifier.iterations = 4
    collection['classification'] = 'MODEL'
    collection['simplification'] = 'Symbolic tubule paths and capped display ends; no cargo destinations or flux encoded.'
    collection.asset_mark()


def build(view):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    flat = view=='2d'
    for layer in range(5):
        collection = bpy.data.collections.new(f'COLL_GOLGI_CISTERNA_{layer+1}')
        scene.collection.children.link(collection)
        cisterna(collection,layer,flat)
    network(scene,flat,False)
    network(scene,flat,True)
    scene['asset_id'] = 'MODEL_GOLGI_STACK'
    scene['review_status'] = 'REVIEW_READY'
    scene['classification'] = 'MODEL'
    scene['audience'] = 'First-year health-science students'
    scene['teaching_message'] = 'Distinct curved cisternae form a polarized stack, from cis at the top to trans at the bottom.'
    scene['simplifications'] = 'Five cisternae are illustrative, not a universal count. Discrete lumens. CGN and TGN paths schematic. No ribosomes, cargo, coats, intercisternal conduits, vesicle trajectories or transport model.'
    scene['cutaway'] = '3D front half removed to expose lumens. 2D shows the corresponding central profiles. Network projections are schematic, not literal sections.'
    scene['source'] = 'https://www.ncbi.nlm.nih.gov/books/NBK9838/'
    camera = bpy.data.cameras.new('CAM_GOLGI')
    cam = bpy.data.objects.new('CAM_GOLGI',camera)
    scene.collection.objects.link(cam)
    cam.location = (0,-16,0) if flat else (7,-12,7)
    target = Vector((0,.3,-.05))
    cam.rotation_euler = (target-cam.location).to_track_quat('-Z','Y').to_euler()
    camera.type = 'ORTHO'
    camera.ortho_scale = 8.2
    scene.camera = cam
    scene.render.engine = 'CYCLES'
    scene.cycles.samples = 32
    scene.render.resolution_x = 1800
    scene.render.resolution_y = 1500
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGBA'
    scene.view_settings.view_transform = 'Standard'
    scene.render.film_transparent = True
    scene.render.filepath = str(RENDERS/f'golgi-{view}-transparent.png')
    assert not any(obj.type=='FONT' for obj in scene.objects)
    bpy.ops.render.render(write_still=True)
    white_background(scene,RENDERS/f'golgi-{view}-transparent.png',RENDERS/f'golgi-{view}-white.png')
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT/f'golgi-{view}-0.1.0.blend'),compress=True)


if __name__ == '__main__':
    if OUT.exists():
        raise FileExistsError('Draft already exists.')
    OUT.mkdir(parents=True)
    RENDERS.mkdir(parents=True)
    for view in ('2d','3d'):
        build(view)
