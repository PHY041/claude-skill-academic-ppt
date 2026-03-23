"""
BaseTemplate ABC and shared academic styling for presentation generation.

All scene templates (defense, conference, seminar) implement this interface.
Community templates can extend BaseTemplate to add new scene types.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN


# ── Academic Color Palette (colorblind-friendly) ──────────────────────

COLORS = {
    "text_primary": RGBColor(0x1A, 0x1A, 0x2E),      # Near-black
    "text_secondary": RGBColor(0x4A, 0x4A, 0x5A),     # Dark gray
    "accent": RGBColor(0x1E, 0x3A, 0x5F),             # Deep navy
    "highlight": RGBColor(0xC0, 0x39, 0x2B),           # Academic red
    "background": RGBColor(0xFF, 0xFF, 0xFF),           # White
    "chart_1": RGBColor(0x1E, 0x3A, 0x5F),             # Navy
    "chart_2": RGBColor(0xC0, 0x39, 0x2B),             # Red
    "chart_3": RGBColor(0x27, 0xAE, 0x60),             # Green
    "chart_4": RGBColor(0xF3, 0x9C, 0x12),             # Amber
    "chart_5": RGBColor(0x8E, 0x44, 0xAD),             # Purple
}

# Colorblind-safe hex values for Matplotlib/Seaborn
CHART_PALETTE_HEX = ["#1E3A5F", "#C0392B", "#27AE60", "#F39C12", "#8E44AD"]


# ── Typography ────────────────────────────────────────────────────────

FONT_FAMILY = "Arial"  # Universally available; Inter preferred if installed

FONT_SIZES = {
    "title_slide_title": Pt(36),
    "title_slide_subtitle": Pt(18),
    "slide_title": Pt(28),
    "body": Pt(18),
    "body_small": Pt(14),
    "caption": Pt(12),
    "speaker_notes": Pt(12),
    "slide_number": Pt(10),
}


# ── Layout Constants ──────────────────────────────────────────────────

SLIDE_WIDTH = Inches(13.333)   # 16:9 widescreen
SLIDE_HEIGHT = Inches(7.5)

MARGINS = {
    "left": Inches(0.8),
    "right": Inches(0.8),
    "top": Inches(0.6),
    "bottom": Inches(0.5),
}

CONTENT_AREA = {
    "left": MARGINS["left"],
    "top": Inches(1.4),  # Below title
    "width": SLIDE_WIDTH - MARGINS["left"] - MARGINS["right"],
    "height": SLIDE_HEIGHT - Inches(1.4) - MARGINS["bottom"],
}

FIGURE_AREA = {
    "left": Inches(1.5),
    "top": Inches(1.6),
    "max_width": Inches(10),
    "max_height": Inches(5.2),
}


# ── Slide Structure Definitions ───────────────────────────────────────

@dataclass
class SlideSpec:
    """Specification for a single slide in the deck."""
    slot: str              # e.g., "title", "motivation", "method_1", "results_1"
    title_hint: str        # Hint for action title generation (e.g., "State the core problem")
    content_type: str      # "text", "figure", "table", "code", "split" (text+figure)
    figure_type: str = ""  # "chart", "diagram", "code_snippet", "" (none)
    notes_hint: str = ""   # Hint for speaker notes


@dataclass
class SlideBudget:
    """Slide allocation by section."""
    total: int
    title: int = 1
    motivation: int = 1
    background: int = 0
    method: int = 2
    experiments: int = 1
    results: int = 2
    analysis: int = 0
    conclusion: int = 1
    qa: int = 1
    extra: int = 0  # Overflow / flexible


# ── BaseTemplate ABC ─────────────────────────────────────────────────

class BaseTemplate(ABC):
    """
    Abstract base class for academic presentation templates.

    Community templates should subclass this and implement all abstract methods.
    Drop new templates into templates/ and register in SKILL.md's TEMPLATES dict.
    """

    @abstractmethod
    def get_name(self) -> str:
        """Human-readable template name, e.g., 'Thesis Defense'."""
        ...

    @abstractmethod
    def get_slide_budget(self, time_minutes: int) -> SlideBudget:
        """
        Return slide allocation for the given time budget.
        Should snap to the nearest supported bracket if exact match not found.
        """
        ...

    @abstractmethod
    def get_structure(self) -> list[SlideSpec]:
        """
        Return ordered list of SlideSpecs defining the deck structure.
        This is the skeleton — content generation fills in the actual text.
        """
        ...

    def get_style(self) -> dict:
        """
        Return style configuration. Override for custom styling.
        Default returns the standard academic style.
        """
        return {
            "font_family": FONT_FAMILY,
            "font_sizes": FONT_SIZES,
            "colors": COLORS,
            "chart_palette": CHART_PALETTE_HEX,
            "slide_width": SLIDE_WIDTH,
            "slide_height": SLIDE_HEIGHT,
            "margins": MARGINS,
            "content_area": CONTENT_AREA,
            "figure_area": FIGURE_AREA,
        }

    def get_design_rules(self) -> list[str]:
        """
        Slide design rules enforced during generation.
        Override to add scene-specific rules.
        """
        return [
            "Action titles: complete sentences stating the takeaway, NOT topic labels",
            "One exhibit per results slide — figure/table with key findings annotated",
            "Ghost deck test: reading titles in sequence tells the entire narrative",
            "White background, single sans-serif font, max 3 colors",
            "Citations on borrowed figures; References slide at the end",
            "Conclusions slide stays visible during Q&A (never 'Thank You' or blank)",
            "No decorative icons, no gradient backgrounds, no clip art",
        ]

    def snap_time(self, time_minutes: int, brackets: list[int]) -> int:
        """Snap time to nearest supported bracket."""
        return min(brackets, key=lambda x: abs(x - time_minutes))


# ── Helper: Bounding Box Overlap ──────────────────────────────────────

def boxes_overlap(shape1, shape2) -> bool:
    """Check if two python-pptx shapes overlap."""
    l1, t1 = shape1.left, shape1.top
    r1, b1 = l1 + shape1.width, t1 + shape1.height
    l2, t2 = shape2.left, shape2.top
    r2, b2 = l2 + shape2.width, t2 + shape2.height
    return not (r1 <= l2 or r2 <= l1 or b1 <= t2 or b2 <= t1)
