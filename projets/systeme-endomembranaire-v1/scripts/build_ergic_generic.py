"""Build paired 2D and 3D teaching models of one generic ERGIC cluster.

MODEL: a pleomorphic tubulovesicular compartment with a visible lumen.
The scene does not show coats, cargo flow, or a molecular structure.
"""

from __future__ import annotations

from math import cos, pi, sin
from pathlib import Path

import bmesh
import bpy
from mathutils import Vector


PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIRECTORY = PROJECT_ROOT / "blender" / "components" / "ergic-generic-01"
RENDER_DIRECTORY = PROJECT_ROOT / "renders" / "components" / "ergic-generic-01"

OUTLINE_RGB = (31, 88, 99)
MEMBRANE_RGB = (70, 151, 164)
MEMBRANE_LIGHT_RGB = (126, 196, 205)
LUMEN_RGB = (202, 229, 232)


def linear_channel(value: int) -> float:
    """Convert one 8-bit sRGB channel to linear color."""
    channel = value / 255.0
    if channel <= 0.04045:
        return channel / 12.92
    return ((channel + 0.055) / 1.055) ** 2.4


def color(rgb: tuple[int, int, int]) -> tuple[float, float, float, float]:
    """Return a Blender linear RGBA color."""
    return tuple(linear_channel(channel) for channel in rgb) + (1.0,)


def flat_material(name: str, rgb: tuple[int, int, int]) -> bpy.types.Material:
    """Create one unlit material for the conventional 2D section."""
    material = bpy.data.materials.new(name)
    material.use_nodes = True
    nodes = material.node_tree.nodes
    nodes.clear()
    output = nodes.new("ShaderNodeOutputMaterial")
    emission = nodes.new("ShaderNodeEmission")
    emission.inputs["Color"].default_value = color(rgb)
    emission.inputs["Strength"].default_value = 1.0
    material.node_tree.links.new(emission.outputs["Emission"], output.inputs["Surface"])
    return material


def shaded_material(
    name: str,
    rgb: tuple[int, int, int],
    roughness: float = 0.64,
) -> bpy.types.Material:
    """Create one soft material for the 3D teaching model."""
    material = bpy.data.materials.new(name)
    material.use_nodes = True
    principled = material.node_tree.nodes.get("Principled BSDF")
    principled.inputs["Base Color"].default_value = color(rgb)
    principled.inputs["Roughness"].default_value = roughness
    if "Specular IOR Level" in principled.inputs:
        principled.inputs["Specular IOR Level"].default_value = 0.28
    return material


def add_profile(
    collection: bpy.types.Collection,
    name: str,
    points: list[tuple[float, float]],
    y: float,
    material: bpy.types.Material,
) -> bpy.types.Object:
    """Create one filled profile in the XZ teaching plane."""
    vertices = [(x, y, z) for x, z in points]
    mesh = bpy.data.meshes.new(name + "_MESH")
    mesh.from_pydata(vertices, [], [tuple(range(len(vertices)))])
    mesh.materials.append(material)
    obj = bpy.data.objects.new(name, mesh)
    collection.objects.link(obj)
    return obj


def irregular_profile(
    center_x: float,
    center_z: float,
    radius_x: float,
    radius_z: float,
    scale: float,
    count: int = 128,
) -> list[tuple[float, float]]:
    """Return a smooth pleomorphic profile without random geometry."""
    points = []
    for index in range(count):
        angle = 2.0 * pi * index / count
        modulation = 1.0 + 0.10 * sin(3.0 * angle + 0.35) + 0.055 * sin(5.0 * angle - 0.7)
        x = center_x + scale * radius_x * modulation * cos(angle)
        z = center_z + scale * radius_z * modulation * sin(angle)
        points.append((x, z))
    return points


