"""Show separate and paired SNARE role symbols, not molecular structures.

Blue represents the vesicle partner. Coral represents the target group.
The two symbols do not encode protein count or helix count.
"""
from pathlib import Path
from math import sqrt
import sys
import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_rab_tether_textbook import color_material, tube
from build_snare_textbook import transmembrane_helix, local_cutaway

PROJECT = Path(__file__).resolve().parents[1]
ROOT = PROJECT.parents[1]
OUT = PROJECT / 'blender/components/snare-schematic-01'
RENDERS = PROJECT / 'renders/components/snare-schematic-01'
PANEL_OFFSET = 7.0


def symbols(collection, flat, paired, x_offset, materials):
    blue, coral, green = materials
    y = -.20
    radius, center_z = (1.61,1.15) if flat else (1.56,1.05)
    normal = Vector((.75,y,-sqrt(radius*radius-.75**2-y*y))).normalized()
    top = Vector((0,0,center_z))+radius*normal
    top_inner = top-normal*(.38 if flat else .25)
    bottom = Vector((1.03,y,-1.61 if flat else -1.81))
    bottom_inner = bottom-Vector((0,0,.38))
    blue_z, coral_z = (-.88,-1.05) if paired else (-.64,-1.28)
    upper = tube(collection,'MODEL_V_SNARE_ROLE',[
        (-1.13,y,blue_z),(-.65,y,blue_z),(.12,y,blue_z),
        (.49,y,blue_z),(.71,y,(blue_z+top.z)*.5),top],.085,blue)
    lower = tube(collection,'MODEL_T_SNARE_GROUP_ROLE',[
        (-1.13,y,coral_z),(-.65,y,coral_z),(.12,y,coral_z),
        (.49,y,coral_z),(.89,y,(coral_z+bottom.z)*.5),bottom],.085,coral)
    upper['meaning'] = 'Vesicle SNARE partner. Symbol, not a molecular structure.'
    lower['meaning'] = 'Target SNARE group. One symbol does not mean one protein or one helix.'
    transmembrane_helix(collection,'MODEL_V_SNARE_HYDROPHOBIC_ANCHOR',top,top_inner,green)
    transmembrane_helix(collection,'MODEL_TARGET_REPRESENTATIVE_TM_ANCHOR',bottom,bottom_inner,green)
    for obj in collection.objects:
        obj.location.x += x_offset
    collection['classification'] = 'MODEL'
    collection['state'] = 'PAIRED' if paired else 'SEPARATE'
    collection.asset_mark()
    return top,top_inner,normal,bottom


def build(view):
    flat = view == '2d'
    source = ROOT/f'assets/cell_components/rab-tether-{view}-0.1.0.blend'
    bpy.ops.wm.open_mainfile(filepath=str(source))
    scene = bpy.context.scene
    for name in ('COLL_RAB_EFFECTOR_GENERIC',):
        bpy.data.collections[name].hide_render = True
        bpy.data.collections[name].hide_viewport = True
    bpy.data.objects['MODEL_CARGO_SOLUBLE_TEXTBOOK'].hide_render = True
    original_membranes = [bpy.data.collections[name] for name in (
        ('COLL_VESICLE_2D','COLL_DONOR_2D') if flat else
        ('COLL_VESICLE_TEXTBOOK','COLL_DONOR_RESEALED'))]
    mats = [color_material('MAT_V_SNARE_ROLE_BLUE',(26,86,127),(85,160,206)),
            color_material('MAT_T_SNARE_ROLE_CORAL',(138,54,47),(214,108,92)),
            color_material('MAT_HYDROPHOBIC_GREEN',(0,119,63),(15,182,86))]
    panels = []
    for paired in (False,True):
        panel = bpy.data.collections.new('COLL_SNARE_'+('PAIRED' if paired else 'SEPARATE'))
        scene.collection.children.link(panel)
        machinery = bpy.data.collections.new(panel.name+'_SYMBOLS')
        panel.children.link(machinery)
        anchors = symbols(machinery,flat,paired,PANEL_OFFSET if paired else 0,mats)
        panels.append(panel)
    top,top_inner,normal,bottom = anchors
    if not flat:
        middle = (top+top_inner)*.5
        tangent = Vector((-normal.z,0,normal.x)).normalized()
        bpy.context.view_layer.update()
        local_cutaway(original_membranes[0],lambda p: abs((p-middle).dot(tangent)) < .16 and abs(p.z-middle.z) < .38 and -.8 < p.y < .08)
        local_cutaway(original_membranes[1],lambda p: abs(p.x-bottom.x) < .17 and p.y < -.02)
    # Reuse the same membrane data in both panels. Only the symbols differ.
    for original in original_membranes:
        for obj in list(original.objects):
            panels[0].objects.link(obj)
            original.objects.unlink(obj)
            duplicate = obj.copy()
            duplicate.location.x += PANEL_OFFSET
            panels[1].objects.link(duplicate)
    for panel in panels:
        panel.asset_mark()
    scene.name = 'SEM_SNARE_SCHEMATIC_'+view.upper()
    scene['asset_id'] = 'MODEL_SNARE_PAIR_SCHEMATIC'
    scene['review_status'] = 'REVIEW_READY'
    scene['teaching_message'] = 'Left: separate partners. Right: pairing connects the vesicle to the target.'
    scene['classification'] = 'MODEL role symbols. Not molecular structures or simulation.'
    scene['simplification'] = 'Coral groups the target SNARE partners. Glyphs do not encode protein count, helix count or universal anchor topology.'
    scene['green_anchors'] = 'A representative transmembrane anchor is shown for each side. Not every target SNARE has a transmembrane domain.'
    scene['membrane_state'] = 'Separate membranes in both panels. Pairing is not fusion.'
    scene['cutaway'] = 'Local 3D cutaways reveal the anchors. They are not pores.'
    scene['structural_companion'] = 'MODEL_SNARE_PAIR_GENERIC; retained unchanged.'
    target = Vector((PANEL_OFFSET/2,0,.38))
    scene.camera.location = (PANEL_OFFSET/2,-24,.38) if flat else (PANEL_OFFSET/2+1,-24,2.1)
    scene.camera.rotation_euler = (target-scene.camera.location).to_track_quat('-Z','Y').to_euler()
    scene.camera.data.ortho_scale = 14.4
    scene.camera.data.dof.use_dof = False
    scene.render.resolution_x = 2600
    scene.render.resolution_y = 1100
    scene.render.resolution_percentage = 100
    assert not any(obj.type == 'FONT' for obj in scene.objects)
    for transparent,suffix in [(False,'white'),(True,'transparent')]:
        scene.render.film_transparent = transparent
        scene.render.filepath = str(RENDERS/f'snare-schematic-{view}-{suffix}.png')
        bpy.ops.render.render(write_still=True)
    scene.render.film_transparent = False
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT/f'snare-schematic-{view}-0.1.0.blend'),compress=True)


if __name__ == '__main__':
    if OUT.exists() or RENDERS.exists():
        raise FileExistsError('Output already exists.')
    OUT.mkdir(parents=True)
    RENDERS.mkdir(parents=True)
    for view in ('2d','3d'):
        build(view)
