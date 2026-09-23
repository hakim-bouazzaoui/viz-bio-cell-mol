"""Build paired sections of a nuclear-envelope fragment with one pore.

MODEL: two membranes join around a pore. Purple blocks are abstract pore
complex symbols, not molecular data. Dimensions are not to scale.
"""
from pathlib import Path
from math import sin, cos, pi
import sys
import bpy
from mathutils import Vector

sys.path.insert(0,str(Path(__file__).resolve().parent))
from build_er_lobes_tutorial import shaded_material
from build_vesicle_textbook import material,linear_color

PROJECT = Path(__file__).resolve().parents[1]
OUT = PROJECT/'blender/components/nuclear-envelope-03'
RENDERS = PROJECT/'renders/components/nuclear-envelope-03'


def flat_material(name,rgb):
    mat = material(name)
    next(node for node in mat.node_tree.nodes if node.type=='EMISSION').inputs['Color'].default_value = (*linear_color(rgb),1)
    return mat


def membrane(collection,mat):
    # The profile joins the upper and lower membranes around a patent pore.
    profile = [(3.2,.44),(2.7,.44),(2.1,.44),(1.5,.44),(1.12,.44)]
    profile += [(1.12-.38*sin(pi*i/32),.44*cos(pi*i/32)) for i in range(1,33)]
    profile += [(1.5,-.44),(2.1,-.44),(2.7,-.44),(3.2,-.44)]
    vertices,faces = [],[]
    count = 97
    # A half fragment gives a true cut edge on the front plane.
    for index in range(count):
        theta = pi*index/(count-1)
        for radius,z in profile:
            vertices.append((radius*cos(theta),radius*sin(theta),z))
    n = len(profile)
    for index in range(count-1):
        for j in range(n-1):
            a = index*n+j
            faces.append((a,a+1,a+n+1,a+n))
    mesh = bpy.data.meshes.new('MODEL_NUCLEAR_ENVELOPE_SURFACE')
    mesh.from_pydata(vertices,[],faces)
    obj = bpy.data.objects.new('MODEL_NUCLEAR_ENVELOPE_JOINED_MEMBRANES',mesh)
    collection.objects.link(obj)
    mesh.materials.append(mat)
    for face in mesh.polygons:
        face.use_smooth = True
    solidify = obj.modifiers.new('MODEL_MEMBRANE_THICKNESS','SOLIDIFY')
    solidify.thickness = .065
    solidify.offset = 0
    obj['classification'] = 'MODEL'
    obj['cutaway'] = 'Front half and outer boundary are display cuts. They are not biological openings.'
    return obj


def pore_symbols(collection,mat):
    profile = [(1.02-.32*sin(pi*i/32),.56*cos(pi*i/32)) for i in range(33)]
    vertices = [(r*cos(pi*j/96),r*sin(pi*j/96),z) for j in range(97) for r,z in profile]
    faces = []
    for j in range(96):
        for i in range(32):
            a = j*33+i
            faces.append((a,a+1,a+34,a+33))
    mesh = bpy.data.meshes.new('MODEL_PORE_ABSTRACT_SLEEVE')
    mesh.from_pydata(vertices,[],faces)
    obj = bpy.data.objects.new('MODEL_NUCLEAR_PORE_ABSTRACT',mesh)
    collection.objects.link(obj)
    mesh.materials.append(mat)
    for polygon in mesh.polygons:
        polygon.use_smooth = True
    modifier = obj.modifiers.new('MODEL_ABSTRACT_SCAFFOLD_THICKNESS','SOLIDIFY')
    modifier.thickness = .14
    modifier.offset = 0
    collection['simplification'] = 'Continuous sleeve symbolizes the whole pore complex. No individual nucleoporins, eightfold subunits or FG barrier are represented.'