def add_flat_tube(
    collection: bpy.types.Collection,
    name: str,
    points: list[tuple[float, float]],
    y: float,
    radius: float,
    material: bpy.types.Material,
) -> bpy.types.Object:
    """Create one flat rounded tube without 3D bevel artifacts."""
    sampled = sample_catmull_rom(points, samples_per_segment=14)
    left = []
    right = []
    for index, (x, z) in enumerate(sampled):
        previous = sampled[max(0, index - 1)]
        following = sampled[min(len(sampled) - 1, index + 1)]
        tangent_x = following[0] - previous[0]
        tangent_z = following[1] - previous[1]
        length = max((tangent_x * tangent_x + tangent_z * tangent_z) ** 0.5, 0.0001)
        normal_x = -tangent_z / length
        normal_z = tangent_x / length
        left.append((x + radius * normal_x, z + radius * normal_z))
        right.append((x - radius * normal_x, z - radius * normal_z))
    obj = add_profile(collection, name, left + list(reversed(right)), y, material)
    add_disk(collection, name + "_START_CAP", *sampled[0], radius, radius, y, material)
    add_disk(collection, name + "_END_CAP", *sampled[-1], radius, radius, y, material)
    return obj


def sample_catmull_rom(
    points: list[tuple[float, float]],
    samples_per_segment: int,
) -> list[tuple[float, float]]:
    """Sample one smooth path through the specified control points."""
    padded = [points[0], *points, points[-1]]
    sampled = []
    for segment in range(1, len(padded) - 2):
        p0, p1, p2, p3 = padded[segment - 1 : segment + 3]
        for step in range(samples_per_segment):
            t = step / samples_per_segment
            t2 = t * t
            t3 = t2 * t
            x = 0.5 * (
                2.0 * p1[0]
                + (-p0[0] + p2[0]) * t
                + (2.0 * p0[0] - 5.0 * p1[0] + 4.0 * p2[0] - p3[0]) * t2
                + (-p0[0] + 3.0 * p1[0] - 3.0 * p2[0] + p3[0]) * t3
            )
            z = 0.5 * (
                2.0 * p1[1]
                + (-p0[1] + p2[1]) * t
                + (2.0 * p0[1] - 5.0 * p1[1] + 4.0 * p2[1] - p3[1]) * t2
                + (-p0[1] + 3.0 * p1[1] - 3.0 * p2[1] + p3[1]) * t3
            )
            sampled.append((x, z))
    sampled.append(points[-1])
    return sampled


def add_disk(
    collection: bpy.types.Collection,
    name: str,
    center_x: float,
    center_z: float,
    radius_x: float,
    radius_z: float,
    y: float,
    material: bpy.types.Material,
) -> bpy.types.Object:
    """Create one elliptical section profile."""
    points = [
        (
            center_x + radius_x * cos(2.0 * pi * index / 64),
            center_z + radius_z * sin(2.0 * pi * index / 64),
        )
        for index in range(64)
    ]
    return add_profile(collection, name, points, y, material)


def configure_render(scene: bpy.types.Scene) -> None:
    """Apply the shared render settings."""
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x = 1800
    scene.render.resolution_y = 1500
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "Medium High Contrast"
    world = bpy.data.worlds.new("WORLD_ERGIC_WHITE")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (1.0, 1.0, 1.0, 1.0)
    world.node_tree.nodes["Background"].inputs[1].default_value = 0.8
    scene.world = world


def add_scene_metadata(scene: bpy.types.Scene, view: str) -> None:
    """Record the scientific scope in the Blender scene."""
    scene["asset_id"] = "MODEL_ERGIC_GENERIC"
    scene["version"] = "0.1.0"
    scene["review_status"] = "REVIEW_READY"
    scene["classification"] = "MODEL"
    scene["audience"] = "First-year health-science students"
    scene["view"] = view
    scene["teaching_message"] = (
        "The ERGIC is a pleomorphic tubulovesicular intermediate compartment, "
        "not a Golgi stack or one transport vesicle."
    )
    scene["simplifications"] = (
        "One generic mammalian ERGIC cluster. Shape, size, profile count, and "
        "membrane thickness are schematic. No coat, cargo, polarity, transport "
        "direction, or connection to the ER or Golgi is asserted."
    )
    scene["scientific_basis"] = (
        "Bannykh et al., J Cell Biol 1996, doi:10.1083/jcb.135.1.19; "
        "Ben-Tekaya et al., Mol Biol Cell 2010, doi:10.1091/mbc.E10-01-0022."
    )


def render_white_and_transparent(scene: bpy.types.Scene, stem: str) -> None:
    """Render one white-background PNG and one transparent PNG."""
    for transparent, suffix in ((False, "white"), (True, "transparent")):
        scene.render.film_transparent = transparent
        scene.render.filepath = str(RENDER_DIRECTORY / f"{stem}-{suffix}.png")
        bpy.ops.render.render(write_still=True)
    scene.render.film_transparent = False


