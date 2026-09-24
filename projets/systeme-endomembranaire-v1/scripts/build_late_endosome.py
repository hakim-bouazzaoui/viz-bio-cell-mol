"""Build a paired teaching model of a multivesicular late endosome.

MODEL: one limiting membrane and eleven closed intraluminal vesicles.
The 2D section intersects eight vesicles. The 3D view keeps all vesicles whole.
All dimensions are schematic.
"""
from pathlib import Path
from math import sin, cos, pi, acos
import sys
import bpy
import bmesh
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_early_endosome as common
import build_early_endosome_v2 as geometry

ROOT = Path(__file__).resolve().parents[1]
REPOSITORY = ROOT.parents[1]
SOURCE = REPOSITORY / "assets/cell_components/early-endosome-3d-0.2.0.blend"
OUT = ROOT / "blender/components/late-endosome-01"
RENDERS = ROOT / "renders/components/late-endosome-01"
VESICLES = [
    (-.90, .03, .70, .25),
    (-.15, .08, 1.05, .22),
    (.67, .00, .75, .28),
    (1.15, .08, .10, .23),
    (.63, .05, -.63, .29),
    (-.16, .00, -.95, .23),
    (-.91, .02, -.43, .27),
    (-.25, .05, .12, .29),
    (-.50, .72, .65, .22),
    (.58, .65, .10, .22),
    (-.50, .62, -.53, .21),
]
AXES = (1.85, 1.45, 1.60)


def check_positions():
    """Require distinct vesicles that fit inside the limiting membrane."""
    for index, (x, y, z, radius) in enumerate(VESICLES):
        extent = sum((value/axis)**2 for value, axis in zip((x,y,z), AXES))**.5
        assert extent + radius/min(AXES) < .93, "A vesicle is too close to the limiting membrane."
        for other in VESICLES[:index]:
            distance = (Vector((x,y,z))-Vector(other[:3])).length
            assert distance > radius + other[3] + .05, "Intraluminal vesicles must not overlap."


def move_to_collection(obj, collection):
    for previous in list(obj.users_collection):
        previous.objects.unlink(obj)
    collection.objects.link(obj)


def check_closed(obj):
    """Check the uncut mesh before adding membrane thickness."""
    mesh = bmesh.new()
    mesh.from_mesh(obj.data)
    assert all(edge.is_manifold for edge in mesh.edges), "The source membrane must be closed."
    mesh.free()


def membrane(obj, materials):
    """Use one consistent bilayer thickness for all membranes."""
    for material in materials:
        obj.data.materials.append(material)
    for polygon in obj.data.polygons:
        polygon.use_smooth = True
    modifier = obj.modifiers.new("Single membrane thickness", "SOLIDIFY")
    modifier.thickness = .035
    modifier.offset = -1
    modifier.material_offset = 1
    modifier.material_offset_rim = 2
    # Even offsets can create spikes at tiny triangles on a section rim.
    modifier.use_even_offset = False
    obj["classification"] = "MODEL"


def cut_sphere(name, parameters):
    """Create regular rings up to the exact plane intersection."""
    x, y, z, radius = parameters
    rings, segments = 40, 96
    final_angle = acos(-y/radius)
    vertices = [(x,y+radius,z)]
    faces = []
    for ring in range(1, rings+1):
        angle = final_angle*ring/rings
        ring_radius = radius*sin(angle)
        ring_y = y+radius*cos(angle) if ring < rings else 0.0
        for index in range(segments):
            around = 2*pi*index/segments
            vertices.append((x+ring_radius*cos(around), ring_y, z+ring_radius*sin(around)))
    for index in range(segments):
        faces.append((0,1+index,1+(index+1)%segments))
    for ring in range(rings-1):
        previous = 1+ring*segments
        following = previous+segments
        for index in range(segments):
            other = (index+1)%segments
            faces.append((previous+index,following+index,following+other,previous+other))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    obj = bpy.data.objects.new(name, mesh)
    edit_mesh = bmesh.new()
    edit_mesh.from_mesh(mesh)
    bmesh.ops.recalc_face_normals(edit_mesh, faces=list(edit_mesh.faces))
    edit_mesh.to_mesh(mesh)
    edit_mesh.free()
    contour = [(a,c) for a,b,c in vertices[-segments:]]
    return obj, contour


