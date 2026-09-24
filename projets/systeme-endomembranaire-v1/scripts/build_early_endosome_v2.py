"""Build a continuous early-endosome model and its matching section.

MODEL, not a measured reconstruction. The two narrow tubules share the
vacuolar lumen. The display cut is not a biological opening.
"""
from pathlib import Path
from math import sin, cos, pi
import sys
import bpy
import bmesh
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_early_endosome as common

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "blender/components/early-endosome-02"
RENDERS = ROOT / "renders/components/early-endosome-02"
VERSION = "0.2.0"


def sphere(name, location, scale):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=64, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return obj


def tube(name, points, radius):
    """Sweep a circular cross-section along a planar curved path."""
    samples = common.sample_catmull_rom(points, 24)
    vertices, faces = [], []
    count = 32
    for i, (x, z) in enumerate(samples):
        a = samples[max(0, i - 1)]
        b = samples[min(len(samples) - 1, i + 1)]
        tangent = Vector((b[0] - a[0], 0, b[1] - a[1])).normalized()
        normal = Vector((-tangent.z, 0, tangent.x))
        for j in range(count):
            angle = j * 2 * pi / count
            vertices.append(Vector((x, 0, z)) + radius * (cos(angle) * Vector((0, 1, 0)) + sin(angle) * normal))
        if i:
            for j in range(count):
                faces.append(((i-1)*count+j, (i-1)*count+(j+1)%count, i*count+(j+1)%count, i*count+j))
    faces.extend([tuple(reversed(range(count))), tuple((len(samples)-1)*count+j for j in range(count))])
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    end = samples[-1]
    cap = sphere(name + "_CAP", (end[0], 0, end[1]), (radius, radius, radius))
    return [obj, cap]


def make_surface():
    """Union the vacuole and two tubules into one watertight surface."""
    body = sphere("MODEL_ENDOSOME_EARLY_SURFACE", (0, 0, 0), (1.85, 1.35, 1.48))
    for vertex in body.data.vertices:
        x, y, z = vertex.co
        vertex.co.x += 0.13 * sin(1.8*z) * (1 - (x/2.1)**2)
        vertex.co.z += 0.07 * sin(2*x)
    parts = [body]
    parts += tube("MODEL_TUBULE_UPPER", [(-1.35, .72), (-1.82, 1.14), (-2.18, 1.7), (-2.85, 1.95), (-3.25, 1.90)], .155)
    parts += tube("MODEL_TUBULE_RIGHT", [(1.35, -.37), (1.96, -.55), (2.6, -.33), (3.12, .15), (3.52, .20)], .145)
    bpy.ops.object.select_all(action="DESELECT")
    for part in parts:
        part.select_set(True)
    bpy.context.view_layer.objects.active = body
    bpy.ops.object.join()
    body.data.remesh_voxel_size = .025
    bpy.ops.object.voxel_remesh()
    smooth = body.modifiers.new("Smooth continuous junctions", "SMOOTH")
    smooth.factor = 1.3
    smooth.iterations = 12
    bpy.ops.object.modifier_apply(modifier=smooth.name)
    bm = bmesh.new()
    bm.from_mesh(body.data)
    bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
    assert all(edge.is_manifold for edge in bm.edges), "The closed surface must be manifold."
    unseen = set(bm.verts)
    stack = [unseen.pop()]
    while stack:
        vertex = stack.pop()
        for edge in vertex.link_edges:
            other = edge.other_vert(vertex)
            if other in unseen:
                unseen.remove(other)
                stack.append(other)
    assert not unseen, "The endosome surface must have one connected component."
    bm.to_mesh(body.data)
    bm.free()
    return body


def section_surface(obj):
    """Cut the same surface used for the complete 3D model."""
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    bmesh.ops.bisect_plane(bm, geom=list(bm.verts)+list(bm.edges)+list(bm.faces), plane_co=(0,0,0), plane_no=(0,1,0), clear_inner=True)
    edges = [edge for edge in bm.edges if edge.is_boundary]
    assert edges and all(abs(v.co.y) < .001 for e in edges for v in e.verts)
    first = edges[0].verts[0]
    current, previous = first, None
    points = []
    while True:
        points.append((current.co.x, current.co.z))
        neighbors = [e.other_vert(current) for e in current.link_edges if e.is_boundary]
        following = next(v for v in neighbors if v != previous)
        previous, current = current, following
        if current == first:
            break
        assert len(points) <= len(edges), "The section contour must form one loop."
    assert len(points) == len(edges), "The cut must have one continuous boundary."
    bm.to_mesh(obj.data)
    bm.free()
    return points


def camera(scene, location, target, scale):
    data = bpy.data.cameras.new("CAM_ENDOSOME_EARLY")
    obj = bpy.data.objects.new(data.name, data)
    scene.collection.objects.link(obj)
    obj.location = location
    obj.rotation_euler = (Vector(target)-obj.location).to_track_quat("-Z", "Y").to_euler()
    data.type = "ORTHO"
    data.ortho_scale = scale
    scene.camera = obj


