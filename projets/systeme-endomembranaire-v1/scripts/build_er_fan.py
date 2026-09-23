"""Build a curved, connected ER model with seven varied cisternal lobes.

This teaching model uses no measured dimensions. The front cut exposes
the lumen. Closed surfaces remain visible on the other lobes.
"""
from pathlib import Path
from math import sin, cos, pi
import json
import sys
import bpy
import bmesh
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_er_lobes_tutorial import shaded_material, wall
from build_er_network_textbook import mesh_component_count
from build_rab_tether_textbook import tube
from build_vesicle_textbook import material, linear_color

PROJECT = Path(__file__).resolve().parents[1]
OUT = PROJECT / 'blender/components/er-fan-01'
RENDERS = PROJECT / 'renders/components/er-fan-01'
LOBE_SETTINGS = [
    (3.3, -.64, .80, .78, .83),
    (3.4, .59, .84, .72, .92),
    (5.3, -.47, 1.01, .80, 1.06),
    (5.4, .44, .94, .74, .88),
    (7.35, -.73, .96, .80, .95),
    (7.4, -.05, .92, .78, 1.03),
    (7.2, .66, .87, .77, .82),
]


def sample_path(points, steps=14):
    """Sample a Catmull-Rom path with fixed endpoints."""
    points = [Vector(point) for point in points]
    result = []
    for index in range(len(points) - 1):
        a = points[max(0, index - 1)]
        b, c = points[index:index + 2]
        d = points[min(len(points) - 1, index + 2)]
        for step in range(steps):
            t = step / steps
            result.append(.5 * ((2*b) + (-a+c)*t +
                (2*a-5*b+4*c-d)*t*t + (-a+3*b-3*c+d)*t*t*t))
    result.append(points[-1])
    return result


def polar_point(point, settings):
    radius, angle, width, spacing, height = settings
    x, y, z = point
    theta = angle + x * width / radius
    r = radius + y * spacing
    return Vector((r*sin(theta), r*cos(theta)-4.5,
                   z*height + .07*sin(x*2.1+angle*4) + .06*cos(y*2.4)))


def make_lobe(index, settings, collection, mat):
    points = [(-2.35,-.65,0),(-1.15,-.76,0),(.45,-.66,0),
              (1.53,-.44,0),(1.72,-.12,0),(1.31,.19,0),
              (.04,.17,0),(-1.35,.34,0),(-1.60,.64,0),
              (-1.20,.96,0),(-.10,1.04,0),(.82,.93,0)]
    # Unequal branch lengths break the repeated comb silhouette.
    points[-1] = (.40 + .16*(index % 4), .93, 0)
    path = sample_path(points)
    rings = []
    for j, center in enumerate(path):
        tangent = path[min(j+1,len(path)-1)] - path[max(j-1,0)]
        tangent.normalize()
        normal = Vector((-tangent.y,tangent.x,0))
        radius = .165 + .018*sin(j*.10+index)
        height = .69 + .07*sin(j*.048+index*.7)
        rings.append((center, normal, radius, height))
    # Elliptical end caps close the sacs with rounded tips.
    first_tangent = (path[1]-path[0]).normalized()
    last_tangent = (path[-1]-path[-2]).normalized()
    first, last = rings[0], rings[-1]
    start, end = [], []
    for step in range(1,7):
        angle = step*pi/14
        scale = cos(angle)
        start.append((first[0]-first_tangent*.20*sin(angle), first[1], first[2]*scale, first[3]*scale))
        end.append((last[0]+last_tangent*.20*sin(angle), last[1], last[2]*scale, last[3]*scale))
    rings = list(reversed(start)) + rings + end
    vertices, faces = [], []
    segments = 24
    for center, normal, radius, height in rings:
        for step in range(segments):
            angle = 2*pi*step/segments
            point = center + normal*radius*cos(angle) + Vector((0,0,height*sin(angle)))
            vertices.append(polar_point(point, settings))
    for ring in range(len(rings)-1):
        for step in range(segments):
            a = ring*segments+step
            b = ring*segments+(step+1)%segments
            faces.append((a,b,b+segments,a+segments))
    faces.append(tuple(reversed(range(segments))))
    faces.append(tuple((len(rings)-1)*segments+j for j in range(segments)))
    mesh = bpy.data.meshes.new('MODEL_ER_CISTERNA_MESH')
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(f'MODEL_ER_CISTERNA_{index+1:02}', mesh)
    collection.objects.link(obj)
    mesh.materials.append(mat)
    for polygon in mesh.polygons:
        polygon.use_smooth = True
    obj['classification'] = 'MODEL'
    return obj, [polar_point(point, settings) for point in path]


def join_network(lobes, paths, collection, mat):
    pieces = list(lobes)
    # A connected graph, with one extra link, avoids isolated decorative sacs.
    links = [(0,1),(0,2),(1,3),(2,3),(2,4),(2,5),(3,6),(5,6)]
    for index, (a,b) in enumerate(links):
        p,q = min(((p,q) for p in paths[a][::4] for q in paths[b][::4]),
                  key=lambda pair: (pair[0]-pair[1]).length)
        p,q = p.copy(),q.copy()
        p.z = q.z = -.22
        mid = (p+q)/2
        mid.z -= .06
        obj = tube(collection, f'MODEL_ER_LINK_{index:02}', [p,mid,q], .13, mat)
        obj.data.use_fill_caps = True
        pieces.append(obj)
    bpy.ops.object.select_all(action='DESELECT')
    for obj in pieces:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = pieces[0]
    bpy.ops.object.convert(target='MESH')
    bpy.ops.object.join()
    obj = bpy.context.object
    obj.name = 'MODEL_ER_CONNECTED_FAN'
    remesh = obj.modifiers.new('MODEL_JOIN_LUMEN_ENVELOPE','REMESH')
    remesh.mode = 'VOXEL'
    remesh.voxel_size = .038
    remesh.use_smooth_shade = True
    bpy.ops.object.modifier_apply(modifier=remesh.name)
    smooth = obj.modifiers.new('MODEL_ROUND_JUNCTIONS','SMOOTH')
    smooth.factor = .65
    smooth.iterations = 5
    bpy.ops.object.modifier_apply(modifier=smooth.name)
    assert mesh_component_count(obj.data) == 1, 'The ER envelope must be connected.'
    return obj