def source_and_display(obj, hidden, visible, materials, cut, sphere_parameters=None):
    """Keep a complete membrane and a separate display copy."""
    check_closed(obj)
    move_to_collection(obj, hidden)
    name = obj.name.replace("COMPLETE", "DISPLAY")
    if sphere_parameters:
        display, contour = cut_sphere(name, sphere_parameters)
    else:
        display = obj.copy()
        display.data = obj.data.copy()
        display.name = name
        contour = geometry.section_surface(display) if cut else None
    visible.objects.link(display)
    if cut:
        mesh = bmesh.new()
        mesh.from_mesh(display.data)
        bmesh.ops.remove_doubles(mesh, verts=list(mesh.verts), dist=.00001)
        bmesh.ops.dissolve_degenerate(mesh, edges=list(mesh.edges), dist=.00001)
        bmesh.ops.recalc_face_normals(mesh, faces=list(mesh.faces))
        mesh.to_mesh(display.data)
        mesh.free()
    membrane(obj, materials)
    membrane(display, materials)
    return contour


def check_evaluated_bounds(collection):
    """Reject membrane modifiers that create large rim spikes."""
    bpy.context.view_layer.update()
    graph = bpy.context.evaluated_depsgraph_get()
    for obj in collection.objects:
        original_min = [min(v.co[axis] for v in obj.data.vertices) for axis in range(3)]
        original_max = [max(v.co[axis] for v in obj.data.vertices) for axis in range(3)]
        evaluated = obj.evaluated_get(graph)
        mesh = evaluated.to_mesh()
        for vertex in mesh.vertices:
            assert all(original_min[axis]-.08 <= vertex.co[axis] <= original_max[axis]+.08 for axis in range(3)), f"Membrane modifier distorts {obj.name}."
        evaluated.to_mesh_clear()


def metadata(scene, view):
    for key in list(scene.keys()):
        del scene[key]
    scene["asset_id"] = "MODEL_ENDOSOME_LATE"
    scene["version"] = "0.1.0"
    scene["review_status"] = "REVIEW_READY"
    scene["classification"] = "MODEL"
    scene["audience"] = "First-year health-science students"
    scene["view"] = view
    scene["teaching_message"] = "A late endosome can have a multivesicular lumen enclosed by one limiting membrane. Each intraluminal vesicle has its own membrane."
    scene["simplifications"] = "Generic static morphology. Shape, eleven vesicles and membrane thickness are schematic. Cargo, pH, Rab proteins, ESCRT and membrane tubules are omitted. The display cut is not a biological opening."
    scene["reused_asset"] = "MODEL_ENDOSOME_EARLY 0.2.0: materials, lighting, camera convention and section method. New geometry represents a different compartment morphology."
    scene["scientific_basis"] = "Vanlandingham and Ceresa, J Biol Chem 2009, doi:10.1074/jbc.M809277200; quantitative CLEM, J Cell Biol, doi:10.1083/jcb.202106044."
    scene["topology_check"] = "Twelve closed source membranes. All eleven internal vesicles remain whole in 3D. Eight intersect the y=0 section plane used only for 2D."


def export(scene, view):
    metadata(scene, view)
    assert not any(obj.type == "FONT" for obj in scene.objects)
    for transparent, suffix in ((False,"white"), (True,"transparent")):
        scene.render.film_transparent = transparent
        scene.render.filepath = str(RENDERS / f"late-endosome-{view}-{suffix}.png")
        bpy.ops.render.render(write_still=True)
    scene.render.film_transparent = False
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT / f"late-endosome-{view}-0.1.0.blend"), compress=True)


