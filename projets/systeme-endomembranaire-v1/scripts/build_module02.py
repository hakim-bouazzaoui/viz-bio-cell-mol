"""Build, save, and render the topology prototype in a separate Blender scene.

Use Blender in background mode. All outputs are placed in a new run directory.
The shared layout also produces true vector SVG files.
"""

import argparse
import html
import json
import math
from pathlib import Path
import sys
from datetime import datetime

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from module02_layout import PALETTE, build_layout, circle_points, topology_checks, visible


PROJECT = Path(__file__).resolve().parents[1]
WIDTH, HEIGHT = 1920, 1080
FONT_FOLDER = Path("/System/Library/Fonts/Supplemental")


def linear_channel(value):
    return value / 12.92 if value <= 0.04045 else ((value+0.055)/1.055)**2.4


def material(color):
    """Use an unlit display color for the flat diagram, with no glow."""
    name = "MAT_SEM_" + color.lstrip("#")
    existing = bpy.data.materials.get(name)
    if existing:
        return existing
    value = bpy.data.materials.new(name)
    rgb = [linear_channel(int(color[i:i+2], 16)/255) for i in (1, 3, 5)]
    value.diffuse_color = (*rgb, 1)
    value.use_nodes = True
    nodes = value.node_tree.nodes
    nodes.clear()
    display = nodes.new("ShaderNodeEmission")
    display.inputs["Color"].default_value = (*rgb, 1)
    display.inputs["Strength"].default_value = 1
    output = nodes.new("ShaderNodeOutputMaterial")
    value.node_tree.links.new(display.outputs[0], output.inputs["Surface"])
    value["purpose"] = "Flat diagram color. No biological light emission is represented."
    return value


def socket(group, name, socket_type, default=None, output=False):
    value = group.interface.new_socket(name=name, in_out="OUTPUT" if output else "INPUT", socket_type=socket_type)
    if default is not None:
        value.default_value = default
        if socket_type == "NodeSocketFloat":
            value.min_value = 0.01
    return value


def node_group(name, inputs, color):
    group = bpy.data.node_groups.new(name, "GeometryNodeTree")
    group.is_modifier = True
    socket(group, "Geometry", "NodeSocketGeometry", output=True)
    for key, value in inputs.items():
        socket(group, key, "NodeSocketFloat", value)
    source = group.nodes.new("NodeGroupInput")
    source.location = (-600, 0)
    target = group.nodes.new("NodeGroupOutput")
    target.location = (650, 0)
    finish = group.nodes.new("GeometryNodeSetMaterial")
    finish.inputs["Material"].default_value = material(color)
    finish.location = (450, 0)
    group.links.new(finish.outputs["Geometry"], target.inputs["Geometry"])
    group.asset_mark()
    group.asset_data.description = "MODEL. Flat membrane topology asset. Graphic units; not to scale."
    return group, source, finish


def math_node(group, operation, source, factor):
    node = group.nodes.new("ShaderNodeMath")
    node.operation = operation
    group.links.new(source, node.inputs[0])
    node.inputs[1].default_value = factor
    return node.outputs[0]


def curve_mesh(group, curve_output, radius_output):
    profile = group.nodes.new("GeometryNodeCurvePrimitiveCircle")
    profile.inputs["Resolution"].default_value = 8
    group.links.new(radius_output, profile.inputs["Radius"])
    converter = group.nodes.new("GeometryNodeCurveToMesh")
    group.links.new(curve_output, converter.inputs["Curve"])
    group.links.new(profile.outputs["Curve"], converter.inputs["Profile Curve"])
    return converter.outputs["Mesh"]


