"""Base et palette d'un deck pédagogique Manimble simple."""

from manim import *
from manim_slides import Slide

FONT = "Arial"
BACKGROUND = "#F8FAFC"
TEXT_COLOR = "#16263B"
MUTED_COLOR = "#526477"
ACCENT = "#2166AC"


class Deck(Slide):
    """Base commune des diapositives."""

    skip_reversing = True
