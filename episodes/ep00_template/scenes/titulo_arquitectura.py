"""Centered architectural-blueprint title scene: Arquitectura de Computadores."""

import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from manim import (
    ORIGIN,
    Scene,
    Write,
)

from core.components.blueprint import setup_blueprint_scene
from core.constants import (
    TEXT_PRIMARY,
    WAIT_MEDIUM,
)
from core.helpers import fit_width, make_title


class TituloArquitectura(Scene):
    """Renders 'Arquitectura de Computadores' with an architectural blueprint aesthetic."""

    def construct(self) -> None:
        setup_blueprint_scene(self)

        title = make_title(
            "Arquitectura de Computadores",
            font_size=64,
            color=TEXT_PRIMARY,
            use_latex=True,
        )
        fit_width(title)
        title.move_to(ORIGIN)

        self.play(Write(title), run_time=1.8)
        self.wait(WAIT_MEDIUM)
