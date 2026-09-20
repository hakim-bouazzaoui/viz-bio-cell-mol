"""Build a reusable, text-free phospholipid bilayer component.

The component is a teaching model. Its procedural variation is illustrative.
It is not a molecular-dynamics simulation.
"""

import argparse
import json
from math import pi
from pathlib import Path
import sys

import bpy
from mathutils import Vector


PROJECT = Path(__file__).resolve().parents[1]
ASSET_ID = "GN_PHOSPHOLIPID_BILAYER"


def srgb(hex_color):
    values = [int(hex_color[index:index + 2], 16) / 255 for index in (1, 3, 5)]
    linear = [value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4 for value in values]
    return (*linear, 1.0)


def material(name, color, roughness=0.58, metallic=0.0):
    value = bpy.data.materials.new(name)
    value.diffuse_color = srgb(color)
    value.use_nodes = True
    shader = value.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Base Color"].default_value = srgb(color)
    shader.inputs["Roughness"].default_value = roughness
    shader.inputs["Metallic"].default_value = metallic
    shader.inputs["Specular IOR Level"].default_value = 0.24
    return value


def move_to_collection(obj, collection):
    for current in list(obj.users_collection):
        current.objects.unlink(obj)
    collection.objects.link(obj)
    return obj


def smooth(obj):
    if obj.type == "MESH":
        for face in obj.data.polygons:
            face.use_smooth = True


def cylinder_between(name, start, end, radius, target_collection, target_material, vertices=12):
    start = Vector(start)
    end = Vector(end)
    direction = end - start
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=direction.length, location=(start + end) / 2)
    obj = bpy.context.object
    obj.name = name
    obj.rotation_euler = direction.to_track_quat("Z", "Y").to_euler()
    obj.data.materials.append(target_material)
    smooth(obj)
    return move_to_collection(obj, target_collection)


def create_lipid(source_collection, head_material, tail_material):
    """Create one compact phospholipid teaching symbol along local -Z."""
    parts = []
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=0.19, location=(0, 0, 0))
    head = bpy.context.object
    head.name = "MODEL_PHOSPHOLIPID_HEAD"
    head.scale = (1.0, 1.0, 0.88)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    head.data.materials.append(head_material)
    smooth(head)
    move_to_collection(head, source_collection)
    parts.append(head)

    parts.append(cylinder_between("MODEL_PHOSPHOLIPID_NECK", (0, 0, -0.12), (0, 0, -0.31), 0.055, source_collection, head_material))
    tail_paths = (
        ((-0.07, 0, -0.29), (-0.11, 0.02, -0.54), (-0.08, 0.055, -0.78), (-0.15, 0.08, -1.00)),
        ((0.07, 0, -0.29), (0.12, -0.02, -0.53), (0.17, -0.055, -0.75), (0.11, -0.08, -0.98)),
    )
    for tail_index, points in enumerate(tail_paths, start=1):
        for segment_index, (start, end) in enumerate(zip(points, points[1:]), start=1):
            parts.append(cylinder_between(
                f"MODEL_PHOSPHOLIPID_TAIL_{tail_index}_{segment_index}",
                start,
                end,
                0.045,
                source_collection,
                tail_material,
                vertices=10,
            ))

    bpy.ops.object.select_all(action="DESELECT")
    for part in parts:
        part.select_set(True)
    bpy.context.view_layer.objects.active = head
    bpy.ops.object.join()
    head.name = "MODEL_PHOSPHOLIPID_GENERIC"
    head["classification"] = "MODEL"
    head["scientific_scope"] = "Generic amphiphilic teaching symbol. Geometry is not atomistic or to molecular scale."
    head["review_status"] = "DRAFT"
    head.asset_mark()
    head.asset_data.description = "DRAFT. Generic phospholipid teaching model with one head and two tails."
    head.hide_render = True
    head.hide_set(True)
    return head


def interface_socket(node_group, name, socket_type, default, minimum=None, maximum=None):
    socket = node_group.interface.new_socket(name=name, in_out="INPUT", socket_type=socket_type)
    socket.default_value = default
    if minimum is not None:
        socket.min_value = minimum
    if maximum is not None:
        socket.max_value = maximum
    return socket


