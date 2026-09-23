"""Build a closed Sec61 teaching symbol in a reused membrane.

The cutaway exposes a sealed channel. This MODEL does not encode subunit
count, helix count, or experimental coordinates. No transport is simulated.
"""
from pathlib import Path
from math import sin, cos, pi
import sys
import json
import bpy
import bmesh
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_snare_textbook import local_cutaway
from build_er_lobes_tutorial import shaded_material
from build_nuclear_envelope_section import flat_material
from import_er_provided import white_background

PROJECT = Path(__file__).resolve().parents[1]
ROOT = PROJECT.parents[1]
OUT = PROJECT/'blender/components/translocon-02'
RENDERS = PROJECT/'renders/components/translocon-02'
PROFILE = [(.84,-.63),(.9,-.43),(.9,.4),(.84,.65),(.66,.74),(.52,.64),
           (.4,.35),(.25,.06),(.24,-.13),(.34,-.4),(.51,-.64),(.66,-.73)]


def profile_samples():
    values = [Vector(p) for p in PROFILE]
    samples = []
    for i, b in enumerate(values):
        a, c, d = values[i-1], values[(i+1)%len(values)], values[(i+2)%len(values)]
        for j in range(12):
            t = j/12
            samples.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t*t*t))
    return samples


def channel(collection, flat, material, green):
    profile = profile_samples()
    if flat:
        for side in (-1,1):
            curve = bpy.data.curves.new('MODEL_SEC61_SECTION','CURVE')
            curve.dimensions = '2D'
            curve.resolution_u = 24
            curve.fill_mode = 'BOTH'
            spline = curve.splines.new('POLY')
            spline.points.add(len(profile)-1)
            spline.use_cyclic_u = True
            for point, (r,z) in zip(spline.points,profile):
                point.co = (side*r,z,0,1)
            obj = bpy.data.objects.new('MODEL_SEC61_SECTION_'+str(side),curve)
            collection.objects.link(obj)
            obj.rotation_euler.x = pi/2
            curve.materials.append(material)
    else:
        n = len(profile)
        vertices = [(r*cos(pi*j/80),r*sin(pi*j/80),z) for j in range(81) for r,z in profile]
        faces = []
        for j in range(80):
            for i in range(n):
                faces.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
        faces += [tuple(reversed(range(n))),tuple(80*n+i for i in range(n))]
        mesh = bpy.data.meshes.new('MODEL_SEC61_CUTAWAY_MESH')
        mesh.from_pydata(vertices,[],faces)
        obj = bpy.data.objects.new('MODEL_SEC61_CUTAWAY',mesh)
        collection.objects.link(obj)
        mesh.materials.append(material)
        mesh.materials.append(green)
        for polygon in mesh.polygons:
            polygon.use_smooth = len(polygon.vertices)==4
            center = sum((mesh.vertices[i].co for i in polygon.vertices),Vector())/len(polygon.vertices)
            if len(polygon.vertices)==4 and center.xy.length>.87 and abs(center.z)<.32:
                polygon.material_index = 1
    # The plug is part of the channel, not a transported cargo.
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,location=(0,-.015,-.15))
    plug = bpy.context.object
    plug.name = 'MODEL_SEC61_PLUG_CLOSED'
    plug.scale = (.285,.04 if flat else .285,.16)
    for owner in list(plug.users_collection):
        owner.objects.unlink(plug)
    collection.objects.link(plug)
    plug.data.materials.append(flat_material('MAT_PLUG_CLOSED',(48,95,136)) if flat else shaded_material('MAT_PLUG_CLOSED',(31,65,103),(97,141,183)))
    for polygon in plug.data.polygons:
        polygon.use_smooth = True
    plug['meaning'] = 'Abstract plug domain within Sec61 alpha; not a separate protein or cargo.'
    collection['classification'] = 'MODEL'
    collection['state'] = 'Closed axial channel; no nascent chain.'
    collection.asset_mark()


