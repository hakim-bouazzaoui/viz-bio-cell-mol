"""Build an ER morphology model with connected sacs and tubular loops.

The network is a model, not a microscopy reconstruction. Its upper half
is hidden to expose a shared lumen. Ribosomes and the nucleus are omitted.
"""
from pathlib import Path
import json
import sys
import bpy
import bmesh
from mathutils import Vector

sys.path.insert(0,str(Path(__file__).resolve().parent))
from build_rab_tether_textbook import color_material, tube
from build_vesicle_textbook import linear_color, material

PROJECT = Path(__file__).resolve().parents[1]
OUT = PROJECT/'blender/components/er-network-textbook-02'
RENDERS = PROJECT/'renders/components/er-network-textbook-02'


def mesh_component_count(mesh):
    adjacent = [[] for _ in mesh.vertices]
    for edge in mesh.edges:
        a,b = edge.vertices
        adjacent[a].append(b)
        adjacent[b].append(a)
    seen = set()
    count = 0
    for index in range(len(adjacent)):
        if index in seen:
            continue
        count += 1
        pending = [index]
        seen.add(index)
        while pending:
            for neighbor in adjacent[pending.pop()]:
                if neighbor not in seen:
                    seen.add(neighbor)
                    pending.append(neighbor)
    return count


def outer_network(collection,mat):
    pieces = []
    for index,(position,scale) in enumerate([
        ((-1.85,-.72,0),(1.60,.66,.26)),
        ((-1.65,.81,0),(1.53,.65,.24))]):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,location=position)
        obj = bpy.context.object
        obj.name = 'MODEL_ER_SAC_SOURCE_'+str(index)
        obj.scale = scale
        bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
        pieces.append(obj)
    # Each route intersects another route or a sac. No closed caps remain at joins.
    routes = [
        [(-2.60,-.72,0),(-2.86,-.15,0),(-2.55,.72,0)],
        [(-.65,-.75,0),(.40,-1.04,0),(1.35,-1.40,0),(2.75,-1.10,0),(3.36,-.28,0),(3.10,.85,0),(2.03,1.48,0),(.81,1.20,0),(-.6,.85,0)],
        [(.40,-1.04,0),(.80,-.36,0),(1.35,.20,0),(.81,1.20,0)],
        [(1.35,.20,0),(2.25,.06,0),(3.36,-.28,0)],
        [(2.25,.06,0),(2.63,.68,0),(2.03,1.48,0)],
        [(-.75,-.65,0),(-.37,-.10,0),(-.6,.80,0)],
    ]
    for index,route in enumerate(routes):
        obj = tube(collection,'MODEL_ER_TUBULE_SOURCE_'+str(index),route,.185,mat)
        obj.data.use_fill_caps = True
        pieces.append(obj)
    bpy.ops.object.select_all(action='DESELECT')
    for obj in pieces:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = pieces[0]
    bpy.ops.object.convert(target='MESH')
    bpy.ops.object.join()
    obj = bpy.context.object
    obj.name = 'MODEL_ER_CONTINUOUS_ENVELOPE'
    remesh = obj.modifiers.new('MODEL_UNION_VOXEL','REMESH')
    remesh.mode = 'VOXEL'
    remesh.voxel_size = .038
    remesh.use_smooth_shade = True
    bpy.ops.object.modifier_apply(modifier=remesh.name)
    smooth = obj.modifiers.new('MODEL_JUNCTION_SMOOTH','SMOOTH')
    smooth.factor = .65
    smooth.iterations = 5
    bpy.ops.object.modifier_apply(modifier=smooth.name)
    bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    for owner in list(obj.users_collection):
        owner.objects.unlink(obj)
    collection.objects.link(obj)
    for polygon in obj.data.polygons:
        polygon.use_smooth = True
    assert mesh_component_count(obj.data) == 1, 'ER envelope must be connected.'
    return obj


def materials():
    outer = color_material('MAT_ER_MEMBRANE_TEAL',(0,109,116),(181,221,224))
    inner = material('MAT_ER_LUMINAL_SURFACE')
    nodes,links = inner.node_tree.nodes,inner.node_tree.links
    geometry = nodes.new('ShaderNodeNewGeometry')
    dot = nodes.new('ShaderNodeVectorMath')
    dot.operation = 'DOT_PRODUCT'
    dot.inputs[1].default_value = (0,-.45,.89)
    links.new(geometry.outputs['Normal'],dot.inputs[0])
    ramp = nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].color = (*linear_color((44,121,132)),1)
    ramp.color_ramp.elements[1].color = (*linear_color((126,183,188)),1)
    links.new(dot.outputs['Value'],ramp.inputs[0])
    emission = next(node for node in nodes if node.type == 'EMISSION')
    links.new(ramp.outputs[0],emission.inputs['Color'])
    rim = material('MAT_ER_CUT_EDGE')
    next(node for node in rim.node_tree.nodes if node.type == 'EMISSION').inputs['Color'].default_value = (*linear_color((202,231,232)),1)
    return outer,inner,rim


