"""Build a detailed biological-looking phospholipid bilayer variant.

This remains a teaching model. Surface undulation, packing variation, and
lipid orientation variation are illustrative, not simulated dynamics.
"""

import argparse
import json
from math import pi
from pathlib import Path
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_phospholipid_bilayer import (
    interface_socket,
    material,
    math_node,
    move_to_collection,
    set_modifier_input,
    smooth,
    srgb,
)


PROJECT = Path(__file__).resolve().parents[1]
ASSET_ID = "GN_PHOSPHOLIPID_BILAYER_BIOLOGICAL"


def curved_tube(name, points, radius, collection, tube_material):
    curve_data = bpy.data.curves.new(name + "_CURVE", "CURVE")
    curve_data.dimensions = "3D"
    curve_data.resolution_u = 8
    curve_data.bevel_depth = radius
    curve_data.bevel_resolution = 3
    curve_data.resolution_u = 8
    spline = curve_data.splines.new("BEZIER")
    spline.bezier_points.add(len(points) - 1)
    for point, coordinate in zip(spline.bezier_points, points):
        point.co = coordinate
        point.handle_left_type = "AUTO"
        point.handle_right_type = "AUTO"
    value = bpy.data.objects.new(name, curve_data)
    collection.objects.link(value)
    value.data.materials.append(tube_material)
    return value


def create_lipid_variant(name, collection, head_material, tail_material, head_scale, tail_paths):
    parts = []
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=0.175, location=(0, 0, 0))
    head = bpy.context.object
    head.name = f"MODEL_{name}_HEAD"
    head.scale = head_scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    head.data.materials.append(head_material)
    smooth(head)
    move_to_collection(head, collection)
    parts.append(head)
    parts.append(curved_tube(
        f"MODEL_{name}_NECK",
        ((0, 0, -0.10), (0, 0, -0.30)),
        0.046,
        collection,
        head_material,
    ))
    for tail_index, points in enumerate(tail_paths, start=1):
        parts.append(curved_tube(
            f"MODEL_{name}_TAIL_{tail_index}",
            points,
            0.036,
            collection,
            tail_material,
        ))
    for part in parts[1:]:
        bpy.ops.object.select_all(action="DESELECT")
        part.select_set(True)
        bpy.context.view_layer.objects.active = part
        bpy.ops.object.convert(target="MESH")
    bpy.ops.object.select_all(action="DESELECT")
    for part in parts:
        part.select_set(True)
    bpy.context.view_layer.objects.active = head
    bpy.ops.object.join()
    head.name = f"MODEL_{name}"
    head["classification"] = "MODEL"
    head["review_status"] = "DRAFT"
    head["scientific_scope"] = "Generic lipid shape variant. Not an identified molecular species."
    head.hide_render = True
    head.hide_set(True)
    return head


def create_lipid_family(collection, materials):
    paths = [
        (
            ((-0.065, 0.00, -0.27), (-0.10, 0.02, -0.50), (-0.08, 0.05, -0.72), (-0.13, 0.07, -0.94)),
            ((0.065, 0.00, -0.27), (0.11, -0.02, -0.51), (0.15, -0.04, -0.74), (0.12, -0.07, -0.96)),
        ),
        (
            ((-0.070, 0.00, -0.27), (-0.13, 0.03, -0.48), (-0.22, 0.09, -0.66), (-0.19, 0.13, -0.91)),
            ((0.065, 0.00, -0.27), (0.10, -0.02, -0.51), (0.09, -0.04, -0.74), (0.13, -0.05, -0.97)),
        ),
        (
            ((-0.060, 0.00, -0.27), (-0.08, -0.04, -0.49), (-0.02, -0.11, -0.69), (-0.10, -0.14, -0.92)),
            ((0.070, 0.00, -0.27), (0.14, 0.03, -0.48), (0.22, 0.10, -0.65), (0.18, 0.14, -0.91)),
        ),
    ]
    variants = [
        create_lipid_variant("LIPID_VARIANT_A", collection, materials["head_a"], materials["tail"], (0.94, 0.88, 0.82), paths[0]),
        create_lipid_variant("LIPID_VARIANT_B", collection, materials["head_b"], materials["tail"], (0.88, 0.98, 0.84), paths[1]),
        create_lipid_variant("LIPID_VARIANT_C", collection, materials["head_c"], materials["tail"], (1.00, 0.86, 0.80), paths[2]),
    ]
    return variants


