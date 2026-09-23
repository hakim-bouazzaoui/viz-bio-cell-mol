"""Define the shared vector layout for the first topology prototype.

Coordinates use a 1920 by 1080 slide. These are graphic units, not lengths.
"""

from dataclasses import dataclass, field
from math import cos, sin, tau


PALETTE = {
    "paper": "#F7F5EF",
    "panel": "#F0EEE7",
    "ink": "#183C49",
    "muted": "#52656B",
    "line": "#CCD4D2",
    "membrane": "#547786",
    "lumen": "#DCECF0",
    "protein": "#183C49",
    "cargo": "#D6AF65",
    "transport": "#31735E",
}


@dataclass
class Element:
    name: str
    kind: str
    geometry: dict
    color: str
    panel: int = 0
    layer: str = "MODEL"
    modes: tuple = ("COURS", "ED_QUESTION", "ED_CORRECTION", "NO_LABELS")
    stage: int = -1
    parameters: dict = field(default_factory=dict)


def build_layout():
    """Return separately editable geometry, symbols, text, and backgrounds."""
    items = []

    def add(name, kind, geometry, color, **kw):
        items.append(Element(name, kind, geometry, PALETTE.get(color, color), **kw))

    def rect(name, x, y, w, h, color, **kw):
        add(name, "polygon", {"points": [(x, y), (x+w, y), (x+w, y+h), (x, y+h)]}, color, **kw)

    def text(name, value, x, y, size=24, color="ink", bold=False, **kw):
        kw.setdefault("modes", ("COURS", "ED_QUESTION", "ED_CORRECTION"))
        add(name, "text", {"text": value, "x": x, "y": y, "size": size, "bold": bold}, color, layer="LABELS", **kw)

    def line(name, points, color="membrane", width=4, **kw):
        add(name, "line", {"points": points, "width": width}, color, **kw)

    def circle(name, x, y, r, color, width=0, **kw):
        add(name, "circle", {"x": x, "y": y, "radius": r, "width": width}, color, **kw)

    def triangle(name, x, y, size=16, **kw):
        add(name, "polygon", {"points": [(x, y-size), (x-size, y+size), (x+size, y+size)]}, "protein", layer="ILLUS", **kw)

    rect("ILLUS_SLIDE_BACKGROUND", 0, 0, 1920, 1080, "paper", layer="BACKGROUND")
    text("ILLUS_TITLE_KICKER", "BIOLOGIE CELLULAIRE  /  SYSTÈME ENDOMEMBRANAIRE  /  02", 80, 77, 18, "muted", True)
    text("ILLUS_TITLE", "La protéine garde son orientation.", 80, 155, 58, bold=True)
    text("ILLUS_SUBTITLE", "Sécrétion : trois états pour suivre les domaines d'une même protéine transmembranaire.", 83, 203, 25, "muted")
    line("ILLUS_HEADER_RULE", [(80, 232), (1840, 232)], "line", 2, layer="ILLUS")

    for index, (left, heading) in enumerate([(80, "Membrane donneuse"), (695, "Vésicule de transport"), (1310, "Après exocytose")], 1):
        text(f"ILLUS_STEP_{index}", f"0{index}", left, 292, 24, "transport", True)
        text(f"ILLUS_HEADING_{index}", heading, left+51, 292, 29, bold=True)
        rect(f"ILLUS_PANEL_{index}", left, 323, 530, 439, "panel", panel=index, layer="BACKGROUND")

    # Planar cuts have cytosol above and lumen or exterior below.
    for index, left in ((1, 80), (3, 1310)):
        rect(f"MODEL_LUMEN_{index}", left, 533, 530, 229, "lumen", panel=index)
        add(f"MODEL_MEMBRANE_{index}", "membrane", {"x": left, "y": 520, "width": 530, "gap": 26, "stroke": 4}, "membrane", panel=index,
            parameters={"asset_id": "GN_MEMBRANE_CUTAWAY", "Width": 530, "Bilayer gap": 26, "Contour width": 4})
        text(f"ILLUS_CYTOSOL_{index}", "Cytosol", left+24, 375, 25, panel=index)
        label = "Lumière du compartiment" if index == 1 else "Milieu extracellulaire"
        text(f"ILLUS_NONCYTOSOL_{index}", label, left+24, 724, 25, panel=index,
             modes=("COURS", "ED_CORRECTION") if index == 3 else ("COURS", "ED_QUESTION", "ED_CORRECTION"))
        text(f"ILLUS_MEMBRANE_NAME_{index}", "Membrane" if index == 1 else "Membrane plasmique", left+23, 494, 20, "muted", panel=index)
        circle(f"MODEL_CARGO_{index}", left+185, 635, 13, "cargo", panel=index)
        circle(f"ILLUS_CARGO_OUTLINE_{index}", left+185, 635, 13, "ink", width=2, panel=index, layer="ILLUS")

    add("MODEL_VESICLE_SECTION", "vesicle", {"x": 960, "y": 576, "radius": 122, "gap": 26, "stroke": 4}, "membrane", panel=2,
        parameters={"asset_id": "GN_VESICLE_SECTION", "Radius": 122, "Bilayer gap": 26, "Contour width": 4})
    text("ILLUS_CYTOSOL_2", "Cytosol", 719, 375, 25, panel=2)
    text("ILLUS_LUMEN_2", "Lumière", 909, 614, 24, panel=2)
    circle("MODEL_CARGO_2", 1000, 648, 13, "cargo", panel=2)
    circle("ILLUS_CARGO_OUTLINE_2", 1000, 648, 13, "ink", width=2, panel=2, layer="ILLUS")

    for index, x, membrane_y in ((1, 445, 520), (2, 960, 454), (3, 1675, 520)):
        add(f"MODEL_PROTEIN_TM_{index}", "protein", {"x": x, "y": membrane_y, "span": 116, "stroke": 12}, "protein", panel=index,
            parameters={"asset_id": "GN_PROTEIN_TM", "Domain span": 116, "Stem width": 12})
        triangle(f"ILLUS_CYTOSOL_DOMAIN_{index}", x, membrane_y-58, panel=index)
        # The empty circle is drawn over the stem. It is a symbol, not a molecular pore.
        circle(f"ILLUS_LUMEN_DOMAIN_FILL_{index}", x, membrane_y+58, 17, "lumen", panel=index, layer="ILLUS")
        circle(f"ILLUS_LUMEN_DOMAIN_{index}", x, membrane_y+58, 17, "protein", width=5, panel=index, layer="ILLUS")

    # Panel arrows describe events between snapshots, not spatial paths.
    for index, x, words in ((1, 652, ("Bourgeonnement", "puis scission")), (2, 1267, ("Fusion", "membranaire"))):
        line(f"ILLUS_ARROW_{index}", [(x-25, 527), (x+20, 527)], "transport", 4, layer="ILLUS")
        add(f"ILLUS_ARROWHEAD_{index}", "polygon", {"points": [(x+24, 527), (x+12, 518), (x+12, 536)]}, "transport", layer="ILLUS")
        # Captions sit below the panels, where the wider label cannot overlap structures.
        text(f"ILLUS_EVENT_{index}", " / ".join(words), x-99, 805, 18, "muted")

    triangle("ILLUS_LEGEND_TRIANGLE", 99, 868, 11)
    text("ILLUS_LEGEND_CYTOSOL", "Domaine cytosolique", 124, 876, 23)
    circle("ILLUS_LEGEND_CIRCLE", 555, 868, 12, "ink", width=3, layer="ILLUS")
    text("ILLUS_LEGEND_LUMEN", "Domaine luminal, puis extracellulaire", 581, 876, 23,
         modes=("COURS", "ED_CORRECTION"))
    text("ILLUS_LEGEND_QUESTION", "Domaine repéré par un cercle", 581, 876, 23, modes=("ED_QUESTION",))
    circle("ILLUS_LEGEND_CARGO", 1135, 868, 10, "cargo", layer="ILLUS")
    text("ILLUS_LEGEND_CARGO_TEXT", "Cargo soluble", 1158, 876, 23)

    rect("ILLUS_TAKEHOME_BACKGROUND", 80, 919, 1760, 75, "lumen", layer="BACKGROUND")
    messages = {
        0: "Le domaine luminal devient extracellulaire. Le domaine cytosolique reste cytosolique.",
        1: "Au départ, repérez les deux domaines de la protéine et le cargo dans la lumière.",
        2: "Dans la vésicule : le cercle reste à l'intérieur ; le triangle reste au contact du cytosol.",
        3: "Après exocytose : le cercle est exposé au milieu extracellulaire.",
    }
    for stage, value in messages.items():
        text(f"ILLUS_TAKEHOME_{stage}", value, 109, 966, 27, bold=True, stage=stage,
             modes=("COURS", "ED_CORRECTION"))
    text("ILLUS_ED_QUESTION", "Après fusion, quel domaine sera extracellulaire : le triangle ou le cercle ?", 109, 966, 27,
         bold=True, modes=("ED_QUESTION",))
    text("ILLUS_FOOTER", "MODEL + ILLUSTRATION  •  Tailles et temps non respectés  •  Validation scientifique requise", 82, 1040, 18, "muted")
    text("ILLUS_VERSION", "PROTOTYPE 0.1", 1660, 1040, 18, "muted", True)
    return items


