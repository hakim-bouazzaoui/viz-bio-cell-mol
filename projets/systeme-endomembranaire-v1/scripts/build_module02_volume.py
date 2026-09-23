"""Build a volumetric cutaway for the topology prototype.

This scene compares two states. The cutaway is an illustration. No membrane
scission or fusion dynamics are simulated.
"""

import argparse
from datetime import datetime
import json
from math import cos, sin, pi
from pathlib import Path
import sys

import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view


PROJECT = Path(__file__).resolve().parents[1]
FONT_ROOT = Path("/System/Library/Fonts/Supplemental")
W, H = 1920, 1080
RADIUS = 2.15
THICKNESS = 0.22


def rgba(hex_color):
    channels = [int(hex_color[i:i+2], 16)/255 for i in (1, 3, 5)]
    return tuple(c/12.92 if c <= 0.04045 else ((c+0.055)/1.055)**2.4 for c in channels)+(1,)


def make_material(name, color, flat=False):
    mat = bpy.data.materials.new("MAT_"+name)
    mat.diffuse_color = rgba(color)
    mat.use_nodes = True
    if flat:
        mat.node_tree.nodes.clear()
        shader = mat.node_tree.nodes.new("ShaderNodeEmission")
        shader.inputs["Color"].default_value = rgba(color)
        output = mat.node_tree.nodes.new("ShaderNodeOutputMaterial")
        mat.node_tree.links.new(shader.outputs[0], output.inputs["Surface"])
    else:
        shader = mat.node_tree.nodes.get("Principled BSDF")
        shader.inputs["Base Color"].default_value = rgba(color)
        shader.inputs["Roughness"].default_value = 0.62
        shader.inputs["Specular IOR Level"].default_value = 0.22
    return mat


