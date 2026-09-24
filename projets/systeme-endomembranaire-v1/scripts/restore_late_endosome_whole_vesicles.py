"""Keep the outer display cut and restore whole internal vesicles in 3D."""
from pathlib import Path
import sys
import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_late_endosome as component

source = component.REPOSITORY / "assets/review_ready/late-endosome-3d-0.1.0.blend"
if not source.exists():
    source = component.REPOSITORY / "assets/cell_components/late-endosome-3d-0.1.0.blend"
bpy.ops.wm.open_mainfile(filepath=str(source))
visible = bpy.data.collections["COLL_MODEL_LATE_ENDOSOME_DISPLAY"]
for index in range(len(component.VESICLES)):
    complete = bpy.data.objects[f"MODEL_ILV_{index:02}_COMPLETE"]
    display = bpy.data.objects[f"MODEL_ILV_{index:02}_DISPLAY"]
    display.data = complete.data.copy()
    display.matrix_world = complete.matrix_world.copy()
    component.check_closed(display)
component.check_evaluated_bounds(visible)
component.export(bpy.context.scene, "3d")
