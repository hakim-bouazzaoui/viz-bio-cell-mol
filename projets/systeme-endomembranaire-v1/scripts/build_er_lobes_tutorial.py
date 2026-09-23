"""Build deep ER lobes using the construction principles of CG Figures.

The tutorial uses a lobe, thickness, smoothing, copies and a shared bend.
This implementation uses a reproducible curve envelope and voxel union.
Connections between lobes preserve a continuous model lumen.
"""
from pathlib import Path
from math import sin
import json
import sys
import bpy
import bmesh
from mathutils import Vector

sys.path.insert(0,str(Path(__file__).resolve().parent))
from build_rab_tether_textbook import tube
from build_vesicle_textbook import material, linear_color
from build_er_network_textbook import mesh_component_count

PROJECT = Path(__file__).resolve().parents[1]
OUT = PROJECT/'blender/components/er-lobes-tutorial-02'
RENDERS = PROJECT/'renders/components/er-lobes-tutorial-02'


def shaded_material(name,dark,light):
    mat = material(name)
    nodes,links = mat.node_tree.nodes,mat.node_tree.links
    normal = nodes.new('ShaderNodeNewGeometry')
    dot = nodes.new('ShaderNodeVectorMath')
    dot.operation = 'DOT_PRODUCT'
    dot.inputs[1].default_value = (-.25,-.50,.83)
    links.new(normal.outputs['Normal'],dot.inputs[0])
    mapping = nodes.new('ShaderNodeMapRange')
    mapping.inputs['From Min'].default_value = -1
    mapping.inputs['From Max'].default_value = 1
    links.new(dot.outputs['Value'],mapping.inputs['Value'])
    ramp = nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].color = (*linear_color(dark),1)
    ramp.color_ramp.elements[1].color = (*linear_color(light),1)
    links.new(mapping.outputs[0],ramp.inputs[0])
    emission = next(node for node in nodes if node.type == 'EMISSION')
    links.new(ramp.outputs[0],emission.inputs['Color'])
    return mat


def lobe_source(collection,mat):
    path = [(-2.40,-.65,0),(-1.1,-.74,0),(.5,-.65,0),(1.55,-.47,0),
            (1.79,-.16,0),(1.40,.13,0),(.05,.12,0),(-1.55,.31,0),
            (-1.80,.62,0),(-1.40,.94,0),(-.1,1.02,0),(.82,.93,0)]
    obj = tube(collection,'MODEL_ER_LOBE_SOURCE',path,.22,mat)
    obj.data.use_fill_caps = True
    bpy.ops.object.select_all(action='DESELECT')
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.convert(target='MESH')
    obj = bpy.context.object
    # An elliptical envelope produces a deep flattened sac, not a round pipe.
    for vertex in obj.data.vertices:
        vertex.co.z *= 4.5
    obj['classification'] = 'MODEL'
    obj['method'] = 'Reusable deep lobe, inspired by CG Figures 8Ta2ViBTNOY, 0:05-9:30.'
    obj.asset_mark()
    return obj


def build_union(source,collection,mat):
    pieces = []
    parameters = [(0,-2.45,1.0,.92),(.22,0,.92,1.0),(-.22,2.50,1.06,.94)]
    for index,(dx,dy,sx,sy) in enumerate(parameters):
        obj = source.copy()
        obj.data = source.data.copy()
        collection.objects.link(obj)
        obj.name = 'MODEL_ER_LOBE_'+str(index+1)
        for vertex in obj.data.vertices:
            vertex.co.x = vertex.co.x*sx+dx
            vertex.co.y = vertex.co.y*sy+dy
        pieces.append(obj)
    # Tubular links join the lumens, rather than merely overlapping copies.
    routes = [
        [(1.40,-2.3,0),(2.12,-1.60,.15),(2.18,-.90,.14),(1.5,-.4,0)],
        [(1.55,-.1,0),(2.35,.68,.12),(2.25,1.53,.18),(1.48,2.08,0)],
        [(-1.50,-1.60,0),(-2.24,-1.22,.08),(-2.35,-.74,.10),(-1.30,-.72,0)],
        [(-1.48,.92,0),(-2.35,1.20,.15),(-2.50,1.65,.13),(-1.50,1.81,0)],
    ]
    for index,points in enumerate(routes):
        # Keep the tubular links below the display cut plane.
        points = [(x,y,z-.35) for x,y,z in points]
        obj = tube(collection,'MODEL_ER_CONNECTOR_'+str(index),points,.18,mat)
        obj.data.use_fill_caps = True
        pieces.append(obj)
    bpy.ops.object.select_all(action='DESELECT')
    for obj in pieces:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = pieces[0]
    bpy.ops.object.convert(target='MESH')
    bpy.ops.object.join()
    obj = bpy.context.object
    obj.name = 'MODEL_ER_CONNECTED_LOBES'
    modifier = obj.modifiers.new('MODEL_VOXEL_JOIN','REMESH')
    modifier.mode = 'VOXEL'
    modifier.voxel_size = .045
    modifier.use_smooth_shade = True
    bpy.ops.object.modifier_apply(modifier=modifier.name)
    smooth = obj.modifiers.new('MODEL_SCULPT_LIKE_SMOOTH','SMOOTH')
    smooth.factor = .6
    smooth.iterations = 5
    bpy.ops.object.modifier_apply(modifier=smooth.name)
    # A shared deterministic bend replaces the tutorial lattice deformation.
    for vertex in obj.data.vertices:
        x,y,z = vertex.co
        vertex.co.z = z + .07*x*x + .08*sin(1.5*y+.35*x)
        vertex.co.x += .055*y*y
    for polygon in obj.data.polygons:
        polygon.use_smooth = True
    assert mesh_component_count(obj.data) == 1, 'All lobes must connect.'
    obj['classification'] = 'MODEL'
    obj['method'] = 'Three varied lobe copies, smooth union, shared static bend.'
    return obj


