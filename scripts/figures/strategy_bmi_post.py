"""Figures of the post on AI business models (pages/blog/posts/2026/05), in the book style.

Same standard as ``strategy_kernel_post.py``: ``umeme.style.diagrams`` (millimetres, Jost headings, Libre
Franklin labels, blue for the subject, orange for what to notice, slate for the rest, pale tints for areas), a
canvas 92 mm wide so that the type stays legible at the width of a phone, and a white card so that each figure
reads in the dark theme. Run with the umeme environment::

    ../umeme/.venv/bin/python scripts/figures/strategy_bmi_post.py
"""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib as mpl
from matplotlib.patches import Circle, FancyArrowPatch

sys.path.insert(0, str(Path(__file__).resolve().parent))

from strategy_kernel_post import SMALL, W, arrow, canvas, card, wrap  # noqa: E402
from umeme.style.diagrams import HEADING, MEDIUM, TEXT, _glyph, _text  # noqa: E402
from umeme.style.tokens import (  # noqa: E402
    INFO,
    INFO_TINT,
    LABEL,
    NETWORK,
    PV,
    REFERENCE,
    SLATE_50,
    SLATE_300,
    STROKE,
    WARNING_TINT,
    ink,
)

OUT = Path(__file__).resolve().parents[2] / "pages" / "blog" / "posts" / "2026" / "05"


def framework():
    """Three stages in order, results feeding back to the data, and value realisation through all of them."""
    height = 109.0
    fig, ax = canvas(height)
    stages = [
        ("database", "Data foundation", "Proprietary data as a cornered resource"),
        ("graph-up-arrow", "Value-centric data exploitation", "Insights anchored to business goals"),
        ("people", "Strategic AI co-innovation", "Redesigning the business model"),
    ]
    cw, h, gap, top = 80.0, 15.0, 5.5, height
    ys = [top - (i + 1) * h - i * gap for i in range(3)]
    for i, ((glyph, name, note), y) in enumerate(zip(stages, ys, strict=True)):
        card(ax, 0, y, cw, h, INFO_TINT)
        ax.add_patch(Circle((6.0, y + h / 2), 3.4, facecolor=INFO, edgecolor="none", zorder=3))
        _text(ax, (6.0, y + h / 2), str(i + 1), HEADING, LABEL, "white", ha="center", va="center", zorder=4)
        _glyph(ax, (cw - 7.0, y + h / 2), glyph, 14, INFO)
        _text(ax, (12.5, y + h - 5.0), name, HEADING, SMALL + 0.6, ink(INFO), va="center")
        _text(ax, (12.5, y + 4.6), note, TEXT, SMALL - 0.2, NETWORK, va="center")
        if i < 2:
            arrow(ax, (cw / 2, y - 0.6), (cw / 2, ys[i + 1] + h + 0.6), INFO)
    # Feedback from the third stage to the first, along the right edge.
    xf = cw + 4.0
    ax.add_patch(
        FancyArrowPatch(
            (cw + 0.6, ys[2] + h / 2),
            (xf, ys[2] + h / 2),
            arrowstyle="-",
            mutation_scale=7,
            linewidth=STROKE,
            color=PV,
            linestyle=(0, (3, 2)),
            zorder=3,
            shrinkA=0,
            shrinkB=0,
        )
    )
    ax.add_patch(
        FancyArrowPatch(
            (xf, ys[2] + h / 2),
            (xf, ys[0] + h / 2),
            arrowstyle="-",
            mutation_scale=7,
            linewidth=STROKE,
            color=PV,
            linestyle=(0, (3, 2)),
            zorder=3,
            shrinkA=0,
            shrinkB=0,
        )
    )
    arrow(ax, (xf, ys[0] + h / 2), (cw + 0.6, ys[0] + h / 2), PV, dash=(0, (3, 2)))
    _text(
        ax,
        (W - 1.0, ys[1] + h / 2),
        "Results feed back to the data",
        TEXT,
        SMALL - 0.6,
        ink(PV),
        ha="center",
        va="center",
        rotation=90,
    )
    # Value realisation: present in every stage, three components.
    y0 = 0.0
    ph = ys[2] - gap - 1.0
    card(ax, 0, y0, W, ph, WARNING_TINT)
    _text(ax, (4.0, ph - 5.0), "Value realisation, in every stage", HEADING, SMALL + 0.8, ink(PV), va="center")
    comps = [
        ("gem", "Value architecture", "Who is it for, and what does it solve?"),
        ("cash-coin", "Monetisation", "How is value captured, and when is that decided?"),
        ("clipboard-check", "Valuation", "Are outcomes tracked, or only activity?"),
    ]
    colw = (W - 8.0) / 3.0
    for k, (glyph, name, question) in enumerate(comps):
        x = 4.0 + k * colw
        _glyph(ax, (x + 2.8, ph - 14.0), glyph, 13, PV)
        _text(ax, (x, ph - 19.5), name.replace(" ", "\n"), HEADING, SMALL, NETWORK, va="top", linespacing=1.15)
        _text(ax, (x, ph - 31.0), wrap(question, 17), TEXT, SMALL - 0.4, NETWORK, va="top", linespacing=1.25)
    fig.savefig(OUT / "bmi-framework.svg", pad_inches=0.0)


