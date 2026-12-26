"""Minimal 16:9 smoke-test scene validating CMU Serif, MathTex, and 3b1b palette."""

import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from manim import (
    DOWN,
    UP,
    Create,
    FadeIn,
    FadeOut,
    Indicate,
    Line,
    Scene,
    VGroup,
    Write,
)

from core.constants import (
    BLUE_PRIMARY,
    BORDER_COLOR,
    GOLD_ACCENT,
    GREEN_OK,
    PURPLE_ABSTRACT,
    RED_ALERT,
    TEAL_SUPPORT,
    TEXT_MUTED,
    WAIT_LONG,
    WAIT_SHORT,
    YELLOW_FOCUS,
)
from core.helpers import make_code_text, make_math, make_panel, make_subtitle, make_title


class Demo16x9(Scene):
    """Smoke test for 16:9 canvas, CMU fonts, LaTeX MathTex, and color palette."""

    def construct(self) -> None:
        # 1. Title & subtitle (CMU Serif)
        title = make_title("Computassic-Videos", color=BLUE_PRIMARY)
        subtitle = make_subtitle("16:9  ·  Manim CE  ·  Divulgación en CS y Matemáticas", color=TEXT_MUTED)
        divider = Line([-4.6, 0, 0], [4.6, 0, 0], color=BORDER_COLOR, stroke_width=1.5)
        header = VGroup(title, subtitle, divider).arrange(DOWN, buff=0.22).to_edge(UP, buff=0.75)

        self.play(Write(title), run_time=0.9)
        self.play(FadeIn(subtitle, shift=UP * 0.15), Create(divider), run_time=0.6)
        self.wait(WAIT_SHORT)

        # 2. LaTeX formula (Computer Modern via MathTex)
        euler = make_math(
            r"e^{i\pi}",
            r" + ",
            r"1",
            r" = ",
            r"0",
            font_size=64,
        )
        euler[0].set_color(TEAL_SUPPORT)
        euler[2].set_color(GOLD_ACCENT)
        euler[4].set_color(GREEN_OK)

        card = make_panel(euler, padding=0.45)
        card.move_to([0, 0.25, 0])

        self.play(FadeIn(card[0]), Write(euler), run_time=1.1)
        self.play(Indicate(euler[0], color=YELLOW_FOCUS), run_time=0.6)
        self.wait(WAIT_SHORT)

        # 3. Palette & monospaced font check (CMU Typewriter Text)
        complexity = make_code_text("O(n log n)  ->  CMU Typewriter Text", font_size=22, color=PURPLE_ABSTRACT)
        note = make_subtitle("Azul · Teal · Verde · Oro · Amarillo · Rojo · Púrpura", font_size=20, color=RED_ALERT)
        footer = VGroup(complexity, note).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.85)

        self.play(FadeIn(footer, shift=UP * 0.15), run_time=0.7)
        self.wait(WAIT_LONG)

        self.play(FadeOut(VGroup(header, card, footer)), run_time=0.7)