def wall(obj,mats):
    obj.data.materials.clear()
    for mat in mats:
        obj.data.materials.append(mat)
    modifier = obj.modifiers.new('MODEL_MEMBRANE_THICKNESS','SOLIDIFY')
    modifier.thickness = .07
    modifier.offset = -1
    modifier.material_offset = 1
    modifier.material_offset_rim = 2
    modifier.use_even_offset = True


def main():
    if OUT.exists() or RENDERS.exists():
        raise FileExistsError('Output already exists.')
    OUT.mkdir(parents=True)
    RENDERS.mkdir(parents=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    source_collection = bpy.data.collections.new('COLL_ER_REUSABLE_LOBE')
    closed_collection = bpy.data.collections.new('COLL_ER_CLOSED_NETWORK')
    display = bpy.data.collections.new('COLL_ER_TEACHING_CUTAWAY')
    for collection in (source_collection,closed_collection,display):
        scene.collection.children.link(collection)
    outer = shaded_material('MAT_ER_TEAL',(59,129,138),(193,226,228))
    inner = shaded_material('MAT_ER_LUMINAL_TEAL',(21,89,99),(111,170,178))
    rim = material('MAT_ER_CUT_EDGE')
    next(node for node in rim.node_tree.nodes if node.type == 'EMISSION').inputs['Color'].default_value = (*linear_color((203,230,232)),1)
    mats = outer,inner,rim
    source = lobe_source(source_collection,outer)
    full = build_union(source,closed_collection,outer)
    cut = full.copy()
    cut.data = full.data.copy()
    cut.name = 'MODEL_ER_OPEN_DISPLAY'
    display.objects.link(cut)
    mesh = bmesh.new()
    mesh.from_mesh(cut.data)
    bmesh.ops.bisect_plane(mesh,geom=list(mesh.verts)+list(mesh.edges)+list(mesh.faces),
        plane_co=(0,0,.60),plane_no=(0,0,1),clear_outer=True,dist=.0001)
    mesh.to_mesh(cut.data)
    mesh.free()
    assert mesh_component_count(cut.data) == 1, 'The display must remain connected.'
    wall(full,mats)
    wall(cut,mats)
    wall(source,mats)
    for collection in (source_collection,closed_collection):
        collection.hide_render = True
        collection.hide_viewport = True
        collection.asset_mark()
    display.asset_mark()
    cut['classification'] = 'MODEL'
    cut['cutaway'] = 'Upper roofs removed for teaching. This is not an open ER membrane.'
    scene['asset_id'] = 'MODEL_ER_LOBES_TEXTBOOK'
    scene['review_status'] = 'REVIEW_READY'
    scene['teaching_message'] = 'Deep flattened sacs connect through tubular links into one ER network.'
    scene['method_source'] = 'CG Figures, 8Ta2ViBTNOY. Full auto-transcript reviewed; frames inspected at 4:03, 8:06, 12:09 and 14:11.'
    scene['adaptation'] = 'Curve envelope and voxel union replace vertex metaballs. Deterministic smoothing and bend replace manual sculpt and lattice. No decorative motion.'
    scene['simplification'] = 'Morphology-only model. Ribosomes and nuclear envelope are omitted. No molecular membrane texture or measured dimensions.'
    scene['ribosome_omission'] = 'Absence of ribosome symbols does not classify the entire model as smooth ER.'
    camera_data = bpy.data.cameras.new('CAM_ER_ORTHOGRAPHIC')
    camera = bpy.data.objects.new('CAM_ER_ORTHOGRAPHIC',camera_data)
    scene.collection.objects.link(camera)
    scene.camera = camera
    camera_data.type = 'ORTHO'
    camera_data.ortho_scale = 9.4
    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 1500
    scene.render.resolution_y = 1400
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGBA'
    scene.view_settings.view_transform = 'Standard'
    world = bpy.data.worlds.new('WORLD_WHITE')
    world.use_nodes = True
    world.node_tree.nodes['Background'].inputs[0].default_value = (1,1,1,1)
    scene.world = world
    target = Vector((.1,.4,0))
    for view in ('2d','3d'):
        camera.location = (.1,.4,14) if view == '2d' else (7,-10,9)
        camera.rotation_euler = (0,0,0) if view == '2d' else (target-camera.location).to_track_quat('-Z','Y').to_euler()
        scene.name = 'SEM_ER_LOBES_'+view.upper()
        for transparent,suffix in [(False,'white'),(True,'transparent')]:
            scene.render.film_transparent = transparent
            scene.render.filepath = str(RENDERS/f'er-lobes-{view}-{suffix}.png')
            bpy.ops.render.render(write_still=True)
        scene.render.film_transparent = False
        bpy.ops.wm.save_as_mainfile(filepath=str(OUT/f'er-lobes-{view}-0.1.0.blend'),compress=True)
    report = {'closed_envelope_components':mesh_component_count(full.data),
              'cutaway_components':mesh_component_count(cut.data),
              'text_objects':sum(obj.type == 'FONT' for obj in scene.objects),
              'animation_objects':sum(obj.animation_data is not None for obj in scene.objects)}
    (RENDERS/'checks.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__ == '__main__':
    main()
