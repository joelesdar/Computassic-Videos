"""Reusable helpers for Text, MathTex, Code windows, layout panels, and camera."""

from __future__ import annotations

import inspect
from typing import Any

from manim import (
    BLACK,
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Code,
    MathTex,
    Mobject,
    RoundedRectangle,
    Tex,
    Text,
    VGroup,
)

from core.constants import (
    BODY_FONT_SIZE,
    BORDER_COLOR,
    CODE_BG_COLOR,
    CODE_FONT,
    CODE_FONT_SIZE,
    CONTENT_MAX_WIDTH,
    MAIN_FONT,
    SUBTITLE_FONT_SIZE,
    TEXT_MUTED,
    TEXT_PRIMARY,
    TITLE_FONT_SIZE,
)


def make_text(
    text: str,
    font_size: int = BODY_FONT_SIZE,
    color: str = TEXT_PRIMARY,
    font: str = MAIN_FONT,
    use_latex: bool = False,
    **kwargs: Any,
) -> Mobject:
    """Create text using CMU Serif by default, or LaTeX (Tex) when use_latex=True."""
    if use_latex:
        return Tex(text, font_size=font_size, color=color, **kwargs)
    return Text(text, font=font, font_size=font_size, color=color, **kwargs)


def make_title(
    text: str,
    font_size: int = TITLE_FONT_SIZE,
    color: str = TEXT_PRIMARY,
    use_latex: bool = False,
    **kwargs: Any,
) -> Mobject:
    """Create a main episode/scene title."""
    return make_text(text, font_size=font_size, color=color, use_latex=use_latex, **kwargs)


def make_subtitle(
    text: str,
    font_size: int = SUBTITLE_FONT_SIZE,
    color: str = TEXT_MUTED,
    use_latex: bool = False,
    **kwargs: Any,
) -> Mobject:
    """Create a muted subtitle or section label."""
    return make_text(text, font_size=font_size, color=color, use_latex=use_latex, **kwargs)


def make_math(
    *tex_strings: str,
    font_size: int = 40,
    color: str = TEXT_PRIMARY,
    **kwargs: Any,
) -> MathTex:
    """Create a Computer Modern MathTex expression."""
    return MathTex(*tex_strings, font_size=font_size, color=color, **kwargs)


def make_code_text(
    text: str,
    font_size: int = CODE_FONT_SIZE,
    color: str = TEXT_PRIMARY,
    **kwargs: Any,
) -> Text:
    """Create inline monospaced text using CMU Typewriter Text."""
    return Text(text, font=CODE_FONT, font_size=font_size, color=color, **kwargs)


def create_code_window(
    code: str,
    language: str = "python",
    font_size: int = CODE_FONT_SIZE,
    line_numbers: bool = True,
    corner_radius: float = 0.14,
    buff: float = 0.35,
    **kwargs: Any,
) -> Mobject:
    """Create a styled Code mobject compatible with Manim 0.18, 0.19+, and 0.22+.

    Detects the installed `Code.__init__` signature so newer keyword names
    (`code_string`, `add_line_numbers`, `paragraph_config`, `background_config`)
    and older names (`code`, `insert_line_no`, `font`, `background_stroke_color`)
    both work seamlessly.
    """
    sig_params = set(inspect.signature(Code.__init__).parameters.keys())
    code_kwargs: dict[str, Any] = dict(kwargs)

    # Source text parameter
    if "code_string" in sig_params:
        code_kwargs.setdefault("code_string", code)
    else:
        code_kwargs.setdefault("code", code)

    code_kwargs.setdefault("language", language)

    # Line numbers parameter
    if "add_line_numbers" in sig_params:
        code_kwargs.setdefault("add_line_numbers", line_numbers)
    elif "insert_line_no" in sig_params:
        code_kwargs.setdefault("insert_line_no", line_numbers)

    # Modern Manim 0.19+ / 0.22+ API
    if "paragraph_config" in sig_params:
        paragraph_cfg = dict(code_kwargs.get("paragraph_config", {}))
        paragraph_cfg.setdefault("font", CODE_FONT)
        paragraph_cfg.setdefault("font_size", font_size)
        code_kwargs["paragraph_config"] = paragraph_cfg
    else:
        code_kwargs.setdefault("font", CODE_FONT)
        code_kwargs.setdefault("font_size", font_size)

    if "background_config" in sig_params:
        bg_cfg = dict(code_kwargs.get("background_config", {}))
        bg_cfg.setdefault("fill_color", CODE_BG_COLOR)
        bg_cfg.setdefault("fill_opacity", 1.0)
        bg_cfg.setdefault("stroke_color", BORDER_COLOR)
        bg_cfg.setdefault("stroke_width", 1.5)
        bg_cfg.setdefault("corner_radius", corner_radius)
        bg_cfg.setdefault("buff", buff)
        code_kwargs["background_config"] = bg_cfg
    else:
        code_kwargs.setdefault("background", "window")
        code_kwargs.setdefault("background_stroke_color", BORDER_COLOR)
        code_kwargs.setdefault("background_stroke_width", 1.5)
        code_kwargs.setdefault("corner_radius", corner_radius)
        code_kwargs.setdefault("margin", buff)
        code_kwargs.setdefault("style", "monokai")

    return Code(**code_kwargs)


def make_panel(
    content: Mobject,
    padding: float = 0.35,
    fill_color: str = CODE_BG_COLOR,
    fill_opacity: float = 0.92,
    stroke_color: str = BORDER_COLOR,
    stroke_width: float = 1.5,
    corner_radius: float = 0.16,
) -> VGroup:
    """Wrap any mobject inside a subtle rounded card/panel."""
    box = RoundedRectangle(
        width=content.width + 2 * padding,
        height=content.height + 2 * padding,
        corner_radius=corner_radius,
        fill_color=fill_color,
        fill_opacity=fill_opacity,
        stroke_color=stroke_color,
        stroke_width=stroke_width,
    )
    box.move_to(content.get_center())
    return VGroup(box, content)


def fit_width(mobject: Mobject, max_width: float = CONTENT_MAX_WIDTH) -> Mobject:
    """Scale down a mobject only if it exceeds max_width."""
    if mobject.width > max_width:
        mobject.scale_to_fit_width(max_width)
    return mobject


def arrange_side_by_side(
    left_obj: Mobject,
    right_obj: Mobject,
    buff: float = 0.8,
    max_width: float = CONTENT_MAX_WIDTH,
) -> VGroup:
    """Place two mobjects horizontally for 16:9 comparisons and fit within safe width."""
    group = VGroup(left_obj, right_obj).arrange(RIGHT, buff=buff)
    return fit_width(group, max_width=max_width)


def reset_camera(scene: Any, center: Any = None, width: float | None = None) -> None:
    """Helper for MovingCameraScene to jump cleanly to a framing."""
    frame = scene.camera.frame
    if width is not None:
        frame.set(width=width)
    if center is not None:
        frame.move_to(center)


def fade_all_except(mobjects: list[Mobject], keep: Mobject | list[Mobject], opacity: float = 0.25) -> None:
    """Set lower opacity on background mobjects immediately (for static setups)."""
    keep_list = keep if isinstance(keep, list) else [keep]
    for mob in mobjects:
        if mob not in keep_list:
            mob.set_opacity(opacity)


__all__ = [
    "BLACK",
    "DOWN",
    "LEFT",
    "RIGHT",
    "UP",
    "arrange_side_by_side",
    "create_code_window",
    "fade_all_except",
    "fit_width",
    "make_code_text",
    "make_math",
    "make_panel",
    "make_subtitle",
    "make_text",
    "make_title",
    "reset_camera",
]
