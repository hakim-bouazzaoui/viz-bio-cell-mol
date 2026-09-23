"""Style the supplied Golgi and derive a literal planar contour section."""
from pathlib import Path
import sys
import bpy
import bmesh
from mathutils import Vector

sys.path.insert(0,str(Path(__file__).resolve().parent))
from import_golgi_provided import OUT,RENDERS
from import_er_provided import make_material,white_background
from build_nuclear_envelope_section import flat_material


def export(scene,name):
    scene.render.filepath = str(RENDERS/f'{name}-transparent.png')
    bpy.ops.render.render(write_still=True)
    white_background(scene,RENDERS/f'{name}-transparent.png',RENDERS/f'{name}-white.png')
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT/f'{name}-0.1.0.blend'),compress=True)


bpy.ops.wm.open_mainfile(filepath=str(OUT/'golgi-source-reference.blend'))
scene = bpy.context.scene
source_collection = bpy.data.collections['COLL_GOLGI_PROVIDED_SOURCE']
body = bpy.data.objects['MODEL_SOURCE_GA']
vesicles = bpy.data.objects['MODEL_SOURCE_vesicles']
body.data.materials.clear()
body.data.materials.append(make_material('MAT_GOLGI_TEAL',(62,143,154)))
vesicles.data.materials.clear()
vesicles.data.materials.append(make_material('MAT_GOLGI_VESICLES_TEAL',(97,166,168)))
for obj in (body,vesicles):
    obj['classification'] = 'MODEL supplied by user'
    obj['geometry_changes'] = 'None. Source vertex coordinates, polygon topology and object transforms retained.'
    obj.asset_mark()
scene['asset_id'] = 'MODEL_GOLGI_PROVIDED'
scene['review_status'] = 'REVIEW_READY'
scene['simplifications'] = 'Third-party schematic organelle. Source cut openings are display conventions, not open biological cisternae. Cis/trans polarity is not assigned without source evidence. Vesicle shapes do not identify cargo or coats.'
scene['teaching_message'] = 'Closely spaced curved cisternae and associated vesicular profiles.'
scene.render.resolution_x = 1800
scene.render.resolution_y = 1500
scene.cycles.samples = 32
export(scene,'golgi-provided-3d')

# Intersect the unchanged source meshes with a horizontal plane.
section = bpy.data.collections.new('COLL_GOLGI_LITERAL_SECTION')
scene.collection.children.link(section)
section_z = .12
line_material = flat_material('MAT_GOLGI_SECTION',(49,120,131))
edge_count = 0
for obj in (body,vesicles):
    mesh = bmesh.new()
    mesh.from_mesh(obj.data)
    bmesh.ops.transform(mesh,matrix=obj.matrix_world,verts=list(mesh.verts))
    result = bmesh.ops.bisect_plane(mesh,geom=list(mesh.verts)+list(mesh.edges)+list(mesh.faces),
                                   dist=1e-6,plane_co=(0,0,section_z),plane_no=(0,0,1),
                                   clear_inner=False,clear_outer=False)
    edges = [item for item in result['geom_cut'] if isinstance(item,bmesh.types.BMEdge)]
    curve = bpy.data.curves.new('MODEL_SECTION_'+obj.name,'CURVE')
    curve.dimensions = '3D'
    curve.bevel_depth = .008
    curve.bevel_resolution = 3
    for edge in edges:
        spline = curve.splines.new('POLY')
        spline.points.add(1)
        for point,vertex in zip(spline.points,edge.verts):
            point.co = (*vertex.co,1)
    edge_count += len(edges)
    outline = bpy.data.objects.new(curve.name,curve)
    section.objects.link(outline)
    curve.materials.append(line_material)
    mesh.free()
source_collection.hide_render = True
source_collection.hide_viewport = True
section.asset_mark()
scene.camera.location = (-.1,0,8)
scene.camera.rotation_euler = (0,0,0)
scene.camera.data.ortho_scale = 3.7
scene['view_type'] = 'Literal horizontal contour section at source z=0.12 m. Source units are arbitrary model units, not biological dimensions.'
scene['section_edges'] = edge_count
scene['section_note'] = 'Only structures intersected by this plane appear. White regions are not labeled as lumen without checking source topology.'
if not edge_count:
    raise ValueError('Section is empty.')
export(scene,'golgi-provided-2d')
