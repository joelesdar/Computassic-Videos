"""Global constants for 16:9 Computassic-Videos animations (3Blue1Brown inspired)."""

# ---------------------------------------------------------------------------
# Canvas / Layout (16:9)
# ---------------------------------------------------------------------------
ASPECT_RATIO = 16 / 9
FRAME_HEIGHT = 8.0
FRAME_WIDTH = FRAME_HEIGHT * ASPECT_RATIO  # 14.2222...

PIXEL_WIDTH_PROD = 1920
PIXEL_HEIGHT_PROD = 1080
FPS_PROD = 60

PIXEL_WIDTH_MEDIUM = 1280
PIXEL_HEIGHT_MEDIUM = 720
FPS_MEDIUM = 30

PIXEL_WIDTH_PREVIEW = 854
PIXEL_HEIGHT_PREVIEW = 480
FPS_PREVIEW = 15

SAFE_MARGIN_X = 0.7
SAFE_MARGIN_Y = 0.6
CONTENT_MAX_WIDTH = FRAME_WIDTH - 2 * SAFE_MARGIN_X   # ~12.82
CONTENT_MAX_HEIGHT = FRAME_HEIGHT - 2 * SAFE_MARGIN_Y  # ~6.80

# ---------------------------------------------------------------------------
# Typography (provided by fonts-cmu on Linux/WSL2)
# ---------------------------------------------------------------------------
MAIN_FONT = "CMU Serif"
CODE_FONT = "CMU Typewriter Text"

TITLE_FONT_SIZE = 44
SUBTITLE_FONT_SIZE = 30
BODY_FONT_SIZE = 24
CAPTION_FONT_SIZE = 18
CODE_FONT_SIZE = 18

# ---------------------------------------------------------------------------
# Base Palette (3Blue1Brown / Manim)
# ---------------------------------------------------------------------------
BG_COLOR = "#000000"         # Pure black background
TEXT_PRIMARY = "#FFFFFF"     # Primary text
TEXT_MUTED = "#BBBBBB"       # Secondary / dimmed text (GREY_B)
CODE_BG_COLOR = "#1C1C1C"    # Code windows / subtle cards
BORDER_COLOR = "#444444"     # Borders / subtle guides (GREY_D)

# Semantic accents (Manim _C series)
BLUE_PRIMARY = "#58C4DD"     # BLUE_C: protagonist / main concept
TEAL_SUPPORT = "#5CD0B3"     # TEAL_C: variables / geometric support
GREEN_OK = "#83C167"         # GREEN_C: correct result / confirmation / theorem
GOLD_ACCENT = "#F0AC5F"      # GOLD_C: warm emphasis / second concept
YELLOW_FOCUS = "#FFFF00"     # YELLOW_C: spotlight / Indicate / focus
RED_ALERT = "#FC6255"        # RED_C: error / counterexample / constraint
PURPLE_ABSTRACT = "#9A72AC"  # PURPLE_C: third concept / abstraction / transforms

# Convenience aliases matching common Manim names
ACCENT_BLUE = BLUE_PRIMARY
ACCENT_TEAL = TEAL_SUPPORT
ACCENT_GREEN = GREEN_OK
ACCENT_GOLD = GOLD_ACCENT
ACCENT_YELLOW = YELLOW_FOCUS
ACCENT_RED = RED_ALERT
ACCENT_PURPLE = PURPLE_ABSTRACT

# ---------------------------------------------------------------------------
# Default animation timings (seconds)
# ---------------------------------------------------------------------------
TIME_FAST = 0.45
TIME_NORMAL = 0.9
TIME_SLOW = 1.5
TIME_CAMERA = 1.4
WAIT_SHORT = 0.6
WAIT_MEDIUM = 1.2
WAIT_LONG = 2.0
