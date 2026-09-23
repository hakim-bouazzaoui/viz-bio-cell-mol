"""Hide ribosomes on the nucleus-facing cisterna in a new draft.

Keep all membrane vertices and all unselected ribosome vertices unchanged.
The user requested this local teaching convention. It is not a general
claim that nucleus-adjacent ER lacks ribosomes.
"""
from pathlib import Path
import sys
import json
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

sys.path.insert(0,str(Path(__file__).resolve().parent))
from inspect_er_layers import components
from import_er_provided import white_background

PROJECT = Path(__file__).resolve().parents[1]
INPUT = PROJECT/'blender/components/er-provided-01'
OUT = PROJECT/'blender/components/er-provided-02'
RENDERS = PROJECT/'renders/components/er-provided-02'


def selected_centers():
    cisterna = bpy.data.objects['MODEL_ER_CISTERNAE']
    ribosomes = bpy.data.objects['MODEL_ER_RIBOSOMES']
    vertices = [cisterna.matrix_world @ v.co for v in cisterna.data.vertices]
    bvh = BVHTree.FromPolygons(vertices,[p.vertices[:] for p in cisterna.data.polygons],all_triangles=True)
    mesh,groups = components(ribosomes)
    selected,report = [],[]
    for index,group in enumerate(groups):
        local = sum((v.co for v in group),Vector())/len(group)
        center = ribosomes.matrix_world @ local
        origin = Vector((.04,.08,center.z))
        direction = Vector((center.x-origin.x,center.y-origin.y,0)).normalized()
        distance = (center-origin).length
        hits = []
        for height in (.06,.09,.12,.15,.18):
            origin.z = height
            hit,normal,face,depth = bvh.ray_cast(origin,direction,.6)
            if hit is not None:
                hits.append(depth)
        inner_distance = min(hits) if hits else 0
        remove = bool(hits) and distance < inner_distance+.025
        report.append({'id':index,'center':list(center),'radius':distance,
                       'inner_radius':inner_distance,'selected':remove})
        if remove:
            selected.append(local)
    mesh.free()
    return selected,report


def separate_selected(centers):
    obj = bpy.data.objects['MODEL_ER_RIBOSOMES']
    # Select complete spheres by distance from their connected-component center.
    # Source ribosomes have local radius approximately one unit.
    matrix = obj.matrix_world
    world_centers = [matrix @ center for center in centers]
    selected_indices = set()
    for vertex in obj.data.vertices:
        world = matrix @ vertex.co
        if any((world-center).length < .014 for center in world_centers):
            selected_indices.add(vertex.index)
    polygons = list(obj.data.polygons)
    kept_faces,hidden_faces = [],[]
    for polygon in polygons:
        flags = [index in selected_indices for index in polygon.vertices]
        assert all(flags) or not any(flags), 'Selection must not cut a ribosome.'
        (hidden_faces if all(flags) else kept_faces).append(tuple(polygon.vertices))
    materials = list(obj.data.materials)
    points = [v.co.copy() for v in obj.data.vertices]
    for name,faces,hidden in [('MODEL_ER_RIBOSOMES',kept_faces,False),
                              ('MODEL_ER_INNER_RIBOSOMES_HIDDEN',hidden_faces,True)]:
        indices = sorted({index for face in faces for index in face})
        remap = {original:new for new,original in enumerate(indices)}
        mesh = bpy.data.meshes.new(name+'_MESH')
        mesh.from_pydata([points[index] for index in indices],[],
                        [tuple(remap[index] for index in face) for face in faces])
        for material in materials:
            mesh.materials.append(material)
        for polygon in mesh.polygons:
            polygon.use_smooth = True
        if hidden:
            archive = bpy.data.collections.new('COLL_INNER_RIBOSOMES_DISABLED')
            bpy.context.scene.collection.children.link(archive)
            copy = bpy.data.objects.new(name,mesh)
            archive.objects.link(copy)
            copy.matrix_world = matrix.copy()
            archive.hide_render = True
            archive.hide_viewport = True
            copy['reason'] = 'User requested a ribosome-free nucleus-facing cisterna.'
        else:
            obj.data = mesh


def main():
    if OUT.exists() or RENDERS.exists():
        raise FileExistsError('Draft already exists.')
    OUT.mkdir(parents=True)
    RENDERS.mkdir(parents=True)
    bpy.ops.wm.open_mainfile(filepath=str(INPUT/'er-provided-3d-0.1.0.blend'))
    centers,report = selected_centers()
    (RENDERS/'selection.json').write_text(json.dumps(report,indent=2)+'\n')
    print('SELECTED_IDS', [item['id'] for item in report if item['selected']],flush=True)
    for view in ('3d','2d'):
        if view == '2d':
            bpy.ops.wm.open_mainfile(filepath=str(INPUT/'er-provided-2d-0.1.0.blend'))
        separate_selected(centers)
        scene = bpy.context.scene
        scene['review_status'] = 'REVIEW_READY'
        scene['inner_ribosome_correction'] = 'Nucleus-facing cisterna cleared at user request. Hidden source ribosomes retained.'
        scene['scientific_scope'] = 'Local illustration convention, not a general rule about ER transition zones.'
        scene.render.film_transparent = True
        transparent = RENDERS/f'er-provided-{view}-transparent.png'
        scene.render.filepath = str(transparent)
        bpy.ops.render.render(write_still=True)
        white_background(scene,transparent,RENDERS/f'er-provided-{view}-white.png')
        bpy.ops.wm.save_as_mainfile(filepath=str(OUT/f'er-provided-{view}-0.1.1.blend'),compress=True)


if __name__ == '__main__':
    main()
