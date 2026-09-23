"""Import the supplied static COLLADA meshes without changing their topology.

This focused reader supports the mesh and matrix subset used by the supplied
Blender export. Unsupported geometry and transforms MUST raise an error.
"""
from pathlib import Path
import xml.etree.ElementTree as ET
import json
import hashlib
import sys
import bpy
from mathutils import Matrix, Vector

sys.path.insert(0,str(Path(__file__).resolve().parent))
from import_er_provided import make_material, light, white_background

PROJECT = Path(__file__).resolve().parents[1]
SOURCE = PROJECT/'sources/golgi-provided/source/AP biology assignment.dae'
OUT = PROJECT/'blender/components/golgi-provided-01'
RENDERS = PROJECT/'renders/components/golgi-provided-01'
NS = {'c':'http://www.collada.org/2005/11/COLLADASchema'}


def build():
    OUT.mkdir(parents=True,exist_ok=True)
    RENDERS.mkdir(parents=True,exist_ok=True)
    if (OUT/'golgi-source-reference.blend').exists():
        raise FileExistsError('Source reference already exists.')
    document = ET.parse(SOURCE).getroot()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    collection = bpy.data.collections.new('COLL_GOLGI_PROVIDED_SOURCE')
    scene.collection.children.link(collection)
    materials = {}
    for entry in document.findall('c:library_materials/c:material',NS):
        effect_id = entry.find('c:instance_effect',NS).get('url')[1:]
        effect = document.find(f"c:library_effects/c:effect[@id='{effect_id}']",NS)
        color = effect.find('.//c:diffuse/c:color',NS)
        rgba = list(map(float,color.text.split()))
        mat = bpy.data.materials.new('MAT_SOURCE_'+entry.get('name'))
        mat.diffuse_color = rgba
        mat.use_nodes = True
        mat.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = rgba
        mat.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .65
        materials[entry.get('id')] = mat
    geometries = {}
    for geometry in document.findall('c:library_geometries/c:geometry',NS):
        mesh_xml = geometry.find('c:mesh',NS)
        if mesh_xml is None:
            raise ValueError('Unsupported geometry type.')
        sources = {}
        for source in mesh_xml.findall('c:source',NS):
            values = list(map(float,source.find('c:float_array',NS).text.split()))
            stride = int(source.find('c:technique_common/c:accessor',NS).get('stride','1'))
            sources[source.get('id')] = [values[i:i+stride] for i in range(0,len(values),stride)]
        vertices_xml = mesh_xml.find('c:vertices',NS)
        position = vertices_xml.find("c:input[@semantic='POSITION']",NS).get('source')[1:]
        vertices = sources[position]
        faces, slots = [],[]
        for primitive in mesh_xml:
            tag = primitive.tag.split('}')[-1]
            if tag in ('source','vertices','extra'):
                continue
            if tag not in ('triangles','polylist'):
                raise ValueError('Unsupported primitive: '+tag)
            inputs = primitive.findall('c:input',NS)
            stride = max(int(item.get('offset','0')) for item in inputs)+1
            offset = int(next(item for item in inputs if item.get('semantic')=='VERTEX').get('offset','0'))
            values = list(map(int,primitive.find('c:p',NS).text.split()))
            indices = values[offset::stride]
            counts = [3]*int(primitive.get('count')) if tag=='triangles' else list(map(int,primitive.find('c:vcount',NS).text.split()))
            cursor = 0
            for count in counts:
                faces.append(tuple(indices[cursor:cursor+count]))
                slots.append(primitive.get('material'))
                cursor += count
            if cursor != len(indices):
                raise ValueError('Primitive index count mismatch.')
        mesh = bpy.data.meshes.new(geometry.get('name'))
        mesh.from_pydata(vertices,[],faces)
        for polygon in mesh.polygons:
            polygon.use_smooth = True
        geometries[geometry.get('id')] = (mesh,slots)
    report = []
    def visit(node,parent):
        matrix = Matrix.Identity(4)
        for child in node:
            tag = child.tag.split('}')[-1]
            if tag=='matrix':
                values = list(map(float,child.text.split()))
                matrix = matrix @ Matrix([values[i:i+4] for i in range(0,16,4)])
            elif tag in ('translate','rotate','scale','skew','lookat'):
                raise ValueError('Unsupported node transform: '+tag)
        world = parent @ matrix
        for instance in node.findall('c:instance_geometry',NS):
            mesh,slots = geometries[instance.get('url')[1:]]
            mesh = mesh.copy()
            bindings = {item.get('symbol'):item.get('target')[1:] for item in instance.findall('.//c:instance_material',NS)}
            keys = list(dict.fromkeys(slots))
            for key in keys:
                mesh.materials.append(materials[bindings[key]])
            for polygon,key in zip(mesh.polygons,slots):
                polygon.material_index = keys.index(key)
            obj = bpy.data.objects.new('MODEL_SOURCE_'+node.get('name',node.get('id')),mesh)
            collection.objects.link(obj)
            obj.matrix_world = world
            report.append({'object':obj.name,'vertices':len(mesh.vertices),'faces':len(mesh.polygons),'translation':list(world.translation),'materials':[m.name for m in mesh.materials]})
        for child in node.findall('c:node',NS):
            visit(child,world)
    visual = document.find('c:library_visual_scenes/c:visual_scene',NS)
    for node in visual.findall('c:node',NS):
        visit(node,Matrix.Identity(4))
    bpy.context.view_layer.update()
    points = [obj.matrix_world @ Vector(p) for obj in collection.objects for p in obj.bound_box]
    low = Vector([min(p[i] for p in points) for i in range(3)])
    high = Vector([max(p[i] for p in points) for i in range(3)])
    center = (low+high)/2
    span = max(high-low)
    camera = bpy.data.cameras.new('CAM_SOURCE_PREVIEW')
    cam = bpy.data.objects.new('CAM_SOURCE_PREVIEW',camera)
    scene.collection.objects.link(cam)
    cam.location = center+Vector((.65,-1,.65))*span*2
    cam.rotation_euler = (center-cam.location).to_track_quat('-Z','Y').to_euler()
    camera.type = 'ORTHO'
    camera.ortho_scale = span*1.4
    scene.camera = cam
    lights = bpy.data.collections.new('COLL_PREVIEW_LIGHTS')
    scene.collection.children.link(lights)
    light(lights,'LIGHT_KEY',center+Vector((-1,-1,2))*span,center,span*span*150,span)
    light(lights,'LIGHT_FILL',center+Vector((1,0,1))*span,center,span*span*80,span)
    scene.world = bpy.data.worlds.new('WORLD_SOURCE')
    scene.world.use_nodes = True
    scene.world.node_tree.nodes['Background'].inputs['Color'].default_value = (1,1,1,1)
    scene.world.node_tree.nodes['Background'].inputs['Strength'].default_value = .4
    scene.render.engine = 'CYCLES'
    scene.cycles.samples = 24
    scene.render.resolution_x = 1400
    scene.render.resolution_y = 1200
    scene.render.resolution_percentage = 100
    scene.render.film_transparent = True
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGBA'
    scene['review_status'] = 'SOURCE_REFERENCE'
    scene['source_sha256'] = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    scene['license'] = 'Not supplied. Keep source and derivatives local pending rights confirmation.'
    scene['classification'] = 'Third-party MODEL, not measured biological data.'
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'golgi-source-reference.blend'),compress=True)
    print(json.dumps({'objects':report,'bounds':[list(low),list(high)]}),flush=True)
    (RENDERS/'source-inspection.json').write_text(json.dumps({'objects':report,'bounds':[list(low),list(high)],'sha256':scene['source_sha256']},indent=2)+'\n')
    scene.render.filepath = str(RENDERS/'golgi-source-transparent.png')
    bpy.ops.render.render(write_still=True)
    white_background(scene,RENDERS/'golgi-source-transparent.png',RENDERS/'golgi-source-white.png')


if __name__=='__main__':
    build()
