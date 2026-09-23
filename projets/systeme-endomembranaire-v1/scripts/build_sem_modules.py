"""Create text-free Blender modules and an illustrative cutaway animation."""

import argparse
import json
from mathutils import Vector
from pathlib import Path
import sys

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_module02_volume import SceneBuilder, PROJECT, RADIUS, THICKNESS


class ModuleBuilder(SceneBuilder):
    def shell(self, center):
        """Use one closed bilayer shell and a separate animated section tool."""
        center = Vector(center)
        shell = self.sphere("MODEL_VESICLE_BILAYER", center, RADIUS, "outer", "MODEL_VESICLE")
        shell.data.materials.append(self.materials["inner"])
        shell.data.materials.append(self.materials["core"])
        solidify = shell.modifiers.new("Single bilayer thickness", "SOLIDIFY")
        solidify.thickness = THICKNESS
        solidify.offset = -1
        solidify.material_offset = 1
        solidify.material_offset_rim = 2
        solidify.use_even_offset = True
        controller = bpy.data.objects.new("ILLUS_CUTAWAY_CONTROL", None)
        self.collections["ILLUS_MARKERS"].objects.link(controller)
        controller["cutaway"] = 1.0
        controller["classification"] = "ILLUSTRATION"
        controller["purpose"] = "Reveal the lumen by a graphic cut. This is not membrane rupture."
        controller.id_properties_ui("cutaway").update(min=0, max=1, description="Illustrative section: 0 closed view, 1 half cutaway")
        bpy.ops.mesh.primitive_cube_add(size=1, location=(center.x, -5, center.z))
        cutter = bpy.context.object
        cutter.name = "ILLUS_SECTION_TOOL"
        cutter.dimensions = (10,10,10)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        self.link(cutter, "ILLUS_MARKERS")
        cutter.hide_render = True
        cutter.display_type = "WIRE"
        cutter.data.materials.append(self.materials["core"])
        cut = shell.modifiers.new("Illustrative cutaway", "BOOLEAN")
        cut.operation = "DIFFERENCE"
        cut.solver = "EXACT"
        cut.object = cutter
        driver = cutter.driver_add("location", 1).driver
        variable = driver.variables.new()
        variable.name = "opening"
        variable.type = "SINGLE_PROP"
        variable.targets[0].id = controller
        variable.targets[0].data_path = '["cutaway"]'
        driver.expression = f"-5 - {RADIUS+0.15} + {RADIUS+0.15} * opening"
        for frame, value in ((1, 0.0), (25, 0.0), (97, 1.0), (144, 1.0)):
            controller["cutaway"] = value
            controller.keyframe_insert(data_path='["cutaway"]', frame=frame)
        self.controller = controller
        return [shell]


def configure_module(builder, module, resolution):
    scene = builder.scene
    scene.render.film_transparent = True
    bpy.data.objects["ILLUS_BACKGROUND"].hide_render = True
    bpy.data.objects["ILLUS_SECTION_TOOL"].hide_set(True)
    scene.render.resolution_x = resolution
    scene.render.resolution_y = resolution if module != "overview" else resolution*9//16
    scene.render.image_settings.color_mode = "RGBA"
    builder.collections["MODEL_VESICLE"].hide_render = module == "membrane"
    builder.collections["MODEL_PLASMA"].hide_render = module == "vesicle"
    for obj in builder.collections["ILLUS_MARKERS"].objects:
        if obj.name.startswith(("ILLUS_TRIANGLE_", "ILLUS_CIRCLE_")):
            obj.hide_render = (module == "membrane" and obj.name.endswith("VESICLE")) or (module == "vesicle" and obj.name.endswith("PLASMA"))
    target = Vector((-4.25,0,.28)) if module == "vesicle" else Vector((4.05,-.3,-.1)) if module == "membrane" else Vector((0,0,.2))
    builder.camera.location = target-builder.forward*23.3
    builder.camera.data.ortho_scale = 6.4 if module != "overview" else 16.4
    scene.frame_set(144)
    bpy.context.view_layer.update()


