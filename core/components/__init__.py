"""Reusable CS & Math visual components (graphs, trees, matrices, arrays, memory...).

Add focused modules here as episodes require them (e.g., `graphs.py`, `arrays.py`,
`matrices.py`, `memory.py`, `trees.py`) and export them for reuse across episodes.
"""

from core.components.blueprint import (
    make_blueprint_background,
    make_blueprint_grid,
    setup_blueprint_scene,
)

__all__ = [
    "make_blueprint_background",
    "make_blueprint_grid",
    "setup_blueprint_scene",
]