def augmentation():
    """Task augmentation and autonomous systems: what changes, the business model and the competitive position."""
    height = 108.0
    fig, ax = canvas(height)
    cards = [
        (
            "layers",
            "Task augmentation",
            NETWORK,
            SLATE_50,
            SLATE_300,
            [
                ("What changes", "Speed and accuracy of existing tasks"),
                ("Business model", "Same structure, a lower cost"),
                ("Position", "Efficiency gains that rivals can copy"),
            ],
            "Examples: faster contract drafting, better demand forecasts",
        ),
        (
            "cpu",
            "Autonomous systems",
            INFO,
            INFO_TINT,
            "none",
            [
                ("What changes", "A whole process replaced by an AI-native one"),
                ("Business model", "New cost structure and revenue model"),
                ("Position", "A structural advantage that is hard to copy"),
            ],
            "Example: Klarna's assistant handled two-thirds of chats in its first month",
        ),
    ]
    ch, gap = 50.0, 8.0
    for i, (glyph, name, colour, face, edge, rows, example) in enumerate(cards):
        y = height - (i + 1) * ch - i * gap
        card(ax, 0, y, W, ch, face, edge)
        _glyph(ax, (6.0, y + ch - 6.0), glyph, 14, colour)
        _text(ax, (12.5, y + ch - 6.0), name, HEADING, LABEL, ink(colour), va="center")
        for k, (label, text) in enumerate(rows):
            yy = y + ch - 15.5 - k * 9.6
            _text(ax, (4.0, yy), label, MEDIUM, SMALL - 0.2, ink(colour), va="center")
            _text(ax, (30.0, yy), wrap(text, 42), TEXT, SMALL - 0.2, NETWORK, va="center", linespacing=1.2)
        ax.plot([4.0, W - 4.0], [y + 10.2, y + 10.2], color=SLATE_300, linewidth=STROKE * 0.5, zorder=2)
        _text(ax, (4.0, y + 5.2), wrap(example, 66), TEXT, SMALL - 0.5, REFERENCE, va="center", linespacing=1.2)
    _text(ax, (W / 2, height - ch - gap / 2), "versus", TEXT, SMALL - 0.4, REFERENCE, ha="center", va="center")
    fig.savefig(OUT / "augmentation-autonomous.svg", pad_inches=0.0)


def capabilities():
    """The three capabilities on which the stages rest."""
    height = 68.0
    fig, ax = canvas(height)
    rows = [
        ("cpu", "Technological", "Data infrastructure, AI and ML platforms, cloud computing, analytics tools"),
        ("people", "Organisational", "A data-driven culture, skilled AI teams, cross-functional alignment, governance"),
        ("compass", "Leadership", "Planned shifts of decision authority to algorithms, risk appetite, AI literacy"),
    ]
    rh, gap = 20.0, 4.0
    for i, (glyph, name, items) in enumerate(rows):
        y = height - (i + 1) * rh - i * gap
        card(ax, 0, y, W, rh, SLATE_50, SLATE_300)
        _glyph(ax, (6.5, y + rh / 2), glyph, 15, NETWORK)
        _text(ax, (14.0, y + rh / 2), name, HEADING, SMALL + 0.6, NETWORK, va="center")
        _text(ax, (38.0, y + rh / 2), wrap(items, 38), TEXT, SMALL - 0.3, NETWORK, va="center", linespacing=1.25)
    fig.savefig(OUT / "capabilities.svg", pad_inches=0.0)


if __name__ == "__main__":
    mpl.rcParams["svg.fonttype"] = "path"
    framework()
    augmentation()
    capabilities()
