"""Reusable architectural blueprint background, grid, and border preset (16:9 YouTube).

Locked to 1920x1080 integer pixels with a 5% action-safe margin:
- Margin: 96 px left/right, 54 px top/bottom -> inner area 1728x972 px (12.80 x 7.20 units)
- Major grid: 16 x 9 squares -> 108x108 px each (0.80 units)
- Minor grid: 4 x 4 subdivisions -> 27x27 px each (0.20 units, zero aliasing)
"""

from __future__ import annotations

import numpy as np
from manim import ImageMobject, Line, ORIGIN, Rectangle, Scene, VGroup

from core.constants import FRAME_HEIGHT, FRAME_WIDTH

# Vibrant architectural blueprint palette
BLUEPRINT_BG_CENTER = np.array([10, 108, 245], dtype=np.float32)  # #0A6CF5
BLUEPRINT_BG_EDGE = np.array([2, 62, 200], dtype=np.float32)      # #023EC8
BLUEPRINT_BG_EDGE_HEX = "#023EC8"
BLUEPRINT_BORDER_COLOR = "#6BD4FF"
BLUEPRINT_GRID_COLOR = "#8BE0FF"

# Exact 16:9 YouTube 5% margin grid
BLUEPRINT_MAJOR_COLS = 16
BLUEPRINT_MAJOR_ROWS = 9
BLUEPRINT_SUBDIVISIONS = 4
BLUEPRINT_MAJOR_STEP = 0.80
BLUEPRINT_MINOR_STEP = BLUEPRINT_MAJOR_STEP / BLUEPRINT_SUBDIVISIONS  # 0.20

BLUEPRINT_INNER_WIDTH = BLUEPRINT_MAJOR_COLS * BLUEPRINT_MAJOR_STEP    # 12.80
BLUEPRINT_INNER_HEIGHT = BLUEPRINT_MAJOR_ROWS * BLUEPRINT_MAJOR_STEP   # 7.20

BLUEPRINT_BORDER_STROKE_WIDTH = 4.0
BLUEPRINT_BORDER_STROKE_OPACITY = 0.95
BLUEPRINT_MAJOR_STROKE_WIDTH = 1.6
BLUEPRINT_MAJOR_STROKE_OPACITY = 0.48
BLUEPRINT_MINOR_STROKE_WIDTH = 0.65
BLUEPRINT_MINOR_STROKE_OPACITY = 0.22


def make_blueprint_background(
    width_px: int = 640,
    height_px: int = 360,
    center_rgb: np.ndarray = BLUEPRINT_BG_CENTER,
    edge_rgb: np.ndarray = BLUEPRINT_BG_EDGE,
) -> ImageMobject:
    """Create a smooth radial blueprint blue gradient background."""
    xs = np.linspace(-1.0, 1.0, width_px, dtype=np.float32)
    ys = np.linspace(-1.0, 1.0, height_px, dtype=np.float32)
    grid_x, grid_y = np.meshgrid(xs, ys)
    dist = np.sqrt(grid_x ** 2 + grid_y ** 2) / np.sqrt(2.0)
    t = np.clip(dist ** 1.35, 0.0, 1.0)[..., None]
    rgb = center_rgb * (1.0 - t) + edge_rgb * t
    img = ImageMobject(np.clip(rgb, 0, 255).astype(np.uint8))
    img.set_width(FRAME_WIDTH)
    img.set_height(FRAME_HEIGHT)
    img.move_to(ORIGIN)
    return img


