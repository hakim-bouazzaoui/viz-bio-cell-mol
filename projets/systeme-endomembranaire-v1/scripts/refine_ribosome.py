"""Separate a smooth teaching model from a direct Molecular Nodes view."""
from pathlib import Path
import sys
import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_ribosome_teaching import load_atoms, PROJECT
from build_nuclear_envelope_section import flat_material
from import_er_provided import white_background, make_material, light

OUT = PROJECT/'blender/components/ribosome-02'
RENDERS = PROJECT/'renders/components/ribosome-02'


def export(scene, name):
    scene['review_status'] = 'REVIEW_READY'
    scene.render.film_transparent = True
    scene.render.filepath = str(RENDERS/f'{name}-transparent.png')
    bpy.ops.render.render(write_still=True)
    white_background(scene, RENDERS/f'{name}-transparent.png', RENDERS/f'{name}-white.png')
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT/f'{name}-0.2.0.blend'), compress=True)


def smooth_model():
    bpy.ops.wm.open_mainfile(filepath=str(PROJECT/'blender/components/ribosome-01/ribosome-3d-0.1.0.blend'))
    scene = bpy.context.scene
    scene['simplifications'] = 'Strongly smoothed teaching envelopes. Fine protrusions and pockets omitted. Not a molecular surface measurement.'
    objects = list(bpy.data.collections['COLL_MODEL_RIBOSOME_80S'].objects)
    for obj in objects:
        bpy.context.view_layer.objects.active = obj
        bounds = [Vector(corner) for corner in obj.bound_box]
        old_extent = Vector([max(p[i] for p in bounds)-min(p[i] for p in bounds) for i in range(3)])
        center = sum((v.co for v in obj.data.vertices),Vector())/len(obj.data.vertices)
        modifier = obj.modifiers.new('Coarse teaching envelope', 'REMESH')
        modifier.mode = 'VOXEL'
        modifier.voxel_size = .085
        modifier.use_smooth_shade = True
        bpy.ops.object.modifier_apply(modifier=modifier.name)
        modifier = obj.modifiers.new('Remove fine protrusions', 'SMOOTH')
        modifier.factor = 1.4
        modifier.iterations = 65
        bpy.ops.object.modifier_apply(modifier=modifier.name)
        # Retain the coarse dimensions after smoothing shrinkage.
        new_center = sum((v.co for v in obj.data.vertices),Vector())/len(obj.data.vertices)
        extent = Vector([max(v.co[i] for v in obj.data.vertices)-min(v.co[i] for v in obj.data.vertices) for i in range(3)])
        for vertex in obj.data.vertices:
            delta = vertex.co-new_center
            vertex.co = center+Vector([delta[i]*old_extent[i]/extent[i]*.93 for i in range(3)])
        modifier = obj.modifiers.new('Smooth continuous outline', 'SUBSURF')
        modifier.levels = 2
        modifier.render_levels = 2
        for polygon in obj.data.polygons:
            polygon.use_smooth = True
    export(scene, 'ribosome-smooth-3d')
    scene.camera.location = (0,-8,0)
    scene.camera.rotation_euler = (-scene.camera.location).to_track_quat('-Z','Y').to_euler()
    for obj in objects:
        obj.data.materials[0] = flat_material('MAT_SMOOTH_FLAT_'+obj['subunit'], (168,126,197) if obj['subunit']=='60S' else (222,159,105))
    scene['view_type'] = 'Flat orthographic projection of the strongly smoothed teaching model.'
    export(scene, 'ribosome-smooth-2d')


def molecular_view():
    bpy.ops.wm.open_mainfile(filepath=str(PROJECT/'blender/components/ribosome-01/ribosome-3d-0.1.0.blend'))
    scene = bpy.context.scene
    for collection in list(scene.collection.children):
        collection.hide_render = True
        collection.hide_viewport = True
    data = bpy.data.collections.new('COLL_DATA_4UG0_DIRECT')
    scene.collection.children.link(data)
    mn, atoms, large, small = load_atoms()
    for name, mask, color in [('60S',large,(168,126,197)),('40S',small,(222,159,105))]:
        molecule = mn.Molecule(atoms[mask])
        molecule.create_object(name='DATA_4UG0_ATOMS_'+name)
        molecule.add_style(mn.StyleSpheres(geometry='Point',radius=1.0), color=None,
                           material=make_material('MAT_ATOMS_'+name,color))
        obj = molecule.object
        for owner in list(obj.users_collection):
            owner.objects.unlink(obj)
        data.objects.link(obj)
        obj['classification'] = 'DATA'
        obj['representation'] = 'Molecular Nodes van der Waals spheres, radius scale 1.0. No coordinate deformation.'
    data.asset_mark()
    lights = bpy.data.collections.new('COLL_LIGHTS_MOLECULAR')
    scene.collection.children.link(lights)
    light(lights,'LIGHT_KEY',(-3,-4,5),Vector((0,0,0)),400,4)
    light(lights,'LIGHT_FILL',(4,-2,1),Vector((0,0,0)),180,3)
    scene.world.node_tree.nodes['Background'].inputs['Strength'].default_value = .35
    scene.cycles.samples = 48
    scene['asset_id'] = 'DATA_RIBOSOME_4UG0'
    scene['simplifications'] = 'Direct Molecular Nodes space-filling representation of experimental coordinates. Subunit colors are illustrative. tRNA and ions omitted. Missing residues are not reconstructed.'
    scene['view_type'] = 'Experimental structure displayed as atomic spheres, not a photograph.'
    export(scene, 'ribosome-molecular-3d')
    scene.camera.location = (0,-8,0)
    scene.camera.rotation_euler = (-scene.camera.location).to_track_quat('-Z','Y').to_euler()
    export(scene, 'ribosome-molecular-2d')


if __name__ == '__main__':
    if OUT.exists():
        raise FileExistsError('Refined draft already exists.')
    OUT.mkdir(parents=True)
    RENDERS.mkdir(parents=True)
    smooth_model()
    molecular_view()