def build_2d() -> None:
    """Build a conventional section with visible membrane and lumen."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    configure_render(scene)

    cluster = bpy.data.collections.new("COLL_MODEL_ERGIC_SECTION")
    peripheral = bpy.data.collections.new("COLL_MODEL_ERGIC_PERIPHERAL_PROFILES")
    scene.collection.children.link(cluster)
    scene.collection.children.link(peripheral)

    outline = flat_material("MAT_ERGIC_OUTLINE", OUTLINE_RGB)
    membrane = flat_material("MAT_ERGIC_MEMBRANE", MEMBRANE_RGB)
    lumen = flat_material("MAT_ERGIC_LUMEN", LUMEN_RGB)

    center = (0.05, 0.05)
    outer_profile = irregular_profile(*center, 1.72, 1.28, 1.0)
    membrane_profile = irregular_profile(*center, 1.72, 1.28, 0.93)
    lumen_profile = irregular_profile(*center, 1.72, 1.28, 0.77)
    add_profile(cluster, "MODEL_ERGIC_CENTRAL_OUTLINE", outer_profile, -0.16, outline)
    add_profile(cluster, "MODEL_ERGIC_CENTRAL_MEMBRANE", membrane_profile, -0.24, membrane)
    add_profile(cluster, "MODEL_ERGIC_CENTRAL_LUMEN", lumen_profile, -0.32, lumen)

    branches = [
        [(-1.20, 0.65), (-2.00, 1.18), (-2.88, 1.08), (-3.44, 0.66)],
        [(-1.42, -0.30), (-2.20, -0.52), (-2.82, -1.02), (-3.42, -0.92)],
        [(0.72, 0.96), (1.28, 1.58), (2.05, 1.62), (2.70, 1.30)],
        [(1.15, -0.54), (1.84, -0.92), (2.48, -0.78), (3.10, -1.15)],
        [(0.06, -1.02), (0.18, -1.72), (-0.18, -2.20)],
    ]
    for index, points in enumerate(branches):
        add_flat_tube(cluster, f"MODEL_ERGIC_BRANCH_{index:02}_OUTLINE", points, 0.10, 0.29, outline)
    for index, points in enumerate(branches):
        add_flat_tube(cluster, f"MODEL_ERGIC_BRANCH_{index:02}_MEMBRANE", points, 0.02, 0.23, membrane)
    for index, points in enumerate(branches):
        add_flat_tube(cluster, f"MODEL_ERGIC_BRANCH_{index:02}_LUMEN", points, -0.07, 0.13, lumen)

    vesicles = [
        (-3.65, 1.48, 0.42, 0.33, -0.25),
        (3.35, 1.54, 0.34, 0.30, 0.18),
        (3.82, 0.40, 0.46, 0.37, -0.15),
        (-3.92, -0.35, 0.31, 0.27, 0.12),
        (2.92, -1.78, 0.38, 0.31, 0.28),
    ]
    for index, (x, z, radius_x, radius_z, _rotation) in enumerate(vesicles):
        add_disk(peripheral, f"MODEL_ERGIC_PROFILE_{index:02}_OUTLINE", x, z, radius_x, radius_z, 0.10, outline)
        add_disk(
            peripheral,
            f"MODEL_ERGIC_PROFILE_{index:02}_MEMBRANE",
            x,
            z,
            radius_x * 0.88,
            radius_z * 0.88,
            0.02,
            membrane,
        )
        add_disk(
            peripheral,
            f"MODEL_ERGIC_PROFILE_{index:02}_LUMEN",
            x,
            z,
            radius_x * 0.58,
            radius_z * 0.58,
            -0.07,
            lumen,
        )

    cluster["classification"] = "MODEL"
    cluster["role"] = "Main pleomorphic tubulovesicular section with a continuous lumen."
    peripheral["classification"] = "MODEL"
    peripheral["role"] = "Nearby membrane profiles. They do not encode motion or coat identity."
    cluster.asset_mark()
    peripheral.asset_mark()

    camera_data = bpy.data.cameras.new("CAM_ERGIC_2D")
    camera = bpy.data.objects.new("CAM_ERGIC_2D", camera_data)
    scene.collection.objects.link(camera)
    camera.location = (0.0, -16.0, 0.0)
    camera.rotation_euler = (Vector((0.0, 0.0, 0.0)) - camera.location).to_track_quat("-Z", "Y").to_euler()
    camera_data.type = "ORTHO"
    camera_data.ortho_scale = 9.2
    scene.camera = camera

    add_scene_metadata(scene, "Conventional 2D section")
    assert not any(obj.type == "FONT" for obj in scene.objects)
    render_white_and_transparent(scene, "ergic-2d")
    bpy.ops.wm.save_as_mainfile(
        filepath=str(OUTPUT_DIRECTORY / "ergic-2d-0.1.0.blend"),
        compress=True,
    )


def create_metaball_shell(collection: bpy.types.Collection) -> bpy.types.Object:
    """Create one continuous pleomorphic surface from deterministic elements."""
    metaball = bpy.data.metaballs.new("MODEL_ERGIC_MAIN_METABALL")
    metaball.resolution = 0.065
    metaball.render_resolution = 0.055
    metaball.threshold = 0.72
    obj = bpy.data.objects.new("MODEL_ERGIC_MAIN_SHELL", metaball)
    collection.objects.link(obj)
    elements = [
        (-1.05, 0.00, 0.10, 0.96),
        (-0.25, 0.06, 0.16, 1.08),
        (0.62, 0.02, 0.06, 0.94),
        (1.28, -0.02, -0.02, 0.70),
        (-1.78, 0.08, 0.48, 0.58),
        (-2.30, 0.08, 0.92, 0.42),
        (1.82, -0.04, -0.42, 0.52),
        (2.30, -0.06, -0.80, 0.36),
        (0.22, 0.10, 0.88, 0.50),
        (0.38, 0.10, 1.42, 0.34),
        (-0.68, -0.02, -0.78, 0.50),
        (-0.76, -0.02, -1.32, 0.34),
    ]
    for x, y, z, radius in elements:
        element = metaball.elements.new()
        element.co = (x, y, z)
        element.radius = radius

    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.convert(target="MESH")
    obj = bpy.context.object
    obj.name = "MODEL_ERGIC_MAIN_CUTAWAY"

    mesh_data = obj.data
    edit_mesh = bmesh.new()
    edit_mesh.from_mesh(mesh_data)
    geometry = list(edit_mesh.verts) + list(edit_mesh.edges) + list(edit_mesh.faces)
    bmesh.ops.bisect_plane(
        edit_mesh,
        geom=geometry,
        plane_co=(0.0, -0.24, 0.0),
        plane_no=(0.0, 1.0, 0.0),
        clear_inner=True,
        clear_outer=False,
    )
    bmesh.ops.recalc_face_normals(edit_mesh, faces=list(edit_mesh.faces))
    edit_mesh.to_mesh(mesh_data)
    edit_mesh.free()
    for polygon in mesh_data.polygons:
        polygon.use_smooth = True
    return obj


def add_uv_ellipsoid(
    collection: bpy.types.Collection,
    name: str,
    location: tuple[float, float, float],
    scale: tuple[float, float, float],
    rotation: tuple[float, float, float],
    material: bpy.types.Material,
) -> bpy.types.Object:
    """Create one editable peripheral vesicular profile."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, location=location, rotation=rotation)
    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    for source_collection in list(obj.users_collection):
        source_collection.objects.unlink(obj)
    collection.objects.link(obj)
    obj.data.materials.append(material)
    for polygon in obj.data.polygons:
        polygon.use_smooth = True
    subdivision = obj.modifiers.new("Smooth profile", "SUBSURF")
    subdivision.levels = 1
    subdivision.render_levels = 1
    return obj