def detail_spacing_nodes(nodes, links, group_input, detail_socket):
    low_compare = nodes.new("FunctionNodeCompare")
    low_compare.data_type = "INT"
    low_compare.operation = "EQUAL"
    low_compare.inputs[1].default_value = 0
    high_compare = nodes.new("FunctionNodeCompare")
    high_compare.data_type = "INT"
    high_compare.operation = "EQUAL"
    high_compare.inputs[1].default_value = 2
    links.new(group_input.outputs[detail_socket.identifier], low_compare.inputs[0])
    links.new(group_input.outputs[detail_socket.identifier], high_compare.inputs[0])
    high_switch = nodes.new("GeometryNodeSwitch")
    high_switch.input_type = "FLOAT"
    high_switch.inputs[1].default_value = 0.38
    high_switch.inputs[2].default_value = 0.31
    links.new(high_compare.outputs[0], high_switch.inputs[0])
    low_switch = nodes.new("GeometryNodeSwitch")
    low_switch.input_type = "FLOAT"
    low_switch.inputs[2].default_value = 0.62
    links.new(low_compare.outputs[0], low_switch.inputs[0])
    links.new(high_switch.outputs[0], low_switch.inputs[1])
    return low_switch.outputs[0]


def surface_vertex_count(nodes, links, size_output, y):
    divide = math_node(nodes, "DIVIDE", "Surface resolution")
    divide.inputs[1].default_value = 0.24
    divide.location = (-800, y)
    floor = math_node(nodes, "FLOOR", "Whole surface intervals")
    floor.location = (-620, y)
    add = math_node(nodes, "ADD", "Surface edge vertices")
    add.inputs[1].default_value = 1.0
    add.location = (-440, y)
    links.new(size_output, divide.inputs[0])
    links.new(divide.outputs[0], floor.inputs[0])
    links.new(floor.outputs[0], add.inputs[0])
    return add.outputs[0]


