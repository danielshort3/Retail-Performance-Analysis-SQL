"""Visualization helpers for consistent styling across charts."""

from __future__ import annotations

from typing import Optional

import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.legend import Legend
from matplotlib.ticker import FuncFormatter


# Palette inspired by danielshort.me
SITE_BG = "#0D1117"
SURFACE_COLOR = "#161B22"
SURFACE_ACCENT = "#1B2430"
PRIMARY_COLOR = "#2396AD"
SECONDARY_COLOR = "#38B37E"
ACCENT_COLOR = "#E0A328"
TEXT_COLOR = "#F1F4F8"
TEXT_MUTED = "#BFC8D3"
BORDER_COLOR = "#21262D"
GRID_COLOR = "#2E3640"


def configure_matplotlib() -> str:
    """Apply the house style to global Matplotlib settings."""
    available_fonts = {f.name for f in font_manager.fontManager.ttflist}
    font_family = "Inter" if "Inter" in available_fonts else "DejaVu Sans"

    plt.rcParams.update(
        {
            "font.family": font_family,
            "axes.titlesize": 16,
            "axes.labelsize": 13,
            "axes.titleweight": "semibold",
            "figure.titlesize": 18,
            "text.color": TEXT_COLOR,
            "axes.labelcolor": TEXT_COLOR,
            "xtick.color": TEXT_MUTED,
            "ytick.color": TEXT_MUTED,
            "figure.facecolor": SITE_BG,
            "axes.facecolor": SURFACE_COLOR,
            "axes.edgecolor": BORDER_COLOR,
            "axes.grid": False,
            "grid.color": GRID_COLOR,
            "grid.alpha": 0.5,
            "axes.axisbelow": True,
            "savefig.facecolor": SITE_BG,
            "savefig.edgecolor": SITE_BG,
        }
    )
    plt.rcParams["axes.spines.top"] = False
    plt.rcParams["axes.spines.right"] = False
    return font_family


def apply_axes_theme(ax) -> None:
    """Apply consistent axis styling."""
    ax.set_facecolor(SURFACE_COLOR)
    ax.set_axisbelow(True)
    for spine in ("bottom", "left"):
        ax.spines[spine].set_color(BORDER_COLOR)
    ax.tick_params(axis="both", colors=TEXT_MUTED)


def style_legend(legend: Optional[Legend]) -> Optional[Legend]:
    """Style a legend frame to match the dark UI."""
    if legend is None:
        return None
    frame = legend.get_frame()
    frame.set_facecolor(SURFACE_ACCENT)
    frame.set_edgecolor(BORDER_COLOR)
    frame.set_alpha(0.92)
    for text in legend.get_texts():
        text.set_color(TEXT_COLOR)
    return legend


def currency_formatter(decimals: int = 0) -> FuncFormatter:
    """Format tick labels as currency with the requested precision."""
    factor = 10**decimals

    def _formatter(value: float, _: object) -> str:
        rounded = round(value * factor) / factor
        return f"${rounded:,.{decimals}f}"

    return FuncFormatter(_formatter)


def integer_formatter() -> FuncFormatter:
    """Format tick labels as grouped integers."""

    def _formatter(value: float, _: object) -> str:
        return f"{int(value):,}"

    return FuncFormatter(_formatter)


def percent_formatter(decimals: int = 1) -> FuncFormatter:
    """Format tick labels as percentages."""

    def _formatter(value: float, _: object) -> str:
        return f"{value:.{decimals}f}%"

    return FuncFormatter(_formatter)


def decimal_formatter(decimals: int = 1) -> FuncFormatter:
    """Format tick labels as decimal numbers with grouping."""

    def _formatter(value: float, _: object) -> str:
        return f"{value:,.{decimals}f}"

    return FuncFormatter(_formatter)