def main():
    if OUT.exists() or RENDERS.exists():
        raise FileExistsError('Output already exists. Use a new draft directory.')
    OUT.mkdir(parents=True)
    RENDERS.mkdir(parents=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    display = bpy.data.collections.new('COLL_ER_FAN_CUTAWAY')
    archive = bpy.data.collections.new('COLL_ER_FAN_CLOSED')
    sources = bpy.data.collections.new('COLL_ER_REUSABLE_CISTERNAE')
    for collection in (display,archive,sources):
        scene.collection.children.link(collection)
    outer = shaded_material('MAT_ER_TEAL',(48,119,130),(187,222,226))
    inner = shaded_material('MAT_ER_LUMEN',(21,80,90),(99,156,165))
    rim = material('MAT_ER_CUT_EDGE')
    emission = next(node for node in rim.node_tree.nodes if node.type == 'EMISSION')
    emission.inputs['Color'].default_value = (*linear_color((202,228,230)),1)
    lobes,paths = [],[]
    for index, settings in enumerate(LOBE_SETTINGS):
        obj,path = make_lobe(index,settings,display,outer)
        source = obj.copy()
        source.data = obj.data.copy()
        sources.objects.link(source)
        source.asset_mark()
        lobes.append(obj)
        paths.append(path)
    full = join_network(lobes,paths,display,outer)
    closed = full.copy()
    closed.data = full.data.copy()
    closed.name = 'MODEL_ER_FAN_CLOSED'
    archive.objects.link(closed)
    # The sloped display cut opens the front sacs but leaves the rear roofs.
    mesh = bmesh.new()
    mesh.from_mesh(full.data)
    bmesh.ops.bisect_plane(mesh,geom=list(mesh.verts)+list(mesh.edges)+list(mesh.faces),
        plane_co=(0,-2,.30),plane_no=(0,-.42,1),clear_outer=True,dist=.0001)
    mesh.to_mesh(full.data)
    mesh.free()
    assert mesh_component_count(full.data) == 1, 'The cutaway must be connected.'
    for obj in (full,closed):
        wall(obj,(outer,inner,rim))
        obj['classification'] = 'MODEL'
    for collection in (archive,sources):
        collection.hide_render = True
        collection.hide_viewport = True
        collection.asset_mark()
    display.asset_mark()
    scene['asset_id'] = 'MODEL_ER_LOBES_TEXTBOOK'
    scene['review_status'] = 'REVIEW_READY'
    scene['teaching_message'] = 'Curved cisternal sacs form a connected ER network.'
    scene['classification'] = 'MODEL; display cut is ILLUSTRATION, not a biological pore.'
    scene['simplification'] = 'Schematic dimensions. Ribosomes, nuclear envelope and molecular details omitted. Not a smooth-ER-only model.'
    scene['reference'] = 'User screenshot, CG Figures tutorial 8Ta2ViBTNOY and public preview of Cem Gurbuz Sketchfab 15ea78c8537b476e8a4660859b7f5ebf. No third-party mesh imported. TurboSquid 2265628 blocked.'
    camera_data = bpy.data.cameras.new('CAM_ER_FAN')
    camera = bpy.data.objects.new('CAM_ER_FAN',camera_data)
    scene.collection.objects.link(camera)
    scene.camera = camera
    camera_data.type = 'ORTHO'
    camera_data.ortho_scale = 15.2
    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 1800
    scene.render.resolution_y = 1350
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGBA'
    scene.view_settings.view_transform = 'Standard'
    world = bpy.data.worlds.new('WORLD_WHITE')
    world.use_nodes = True
    world.node_tree.nodes['Background'].inputs[0].default_value = (1,1,1,1)
    scene.world = world
    target = Vector((-.2,-.1,0))
    for view in ('2d','3d'):
        camera.location = (-.2,-.1,18) if view == '2d' else (4,-12,11)
        camera.rotation_euler = (0,0,0) if view == '2d' else (target-camera.location).to_track_quat('-Z','Y').to_euler()
        scene.name = 'SEM_ER_FAN_'+view.upper()
        for transparent,suffix in ((False,'white'),(True,'transparent')):
            scene.render.film_transparent = transparent
            scene.render.filepath = str(RENDERS/f'er-fan-{view}-{suffix}.png')
            bpy.ops.render.render(write_still=True)
        scene.render.film_transparent = False
        bpy.ops.wm.save_as_mainfile(filepath=str(OUT/f'er-fan-{view}-0.2.0.blend'),compress=True)
    report = {'closed_envelope_components':mesh_component_count(closed.data),
              'cutaway_components':mesh_component_count(full.data),
              'text_objects':sum(obj.type == 'FONT' for obj in scene.objects),
              'lobe_count':len(LOBE_SETTINGS),
              'scientific_review':'Pending; mesh connectivity does not prove lumen topology.'}
    (RENDERS/'checks.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__ == '__main__':
    main()