def build_node_group(lipid_collection):
    group = bpy.data.node_groups.new(ASSET_ID, "GeometryNodeTree")
    group.interface.new_socket(name="Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    width = interface_socket(group, "Width", "NodeSocketFloat", 6.5, 1.0, 20.0)
    depth = interface_socket(group, "Depth", "NodeSocketFloat", 4.5, 1.0, 20.0)
    gap = interface_socket(group, "Leaflet Gap", "NodeSocketFloat", 1.00, 0.7, 1.5)
    detail = interface_socket(group, "Detail Level", "NodeSocketInt", 1, 0, 2)
    undulation = interface_socket(group, "Undulation", "NodeSocketFloat", 0.075, 0.0, 0.25)
    surface_scale = interface_socket(group, "Undulation Scale", "NodeSocketFloat", 0.42, 0.05, 2.0)
    seed = interface_socket(group, "Seed", "NodeSocketInt", 31, 0, 100000)

    nodes = group.nodes
    links = group.links
    group_input = nodes.new("NodeGroupInput")
    group_input.location = (-1250, 100)
    group_output = nodes.new("NodeGroupOutput")
    group_output.location = (1050, 80)

    grid = nodes.new("GeometryNodeMeshGrid")
    grid.location = (-250, -100)
    links.new(group_input.outputs[width.identifier], grid.inputs["Size X"])
    links.new(group_input.outputs[depth.identifier], grid.inputs["Size Y"])
    links.new(surface_vertex_count(nodes, links, group_input.outputs[width.identifier], -190), grid.inputs["Vertices X"])
    links.new(surface_vertex_count(nodes, links, group_input.outputs[depth.identifier], -300), grid.inputs["Vertices Y"])

    position = nodes.new("GeometryNodeInputPosition")
    noise = nodes.new("ShaderNodeTexNoise")
    noise.noise_dimensions = "3D"
    noise.inputs["Detail"].default_value = 2.2
    noise.inputs["Roughness"].default_value = 0.42
    noise.inputs["Distortion"].default_value = 0.08
    links.new(position.outputs["Position"], noise.inputs["Vector"])
    links.new(group_input.outputs[surface_scale.identifier], noise.inputs["Scale"])
    negative_amplitude = math_node(nodes, "MULTIPLY", "Negative undulation")
    negative_amplitude.inputs[1].default_value = -1.0
    links.new(group_input.outputs[undulation.identifier], negative_amplitude.inputs[0])
    remap = nodes.new("ShaderNodeMapRange")
    remap.clamp = True
    links.new(noise.outputs["Fac"], remap.inputs["Value"])
    links.new(negative_amplitude.outputs[0], remap.inputs["To Min"])
    links.new(group_input.outputs[undulation.identifier], remap.inputs["To Max"])
    offset = nodes.new("ShaderNodeCombineXYZ")
    links.new(remap.outputs["Result"], offset.inputs["Z"])
    undulated_surface = nodes.new("GeometryNodeSetPosition")
    links.new(grid.outputs["Mesh"], undulated_surface.inputs["Geometry"])
    links.new(offset.outputs[0], undulated_surface.inputs["Offset"])

    normal = nodes.new("GeometryNodeInputNormal")
    half_gap = math_node(nodes, "MULTIPLY", "Half leaflet gap")
    half_gap.inputs[1].default_value = 0.5
    links.new(group_input.outputs[gap.identifier], half_gap.inputs[0])
    negative_gap = math_node(nodes, "MULTIPLY", "Negative half leaflet gap")
    negative_gap.inputs[1].default_value = -1.0
    links.new(half_gap.outputs[0], negative_gap.inputs[0])
    positive_gap_vector = nodes.new("ShaderNodeCombineXYZ")
    negative_gap_vector = nodes.new("ShaderNodeCombineXYZ")
    for axis in ("X", "Y", "Z"):
        links.new(half_gap.outputs[0], positive_gap_vector.inputs[axis])
        links.new(negative_gap.outputs[0], negative_gap_vector.inputs[axis])
    top_normal_offset = nodes.new("ShaderNodeVectorMath")
    top_normal_offset.operation = "MULTIPLY"
    bottom_normal_offset = nodes.new("ShaderNodeVectorMath")
    bottom_normal_offset.operation = "MULTIPLY"
    links.new(normal.outputs["Normal"], top_normal_offset.inputs[0])
    links.new(positive_gap_vector.outputs[0], top_normal_offset.inputs[1])
    links.new(normal.outputs["Normal"], bottom_normal_offset.inputs[0])
    links.new(negative_gap_vector.outputs[0], bottom_normal_offset.inputs[1])
    top_surface = nodes.new("GeometryNodeSetPosition")
    bottom_surface = nodes.new("GeometryNodeSetPosition")
    links.new(undulated_surface.outputs["Geometry"], top_surface.inputs["Geometry"])
    links.new(undulated_surface.outputs["Geometry"], bottom_surface.inputs["Geometry"])
    links.new(top_normal_offset.outputs[0], top_surface.inputs["Offset"])
    links.new(bottom_normal_offset.outputs[0], bottom_surface.inputs["Offset"])

    spacing = detail_spacing_nodes(nodes, links, group_input, detail)
    top_points = nodes.new("GeometryNodeDistributePointsOnFaces")
    top_points.distribute_method = "POISSON"
    bottom_points = nodes.new("GeometryNodeDistributePointsOnFaces")
    bottom_points.distribute_method = "POISSON"
    links.new(top_surface.outputs["Geometry"], top_points.inputs["Mesh"])
    links.new(bottom_surface.outputs["Geometry"], bottom_points.inputs["Mesh"])
    links.new(spacing, top_points.inputs["Distance Min"])
    links.new(spacing, bottom_points.inputs["Distance Min"])
    top_points.inputs["Density Max"].default_value = 60.0
    bottom_points.inputs["Density Max"].default_value = 60.0
    links.new(group_input.outputs[seed.identifier], top_points.inputs["Seed"])
    bottom_seed = math_node(nodes, "ADD", "Independent bottom leaflet seed")
    bottom_seed.inputs[1].default_value = 137
    links.new(group_input.outputs[seed.identifier], bottom_seed.inputs[0])
    links.new(bottom_seed.outputs[0], bottom_points.inputs["Seed"])

    collection_info = nodes.new("GeometryNodeCollectionInfo")
    collection_info.inputs["Collection"].default_value = lipid_collection
    collection_info.inputs["Separate Children"].default_value = True
    collection_info.inputs["Reset Children"].default_value = True
    scale_random = nodes.new("FunctionNodeRandomValue")
    scale_random.data_type = "FLOAT_VECTOR"
    scale_random.inputs["Min"].default_value = (0.92, 0.92, 0.94)
    scale_random.inputs["Max"].default_value = (1.08, 1.08, 1.06)
    links.new(group_input.outputs[seed.identifier], scale_random.inputs["Seed"])

    top_instances = nodes.new("GeometryNodeInstanceOnPoints")
    bottom_instances = nodes.new("GeometryNodeInstanceOnPoints")
    for instances, points in ((top_instances, top_points), (bottom_instances, bottom_points)):
        instances.inputs["Pick Instance"].default_value = True
        links.new(points.outputs["Points"], instances.inputs["Points"])
        links.new(points.outputs["Rotation"], instances.inputs["Rotation"])
        links.new(collection_info.outputs["Instances"], instances.inputs["Instance"])
        links.new(scale_random.outputs["Value"], instances.inputs["Scale"])

    bottom_flip = nodes.new("GeometryNodeRotateInstances")
    bottom_flip.inputs["Rotation"].default_value = (pi, 0.0, 0.0)
    bottom_flip.inputs["Local Space"].default_value = True
    links.new(bottom_instances.outputs["Instances"], bottom_flip.inputs["Instances"])

    def organic_rotation(input_geometry, seed_offset):
        seed_math = math_node(nodes, "ADD", "Orientation seed")
        seed_math.inputs[1].default_value = seed_offset
        links.new(group_input.outputs[seed.identifier], seed_math.inputs[0])
        random_rotation = nodes.new("FunctionNodeRandomValue")
        random_rotation.data_type = "FLOAT_VECTOR"
        random_rotation.inputs["Min"].default_value = (-0.07, -0.07, -pi)
        random_rotation.inputs["Max"].default_value = (0.07, 0.07, pi)
        links.new(seed_math.outputs[0], random_rotation.inputs["Seed"])
        rotate = nodes.new("GeometryNodeRotateInstances")
        rotate.inputs["Local Space"].default_value = True
        links.new(input_geometry, rotate.inputs["Instances"])
        links.new(random_rotation.outputs["Value"], rotate.inputs["Rotation"])
        return rotate.outputs["Instances"]

    top_rotated = organic_rotation(top_instances.outputs["Instances"], 19)
    bottom_rotated = organic_rotation(bottom_flip.outputs["Instances"], 211)
    join = nodes.new("GeometryNodeJoinGeometry")
    links.new(top_rotated, join.inputs["Geometry"])
    links.new(bottom_rotated, join.inputs["Geometry"])
    links.new(join.outputs["Geometry"], group_output.inputs["Geometry"])

    group["classification"] = "MODEL"
    group["review_status"] = "DRAFT"
    group["simulation"] = False
    group["scientific_scope"] = "Detailed generic bilayer. Variations are illustrative, not simulated dynamics or measured composition."
    group.asset_mark()
    group.asset_data.description = "DRAFT. Detailed biological-looking phospholipid bilayer teaching model."
    return group


def configure_scene():
    scene = bpy.data.scenes.new("SEM_BIOLOGICAL_BILAYER_DRAFT")
    bpy.context.window.scene = scene
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x = 1800
    scene.render.resolution_y = 1400
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.render.film_transparent = True
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "None"
    scene.world = bpy.data.worlds.new("WORLD_BIOLOGICAL_COMPONENT")
    scene.world.use_nodes = True
    scene.world.node_tree.nodes["Background"].inputs["Color"].default_value = srgb("#F7F6F1")
    scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.15
    scene["asset_id"] = ASSET_ID
    scene["version"] = "0.1.0"
    scene["classification"] = "MODEL"
    scene["review_status"] = "DRAFT"
    scene["text_free"] = True
    scene["simulation"] = False
    return scene


def add_studio(scene, collection):
    camera_data = bpy.data.cameras.new("CAM_BIOLOGICAL_BILAYER")
    camera = bpy.data.objects.new("CAM_BIOLOGICAL_BILAYER", camera_data)
    collection.objects.link(camera)
    camera.location = (7.8, -9.2, 5.8)
    camera.rotation_euler = (Vector((0, 0, 0)) - camera.location).to_track_quat("-Z", "Y").to_euler()
    camera_data.type = "ORTHO"
    camera_data.ortho_scale = 8.2
    scene.camera = camera
    for name, location, energy, size in (
        ("LIGHT_KEY", (-4.0, -5.0, 8.0), 760, 5.0),
        ("LIGHT_FILL", (6.0, -1.0, 4.0), 360, 4.0),
        ("LIGHT_RIM", (0.0, 6.0, 7.0), 560, 3.5),
    ):
        data = bpy.data.lights.new(name, "AREA")
        data.energy = energy
        data.shape = "DISK"
        data.size = size
        light = bpy.data.objects.new(name, data)
        light.location = location
        light.rotation_euler = (Vector((0, 0, 0)) - light.location).to_track_quat("-Z", "Y").to_euler()
        collection.objects.link(light)
    return camera


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-id", default="biological-bilayer-draft-01")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    if not args.run_id or any(character not in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_" for character in args.run_id):
        raise ValueError("Invalid run ID.")
    render_directory = PROJECT / "renders" / "components" / args.run_id
    blend_directory = PROJECT / "blender" / "components" / args.run_id
    if render_directory.exists() or blend_directory.exists():
        raise FileExistsError("Run outputs already exist. Use a new run ID.")
    render_directory.mkdir(parents=True)
    blend_directory.mkdir(parents=True)

    scene = configure_scene()
    collections = {}
    for key in ("MODEL", "LIPID_VARIANTS", "STUDIO"):
        value = bpy.data.collections.new("COLL_" + key)
        scene.collection.children.link(value)
        collections[key] = value
    materials = {
        "head_a": material("MAT_BIO_HEAD_A", "#70B2BE", 0.52),
        "head_b": material("MAT_BIO_HEAD_B", "#6599A5", 0.56),
        "head_c": material("MAT_BIO_HEAD_C", "#83BBC1", 0.50),
        "tail": material("MAT_BIO_TAIL", "#244C60", 0.66),
    }
    variants = create_lipid_family(collections["LIPID_VARIANTS"], materials)
    collections["LIPID_VARIANTS"].asset_mark()
    collections["LIPID_VARIANTS"].asset_data.description = "Generic phospholipid shape variants for the biological bilayer model."
    node_group = build_node_group(collections["LIPID_VARIANTS"])
    controller = bpy.data.objects.new("MODEL_BIOLOGICAL_BILAYER_CONTROLLER", bpy.data.meshes.new("MODEL_BIOLOGICAL_BILAYER_CONTROLLER"))
    collections["MODEL"].objects.link(controller)
    modifier = controller.modifiers.new(ASSET_ID, "NODES")
    modifier.node_group = node_group
    controller["classification"] = "MODEL"
    controller["review_status"] = "DRAFT"
    controller["simulation"] = False
    controller.asset_mark()
    controller.asset_data.description = "DRAFT. Detailed biological bilayer controller."
    camera = add_studio(scene, collections["STUDIO"])
    default_camera_location = camera.location.copy()
    default_camera_rotation = camera.rotation_euler.copy()
    default_ortho_scale = camera.data.ortho_scale
    default_resolution = (scene.render.resolution_x, scene.render.resolution_y)
    bpy.ops.file.pack_all()
    assert not any(obj.type == "FONT" for obj in scene.objects)

    renders = []
    for detail_level, filename in ((1, "biological-teaching.png"), (2, "biological-high.png")):
        set_modifier_input(modifier, "Detail Level", detail_level)
        scene.render.filepath = str(render_directory / filename)
        bpy.context.view_layer.update()
        bpy.ops.render.render(write_still=True, scene=scene.name)
        renders.append(filename)

    camera.location = (7.4, -10.8, 1.45)
    camera.rotation_euler = (Vector((0, 0, 0)) - camera.location).to_track_quat("-Z", "Y").to_euler()
    camera.data.ortho_scale = 7.7
    scene.render.resolution_x = 1800
    scene.render.resolution_y = 1050
    set_modifier_input(modifier, "Detail Level", 1)
    scene.render.filepath = str(render_directory / "biological-cross-section.png")
    bpy.ops.render.render(write_still=True, scene=scene.name)
    renders.append("biological-cross-section.png")

    controller.hide_render = True
    for index, variant in enumerate(variants):
        variant.hide_set(False)
        variant.hide_render = False
        variant.location = ((index - 1) * 0.62, 0, 0)
    camera.location = (3.1, -5.5, 2.1)
    camera.rotation_euler = (Vector((0, 0, -0.42)) - camera.location).to_track_quat("-Z", "Y").to_euler()
    camera.data.ortho_scale = 2.5
    scene.render.resolution_x = 1600
    scene.render.resolution_y = 1200
    scene.render.filepath = str(render_directory / "lipid-variants.png")
    bpy.ops.render.render(write_still=True, scene=scene.name)
    renders.append("lipid-variants.png")

    controller.hide_render = False
    for variant in variants:
        variant.hide_set(True)
        variant.hide_render = True
        variant.location = (0, 0, 0)
    camera.location = default_camera_location
    camera.rotation_euler = default_camera_rotation
    camera.data.ortho_scale = default_ortho_scale
    scene.render.resolution_x, scene.render.resolution_y = default_resolution
    set_modifier_input(modifier, "Detail Level", 1)
    scene["review_status"] = "REVIEW_READY"
    node_group["review_status"] = "REVIEW_READY"
    controller["review_status"] = "REVIEW_READY"
    for variant in variants:
        variant["review_status"] = "REVIEW_READY"
    blend_path = blend_directory / f"{ASSET_ID.lower()}-0.1.0.blend"
    bpy.ops.wm.save_as_mainfile(filepath=str(blend_path))

    report = {
        "asset_id": ASSET_ID,
        "version": "0.1.0",
        "status": "REVIEW_READY",
        "classification": "MODEL",
        "blender": bpy.app.version_string,
        "text_objects": 0,
        "simulation": False,
        "lipid_variants": len(variants),
        "renders": renders,
        "parameters": ["Width", "Depth", "Leaflet Gap", "Detail Level", "Undulation", "Undulation Scale", "Seed"],
        "checks": [
            "The two leaflets use independent point distributions.",
            "Bottom-leaflet lipids are rotated 180 degrees.",
            "All lipid variants keep heads outside and tails in the hydrophobic core.",
            "Undulation and packing variation are illustrative, not a simulation.",
        ],
        "scientific_review": "pending",
    }
    (render_directory / "build-report.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report))


if __name__ == "__main__":
    main()
