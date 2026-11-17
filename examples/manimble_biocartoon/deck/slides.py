"""Démonstrateur 2D d'une substitution illustrative (sans donnée de patient)."""

from common import *


class Introduction(Deck):
    def construct(self):
        title = Text("Substitution nucleotidique", font=FONT, font_size=48, color=TEXT_COLOR).move_to((0, 0.9, 0))
        subtitle = Text("Un exemple de transformation visuelle", font=FONT, font_size=27, color=MUTED_COLOR).move_to((0, -0.3, 0))
        self.play(FadeIn(title), FadeIn(subtitle), run_time=0.9)


class SequenceChange(Deck):
    def construct(self):
        heading = Text("Une substitution dans une sequence d'ADN", font=FONT, font_size=37, color=TEXT_COLOR).move_to((0, 2.7, 0))
        note = Text("Sequence fictive - illustration, pas une donnee clinique", font=FONT, font_size=22, color=MUTED_COLOR).move_to((0, -2.65, 0))
        reference = Text("5'  A C T G A  3'", font=FONT, font_size=54, color=TEXT_COLOR).move_to((0, 0.6, 0))
        self.add(heading, note)
        self.play(FadeIn(reference), run_time=0.6)
        self.next_slide()

        altered = Text("5'  A C C G A  3'", font=FONT, font_size=54, color=ACCENT).move_to((0, 0.6, 0))
        self.play(Transform(reference, altered), run_time=1.0)
        self.next_slide()

        caption = Text("Position 3 : T vers C. Aucun effet fonctionnel n'est infere.", font=FONT, font_size=24, color=MUTED_COLOR).move_to((0, -1.2, 0))
        self.play(FadeIn(caption), run_time=0.5)