class SceneBuilder:
    def __init__(self):
        self.scene = bpy.data.scenes.new("SEM_M02_VOLUME_DRAFT")
        bpy.context.window.scene = self.scene
        self.collections = {}
        for name in ("MODEL_VESICLE", "MODEL_PLASMA", "ILLUS_MARKERS", "LABELS", "STUDIO"):
            collection = bpy.data.collections.new("COLL_"+name)
            self.scene.collection.children.link(collection)
            self.collections[name] = collection
        self.materials = {
            "outer": make_material("MEMBRANE_OUTER", "#5B8994"),
            "inner": make_material("MEMBRANE_INNER", "#9CB9C2"),
            "core": make_material("MEMBRANE_SECTION", "#C4CFCD"),
            "protein": make_material("PROTEIN_GENERIC", "#244C60"),
            "cargo": make_material("SOLUBLE_CARGO", "#D1A45D"),
            "badge": make_material("TOPOLOGY_BADGE", "#FAFCF9", True),
            "ink": make_material("TEXT_INK", "#193D49", True),
            "muted": make_material("TEXT_MUTED", "#5C6C70", True),
            "rule": make_material("RULE", "#CCD5D4", True),
            "paper": make_material("PAPER", "#F7F6F1", True),
            "accent": make_material("ANNOTATION", "#356F70", True),
        }
        self.fonts = {False: bpy.data.fonts.load(str(FONT_ROOT/"Arial.ttf")),
                      True: bpy.data.fonts.load(str(FONT_ROOT/"Arial Bold.ttf"))}
        camera_data = bpy.data.cameras.new("CAM_TOPOLOGY_OBLIQUE")
        camera = bpy.data.objects.new(camera_data.name, camera_data)
        camera.location = (0, -20, 12)
        camera.rotation_euler = (Vector((0, 0, 0))-camera.location).to_track_quat("-Z", "Y").to_euler()
        camera_data.type = "ORTHO"
        camera_data.ortho_scale = 19.2
        camera_data.clip_end = 200
        self.collections["STUDIO"].objects.link(camera)
        self.scene.camera = camera
        self.camera = camera
        self.rotation = camera.rotation_euler.to_quaternion()
        self.right = self.rotation @ Vector((1, 0, 0))
        self.up = self.rotation @ Vector((0, 1, 0))
        self.forward = self.rotation @ Vector((0, 0, -1))
        self.label_objects = []
        self.build_report = []

    def link(self, obj, collection):
        for existing in list(obj.users_collection):
            existing.objects.unlink(obj)
        self.collections[collection].objects.link(obj)
        obj["classification"] = "MODEL" if collection.startswith("MODEL") else "ILLUSTRATION"
        obj["review_status"] = "DRAFT"
        return obj

    def mesh(self, name, vertices, faces, material, collection, smooth=False):
        data = bpy.data.meshes.new(name)
        data.from_pydata(vertices, [], faces)
        data.update()
        data.materials.append(self.materials[material])
        for face in data.polygons:
            face.use_smooth = smooth
        return self.link(bpy.data.objects.new(name, data), collection)

    def sphere(self, name, position, radius, material, collection, scale=(1, 1, 1)):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=40, ring_count=24, radius=radius, location=position)
        obj = bpy.context.object
        obj.name = name
        obj.scale = scale
        obj.data.materials.append(self.materials[material])
        for face in obj.data.polygons:
            face.use_smooth = True
        return self.link(obj, collection)

    def tube(self, name, points, radius, material, collection, closed=False):
        data = bpy.data.curves.new(name, "CURVE")
        data.dimensions = "3D"
        data.bevel_depth = radius
        data.bevel_resolution = 3
        data.use_fill_caps = True
        spline = data.splines.new("POLY")
        spline.points.add(len(points)-1)
        for target, point in zip(spline.points, points):
            target.co = (*point, 1)
        spline.use_cyclic_u = closed
        data.materials.append(self.materials[material])
        return self.link(bpy.data.objects.new(name, data), collection)

    def screen_point(self, x, y, depth=7):
        return self.camera.location+self.forward*depth+self.right*((x-W/2)/100)+self.up*((H/2-y)/100)

    def text(self, name, body, x, y, size, bold=False, color="ink"):
        data = bpy.data.curves.new(name, "FONT")
        data.body = body
        data.font = self.fonts[bold]
        data.size = size/100
        data.materials.append(self.materials[color])
        obj = bpy.data.objects.new(name, data)
        obj.location = self.screen_point(x, y)
        obj.rotation_euler = self.camera.rotation_euler
        self.label_objects.append(self.link(obj, "LABELS"))
        return obj

    def screen_line(self, name, points, color="rule", width=1.5):
        return self.tube(name, [self.screen_point(x, y) for x, y in points], width/200, color, "LABELS")

    def project(self, position):
        value = world_to_camera_view(self.scene, self.camera, Vector(position))
        return value.x*W, (1-value.y)*H

    def callout(self, name, label, x, y, target, size=25):
        self.text("ILLUS_"+name, label, x, y, size)
        end = self.project(target)
        self.screen_line("ILLUS_LEADER_"+name, [(x, y+12), (x+90, y+12), end], "muted", 1.2)

    def shell(self, center):
        """Create a hemisphere with a connected rim and a visible inner surface."""
        center = Vector(center)
        rings, segments = 44, 128
        parts = []
        for radius, material, inside in ((RADIUS, "outer", False), (RADIUS-THICKNESS, "inner", True)):
            vertices = []
            for i in range(rings+1):
                theta = 0.001+(pi/2-0.001)*i/rings
                for j in range(segments):
                    phi = 2*pi*j/segments
                    vertices.append(tuple(center+Vector((radius*sin(theta)*cos(phi), radius*cos(theta), radius*sin(theta)*sin(phi)))))
            faces = []
            for i in range(rings):
                for j in range(segments):
                    face = (i*segments+j, i*segments+(j+1)%segments, (i+1)*segments+(j+1)%segments, (i+1)*segments+j)
                    faces.append(tuple(reversed(face)) if inside else face)
            parts.append(self.mesh("MODEL_VESICLE_"+material.upper(), vertices, faces, material, "MODEL_VESICLE", True))
        vertices = []
        for radius in (RADIUS, RADIUS-THICKNESS):
            vertices.extend(tuple(center+Vector((radius*cos(2*pi*j/segments), 0, radius*sin(2*pi*j/segments)))) for j in range(segments))
        faces = [(j, (j+1)%segments, (j+1)%segments+segments, j+segments) for j in range(segments)]
        parts.append(self.mesh("MODEL_VESICLE_CUT_SURFACE", vertices, faces, "core", "MODEL_VESICLE"))
        for radius, name in ((RADIUS, "OUTER"), (RADIUS-THICKNESS, "INNER")):
            points = [center+Vector((radius*cos(2*pi*j/segments), 0, radius*sin(2*pi*j/segments))) for j in range(segments)]
            parts.append(self.tube("MODEL_VESICLE_RIM_"+name, points, 0.018, "outer", "MODEL_VESICLE", True))
        return parts

    def membrane_patch(self, center):
        """Build one slab with two aqueous surfaces and a cut core."""
        bpy.ops.mesh.primitive_cube_add(size=1, location=center)
        core = bpy.context.object
        core.name = "MODEL_PLASMA_BILAYER_CORE"
        core.dimensions = (5.2, 3.1, THICKNESS)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        core.data.materials.append(self.materials["core"])
        bevel = core.modifiers.new("Rounded cut edges", "BEVEL")
        bevel.width = 0.045
        bevel.segments = 3
        self.link(core, "MODEL_PLASMA")
        for side, material in ((1, "outer"), (-1, "inner")):
            z = center[2]+side*(THICKNESS/2+0.004)
            # The exposed front edge remains open as a cross-section of one bilayer.
            points = [(center[0]-2.6, center[1]-1.55, z), (center[0]+2.6, center[1]-1.55, z),
                      (center[0]+2.6, center[1]+1.55, z), (center[0]-2.6, center[1]+1.55, z)]
            self.mesh("MODEL_PLASMA_SURFACE_"+material.upper(), points, [(0,1,2,3)], material, "MODEL_PLASMA")

    def symbol(self, name, position, kind, size=0.115):
        """Place a graphic badge on the visible face of a generic protein domain."""
        center = Vector(position)-self.forward*0.36
        if kind == "triangle":
            points = [center+self.up*size,
                      center-self.up*size*0.72-self.right*size*0.9,
                      center-self.up*size*0.72+self.right*size*0.9]
            return self.mesh(name, points, [(0,1,2)], "badge", "ILLUS_MARKERS")
        points = [center+self.right*size*cos(2*pi*j/64)+self.up*size*sin(2*pi*j/64) for j in range(64)]
        return self.tube(name, points, 0.020, "badge", "ILLUS_MARKERS", True)

    def protein(self, name, membrane_center, outward, collection):
        point = Vector(membrane_center)
        normal = Vector(outward).normalized()
        cytosolic = point+normal*0.66
        luminal = point-normal*0.66
        stem = self.tube("MODEL_PROTEIN_TM_"+name, [luminal, cytosolic], .115, "protein", collection)
        self.sphere("MODEL_DOMAIN_CYTOSOL_"+name, cytosolic, .31, "protein", collection, (1, .92, 1.08))
        self.sphere("MODEL_DOMAIN_LUMEN_"+name, luminal, .31, "protein", collection, (1, .92, 1.08))
        self.symbol("ILLUS_TRIANGLE_"+name, cytosolic, "triangle")
        self.symbol("ILLUS_CIRCLE_"+name, luminal, "circle")
        stem["scientific_scope"] = "Generic single-pass protein. Shapes do not represent an atomic structure."
        return cytosolic, luminal

    def setup_render(self):
        scene = self.scene
        engines = {item.identifier for item in scene.render.bl_rna.properties["engine"].enum_items}
        scene.render.engine = "BLENDER_EEVEE" if "BLENDER_EEVEE" in engines else "BLENDER_EEVEE_NEXT"
        scene.render.resolution_x, scene.render.resolution_y = W, H
        scene.render.resolution_percentage = 100
        scene.render.image_settings.file_format = "PNG"
        scene.render.image_settings.color_mode = "RGBA"
        scene.view_settings.view_transform = "Standard"
        scene.view_settings.look = "None"
        scene.world = bpy.data.worlds.new("WORLD_SOFT_STUDIO")
        scene.world.use_nodes = True
        scene.world.node_tree.nodes.get("Background").inputs["Color"].default_value = (0.5, .6, .65, 1)
        scene.world.node_tree.nodes.get("Background").inputs["Strength"].default_value = 0.3
        for name, position, power, size in (("KEY", (-7,-9,11), 1700, 8), ("FILL", (7,-3,6), 950, 7), ("TOP", (0,5,9), 1300, 6)):
            data = bpy.data.lights.new("LIGHT_"+name, "AREA")
            data.energy, data.shape, data.size = power, "DISK", size
            obj = bpy.data.objects.new(data.name, data)
            obj.location = position
            obj.rotation_euler = (-obj.location).to_track_quat("-Z", "Y").to_euler()
            self.collections["STUDIO"].objects.link(obj)
        background = [self.screen_point(x, y, 40) for x,y in ((0,0),(W,0),(W,H),(0,H))]
        self.mesh("ILLUS_BACKGROUND", background, [(0,1,2,3)], "paper", "STUDIO")
        scene["status"] = "DRAFT"
        scene["representation"] = "Orthographic 3D cutaway. An illustrative opening exposes the vesicle lumen."
        scene["simulation"] = False
        for screen in bpy.data.screens:
            for area in screen.areas:
                if area.type == "VIEW_3D":
                    area.spaces.active.region_3d.view_perspective = "CAMERA"

    def build(self, annotations=False):
        self.setup_render()
        center = Vector((-4.25, 0, -.05))
        normal = Vector((-.16, .27, .95)).normalized()
        self.shell(center)
        cytosol, lumen = self.protein("VESICLE", center+normal*(RADIUS-THICKNESS/2), normal, "MODEL_VESICLE")
        cargo_offsets = [Vector((-.65, .42, -.55)), Vector((.62, .50, -.85))]
        for i, offset in enumerate(cargo_offsets):
            self.sphere(f"MODEL_CARGO_VESICLE_{i}", center+offset, .22, "cargo", "MODEL_VESICLE")
        # All domain and cargo extents must lie on their assigned side.
        assert (cytosol-center).length-.34 > RADIUS
        assert (lumen-center).length+.34 < RADIUS-THICKNESS
        assert all(offset.length+.22 < RADIUS-THICKNESS for offset in cargo_offsets)
        self.build_report.append("Vesicle: cytosolic domain outside; luminal domain and cargos inside.")

        patch_center = Vector((4.05, .1, .12))
        self.membrane_patch(patch_center)
        cytosol_target, exterior = self.protein("PLASMA", patch_center+Vector((.65,-1.05,0)), (0,0,1), "MODEL_PLASMA")
        for i, offset in enumerate((Vector((-.85,-1.0,-1.15)), Vector((.15,-.7,-1.65)))):
            self.sphere(f"MODEL_CARGO_EXTERIOR_{i}", patch_center+offset, .22, "cargo", "MODEL_PLASMA")
        assert cytosol_target.z-.34 > patch_center.z+THICKNESS/2
        assert exterior.z+.34 < patch_center.z-THICKNESS/2
        self.build_report.append("Plasma membrane: cytosolic domain above; former luminal domain below.")
        bpy.context.view_layer.update()

        if not annotations:
            return

        self.text("ILLUS_KICKER", "SYSTÈME ENDOMEMBRANAIRE  /  ÉQUIVALENCE TOPOLOGIQUE", 80, 72, 19, True, "muted")
        self.text("ILLUS_TITLE", "De la lumière au milieu extracellulaire.", 80, 151, 60, True)
        self.text("ILLUS_SUBTITLE", "La même protéine, avant et après exocytose. Ses deux domaines gardent leur orientation.", 82, 198, 27, color="muted")
        self.screen_line("ILLUS_RULE", [(80,232),(1840,232)])
        self.text("ILLUS_STEP_ONE", "01  VÉSICULE EN COUPE", 80, 290, 24, True, "accent")
        self.text("ILLUS_STEP_TWO", "02  MEMBRANE PLASMIQUE", 1100, 290, 24, True, "accent")
        self.callout("VESICLE_CYTOSOL", "Domaine cytosolique", 100, 372, cytosol)
        self.callout("VESICLE_LUMEN", "Lumière", 160, 736, center+Vector((.2,.45,-.3)))
        self.text("ILLUS_PLASMA_CYTOSOL", "Cytosol", 1230, 370, 26)
        self.text("ILLUS_PLASMA_EXTERIOR", "Milieu extracellulaire", 1190, 785, 26)
        self.screen_line("ILLUS_FUSION_ARROW", [(877,532),(1017,532)], "accent", 3)
        self.screen_line("ILLUS_FUSION_HEAD", [(1006,524),(1017,532),(1006,540)], "accent", 3)
        self.text("ILLUS_FUSION_LABEL", "Fusion", 907, 502, 24, color="accent")
        self.text("ILLUS_CUT_NOTE", "Ouverture illustrative pour voir l'intérieur", 190, 840, 20, color="muted")
        self.text("ILLUS_BILAYER_NOTE", "Une seule bicouche, montrée en épaisseur", 1130, 840, 20, color="muted")
        self.screen_line("ILLUS_FOOTER_RULE", [(80,898),(1840,898)])
        self.text("ILLUS_MAIN_MESSAGE", "Le domaine luminal devient extracellulaire.", 80, 960, 36, True)
        self.text("ILLUS_SYMBOL_LEGEND", "Repères sur la protéine : triangle = cytosolique ; cercle = luminal, puis extracellulaire.", 82, 1000, 22, color="muted")
        self.text("ILLUS_STATUS", "MODEL + ILLUSTRATION  •  Tailles non respectées  •  Validation scientifique requise", 82, 1048, 17, color="muted")
        self.text("ILLUS_VERSION", "PROTOTYPE 0.2", 1660, 1048, 17, True, "muted")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-id", default="volume-"+datetime.now().strftime("%Y%m%d-%H%M%S"))
    parser.add_argument("--resolution", type=int, default=1920)
    parser.add_argument("--with-labels", action="store_true")
    args = parser.parse_args(sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else [])
    if not args.run_id or any(c not in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_" for c in args.run_id):
        raise ValueError("Run ID must contain only letters, numbers, hyphens, and underscores.")
    directory = PROJECT/"renders"/"module-02"/args.run_id
    blend_file = PROJECT/"blender"/"scenes"/("module-02-"+args.run_id+".blend")
    if directory.exists() or blend_file.exists():
        raise FileExistsError("Run outputs already exist. Use a new run ID.")
    directory.mkdir(parents=True)
    blend_file.parent.mkdir(parents=True, exist_ok=True)
    builder = SceneBuilder()
    builder.build(annotations=args.with_labels)
    scene = builder.scene
    scene.render.resolution_x = args.resolution
    scene.render.resolution_y = args.resolution*9//16
    scene.render.filepath = str(directory/"cours-volume.png")
    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=str(blend_file))
    bpy.ops.render.render(write_still=True, scene=scene.name)
    report = {"status": "DRAFT", "version": "0.2.0", "blender": bpy.app.version_string,
              "geometry_checks": builder.build_report, "objects": len(scene.objects),
              "human_scientific_review": "pending", "continuous_fusion_animation": False,
              "simplifications": ["Half of the vesicle is removed to expose the lumen.", "Protein shapes are generic. Symbols are graphic badges.", "The scene compares two static states. Relative sizes are schematic."]}
    (directory/"build-report.json").write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps(report))


if __name__ == "__main__":
    main()