def make_groups():
    """Build real node groups for width, gap, radius, and protein span."""
    groups = {}
    for circular, name in ((False, "GN_MEMBRANE_CUTAWAY"), (True, "GN_VESICLE_SECTION")):
        inputs = {"Radius" if circular else "Width": 122 if circular else 530,
                  "Bilayer gap": 26, "Contour width": 4}
        group, source, finish = node_group(name, inputs, PALETTE["membrane"])
        join = group.nodes.new("GeometryNodeJoinGeometry")
        for side in (-1, 1):
            half_gap = math_node(group, "MULTIPLY", source.outputs["Bilayer gap"], side/2)
            if circular:
                radius = group.nodes.new("ShaderNodeMath")
                radius.operation = "ADD"
                group.links.new(source.outputs["Radius"], radius.inputs[0])
                group.links.new(half_gap, radius.inputs[1])
                curve = group.nodes.new("GeometryNodeCurvePrimitiveCircle")
                curve.inputs["Resolution"].default_value = 128
                group.links.new(radius.outputs[0], curve.inputs["Radius"])
            else:
                curve = group.nodes.new("GeometryNodeCurvePrimitiveLine")
                for direction, label in ((-1, "Start"), (1, "End")):
                    position = group.nodes.new("ShaderNodeCombineXYZ")
                    group.links.new(math_node(group, "MULTIPLY", source.outputs["Width"], direction/2), position.inputs["X"])
                    group.links.new(half_gap, position.inputs["Y"])
                    group.links.new(position.outputs[0], curve.inputs[label])
            mesh = curve_mesh(group, curve.outputs["Curve"], math_node(group, "MULTIPLY", source.outputs["Contour width"], 0.5))
            group.links.new(mesh, join.inputs["Geometry"])
        group.links.new(join.outputs[0], finish.inputs["Geometry"])
        groups[name] = group

    group, source, finish = node_group("GN_PROTEIN_TM", {"Domain span": 116, "Stem width": 12}, PALETTE["protein"])
    line = group.nodes.new("GeometryNodeCurvePrimitiveLine")
    for side, label in ((-1, "Start"), (1, "End")):
        position = group.nodes.new("ShaderNodeCombineXYZ")
        group.links.new(math_node(group, "MULTIPLY", source.outputs["Domain span"], side/2), position.inputs["Y"])
        group.links.new(position.outputs[0], line.inputs[label])
    group.links.new(curve_mesh(group, line.outputs["Curve"], math_node(group, "MULTIPLY", source.outputs["Stem width"], 0.5)), finish.inputs["Geometry"])
    groups["GN_PROTEIN_TM"] = group
    # Arrange nodes without changing their function. The graph stays editable.
    for group in groups.values():
        for index, node in enumerate(group.nodes):
            node.location = ((index % 5)*230, -(index//5)*200)
    return groups


def polygon(name, points, color, z):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([(x, HEIGHT-y, z) for x, y in points], [], [tuple(range(len(points)))])
    mesh.materials.append(material(color))
    return bpy.data.objects.new(name, mesh)


def stroke(name, points, color, width, z, closed=False):
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = width/2
    curve.bevel_resolution = 1
    spline = curve.splines.new("POLY")
    spline.points.add(len(points)-1)
    for point, (x, y) in zip(spline.points, points):
        point.co = (x, HEIGHT-y, z, 1)
    spline.use_cyclic_u = closed
    curve.materials.append(material(color))
    return bpy.data.objects.new(name, curve)


def build_objects(scene, layout, groups):
    collections = {}
    for layer in ("BACKGROUND", "MODEL", "ILLUS", "LABELS"):
        collection = bpy.data.collections.new("COLL_M02_"+layer)
        scene.collection.children.link(collection)
        collections[layer] = collection
    fonts = {False: bpy.data.fonts.load(str(FONT_FOLDER / "Arial.ttf")),
             True: bpy.data.fonts.load(str(FONT_FOLDER / "Arial Bold.ttf"))}
    result = []
    for index, element in enumerate(layout):
        g = element.geometry
        z = index * 10
        objects = []
        if element.kind == "text":
            data = bpy.data.curves.new(element.name, "FONT")
            data.body = g["text"]
            data.size = g["size"]
            data.font = fonts[g["bold"]]
            data.materials.append(material(element.color))
            obj = bpy.data.objects.new(element.name, data)
            obj.location = (g["x"], HEIGHT-g["y"], z)
        elif element.kind == "polygon":
            obj = polygon(element.name, g["points"], element.color, z)
        elif element.kind == "line":
            obj = stroke(element.name, g["points"], element.color, g["width"], z)
        elif element.kind == "circle":
            points = circle_points(g["x"], g["y"], g["radius"])
            obj = stroke(element.name, points, element.color, g["width"], z, True) if g["width"] else polygon(element.name, points, element.color, z)
        else:
            if element.kind == "vesicle":
                fill = polygon("MODEL_VESICLE_LUMEN", circle_points(g["x"], g["y"], g["radius"]-g["gap"]/2), PALETTE["lumen"], z-0.2)
                objects.append(fill)
            obj = bpy.data.objects.new(element.name, bpy.data.meshes.new(element.name))
            obj.location = (g["x"]+g.get("width", 0)/2, HEIGHT-g["y"], z)
            modifier = obj.modifiers.new(element.parameters["asset_id"], "NODES")
            modifier.node_group = groups[element.parameters["asset_id"]]
            for item in modifier.node_group.interface.items_tree:
                if item.item_type == "SOCKET" and item.in_out == "INPUT":
                    value = float(element.parameters[item.name])
                    if bpy.app.version >= (5, 2, 0):
                        getattr(modifier.properties.inputs, item.identifier).value = value
                    else:
                        modifier[item.identifier] = value
        objects.append(obj)
        for obj in objects:
            collections[element.layer].objects.link(obj)
            obj["classification"] = "MODEL" if element.layer == "MODEL" else "ILLUSTRATION"
            obj["review_status"] = "DRAFT"
            obj["panel"] = element.panel
            result.append((element, obj))
    return result


def svg_element(item):
    g, color = item.geometry, item.color
    def points(values):
        return " ".join(f"{x:.3f},{y:.3f}" for x, y in values)
    if item.kind == "text":
        weight = 700 if g["bold"] else 400
        return f'<text x="{g["x"]}" y="{g["y"]}" font-family="Arial, sans-serif" font-size="{g["size"]}" font-weight="{weight}" fill="{color}">{html.escape(g["text"])}</text>'
    if item.kind == "polygon":
        return f'<polygon points="{points(g["points"])}" fill="{color}"/>'
    if item.kind == "line":
        return f'<polyline points="{points(g["points"])}" fill="none" stroke="{color}" stroke-width="{g["width"]}" stroke-linecap="round"/>'
    if item.kind == "circle":
        fill = "none" if g["width"] else color
        return f'<circle cx="{g["x"]}" cy="{g["y"]}" r="{g["radius"]}" fill="{fill}" stroke="{color}" stroke-width="{g["width"]}"/>'
    if item.kind == "protein":
        return f'<path d="M {g["x"]} {g["y"]-g["span"]/2} v {g["span"]}" stroke="{color}" stroke-width="{g["stroke"]}" stroke-linecap="round"/>'
    if item.kind == "membrane":
        return "".join(f'<path d="M {g["x"]} {g["y"]+side*g["gap"]/2} h {g["width"]}" stroke="{color}" stroke-width="{g["stroke"]}"/>' for side in (-1, 1))
    fill = f'<circle cx="{g["x"]}" cy="{g["y"]}" r="{g["radius"]-g["gap"]/2}" fill="{PALETTE["lumen"]}"/>'
    return fill+"".join(f'<circle cx="{g["x"]}" cy="{g["y"]}" r="{g["radius"]+side*g["gap"]/2}" fill="none" stroke="{color}" stroke-width="{g["stroke"]}"/>' for side in (-1, 1))


def export_svg(layout, path, mode="COURS", stage=0, transparent=False):
    body = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080">',
            '<title>Équivalence topologique — prototype scientifique DRAFT</title>']
    for item in layout:
        if visible(item, mode, stage, transparent):
            body.append(f'<g id="{item.name}">{svg_element(item)}</g>')
    body.append("</svg>")
    path.write_text("\n".join(body), encoding="utf-8")


def configure_scene():
    scene = bpy.data.scenes.new("SEM_M02_TOPOLOGY_DRAFT")
    bpy.context.window.scene = scene
    engines = {value.identifier for value in scene.render.bl_rna.properties["engine"].enum_items}
    scene.render.engine = next(value for value in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT") if value in engines)
    scene.render.resolution_x, scene.render.resolution_y = WIDTH, HEIGHT
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.render.fps = 30
    scene.frame_start, scene.frame_end = 1, 720
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "None"
    scene.view_settings.exposure = 0
    scene.view_settings.gamma = 1
    scene.world = bpy.data.worlds.new("WORLD_SEM_FLAT")
    scene.world.color = (1, 1, 1)
    scene["review_status"] = "DRAFT"
    scene["animation_kind"] = "ILLUSTRATION: progressive reveal of static states. No simulated fusion."
    camera = bpy.data.cameras.new("CAM_M02_ORTHO_16x9")
    camera.type = "ORTHO"
    camera.ortho_scale = WIDTH
    camera.clip_end = 10000
    camera.dof.use_dof = False
    obj = bpy.data.objects.new(camera.name, camera)
    obj.location = (WIDTH/2, HEIGHT/2, 2000)
    scene.collection.objects.link(obj)
    scene.camera = obj
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == "VIEW_3D":
                area.spaces.active.region_3d.view_perspective = "CAMERA"
    return scene


def render_variant(scene, objects, path, mode="COURS", stage=0, transparent=False, resolution=1920):
    for element, obj in objects:
        obj.hide_render = not visible(element, mode, stage, transparent)
        obj.hide_viewport = obj.hide_render
    scene.render.film_transparent = transparent
    scene.render.resolution_x, scene.render.resolution_y = resolution, int(resolution*9/16)
    scene.render.filepath = str(path)
    bpy.ops.render.render(write_still=True, scene=scene.name)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-id", default=datetime.now().strftime("%Y%m%d-%H%M%S"))
    parser.add_argument("--draft-only", action="store_true")
    args = parser.parse_args(sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else [])
    if not args.run_id or any(c not in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_" for c in args.run_id):
        raise ValueError("Run ID must contain only letters, numbers, hyphens, and underscores.")
    output = PROJECT / "renders" / "module-02" / args.run_id
    blend_path = PROJECT / "blender" / "scenes" / f"module-02-{args.run_id}.blend"
    if output.exists() or blend_path.exists():
        raise FileExistsError("Run outputs already exist. Use a new run ID.")
    output.mkdir(parents=True)
    blend_path.parent.mkdir(parents=True, exist_ok=True)
    checks = topology_checks()
    layout = build_layout()
    scene = configure_scene()
    objects = build_objects(scene, layout, make_groups())
    bpy.context.view_layer.update()
    # Verify live evaluated geometry, not just names or inputs.
    evaluated = bpy.context.evaluated_depsgraph_get()
    node_counts = {}
    for element, obj in objects:
        if obj.modifiers:
            result = obj.evaluated_get(evaluated).to_mesh()
            node_counts[obj.name] = len(result.vertices)
            assert len(result.vertices) > 0, f"Empty node output: {obj.name}"
            obj.evaluated_get(evaluated).to_mesh_clear()

    variants = [("cours", "COURS", False), ("ed-question", "ED_QUESTION", False),
                ("ed-correction", "ED_CORRECTION", False), ("sans-labels-transparent", "NO_LABELS", True)]
    for filename, mode, transparent in variants:
        export_svg(layout, output / (filename+".svg"), mode, transparent=transparent)
        if not args.draft_only or filename == "cours":
            render_variant(scene, objects, output / (filename+".png"), mode, transparent=transparent,
                           resolution=1920 if args.draft_only else 3840)

    if not args.draft_only:
        for stage in (1, 2, 3, 0):
            render_variant(scene, objects, output / f"stage-{stage}.png", stage=stage)
            export_svg(layout, output / f"stage-{stage}.svg", stage=stage)

    # The timeline reveals already verified states. It does not interpolate membrane geometry.
    for element, obj in objects:
        for frame, stage in ((1, 1), (181, 2), (361, 3), (541, 0)):
            obj.hide_render = not visible(element, stage=stage)
            obj.hide_viewport = obj.hide_render
            obj.keyframe_insert(data_path="hide_render", frame=frame)
            obj.keyframe_insert(data_path="hide_viewport", frame=frame)
    for frame, name in ((1, "Donneur"), (181, "Vésicule"), (361, "Après exocytose"), (541, "Synthèse")):
        scene.timeline_markers.new(name, frame=frame)
    scene.frame_set(541)
    scene.render.film_transparent = False
    scene.render.resolution_x, scene.render.resolution_y = WIDTH, HEIGHT
    scene.render.filepath = "//../../renders/module-02/" + args.run_id + "/animation/"
    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=str(blend_path))
    report = {"status": "DRAFT", "blender_version": bpy.app.version_string,
              "run_id": args.run_id, "topology_checks": checks, "node_output_vertices": node_counts,
              "animation": "24-second progressive reveal, not continuous budding or fusion",
              "human_scientific_review": "pending", "blend_file": str(blend_path.relative_to(PROJECT)),
              "render_directory": str(output.relative_to(PROJECT))}
    (output / "build-report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
    (output / "sequence.txt").write_text("".join(f"file 'stage-{stage}.png'\nduration 6\n" for stage in (1, 2, 3, 0))+"file 'stage-0.png'\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False))


if __name__ == "__main__":
    main()