def build(view):
    flat = view=='2d'
    source = ROOT/f'assets/cell_components/post-fusion-{view}-0.1.0.blend'
    bpy.ops.wm.open_mainfile(filepath=str(source))
    scene = bpy.context.scene
    for collection in list(scene.collection.children):
        collection.hide_render = True
        collection.hide_viewport = True
    membrane = bpy.data.collections['COLL_DONOR_2D' if flat else 'COLL_DONOR_RESEALED']
    membrane.hide_render = False
    membrane.hide_viewport = False
    # Remove lipids occupied by the channel. The accepted membrane is unchanged.
    removed = local_cutaway(membrane, lambda p: abs(p.x)<.91 if flat else p.xy.length<.91)
    for obj in membrane.objects:
        obj.location.z += (1.8 if flat else 2.0)*2.1
        obj.scale.z *= 2.1
        if obj.type == 'MESH' and 'HEAD' in obj.name:
            # Keep each lipid head round when increasing leaflet separation.
            mesh = bmesh.new()
            mesh.from_mesh(obj.data)
            seen = set()
            for seed in mesh.verts:
                if seed in seen:
                    continue
                pending, component = [seed], []
                seen.add(seed)
                while pending:
                    vertex = pending.pop()
                    component.append(vertex)
                    for edge in vertex.link_edges:
                        neighbor = edge.other_vert(vertex)
                        if neighbor not in seen:
                            seen.add(neighbor)
                            pending.append(neighbor)
                center_z = sum(v.co.z for v in component)/len(component)
                for vertex in component:
                    vertex.co.z = center_z+(vertex.co.z-center_z)/2.1
            mesh.to_mesh(obj.data)
            mesh.free()
    collection = bpy.data.collections.new('COLL_MODEL_SEC61_CLOSED')
    scene.collection.children.link(collection)
    blue = flat_material('MAT_SEC61_BLUE',(94,159,198)) if flat else shaded_material('MAT_SEC61_BLUE',(40,99,142),(138,192,220))
    green = shaded_material('MAT_SEC61_LIPID_CONTACT',(0,113,69),(67,172,108))
    channel(collection,flat,blue,green)
    scene.name = 'SEM_TRANSLOCON_CLOSED_'+view.upper()
    scene['asset_id'] = 'MODEL_TRANSLOCON_GENERIC'
    scene['review_status'] = 'REVIEW_READY'
    scene['classification'] = 'MODEL; no atomistic structure asserted'
    scene['teaching_message'] = 'Sec61 spans the ER bilayer. Its axial passage is sealed in this closed-state symbol.'
    scene['audience'] = 'First-year health-science students'
    scene['orientation'] = 'Cytosol above; ER lumen below.'
    scene['simplifications'] = 'Smooth channel symbol, not a reconstruction. Two section walls do not mean two subunits. Helices, beta and gamma, lateral gate, and pore ring are not resolved. Plug is exaggerated. Green on the 3D outer wall marks schematic lipid contact, not a residue annotation.'
    scene['cutaway'] = 'Front half removed for display. This is not an open lateral gate.'
    scene['source'] = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4081569/'
    scene['reused_membrane'] = str(source.relative_to(ROOT))
    scene['membrane_scale'] = 'Thickness exaggerated 2.1 times to show lipid tails; not to molecular scale.'
    target = Vector((0,.25,0))
    scene.camera.location = (0,-12,0) if flat else (1.6,-12,3.5)
    scene.camera.rotation_euler = (target-scene.camera.location).to_track_quat('-Z','Y').to_euler()
    scene.camera.data.ortho_scale = 7.8
    scene.camera.data.dof.use_dof = False
    scene.render.resolution_x = 1800
    scene.render.resolution_y = 1000
    scene.render.resolution_percentage = 100
    scene.cycles.samples = 32
    scene.render.film_transparent = True
    scene.render.filepath = str(RENDERS/f'translocon-{view}-transparent.png')
    assert not any(obj.type=='FONT' for obj in scene.objects)
    bpy.ops.render.render(write_still=True)
    white_background(scene,RENDERS/f'translocon-{view}-transparent.png',RENDERS/f'translocon-{view}-white.png')
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT/f'translocon-{view}-0.1.0.blend'),compress=True)
    return {'view':view,'removed_lipid_heads':removed,'text_objects':0}


if __name__ == '__main__':
    if OUT.exists():
        raise FileExistsError('Draft already exists.')
    OUT.mkdir(parents=True)
    RENDERS.mkdir(parents=True)
    checks = [build(view) for view in ('2d','3d')]
    (RENDERS/'checks.json').write_text(json.dumps(checks,indent=2)+'\n')