def build_3d():
    """Reuse the validated setup and create the new membrane geometry."""
    bpy.ops.wm.open_mainfile(filepath=str(SOURCE))
    scene = bpy.context.scene
    expected = {"MODEL_ENDOSOME_EARLY_COMPLETE", "MODEL_ENDOSOME_EARLY_DISPLAY_CUT"}
    model_objects = [obj for obj in bpy.data.objects if obj.name.startswith("MODEL_")]
    assert {obj.name for obj in model_objects} == expected, "Inspect changes to the validated source before reuse."
    materials = [bpy.data.materials[name] for name in ("MAT_MEMBRANE_OUTER", "MAT_MEMBRANE_LUMINAL", "MAT_MEMBRANE_CUT_EDGE")]
    # Only copied source objects are removed. The validated file is never saved.
    for obj in model_objects:
        bpy.data.objects.remove(obj, do_unlink=True)
    hidden = bpy.data.collections["COLL_MODEL_COMPLETE_ALTERNATIVE"]
    hidden.name = "COLL_MODEL_LATE_ENDOSOME_COMPLETE_ALTERNATIVE"
    visible = bpy.data.collections.new("COLL_MODEL_LATE_ENDOSOME_DISPLAY")
    scene.collection.children.link(visible)
    body = geometry.sphere("MODEL_LATE_ENDOSOME_COMPLETE", (0,0,0), AXES)
    for vertex in body.data.vertices:
        x,y,z = vertex.co
        vertex.co.x += .055*sin(1.8*z)*(1-(x/2.1)**2)
        vertex.co.z += .035*sin(2*x)
    outer_contour = source_and_display(body, hidden, visible, materials, True)
    sections = []
    for index, (x,y,z,radius) in enumerate(VESICLES):
        vesicle = geometry.sphere(f"MODEL_ILV_{index:02}_COMPLETE", (x,y,z), (radius,radius,radius))
        bpy.context.view_layer.objects.active = vesicle
        bpy.ops.object.transform_apply(location=True, rotation=False, scale=False)
        source_and_display(vesicle, hidden, visible, materials, False)
        if y < radius:
            section_radius = (radius*radius-y*y)**.5
            contour = [(x+section_radius*cos(2*pi*j/96), z+section_radius*sin(2*pi*j/96)) for j in range(96)]
            sections.append((index, contour))
    assert len(sections) == 8
    visible.asset_mark()
    hidden.asset_mark()
    hidden.hide_render = True
    hidden.hide_viewport = True
    scene.camera.name = "CAM_LATE_ENDOSOME_3D"
    scene.camera.data.name = "CAM_LATE_ENDOSOME_3D"
    scene.camera.location = (3.8,-10,4.6)
    scene.camera.rotation_euler = (Vector((0,0,0))-scene.camera.location).to_track_quat("-Z","Y").to_euler()
    scene.camera.data.ortho_scale = 5.4
    scene.render.resolution_x = 1800
    scene.render.resolution_y = 1500
    scene.cycles.samples = 48
    check_evaluated_bounds(visible)
    export(scene, "3d")
    return outer_contour, sections


def build_2d(outer_contour, sections):
    """Render actual intersections of the same membranes with the cut plane."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    common.configure_render(scene)
    collection = bpy.data.collections.new("COLL_MODEL_LATE_ENDOSOME_SECTION")
    scene.collection.children.link(collection)
    lumen = common.flat_material("MAT_LUMEN", (228,242,242))
    outline = common.flat_material("MAT_MEMBRANE_EDGE", (38,104,114))
    membrane_material = common.flat_material("MAT_MEMBRANE", (91,164,173))
    common.add_profile(collection, "MODEL_ENDOSOME_LUMEN", outer_contour, 0, lumen)
    for name, contour in [("LIMITING",outer_contour)]+[(f"ILV_{index:02}",points) for index,points in sections]:
        geometry.stroke(collection, f"MODEL_{name}_OUTLINE", contour, .035, outline, -.08)
        geometry.stroke(collection, f"MODEL_{name}_MEMBRANE", contour, .019, membrane_material, -.14)
    collection.asset_mark()
    geometry.camera(scene, (0,-15,0), (0,0,0), 5.2)
    scene.camera.name = "CAM_LATE_ENDOSOME_2D"
    scene.camera.data.name = "CAM_LATE_ENDOSOME_2D"
    export(scene, "2d")


def main():
    check_positions()
    OUT.mkdir(parents=True, exist_ok=True)
    RENDERS.mkdir(parents=True, exist_ok=True)
    contour, sections = build_3d()
    build_2d(contour, sections)


if __name__ == "__main__":
    main()