def main():
    if OUT.exists() or RENDERS.exists():
        raise FileExistsError('Draft exists.')
    OUT.mkdir(parents=True)
    RENDERS.mkdir(parents=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    membranes = bpy.data.collections.new('COLL_NUCLEAR_ENVELOPE_MEMBRANES')
    pores = bpy.data.collections.new('COLL_NUCLEAR_PORE_ABSTRACT')
    scene.collection.children.link(membranes)
    scene.collection.children.link(pores)
    teal = shaded_material('MAT_MEMBRANE_TEAL',(53,120,130),(188,224,227))
    purple = shaded_material('MAT_PORE_PURPLE',(86,65,122),(173,154,199))
    flat_teal = flat_material('MAT_MEMBRANE_TEAL_2D',(53,120,130))
    flat_purple = flat_material('MAT_PORE_PURPLE_2D',(125,100,161))
    envelope = membrane(membranes,teal)
    pore_symbols(pores,purple)
    for collection in (membranes,pores):
        collection.asset_mark()
    scene['asset_id'] = 'MODEL_NUCLEAR_ENVELOPE'
    scene['review_status'] = 'REVIEW_READY'
    scene['classification'] = 'MODEL. Section boundary is ILLUSTRATION.'
    scene['teaching_message'] = 'Two membranes enclose a perinuclear space and join around a nuclear pore.'
    scene['simplifications'] = 'Local fragment, not a whole nucleus. Scale exaggerated. ER continuity, lamina, chromatin, ribosomes and transport are outside this view. Pore symbols are not molecular structures.'
    scene['source'] = 'https://www.ncbi.nlm.nih.gov/books/NBK26932/'
    camera_data = bpy.data.cameras.new('CAM_NUCLEAR_ENVELOPE')
    camera = bpy.data.objects.new('CAM_NUCLEAR_ENVELOPE',camera_data)
    scene.collection.objects.link(camera)
    scene.camera = camera
    camera_data.type = 'ORTHO'
    camera_data.ortho_scale = 7.8
    world = bpy.data.worlds.new('WORLD_WHITE')
    world.use_nodes = True
    world.node_tree.nodes['Background'].inputs[0].default_value = (1,1,1,1)
    scene.world = world
    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 1800
    scene.render.resolution_y = 1050
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGBA'
    scene.view_settings.view_transform = 'Standard'
    for view in ('3d','2d'):
        target = Vector((0,.7,0)) if view=='3d' else Vector((0,0,0))
        camera.location = (4,-8,5) if view=='3d' else (0,-15,0)
        camera.rotation_euler = (target-camera.location).to_track_quat('-Z','Y').to_euler()
        if view=='2d':
            envelope.hide_render = True
            # Display only the exact two front profiles, not the rear wall projection.
            profile_size = len(envelope.data.vertices)//97
            for side,start in enumerate((0,96*profile_size)):
                curve = bpy.data.curves.new('MODEL_SECTION_PROFILE','CURVE')
                curve.dimensions = '3D'
                curve.bevel_depth = .0325
                curve.bevel_resolution = 3
                spline = curve.splines.new('POLY')
                spline.points.add(profile_size-1)
                for index,point in enumerate(spline.points):
                    coordinate = envelope.data.vertices[start+index].co
                    point.co = (*coordinate,1)
                obj = bpy.data.objects.new(f'MODEL_SECTION_PROFILE_{side}',curve)
                membranes.objects.link(obj)
                curve.materials.append(flat_teal)
            for obj in list(pores.objects):
                obj.hide_render = True
                for side,start in enumerate((0,96*33)):
                    curve = bpy.data.curves.new('MODEL_PORE_SECTION','CURVE')
                    curve.dimensions = '3D'
                    curve.bevel_depth = .07
                    curve.bevel_resolution = 3
                    spline = curve.splines.new('POLY')
                    spline.points.add(32)
                    for i,point in enumerate(spline.points):
                        point.co = (*obj.data.vertices[start+i].co,1)
                    section = bpy.data.objects.new(f'MODEL_PORE_SECTION_{side}',curve)
                    pores.objects.link(section)
                    curve.materials.append(flat_purple)
        scene.name = 'SEM_NUCLEAR_ENVELOPE_'+view.upper()
        for transparent,suffix in [(False,'white'),(True,'transparent')]:
            scene.render.film_transparent = transparent
            scene.render.filepath = str(RENDERS/f'nuclear-envelope-{view}-{suffix}.png')
            bpy.ops.render.render(write_still=True)
        bpy.ops.wm.save_as_mainfile(filepath=str(OUT/f'nuclear-envelope-{view}-0.1.0.blend'),compress=True)


if __name__ == '__main__':
    main()