def prepare_assets(builder):
    """Keep symbols and section dependencies inside each appendable module."""
    for obj in list(builder.collections["ILLUS_MARKERS"].objects):
        target = builder.collections["MODEL_PLASMA"] if obj.name.endswith("PLASMA") else builder.collections["MODEL_VESICLE"]
        if obj.name not in target.objects:
            target.objects.link(obj)
    builder.collections["MODEL_VESICLE"].instance_offset = (-4.25, 0, -.05)
    builder.collections["MODEL_PLASMA"].instance_offset = (4.05, .1, .12)
    for name in ("MODEL_VESICLE", "MODEL_PLASMA"):
        asset = builder.collections[name]
        asset.asset_mark()
        asset.asset_data.description = "DRAFT. Generic teaching model. No text. Includes separate symbols."
    parts = {
        "PROTEIN_TM": [obj for obj in builder.scene.objects if obj.name.endswith("VESICLE") and obj.name.startswith(("MODEL_PROTEIN_", "MODEL_DOMAIN_", "ILLUS_TRIANGLE_", "ILLUS_CIRCLE_"))],
        "CARGO_SOLUBLE": [bpy.data.objects["MODEL_CARGO_VESICLE_0"]],
    }
    for name, objects in parts.items():
        asset = bpy.data.collections.new("COLL_ASSET_"+name)
        for obj in objects:
            asset.objects.link(obj)
        if name == "PROTEIN_TM":
            asset.instance_offset = (bpy.data.objects["MODEL_DOMAIN_CYTOSOL_VESICLE"].location+bpy.data.objects["MODEL_DOMAIN_LUMEN_VESICLE"].location)/2
        else:
            asset.instance_offset = tuple(objects[0].location)
        asset.asset_mark()
        asset.use_fake_user = True
        asset.asset_data.description = "MODEL. Generic reusable component. DRAFT."


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-id", default="modules-01")
    parser.add_argument("--animation", action="store_true")
    parser.add_argument("--resolution", type=int, default=1600)
    args = parser.parse_args(sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else [])
    if not args.run_id or any(c not in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_" for c in args.run_id):
        raise ValueError("Invalid run ID.")
    directory = PROJECT/"renders"/"modules"/args.run_id
    blend_directory = PROJECT/"blender"/"modules"/args.run_id
    if directory.exists() or blend_directory.exists():
        raise FileExistsError("Run outputs already exist. Use a new run ID.")
    directory.mkdir(parents=True)
    blend_directory.mkdir(parents=True)
    builder = ModuleBuilder()
    builder.build(annotations=False)
    prepare_assets(builder)
    scene = builder.scene
    scene.render.fps = 24
    scene.frame_start, scene.frame_end = 1,144
    scene["animation_kind"] = "Illustrative cutaway reveal. No physical membrane opening."
    scene["text_free"] = True
    bpy.ops.file.pack_all()
    assert not any(obj.type == "FONT" for obj in scene.objects)
    for module in ("overview", "membrane", "vesicle"):
        configure_module(builder, module, args.resolution)
        scene.render.filepath = str(directory/(module+".png"))
        bpy.ops.render.render(write_still=True, scene=scene.name)
        scene.name = "SEM_"+module.upper()+"_DRAFT"
        bpy.ops.wm.save_as_mainfile(filepath=str(blend_directory/(module+".blend")))
    # Collections can be appended to other Blender scenes as independent modules.
    bpy.ops.wm.save_as_mainfile(filepath=str(blend_directory/"asset-library.blend"))
    if args.animation:
        configure_module(builder, "vesicle", 960)
        scene.render.resolution_y = 960
        scene.render.filepath = str(directory/"frames"/"vesicle-")
        (directory/"frames").mkdir()
        bpy.ops.render.render(animation=True, scene=scene.name)
    report = {"status":"DRAFT", "text_objects":0, "blender":bpy.app.version_string,
              "geometry_checks":builder.build_report, "duration_seconds":6, "fps":24,
              "animation":"Illustrative cutaway reveal", "simulation":False,
              "human_scientific_review":"pending"}
    (directory/"build-report.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report))


if __name__ == "__main__":
    main()