def visible(element, mode="COURS", stage=0, transparent=False):
    """Use one visibility rule for Blender, SVG, and the teaching variants."""
    if mode not in element.modes or (transparent and element.name == "ILLUS_SLIDE_BACKGROUND"):
        return False
    if element.stage not in (-1, stage):
        return False
    if mode == "ED_QUESTION" and element.panel == 3:
        return element.name == "ILLUS_PANEL_3"
    return stage == 0 or element.panel == 0 or element.panel <= stage


def circle_points(x, y, radius, count=96):
    return [(x+radius*cos(tau*i/count), y+radius*sin(tau*i/count)) for i in range(count)]


def topology_checks():
    """Check marker and cargo positions against the actual layout boundaries."""
    layout = build_layout()
    by_name = {item.name: item for item in layout}
    checks = []
    for index in (1, 2, 3):
        protein = by_name[f"MODEL_PROTEIN_TM_{index}"].geometry
        triangle = by_name[f"ILLUS_CYTOSOL_DOMAIN_{index}"].geometry["points"]
        circle = by_name[f"ILLUS_LUMEN_DOMAIN_{index}"].geometry
        cargo = by_name[f"MODEL_CARGO_{index}"].geometry
        if index == 2:
            vesicle = by_name["MODEL_VESICLE_SECTION"].geometry
            center = (vesicle["x"], vesicle["y"])
            inner = vesicle["radius"]-vesicle["gap"]/2
            outer = vesicle["radius"]+vesicle["gap"]/2
            distance = lambda point: ((point[0]-center[0])**2+(point[1]-center[1])**2)**0.5
            assert all(distance(point) > outer for point in triangle)
            assert distance((circle["x"], circle["y"]))+circle["radius"] < inner
            assert distance((cargo["x"], cargo["y"]))+cargo["radius"] < inner
        else:
            membrane = by_name[f"MODEL_MEMBRANE_{index}"].geometry
            assert max(point[1] for point in triangle) < membrane["y"]-membrane["gap"]/2
            assert circle["y"]-circle["radius"] > membrane["y"]+membrane["gap"]/2
            assert cargo["y"]-cargo["radius"] > membrane["y"]+membrane["gap"]/2
        assert protein["y"]-protein["span"]/2 < protein["y"] < protein["y"]+protein["span"]/2
        checks.append({"panel": index, "cytosolic_marker": "outside_lumen", "luminal_marker_and_cargo": "inside_lumen_or_exterior", "passed": True})
    return checks
