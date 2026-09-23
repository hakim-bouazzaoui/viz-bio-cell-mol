"""Build paired static Rab-effector tethering models from existing membranes."""
from pathlib import Path
import sys
import bpy
from mathutils import Vector
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_vesicle_textbook import material, linear_color

PROJECT = Path(__file__).resolve().parents[1]
ROOT = PROJECT.parents[1]
OUT = PROJECT / 'blender/components/rab-tether-textbook-02'
RENDERS = PROJECT / 'renders/components/rab-tether-textbook-02'


def color_material(name, dark, light):
    mat = material(name, outlined=True)
    for node in mat.node_tree.nodes:
        if node.type == 'VALTORGB':
            for index, stop in enumerate(node.color_ramp.elements):
                stop.color = (*linear_color(dark if index < 2 else light), 1)
    return mat


def tube(collection, name, coordinates, radius, mat):
    curve = bpy.data.curves.new(name, 'CURVE')
    curve.dimensions = '3D'
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    spline = curve.splines.new('BEZIER')
    spline.bezier_points.add(len(coordinates)-1)
    for point, coordinate in zip(spline.bezier_points, coordinates):
        point.co = coordinate
        point.handle_left_type = 'AUTO'
        point.handle_right_type = 'AUTO'
    obj = bpy.data.objects.new(name, curve)
    collection.objects.link(obj)
    curve.materials.append(mat)
    obj['classification'] = 'MODEL'
    return obj


def promote_accepted_volume():
    target = ROOT / 'assets/cell_components/multi-pass-3d-0.1.1.blend'
    if target.exists():
        return
    source = PROJECT / 'blender/components/multi-pass-textbook-02/multi-pass-3d-0.1.1.blend'
    bpy.ops.wm.open_mainfile(filepath=str(source))
    bpy.context.scene['review_status'] = 'VALIDATED'
    bpy.context.scene['validation_basis'] = 'User accepted corrected 3D: ok next.'
    bpy.ops.wm.save_as_mainfile(filepath=str(target), compress=True)


def build(view):
    source = PROJECT / f'blender/components/approach-textbook-01/approach-{view}-0.1.0.blend'
    bpy.ops.wm.open_mainfile(filepath=str(source))
    scene = bpy.context.scene
    is_flat = view == '2d'
    if is_flat:
        for obj in bpy.data.collections['COLL_VESICLE_2D'].objects:
            obj.location.z += 0.65
        bpy.data.objects['MODEL_CARGO_SOLUBLE_TEXTBOOK'].location.z += 0.65
    collection = bpy.data.collections.new('COLL_RAB_EFFECTOR_GENERIC')
    scene.collection.children.link(collection)
    rab_mat = color_material('MAT_RAB_OCHRE', (141,81,21), (225,169,81))
    effector_mat = color_material('MAT_EFFECTOR_BLUE', (26,86,127), (85,160,206))
    anchor_mat = color_material('MAT_PRENYL_GREEN', (0,119,63), (15,182,86))
    bottom = -0.46 if is_flat else -0.51
    target_top = -1.61 if is_flat else -1.81
    center = bottom-0.34
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, location=(0,0,center))
    rab = bpy.context.object
    rab.name = 'MODEL_RAB_ACTIVE_GENERIC'
    rab.scale = (0.23,0.18,0.20)
    for owner in list(rab.users_collection):
        owner.objects.unlink(rab)
    collection.objects.link(rab)
    rab.data.materials.append(rab_mat)
    for face in rab.data.polygons:
        face.use_smooth = True
    rab['classification'] = 'MODEL'
    rab['meaning'] = 'Abstract active Rab. Shape does not encode molecular structure.'
    tube(collection, 'MODEL_RAB_C_TERMINAL_LINKER', [(0,0,center+0.16),(0,0,bottom-0.08)], .036, effector_mat)
    # Prenyl anchors enter only the cytosolic leaflet, not the whole bilayer.
    for side in (-1,1):
        tube(collection, 'MODEL_PRENYL_ANCHOR_'+str(side), [(0,0,bottom-0.08),(side*.055,0,bottom+.025),(side*.06,0,bottom+.10)], .024, anchor_mat)
    tube(collection, 'MODEL_TETHER_EFFECTOR', [(0.60,0,target_top+.10),(0.50,0,target_top+.35),(0.28,0,center-.18),(0.10,0,center-.10)], .068, effector_mat)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, location=(0.60,0,target_top+.10))
    attachment = bpy.context.object
    attachment.name = 'MODEL_EFFECTOR_MEMBRANE_ASSOCIATION'
    attachment.scale = (.17,.12,.10)
    for owner in list(attachment.users_collection):
        owner.objects.unlink(attachment)
    collection.objects.link(attachment)
    attachment.data.materials.append(effector_mat)
    attachment['classification'] = 'MODEL'
    for face in attachment.data.polygons:
        face.use_smooth = True
    collection.asset_mark()
    scene.name = 'SEM_RAB_TETHER_'+view.upper()
    scene['review_status'] = 'REVIEW_READY'
    scene['teaching_message'] = 'A Rab-effector tether connects separate membranes before fusion.'
    scene['simplification'] = 'Generic association model. Shapes, scale and stoichiometry are illustrative. No SNARE complex or fusion pore.'
    scene['source'] = 'https://www.ncbi.nlm.nih.gov/books/NBK26859/'
    target = Vector((0,0,0.1))
    scene.camera.location = (0,-12,0.1) if is_flat else (1.2,-14,1.6)
    scene.camera.rotation_euler = (target-scene.camera.location).to_track_quat('-Z','Y').to_euler()
    scene.camera.data.ortho_scale = 8.1
    assert not any(obj.type == 'FONT' for obj in scene.objects)
    for transparent, suffix in [(False,'white'),(True,'transparent')]:
        scene.render.film_transparent = transparent
        scene.render.filepath = str(RENDERS / f'rab-tether-{view}-{suffix}.png')
        bpy.ops.render.render(write_still=True)
    scene.render.film_transparent = False
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT / f'rab-tether-{view}-0.1.0.blend'), compress=True)


if __name__ == '__main__':
    if OUT.exists():
        raise FileExistsError('Output already exists.')
    OUT.mkdir(parents=True)
    RENDERS.mkdir(parents=True)
    promote_accepted_volume()
    for view in ('2d','3d'):
        build(view)