def math_node(nodes, operation, name):
    node = nodes.new("ShaderNodeMath")
    node.operation = operation
    node.name = name
    node.label = name
    return node


def build_node_group(lipid):
    group = bpy.data.node_groups.new(ASSET_ID, "GeometryNodeTree")
    group.interface.new_socket(name="Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    width_socket = interface_socket(group, "Width", "NodeSocketFloat", 6.5, 1.0, 20.0)
    depth_socket = interface_socket(group, "Depth", "NodeSocketFloat", 4.5, 1.0, 20.0)
    gap_socket = interface_socket(group, "Leaflet Gap", "NodeSocketFloat", 1.04, 0.7, 2.0)
    detail_socket = interface_socket(group, "Detail Level", "NodeSocketInt", 1, 0, 2)
    position_jitter_socket = interface_socket(group, "Position Jitter", "NodeSocketFloat", 0.055, 0.0, 0.2)
    jitter_socket = interface_socket(group, "Rotation Variation", "NodeSocketFloat", 0.16, 0.0, 0.7)
    seed_socket = interface_socket(group, "Seed", "NodeSocketInt", 17, 0, 100000)

    nodes = group.nodes
    links = group.links
    input_node = nodes.new("NodeGroupInput")
    input_node.location = (-1000, 100)
    output_node = nodes.new("NodeGroupOutput")
    output_node.location = (780, 80)

    # Map detail 0, 1, 2 to stable spacings 0.72, 0.49, 0.34.
    detail_compare_low = nodes.new("FunctionNodeCompare")
    detail_compare_low.data_type = "INT"
    detail_compare_low.operation = "EQUAL"
    detail_compare_low.inputs[1].default_value = 0
    detail_compare_low.location = (-820, -400)
    detail_compare_high = nodes.new("FunctionNodeCompare")
    detail_compare_high.data_type = "INT"
    detail_compare_high.operation = "EQUAL"
    detail_compare_high.inputs[1].default_value = 2
    detail_compare_high.location = (-820, -520)
    links.new(input_node.outputs[detail_socket.identifier], detail_compare_low.inputs[0])
    links.new(input_node.outputs[detail_socket.identifier], detail_compare_high.inputs[0])

    high_switch = nodes.new("GeometryNodeSwitch")
    high_switch.input_type = "FLOAT"
    high_switch.inputs[1].default_value = 0.49
    high_switch.inputs[2].default_value = 0.34
    high_switch.location = (-620, -500)
    links.new(detail_compare_high.outputs[0], high_switch.inputs[0])
    low_switch = nodes.new("GeometryNodeSwitch")
    low_switch.input_type = "FLOAT"
    low_switch.inputs[2].default_value = 0.72
    low_switch.location = (-440, -410)
    links.new(detail_compare_low.outputs[0], low_switch.inputs[0])
    links.new(high_switch.outputs[0], low_switch.inputs[1])

    def vertex_count(y, size_output):
        divide = math_node(nodes, "DIVIDE", "Size divided by spacing")
        divide.location = (-400, y)
        floor = math_node(nodes, "FLOOR", "Whole intervals")
        floor.location = (-220, y)
        add = math_node(nodes, "ADD", "Include both edges")
        add.inputs[1].default_value = 1.0
        add.location = (-40, y)
        links.new(size_output, divide.inputs[0])
        links.new(low_switch.outputs[0], divide.inputs[1])
        links.new(divide.outputs[0], floor.inputs[0])
        links.new(floor.outputs[0], add.inputs[0])
        return add.outputs[0]

    grid = nodes.new("GeometryNodeMeshGrid")
    grid.location = (160, -270)
    links.new(input_node.outputs[width_socket.identifier], grid.inputs["Size X"])
    links.new(input_node.outputs[depth_socket.identifier], grid.inputs["Size Y"])
    links.new(vertex_count(-120, input_node.outputs[width_socket.identifier]), grid.inputs["Vertices X"])
    links.new(vertex_count(-230, input_node.outputs[depth_socket.identifier]), grid.inputs["Vertices Y"])

    random_offset = nodes.new("FunctionNodeRandomValue")
    random_offset.data_type = "FLOAT_VECTOR"
    random_offset.location = (-30, -610)
    random_offset.inputs["Min"].default_value = (-1.0, -1.0, 0.0)
    random_offset.inputs["Max"].default_value = (1.0, 1.0, 0.0)
    links.new(input_node.outputs[seed_socket.identifier], random_offset.inputs["Seed"])
    jitter_vector = nodes.new("ShaderNodeCombineXYZ")
    jitter_vector.location = (140, -610)
    links.new(input_node.outputs[position_jitter_socket.identifier], jitter_vector.inputs["X"])
    links.new(input_node.outputs[position_jitter_socket.identifier], jitter_vector.inputs["Y"])
    scale_offset = nodes.new("ShaderNodeVectorMath")
    scale_offset.operation = "MULTIPLY"
    scale_offset.location = (310, -580)
    links.new(random_offset.outputs["Value"], scale_offset.inputs[0])
    links.new(jitter_vector.outputs[0], scale_offset.inputs[1])
    jittered_grid = nodes.new("GeometryNodeSetPosition")
    jittered_grid.location = (350, -400)
    links.new(grid.outputs["Mesh"], jittered_grid.inputs["Geometry"])
    links.new(scale_offset.outputs[0], jittered_grid.inputs["Offset"])

    object_info = nodes.new("GeometryNodeObjectInfo")
    object_info.transform_space = "ORIGINAL"
    object_info.inputs["Object"].default_value = lipid
    object_info.location = (120, 310)

    half_gap = math_node(nodes, "MULTIPLY", "Half leaflet gap")
    half_gap.inputs[1].default_value = 0.5
    half_gap.location = (-220, 220)
    links.new(input_node.outputs[gap_socket.identifier], half_gap.inputs[0])
    negative_gap = math_node(nodes, "MULTIPLY", "Negative half gap")
    negative_gap.inputs[1].default_value = -1.0
    negative_gap.location = (-20, 130)
    links.new(half_gap.outputs[0], negative_gap.inputs[0])

    top_translation = nodes.new("ShaderNodeCombineXYZ")
    top_translation.location = (160, 80)
    links.new(half_gap.outputs[0], top_translation.inputs["Z"])
    bottom_translation = nodes.new("ShaderNodeCombineXYZ")
    bottom_translation.location = (160, -40)
    links.new(negative_gap.outputs[0], bottom_translation.inputs["Z"])

    top_grid = nodes.new("GeometryNodeTransform")
    top_grid.location = (350, -150)
    bottom_grid = nodes.new("GeometryNodeTransform")
    bottom_grid.location = (350, -300)
    links.new(jittered_grid.outputs["Geometry"], top_grid.inputs["Geometry"])
    links.new(jittered_grid.outputs["Geometry"], bottom_grid.inputs["Geometry"])
    links.new(top_translation.outputs[0], top_grid.inputs["Translation"])
    links.new(bottom_translation.outputs[0], bottom_grid.inputs["Translation"])

    random_rotation = nodes.new("FunctionNodeRandomValue")
    random_rotation.data_type = "FLOAT"
    random_rotation.location = (120, 470)
    random_rotation.inputs["Min"].default_value = -1.0
    random_rotation.inputs["Max"].default_value = 1.0
    links.new(input_node.outputs[seed_socket.identifier], random_rotation.inputs["Seed"])
    varied_angle = math_node(nodes, "MULTIPLY", "Rotation variation")
    varied_angle.location = (330, 470)
    links.new(random_rotation.outputs["Value"], varied_angle.inputs[0])
    links.new(input_node.outputs[jitter_socket.identifier], varied_angle.inputs[1])

    top_rotation = nodes.new("ShaderNodeCombineXYZ")
    top_rotation.location = (520, 410)
    links.new(varied_angle.outputs[0], top_rotation.inputs["Z"])
    bottom_rotation = nodes.new("ShaderNodeCombineXYZ")
    bottom_rotation.location = (520, 300)
    bottom_rotation.inputs["X"].default_value = pi
    links.new(varied_angle.outputs[0], bottom_rotation.inputs["Z"])

    top_instances = nodes.new("GeometryNodeInstanceOnPoints")
    top_instances.location = (560, 80)
    bottom_instances = nodes.new("GeometryNodeInstanceOnPoints")
    bottom_instances.location = (560, -130)
    links.new(top_grid.outputs["Geometry"], top_instances.inputs["Points"])
    links.new(bottom_grid.outputs["Geometry"], bottom_instances.inputs["Points"])
    links.new(object_info.outputs["Geometry"], top_instances.inputs["Instance"])
    links.new(object_info.outputs["Geometry"], bottom_instances.inputs["Instance"])
    links.new(top_rotation.outputs[0], top_instances.inputs["Rotation"])
    links.new(bottom_rotation.outputs[0], bottom_instances.inputs["Rotation"])

    join = nodes.new("GeometryNodeJoinGeometry")
    join.location = (710, 60)
    links.new(top_instances.outputs["Instances"], join.inputs["Geometry"])
    links.new(bottom_instances.outputs["Instances"], join.inputs["Geometry"])
    links.new(join.outputs["Geometry"], output_node.inputs["Geometry"])

    group["classification"] = "MODEL"
    group["review_status"] = "DRAFT"
    group["simulation"] = False
    group["scientific_scope"] = "Generic bilayer. Random rotation is illustrative and does not represent lipid dynamics."
    group.asset_mark()
    group.asset_data.description = "DRAFT. Parametric text-free phospholipid bilayer for teaching visuals."
    return group


def add_camera_and_lights(scene, studio_collection):
    camera_data = bpy.data.cameras.new("CAM_COMPONENT_3Q")
    camera = bpy.data.objects.new("CAM_COMPONENT_3Q", camera_data)
    studio_collection.objects.link(camera)
    camera.location = (7.8, -8.8, 6.4)
    camera.rotation_euler = (Vector((0, 0, 0)) - camera.location).to_track_quat("-Z", "Y").to_euler()
    camera_data.type = "ORTHO"
    camera_data.ortho_scale = 8.5
    scene.camera = camera
    for name, location, energy, size in (
        ("LIGHT_KEY", (-4.5, -4.0, 8.0), 820, 5.0),
        ("LIGHT_FILL", (6.0, -1.0, 4.0), 420, 4.0),
        ("LIGHT_RIM", (0.0, 6.0, 7.0), 620, 3.5),
    ):
        light_data = bpy.data.lights.new(name, "AREA")
        light_data.energy = energy
        light_data.shape = "DISK"
        light_data.size = size
        light = bpy.data.objects.new(name, light_data)
        light.location = location
        light.rotation_euler = (Vector((0, 0, 0)) - light.location).to_track_quat("-Z", "Y").to_euler()
        studio_collection.objects.link(light)


def set_modifier_input(modifier, name, value):
    socket = next(item for item in modifier.node_group.interface.items_tree if item.item_type == "SOCKET" and item.in_out == "INPUT" and item.name == name)
    getattr(modifier.properties.inputs, socket.identifier).value = value


def configure_scene():
    scene = bpy.data.scenes.new("SEM_PHOSPHOLIPID_BILAYER_DRAFT")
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
    scene.world = bpy.data.worlds.new("WORLD_COMPONENT")
    scene.world.use_nodes = True
    scene.world.node_tree.nodes["Background"].inputs["Color"].default_value = srgb("#F7F6F1")
    scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.18
    scene["asset_id"] = ASSET_ID
    scene["version"] = "0.1.0"
    scene["classification"] = "MODEL"
    scene["review_status"] = "DRAFT"
    scene["text_free"] = True
    scene["simulation"] = False
    return scene


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-id", default="bilayer-draft-01")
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
    for key in ("MODEL", "SOURCE", "STUDIO"):
        collection = bpy.data.collections.new("COLL_" + key)
        scene.collection.children.link(collection)
        collections[key] = collection

    materials = {
        "head": material("MAT_MEMBRANE_HYDROPHILIC_HEAD", "#72B8C6", 0.48),
        "tail": material("MAT_MEMBRANE_HYDROPHOBIC_TAIL", "#315D68", 0.62),
    }
    lipid = create_lipid(collections["SOURCE"], materials["head"], materials["tail"])
    node_group = build_node_group(lipid)

    mesh = bpy.data.meshes.new("MODEL_BILAYER_CONTROLLER")
    controller = bpy.data.objects.new("MODEL_BILAYER_CONTROLLER", mesh)
    collections["MODEL"].objects.link(controller)
    modifier = controller.modifiers.new(ASSET_ID, "NODES")
    modifier.node_group = node_group
    controller["classification"] = "MODEL"
    controller["review_status"] = "DRAFT"
    controller["simulation"] = False
    controller.asset_mark()
    controller.asset_data.description = "DRAFT. Bilayer controller with exposed procedural parameters."

    add_camera_and_lights(scene, collections["STUDIO"])
    bpy.ops.file.pack_all()
    assert not any(obj.type == "FONT" for obj in scene.objects)

    camera = scene.camera
    default_camera_location = camera.location.copy()
    default_camera_rotation = camera.rotation_euler.copy()
    default_ortho_scale = camera.data.ortho_scale
    renders = []
    for detail, filename in ((0, "preview-low.png"), (1, "teaching.png"), (2, "final-high.png")):
        set_modifier_input(modifier, "Detail Level", detail)
        scene.render.filepath = str(render_directory / filename)
        bpy.context.view_layer.update()
        bpy.ops.render.render(write_still=True, scene=scene.name)
        renders.append(filename)

    # Isolated lipid preview for validation and reuse.
    controller.hide_render = True
    lipid.hide_render = False
    lipid.hide_set(False)
    camera.location = (2.25, -2.9, 1.45)
    camera.rotation_euler = (Vector((0, 0, -0.42)) - camera.location).to_track_quat("-Z", "Y").to_euler()
    camera.data.ortho_scale = 1.75
    scene.render.resolution_x = 1200
    scene.render.resolution_y = 1400
    scene.render.filepath = str(render_directory / "phospholipid.png")
    bpy.ops.render.render(write_still=True, scene=scene.name)
    renders.append("phospholipid.png")

    # Low-angle view makes the two leaflets and the hydrophobic core explicit.
    lipid.hide_render = True
    lipid.hide_set(True)
    controller.hide_render = False
    set_modifier_input(modifier, "Detail Level", 1)
    camera.location = (7.2, -10.5, 1.5)
    camera.rotation_euler = (Vector((0, 0, 0)) - camera.location).to_track_quat("-Z", "Y").to_euler()
    camera.data.ortho_scale = 7.7
    scene.render.resolution_x = 1800
    scene.render.resolution_y = 1050
    scene.render.filepath = str(render_directory / "cross-section.png")
    bpy.ops.render.render(write_still=True, scene=scene.name)
    renders.append("cross-section.png")

    # Preserve TEACHING as the default state in the source file.
    set_modifier_input(modifier, "Detail Level", 1)
    camera.location = default_camera_location
    camera.rotation_euler = default_camera_rotation
    camera.data.ortho_scale = default_ortho_scale
    scene.render.resolution_x = 1800
    scene.render.resolution_y = 1400
    bpy.context.view_layer.update()
    blend_path = blend_directory / f"{ASSET_ID.lower()}-0.1.0.blend"
    bpy.ops.wm.save_as_mainfile(filepath=str(blend_path))

    report = {
        "asset_id": ASSET_ID,
        "version": "0.1.0",
        "status": "DRAFT",
        "classification": "MODEL",
        "blender": bpy.app.version_string,
        "text_objects": 0,
        "simulation": False,
        "renders": renders,
        "parameters": ["Width", "Depth", "Leaflet Gap", "Detail Level", "Position Jitter", "Rotation Variation", "Seed"],
        "checks": [
            "Both leaflets derive from one surface grid.",
            "The second leaflet is rotated 180 degrees.",
            "Hydrophilic heads face the aqueous sides; hydrophobic tails face the bilayer core.",
        ],
        "scientific_review": "pending",
    }
    (render_directory / "build-report.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report))


if __name__ == "__main__":
    main()