def add_area_light(
    scene: bpy.types.Scene,
    name: str,
    location: tuple[float, float, float],
    energy: float,
    size: float,
) -> None:
    """Add one soft studio light."""
    light_data = bpy.data.lights.new(name, "AREA")
    light_data.energy = energy
    light_data.shape = "DISK"
    light_data.size = size
    light = bpy.data.objects.new(name, light_data)
    scene.collection.objects.link(light)
    light.location = location
    light.rotation_euler = (Vector((0.0, 0.0, 0.0)) - light.location).to_track_quat("-Z", "Y").to_euler()


def build_3d() -> None:
    """Build an editable cutaway shell and nearby vesicular profiles."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    configure_render(scene)
    scene.view_settings.look = "Medium High Contrast"

    cluster = bpy.data.collections.new("COLL_MODEL_ERGIC_CLUSTER")
    peripheral = bpy.data.collections.new("COLL_MODEL_ERGIC_PERIPHERAL_PROFILES")
    scene.collection.children.link(cluster)
    scene.collection.children.link(peripheral)

    outer_material = shaded_material("MAT_ERGIC_OUTER", (55, 132, 146))
    lumen_material = shaded_material("MAT_ERGIC_LUMEN", (183, 217, 222), 0.78)
    rim_material = shaded_material("MAT_ERGIC_CUT_RIM", (43, 111, 122), 0.62)

    shell = create_metaball_shell(cluster)
    shell.data.materials.append(outer_material)
    shell.data.materials.append(lumen_material)
    shell.data.materials.append(rim_material)
    solidify = shell.modifiers.new("Biological membrane shell", "SOLIDIFY")
    solidify.thickness = -0.14
    solidify.offset = 0.0
    solidify.use_even_offset = True
    solidify.material_offset = 1
    solidify.material_offset_rim = 2
    subdivision = shell.modifiers.new("Smooth organic surface", "SUBSURF")
    subdivision.levels = 1
    subdivision.render_levels = 1

    vesicles = [
        ((-3.05, -0.15, 0.72), (0.46, 0.34, 0.40), (0.1, 0.2, -0.3)),
        ((-2.82, 0.46, -0.65), (0.36, 0.29, 0.32), (0.2, -0.1, 0.35)),
        ((2.88, -0.22, 0.72), (0.42, 0.31, 0.36), (-0.1, 0.2, 0.4)),
        ((3.18, 0.28, -0.36), (0.34, 0.28, 0.30), (0.3, 0.0, -0.2)),
        ((1.92, 0.88, -0.92), (0.50, 0.27, 0.30), (0.15, 0.4, 0.75)),
    ]
    for index, (location, scale, rotation) in enumerate(vesicles):
        add_uv_ellipsoid(
            peripheral,
            f"MODEL_ERGIC_PERIPHERAL_PROFILE_{index:02}",
            location,
            scale,
            rotation,
            outer_material,
        )

    cluster["classification"] = "MODEL"
    cluster["role"] = "Continuous pleomorphic shell with a display cut and visible lumen."
    peripheral["classification"] = "MODEL"
    peripheral["role"] = "Nearby membrane profiles. They do not encode transport direction."
    cluster.asset_mark()
    peripheral.asset_mark()

    camera_data = bpy.data.cameras.new("CAM_ERGIC_3D")
    camera = bpy.data.objects.new("CAM_ERGIC_3D", camera_data)
    scene.collection.objects.link(camera)
    camera.location = (5.2, -12.0, 4.2)
    target = Vector((0.0, 0.08, 0.0))
    camera.rotation_euler = (target - camera.location).to_track_quat("-Z", "Y").to_euler()
    camera_data.type = "ORTHO"
    camera_data.ortho_scale = 8.4
    scene.camera = camera

    scene.world.node_tree.nodes["Background"].inputs[1].default_value = 0.82
    add_area_light(scene, "LIGHT_KEY", (-4.5, -5.5, 8.5), 260.0, 5.5)
    add_area_light(scene, "LIGHT_FILL", (6.0, -2.0, 3.0), 110.0, 4.0)
    add_area_light(scene, "LIGHT_RIM", (0.0, 5.0, 7.0), 180.0, 3.5)

    add_scene_metadata(scene, "3D cutaway")
    assert not any(obj.type == "FONT" for obj in scene.objects)
    render_white_and_transparent(scene, "ergic-3d")
    bpy.ops.wm.save_as_mainfile(
        filepath=str(OUTPUT_DIRECTORY / "ergic-3d-0.1.0.blend"),
        compress=True,
    )


def main() -> None:
    """Build both views in a new draft directory."""
    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    RENDER_DIRECTORY.mkdir(parents=True, exist_ok=True)
    build_2d()
    build_3d()


if __name__ == "__main__":
    main()