def make_blueprint_grid(
    major_cols: int = BLUEPRINT_MAJOR_COLS,
    major_rows: int = BLUEPRINT_MAJOR_ROWS,
    subdivisions: int = BLUEPRINT_SUBDIVISIONS,
    major_step: float = BLUEPRINT_MAJOR_STEP,
    grid_color: str = BLUEPRINT_GRID_COLOR,
    border_color: str = BLUEPRINT_BORDER_COLOR,
    border_stroke_width: float = BLUEPRINT_BORDER_STROKE_WIDTH,
    border_stroke_opacity: float = BLUEPRINT_BORDER_STROKE_OPACITY,
    major_stroke_width: float = BLUEPRINT_MAJOR_STROKE_WIDTH,
    major_stroke_opacity: float = BLUEPRINT_MAJOR_STROKE_OPACITY,
    minor_stroke_width: float = BLUEPRINT_MINOR_STROKE_WIDTH,
    minor_stroke_opacity: float = BLUEPRINT_MINOR_STROKE_OPACITY,
) -> VGroup:
    """Create a two-level blueprint grid (minor + major) with a YouTube 5% border.

    Returns VGroup(minor_lines, major_lines, border).
    """
    minor_step = major_step / subdivisions
    inner_width = major_cols * major_step
    inner_height = major_rows * major_step
    half_w = inner_width / 2
    half_h = inner_height / 2

    minor_lines = VGroup()
    major_lines = VGroup()

    total_cols = major_cols * subdivisions
    for col in range(1, total_cols):
        x = -half_w + col * minor_step
        is_major = (col % subdivisions == 0)
        line = Line(
            start=[x, -half_h, 0],
            end=[x, half_h, 0],
            color=grid_color,
            stroke_width=major_stroke_width if is_major else minor_stroke_width,
            stroke_opacity=major_stroke_opacity if is_major else minor_stroke_opacity,
        )
        (major_lines if is_major else minor_lines).add(line)

    total_rows = major_rows * subdivisions
    for row in range(1, total_rows):
        y = -half_h + row * minor_step
        is_major = (row % subdivisions == 0)
        line = Line(
            start=[-half_w, y, 0],
            end=[half_w, y, 0],
            color=grid_color,
            stroke_width=major_stroke_width if is_major else minor_stroke_width,
            stroke_opacity=major_stroke_opacity if is_major else minor_stroke_opacity,
        )
        (major_lines if is_major else minor_lines).add(line)

    border = Rectangle(
        width=inner_width,
        height=inner_height,
        color=border_color,
        stroke_width=border_stroke_width,
        stroke_opacity=border_stroke_opacity,
    )
    border.move_to(ORIGIN)

    return VGroup(minor_lines, major_lines, border)


def setup_blueprint_scene(scene: Scene) -> tuple[ImageMobject, VGroup]:
    """Apply the architectural blueprint background, grid, and border from frame 0."""
    scene.camera.background_color = BLUEPRINT_BG_EDGE_HEX
    background = make_blueprint_background()
    grid = make_blueprint_grid()
    scene.add(background, grid)
    return background, grid


__all__ = [
    "BLUEPRINT_BG_CENTER",
    "BLUEPRINT_BG_EDGE",
    "BLUEPRINT_BG_EDGE_HEX",
    "BLUEPRINT_BORDER_COLOR",
    "BLUEPRINT_BORDER_STROKE_OPACITY",
    "BLUEPRINT_BORDER_STROKE_WIDTH",
    "BLUEPRINT_GRID_COLOR",
    "BLUEPRINT_INNER_HEIGHT",
    "BLUEPRINT_INNER_WIDTH",
    "BLUEPRINT_MAJOR_COLS",
    "BLUEPRINT_MAJOR_ROWS",
    "BLUEPRINT_MAJOR_STEP",
    "BLUEPRINT_MAJOR_STROKE_OPACITY",
    "BLUEPRINT_MAJOR_STROKE_WIDTH",
    "BLUEPRINT_MINOR_STEP",
    "BLUEPRINT_MINOR_STROKE_OPACITY",
    "BLUEPRINT_MINOR_STROKE_WIDTH",
    "BLUEPRINT_SUBDIVISIONS",
    "make_blueprint_background",
    "make_blueprint_grid",
    "setup_blueprint_scene",
]
