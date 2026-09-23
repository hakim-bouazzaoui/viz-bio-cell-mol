"""Build a textbook-style 2D interpretation of the validated ER model.

This is a schematic section, not a measured plane through the source mesh.
Ribosomes may bind to all rough-ER profiles, including the innermost one.
"""
from pathlib import Path
from math import sin, cos, pi
import sys
import bpy

sys.path.insert(0,str(Path(__file__).resolve().parent))
from build_vesicle_textbook import material, linear_color
from build_rab_tether_textbook import tube

PROJECT = Path(__file__).resolve().parents[1]
OUT = PROJECT/'blender/components/er-conventional-section-02'
RENDERS = PROJECT/'renders/components/er-conventional-section-02'


def flat_material(name,rgb):
    mat = material(name)
    emission = next(node for node in mat.node_tree.nodes if node.type=='EMISSION')
    emission.inputs['Color'].default_value = (*linear_color(rgb),1)
    return mat


def disk(collection,name,x,y,z,radius,mat):
    vertices = [(x+radius*cos(2*pi*i/40),y+radius*sin(2*pi*i/40),z) for i in range(40)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices,[],[tuple(range(40))])
    obj = bpy.data.objects.new(name,mesh)
    collection.objects.link(obj)
    mesh.materials.append(mat)
    return obj


def arc_point(layer,angle):
    radius = 2.05+.48*layer
    modulation = .035*sin(angle*3+layer*.6)
    return (1.05+(radius+modulation)*cos(angle),
            (radius*.88+modulation)*sin(angle))


def stroke(collection,name,points,radius,z,mat):
    obj = tube(collection,name,[(x,y,z) for x,y in points],radius,mat)
    obj.data.bevel_resolution = 5
    for index,(x,y) in enumerate((points[0],points[-1])):
        disk(collection,name+'_CAP_'+str(index),x,y,z+radius,radius,mat)
    return obj


def main():
    if OUT.exists() or RENDERS.exists():
        raise FileExistsError('Draft already exists.')
    OUT.mkdir(parents=True)
    RENDERS.mkdir(parents=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    membranes = bpy.data.collections.new('COLL_ER_SECTION_MEMBRANES')
    ribosomes = bpy.data.collections.new('COLL_ER_SECTION_RIBOSOMES')
    scene.collection.children.link(membranes)
    scene.collection.children.link(ribosomes)
    outline = flat_material('MAT_ER_MEMBRANE_TEAL',(51,118,128))
    lumen = flat_material('MAT_ER_LUMEN_PALE',(217,238,239))
    ribosome_mat = flat_material('MAT_RIBOSOME_BLUE',(39,72,102))
    paths = []
    bounds = [(52,317),(48,309),(55,320),(43,305),(49,312)]
    for layer,(start,end) in enumerate(bounds):
        points = [arc_point(layer,(start+(end-start)*i/96)*pi/180) for i in range(97)]
        paths.append((f'CISTERNA_{layer+1:02}',points,.135))
    # A few shared branches express continuity without a repeated ladder motif.
    for layer,angle in [(0,205),(1,146),(2,225),(3,165)]:
        a,b = arc_point(layer,angle*pi/180),arc_point(layer+1,(angle+3)*pi/180)
        paths.append((f'INTERCISTERNAL_LINK_{layer}',[a,((a[0]+b[0])*.5-.03,(a[1]+b[1])*.5),b],.105))
    a = arc_point(4,159*pi/180)
    b = arc_point(4,198*pi/180)
    smooth_paths = [
        [a,(-3.38,1.22),(-4.18,1.40),(-4.75,1.02),(-4.91,.40),(-4.50,-.13),(-3.85,-.27),b],
        [(-3.38,1.22),(-3.82,.74),(-3.85,-.27)],
        [(-4.18,1.40),(-4.38,2.06),(-5.03,2.36)],
        [(-4.75,1.02),(-5.38,1.23),(-5.83,.87),(-5.79,.19),(-4.91,.40)],
        [(-4.50,-.13),(-4.81,-.81),(-4.39,-1.42),(-3.63,-1.25),b],
        [(-5.79,.19),(-5.97,-.62),(-5.54,-1.20),(-4.81,-.81)],
        [(-5.54,-1.20),(-5.64,-1.91),(-5.16,-2.23),(-4.39,-1.42)],
    ]
    paths.extend((f'SMOOTH_BRANCH_{i}',path,.135) for i,path in enumerate(smooth_paths))
    # Draw all outlines first, then all lumens, so branch junctions stay open.
    for name,points,radius in paths:
        stroke(membranes,'MODEL_'+name+'_MEMBRANE',points,radius,0,outline)
    for name,points,radius in paths:
        stroke(membranes,'MODEL_'+name+'_LUMEN',points,radius-.039,.4,lumen)
    count = 0
    for layer in range(5):
        start,end = bounds[layer]
        n = 17+layer*3
        for index in range(n):
            angle = (start+6+(end-start-12)*(index+.20*(layer%2))/(n-1))*pi/180
            # Leave junction neighborhoods free of symbols.
            if any(abs(angle*180/pi-a)<6 for a in (146,165,198,205,225)):
                continue
            x,y = arc_point(layer,angle)
            side = 1 if index%2 else -1
            offset = .188
            disk(ribosomes,f'MODEL_RIBOSOME_{count:03}',x+side*offset*cos(angle),
                 y+side*offset*sin(angle),.9,.059,ribosome_mat)
            count += 1
    membranes.asset_mark()
    ribosomes.asset_mark()
    scene['asset_id'] = 'MODEL_ER_CONVENTIONAL_SECTION'
    scene['review_status'] = 'REVIEW_READY'
    scene['classification'] = 'MODEL schematic section; not a literal slice or measured reconstruction.'
    scene['teaching_message'] = 'Ribosome-bearing cisternae, a clear lumen and a connected tubular region.'
    scene['reference_asset'] = 'MODEL_ER_PROVIDED 0.1.2. Ribosomes restored on inner rough-ER cisterna.'
    scene['simplifications'] = 'Five cisternal profiles. Branch paths and ribosome counts are schematic. No nucleus added. No ER exit site is specifically identified.'
    scene['scientific_correction'] = 'Nucleus proximity does not define ribosome-free transitional ER. ER exit sites feed cis-Golgi, not trans-Golgi.'
    camera_data = bpy.data.cameras.new('CAM_ER_SECTION')
    camera = bpy.data.objects.new('CAM_ER_SECTION',camera_data)
    scene.collection.objects.link(camera)
    camera.location = (-.8,0,20)
    camera_data.type = 'ORTHO'
    camera_data.ortho_scale = 12.0
    scene.camera = camera
    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 2100
    scene.render.resolution_y = 1550
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGBA'
    scene.view_settings.view_transform = 'Standard'
    world = bpy.data.worlds.new('WORLD_WHITE')
    world.use_nodes = True
    world.node_tree.nodes['Background'].inputs[0].default_value = (1,1,1,1)
    scene.world = world
    for transparent,suffix in [(False,'white'),(True,'transparent')]:
        scene.render.film_transparent = transparent
        scene.render.filepath = str(RENDERS/f'er-section-2d-{suffix}.png')
        bpy.ops.render.render(write_still=True)
    assert not any(obj.type=='FONT' for obj in scene.objects)
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'er-conventional-section-2d-0.1.0.blend'),compress=True)


if __name__ == '__main__':
    main()