def add_wall(obj,mats):
    obj.data.materials.clear()
    for mat in mats:
        obj.data.materials.append(mat)
    wall = obj.modifiers.new('MODEL_MEMBRANE_WALL','SOLIDIFY')
    wall.thickness = .060
    wall.offset = -1
    wall.material_offset = 1
    wall.material_offset_rim = 2
    wall.use_even_offset = True
    return wall


def main():
    if OUT.exists() or RENDERS.exists():
        raise FileExistsError('Output already exists.')
    OUT.mkdir(parents=True)
    RENDERS.mkdir(parents=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    source_collection = bpy.data.collections.new('COLL_ER_CLOSED_MASTER')
    display = bpy.data.collections.new('COLL_ER_CUTAWAY')
    scene.collection.children.link(source_collection)
    scene.collection.children.link(display)
    # The shared tube helper requires a material, including for temporary pieces.
    mats = materials()
    full = outer_network(source_collection,mats[0])
    full['classification'] = 'MODEL'
    full['meaning'] = 'Connected ER morphology model; not measured geometry.'
    full.asset_mark()
    cut = full.copy()
    cut.data = full.data.copy()
    cut.name = 'MODEL_ER_LUMEN_CUTAWAY'
    display.objects.link(cut)
    add_wall(full,mats)
    wall = add_wall(cut,mats)
    bpy.context.view_layer.objects.active = cut
    cut.select_set(True)
    bpy.ops.object.modifier_apply(modifier=wall.name)
    # Remove only the upper front quadrant; keep the back membrane intact.
    bpy.ops.mesh.primitive_cube_add(size=2,location=(0,-2.5,2.5))
    cutter = bpy.context.object
    cutter.name = 'ILLUS_ER_CUTTER'
    cutter.scale = (5,2.5,2.5)
    cutter.data.materials.append(mats[2])
    bpy.context.view_layer.objects.active = cut
    boolean = cut.modifiers.new('ILLUS_FRONT_CUTAWAY','BOOLEAN')
    boolean.operation = 'DIFFERENCE'
    boolean.solver = 'EXACT'
    boolean.object = cutter
    bpy.ops.object.modifier_apply(modifier=boolean.name)
    bpy.data.objects.remove(cutter,do_unlink=True)
    assert mesh_component_count(cut.data) == 1, 'The cut membrane must remain connected.'
    cut['classification'] = 'MODEL'
    cut['cutaway'] = 'Upper front membrane removed for display only; the ER is not open to cytosol.'
    source_collection.hide_render = True
    source_collection.hide_viewport = True
    source_collection.asset_mark()
    display.asset_mark()
    scene['asset_id'] = 'MODEL_ER_NETWORK_TEXTBOOK'
    scene['review_status'] = 'REVIEW_READY'
    scene['teaching_message'] = 'Flattened sacs and branching tubules share one connected lumen.'
    scene['classification'] = 'MODEL; cutaway is an ILLUSTRATION convention.'
    scene['simplification'] = 'Local ER fragment. Nuclear envelope, ribosomes and lipid molecules omitted. Membrane thickness is exaggerated.'
    scene['not_smooth_er_label'] = 'Ribosomes are omitted for this base morphology component; this does not classify all shown membranes as smooth ER.'
    scene['source'] = 'Course pages 14-17; https://www.ncbi.nlm.nih.gov/books/NBK26841/'
    camera_data = bpy.data.cameras.new('CAM_ER_ORTHOGRAPHIC')
    camera = bpy.data.objects.new('CAM_ER_ORTHOGRAPHIC',camera_data)
    scene.collection.objects.link(camera)
    camera_data.type = 'ORTHO'
    camera_data.ortho_scale = 8.9
    scene.camera = camera
    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 1800
    scene.render.resolution_y = 1100
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGBA'
    scene.view_settings.view_transform = 'Standard'
    world = bpy.data.worlds.new('WORLD_WHITE')
    world.use_nodes = True
    world.node_tree.nodes['Background'].inputs[0].default_value = (1,1,1,1)
    scene.world = world
    for view in ('2d','3d'):
        camera.location = (0,0,12) if view == '2d' else (3,-6,7)
        camera.rotation_euler = (0,0,0) if view == '2d' else (-camera.location).to_track_quat('-Z','Y').to_euler()
        scene.name = 'SEM_ER_NETWORK_'+view.upper()
        for transparent,suffix in [(False,'white'),(True,'transparent')]:
            scene.render.film_transparent = transparent
            scene.render.filepath = str(RENDERS/f'er-network-{view}-{suffix}.png')
            bpy.ops.render.render(write_still=True)
        scene.render.film_transparent = False
        bpy.ops.wm.save_as_mainfile(filepath=str(OUT/f'er-network-{view}-0.1.0.blend'),compress=True)
    report = {'closed_envelope_components':mesh_component_count(full.data),
              'cutaway_components':mesh_component_count(cut.data),
              'text_objects':sum(obj.type == 'FONT' for obj in scene.objects)}
    (RENDERS/'checks.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__ == '__main__':
    main()