def metadata(scene, view):
    common.add_scene_metadata(scene, view)
    scene["version"] = VERSION
    scene["simplifications"] = "Generic early endosome with two tubular extensions. Dimensions are schematic. Membrane thickness is enlarged for readability. Cargo, molecular markers and intraluminal vesicles are omitted."
    scene["topology_check"] = "One connected closed source surface; one continuous section contour."


def export(scene, view):
    metadata(scene, view)
    assert not any(o.type == "FONT" for o in scene.objects)
    for transparent, suffix in ((False, "white"), (True, "transparent")):
        scene.render.film_transparent = transparent
        scene.render.filepath = str(RENDERS / f"early-endosome-{view}-{suffix}.png")
        bpy.ops.render.render(write_still=True)
    scene.render.film_transparent = False
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT / f"early-endosome-{view}-{VERSION}.blend"), compress=True)


def stroke(collection, name, points, width, material, y):
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.resolution_u = 2
    curve.bevel_depth = width
    curve.bevel_resolution = 3
    spline = curve.splines.new("POLY")
    spline.points.add(len(points)-1)
    for point, (x,z) in zip(spline.points, points):
        point.co = (x,y,z,1)
    spline.use_cyclic_u = True
    obj = bpy.data.objects.new(name, curve)
    collection.objects.link(obj)
    curve.materials.append(material)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    RENDERS.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    common.configure_render(scene)
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 48
    scene.cycles.use_denoising = True
    scene.view_settings.look = "Medium High Contrast"
    body = make_surface()
    complete = body.copy()
    complete.data = body.data.copy()
    hidden = bpy.data.collections.new("COLL_MODEL_COMPLETE_ALTERNATIVE")
    scene.collection.children.link(hidden)
    hidden.objects.link(complete)
    hidden.hide_render = True
    hidden.hide_viewport = True
    complete.name = "MODEL_ENDOSOME_EARLY_COMPLETE"
    points = section_surface(body)
    body.name = "MODEL_ENDOSOME_EARLY_DISPLAY_CUT"
    outer = common.shaded_material("MAT_MEMBRANE_OUTER", (67,146,157), .48)
    inner = common.shaded_material("MAT_MEMBRANE_LUMINAL", (159,204,207), .62)
    rim = common.shaded_material("MAT_MEMBRANE_CUT_EDGE", (34,102,114), .62)
    for obj in (body, complete):
        for mat in (outer, inner, rim):
            obj.data.materials.append(mat)
        for polygon in obj.data.polygons:
            polygon.use_smooth = True
        shell = obj.modifiers.new("Single membrane with visible thickness", "SOLIDIFY")
        shell.thickness = .042
        shell.offset = -1
        shell.material_offset = 1
        shell.material_offset_rim = 2
        shell.use_even_offset = True
        obj["classification"] = "MODEL"
        obj.asset_mark()
    # Camera rays see white. Ambient light remains low enough to reveal depth.
    nodes = scene.world.node_tree.nodes
    nodes.clear()
    output = nodes.new("ShaderNodeOutputWorld")
    mix = nodes.new("ShaderNodeMixShader")
    path = nodes.new("ShaderNodeLightPath")
    ambient = nodes.new("ShaderNodeBackground")
    ambient.inputs["Strength"].default_value = .28
    white = nodes.new("ShaderNodeBackground")
    white.inputs["Color"].default_value = (1,1,1,1)
    white.inputs["Strength"].default_value = 1
    links = scene.world.node_tree.links
    links.new(path.outputs["Is Camera Ray"], mix.inputs[0])
    links.new(ambient.outputs[0], mix.inputs[1])
    links.new(white.outputs[0], mix.inputs[2])
    links.new(mix.outputs[0], output.inputs[0])
    common.add_area_light(scene, "LIGHT_KEY", (-3,-4,7), 450, 4)
    common.add_area_light(scene, "LIGHT_FILL", (4,-2,1), 110, 5)
    camera(scene, (3.8,-10,4.6), (.1,0,.25), 8.3)
    export(scene, "3d")
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    common.configure_render(scene)
    collection = bpy.data.collections.new("COLL_MODEL_ENDOSOME_EARLY_SECTION")
    scene.collection.children.link(collection)
    lumen = common.flat_material("MAT_LUMEN", (228,242,242))
    outline = common.flat_material("MAT_MEMBRANE_EDGE", (38,104,114))
    membrane = common.flat_material("MAT_MEMBRANE", (91,164,173))
    common.add_profile(collection, "MODEL_CONTINUOUS_LUMEN", points, 0, lumen)
    stroke(collection, "MODEL_MEMBRANE_OUTLINE", points, .047, outline, -.08)
    stroke(collection, "MODEL_MEMBRANE", points, .026, membrane, -.14)
    collection.asset_mark()
    camera(scene, (.1,-15,.25), (.1,0,.25), 8.1)
    export(scene, "2d")


if __name__ == "__main__":
    main()
