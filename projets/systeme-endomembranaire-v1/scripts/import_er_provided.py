"""Import the user ER model without changing its geometry.

Keep an original Blender copy. Apply teaching materials to a separate copy.
This is a third-party MODEL, not a measured cell reconstruction.
"""
from pathlib import Path
import json
import sys
import hashlib
import bpy
import numpy as np
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_vesicle_textbook import linear_color

PROJECT = Path(__file__).resolve().parents[1]
SOURCE = PROJECT / 'sources/er-provided/source/ER.glb'
OUT = PROJECT / 'blender/components/er-provided-01'
RENDERS = PROJECT / 'renders/components/er-provided-01'


def white_background(scene, source_path, output_path):
    """Composite an exported transparent render over white in Blender."""
    image = bpy.data.images.load(str(source_path), check_existing=False)
    pixels = np.empty(len(image.pixels), dtype=np.float32)
    image.pixels.foreach_get(pixels)
    rgba = pixels.reshape((-1,4))
    alpha = rgba[:,3:4].copy()
    rgba[:,:3] = rgba[:,:3]*alpha + (1-alpha)
    rgba[:,3] = 1
    image.pixels.foreach_set(pixels)
    transform = scene.view_settings.view_transform
    scene.view_settings.view_transform = 'Standard'
    image.save_render(str(output_path), scene=scene)
    scene.view_settings.view_transform = transform
    bpy.data.images.remove(image)


def make_material(name, rgb):
    material = bpy.data.materials.new(name)
    material.use_nodes = True
    shader = material.node_tree.nodes.get('Principled BSDF')
    shader.inputs['Base Color'].default_value = (*linear_color(rgb), 1)
    shader.inputs['Roughness'].default_value = .72
    shader.inputs['Specular IOR Level'].default_value = .20
    return material


def light(collection, name, location, target, power, size):
    data = bpy.data.lights.new(name, 'AREA')
    data.energy = power
    data.shape = 'DISK'
    data.size = size
    obj = bpy.data.objects.new(name, data)
    collection.objects.link(obj)
    obj.location = location
    obj.rotation_euler = (target-obj.location).to_track_quat('-Z','Y').to_euler()


def main():
    if OUT.exists() or RENDERS.exists():
        raise FileExistsError('Draft exists. Use a new output directory.')
    OUT.mkdir(parents=True)
    RENDERS.mkdir(parents=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(SOURCE))
    scene = bpy.context.scene
    meshes = [obj for obj in scene.objects if obj.type == 'MESH']
    report = {'source_sha256': hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
              'source': str(SOURCE.relative_to(PROJECT)), 'objects': []}
    for obj in meshes:
        report['objects'].append({'name':obj.name,'vertices':len(obj.data.vertices),
                                  'polygons':len(obj.data.polygons),
                                  'dimensions':list(obj.dimensions)})
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'er-original-import.blend'),compress=True)
    palette = {
        'roughER': ('MODEL_ER_CISTERNAE', (97,172,180)),
        'smoothER': ('MODEL_ER_TUBULES', (117,186,188)),
        'ribosomesER': ('MODEL_ER_RIBOSOMES', (39,72,102)),
    }
    geometry = bpy.data.collections.new('COLL_ER_PROVIDED_GEOMETRY')
    scene.collection.children.link(geometry)
    for obj in meshes:
        original_name = obj.name
        name, rgb = palette[original_name]
        obj.name = name
        obj['source_object'] = original_name
        obj['classification'] = 'MODEL'
        obj['geometry_edit'] = 'None. Source topology and transforms retained.'
        for collection in list(obj.users_collection):
            collection.objects.unlink(obj)
        geometry.objects.link(obj)
        obj.data.materials.clear()
        obj.data.materials.append(make_material('MAT_'+name,rgb))
        obj.asset_mark()
    geometry.asset_mark()
    corners = [obj.matrix_world @ Vector(corner) for obj in meshes for corner in obj.bound_box]
    minimum = Vector(tuple(min(p[i] for p in corners) for i in range(3)))
    maximum = Vector(tuple(max(p[i] for p in corners) for i in range(3)))
    target = (minimum+maximum)/2
    extent = max(maximum-minimum)
    report['bounds'] = [list(minimum),list(maximum)]
    camera_data = bpy.data.cameras.new('CAM_ER_ORTHOGRAPHIC')
    camera = bpy.data.objects.new('CAM_ER_ORTHOGRAPHIC',camera_data)
    scene.collection.objects.link(camera)
    scene.camera = camera
    camera_data.type = 'ORTHO'
    camera_data.clip_end = extent*100
    camera_data.clip_start = extent*.001
    lights = bpy.data.collections.new('COLL_STUDIO')
    scene.collection.children.link(lights)
    light(lights,'LIGHT_KEY',target+Vector((-2,-3,5))*extent,target,900*extent**2,3*extent)
    light(lights,'LIGHT_FILL',target+Vector((3,1,2))*extent,target,450*extent**2,3*extent)
    world = bpy.data.worlds.new('WORLD_STUDIO')
    world.use_nodes = True
    world.node_tree.nodes['Background'].inputs[0].default_value = (1,1,1,1)
    world.node_tree.nodes['Background'].inputs[1].default_value = .45
    scene.world = world
    scene.render.engine = 'CYCLES'
    scene.cycles.samples = 48
    scene.cycles.use_denoising = True
    scene.render.resolution_x = 1600
    scene.render.resolution_y = 1400
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGBA'
    scene.view_settings.view_transform = 'AgX'
    scene['asset_id'] = 'MODEL_ER_PROVIDED'
    scene['review_status'] = 'REVIEW_READY'
    scene['teaching_message'] = 'Distinguish ribosome-bearing cisternae from the tubular region.'
    scene['source'] = 'User supplied endoplasmic-reticulum.zip, source/ER.glb.'
    scene['limitations'] = 'Authorship and license unverified. Source openings and morphology retained, not scientifically validated. No nuclear envelope added.'
    for view,direction in [('3d',Vector((1,-1.7,1.5))),('2d',Vector((0,0,1)))]:
        camera.location = target+direction.normalized()*extent*4
        camera.rotation_euler = (target-camera.location).to_track_quat('-Z','Y').to_euler()
        # Fit the projected source bounds to both image dimensions.
        inverse_rotation = camera.rotation_euler.to_matrix().transposed()
        projected = [inverse_rotation @ (p-target) for p in corners]
        width = max(p.x for p in projected)-min(p.x for p in projected)
        height = max(p.y for p in projected)-min(p.y for p in projected)
        aspect = scene.render.resolution_x/scene.render.resolution_y
        camera_data.ortho_scale = max(width,height*aspect)*1.14
        scene.name = 'SEM_ER_PROVIDED_'+view.upper()
        scene.render.film_transparent = True
        transparent_path = RENDERS/f'er-provided-{view}-transparent.png'
        scene.render.filepath = str(transparent_path)
        bpy.ops.render.render(write_still=True)
        white_background(scene, transparent_path, RENDERS/f'er-provided-{view}-white.png')
        bpy.ops.wm.save_as_mainfile(filepath=str(OUT/f'er-provided-{view}-0.1.0.blend'),compress=True)
    report['geometry_changed'] = False
    report['text_objects'] = sum(obj.type=='FONT' for obj in scene.objects)
    (RENDERS/'inspection.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__ == '__main__':
    main()
