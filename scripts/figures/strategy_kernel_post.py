"""Figures of the post "The Strategic Kernel and the AI Strategy Gap" (pages/blog/posts/2026/03), in the book style.

Standard: ``umeme.style.diagrams`` (millimetres, Jost headings, Libre Franklin labels, blue for the subject, orange
for what to notice, slate for the rest, pale tints for areas). The canvas is 92 mm wide so that the type stays
legible at the width of a phone (the post shows each figure at 90 per cent of the column), and each figure sits on
a white card so that it reads in the dark theme. Run with the umeme environment::

    ../umeme/.venv/bin/python scripts/figures/strategy_kernel_post.py
"""

from __future__ import annotations

import textwrap
from pathlib import Path

import matplotlib as mpl
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from umeme.style.diagrams import HEADING, MEDIUM, TEXT, _canvas, _glyph, _text
from umeme.style.tokens import (
    INFO,
    INFO_TINT,
    LABEL,
    NETWORK,
    NOTE,
    PV,
    REFERENCE,
    SLATE_50,
    SLATE_300,
    STROKE,
    WARNING_TINT,
    ink,
)

OUT = Path(__file__).resolve().parents[2] / "pages" / "blog" / "posts" / "2026" / "03"
W = 92.0  # content width in millimetres; the card adds a margin of PAD on each side
PAD = 4.0
SMALL = NOTE + 0.6  # smallest type of the figures (pt)


def canvas(height):
    """A white card of ``W`` by ``height`` millimetres, with data coordinates starting at the content corner."""
    fig, ax = _canvas(height + 2 * PAD, W + 2 * PAD)
    ax.set_xlim(-PAD, W + PAD)
    ax.set_ylim(-PAD, height + PAD)
    ax.add_patch(
        FancyBboxPatch(
            (-PAD, -PAD),
            W + 2 * PAD,
            height + 2 * PAD,
            boxstyle="round,pad=0,rounding_size=2.0",
            facecolor="white",
            edgecolor=SLATE_300,
            linewidth=STROKE * 0.5,
            zorder=0,
        )
    )
    return fig, ax


def card(ax, left, bottom, width, height, face, edge="none", dash=None, z=1):
    """Draw a rounded card."""
    ax.add_patch(
        FancyBboxPatch(
            (left, bottom),
            width,
            height,
            boxstyle="round,pad=0,rounding_size=1.4",
            facecolor=face,
            edgecolor=edge,
            linewidth=STROKE * 0.6,
            linestyle=dash or "-",
            zorder=z,
        )
    )


def wrap(text, width):
    """Wrap ``text`` to ``width`` characters."""
    return "\n".join(textwrap.wrap(text, width))


def arrow(ax, start, end, colour=NETWORK, dash=None):
    """Draw an arrow."""
    ax.add_patch(
        FancyArrowPatch(
            start,
            end,
            arrowstyle="-|>",
            mutation_scale=7,
            linewidth=STROKE * 1.0,
            color=colour,
            linestyle=dash or "-",
            shrinkA=0,
            shrinkB=0,
            zorder=3,
        )
    )


def kernel():
    """Rumelt's kernel: three linked elements, with the crux found within the diagnosis and shaping the rest."""
    height = 84.0
    fig, ax = canvas(height)
    cx, cw = 30.0, 62.0  # the cards of the kernel
    rows = [
        ("search", "Diagnosis", "Where are we now?", "Name the real obstacle honestly"),
        ("compass", "Guiding policy", "Where do we want to go?", "Decide what we will and will not do"),
        ("diagram-3", "Coherent actions", "How can we get there?", "Align money, people and time"),
    ]
    h, gap = 22.0, 8.0
    ys = [height - (i + 1) * h - i * gap for i in range(3)]
    for (glyph, name, question, note), y in zip(rows, ys, strict=True):
        card(ax, cx, y, cw, h, INFO_TINT)
        _glyph(ax, (cx + 6.5, y + h - 6.0), glyph, 14, INFO)
        _text(ax, (cx + 13.0, y + h - 6.0), name, HEADING, LABEL, ink(INFO), va="center")
        _text(ax, (cx + 4.0, y + 8.6), question, MEDIUM, SMALL, NETWORK, va="center")
        _text(ax, (cx + 4.0, y + 3.6), note, TEXT, SMALL - 0.3, REFERENCE, va="center")
    for upper, lower, label in ((ys[0], ys[1], "shapes"), (ys[1], ys[2], "drives")):
        arrow(ax, (cx + cw / 2, upper - 0.6), (cx + cw / 2, lower + h + 0.6))
        _text(ax, (cx + cw / 2 + 2.4, upper - gap / 2), label, TEXT, SMALL - 0.4, REFERENCE, va="center")
    # The crux: one obstacle, found within the diagnosis and the anchor of the other two elements.
    card(ax, 0, ys[2], 22.0, height - ys[2], WARNING_TINT)
    _glyph(ax, (11.0, height - 10.0), "bullseye", 16, PV)
    _text(ax, (11.0, height - 19.0), "The crux", HEADING, LABEL, ink(PV), ha="center", va="center")
    _text(
        ax,
        (11.0, height / 2 - 4.0),
        wrap("The most important challenge that can be solved", 14),
        TEXT,
        SMALL,
        NETWORK,
        ha="center",
        va="center",
        linespacing=1.3,
    )
    labels = ("found within", "built around", "built around")
    for y, label in zip(ys, labels, strict=True):
        arrow(ax, (22.6, y + h / 2), (cx - 0.6, y + h / 2), PV, dash=(0, (3, 2)))
        _text(
            ax,
            (26.3, y + h / 2 + 2.4),
            wrap(label, 7),
            TEXT,
            SMALL - 1.0,
            ink(PV),
            ha="center",
            va="bottom",
            linespacing=1.1,
        )
    fig.savefig(OUT / "crux_kernel.svg", pad_inches=0.0)


def start_points():
    """Two ways to start an AI strategy: from the capability, or from the customer need."""
    height = 114.0
    fig, ax = canvas(height)
    colw, xl, xr = 43.0, 0.0, 49.0
    _text(ax, (xl, height - 3.0), "Technology-driven", HEADING, LABEL + 0.5, ink(NETWORK), va="center")
    _text(ax, (xl, height - 8.4), "How most AI strategies are built", TEXT, SMALL - 0.4, REFERENCE, va="center")
    _text(ax, (xr, height - 3.0), "Market-driven", HEADING, LABEL + 0.5, ink(INFO), va="center")
    _text(ax, (xr, height - 8.4), "How they should be built", TEXT, SMALL - 0.4, REFERENCE, va="center")
    ax.plot([46.0, 46.0], [2.0, height - 2.0], color=SLATE_300, linewidth=STROKE * 0.6, zorder=1)
    h, gap, top = 17.0, 7.0, height - 14.0

    def step(x, i, glyph, name, face, edge, colour, dash=None):
        y = top - i * (h + gap) - h
        card(ax, x, y, colw, h, face, edge, dash)
        _glyph(ax, (x + 6.0, y + h / 2), glyph, 14, colour)
        _text(
            ax, (x + 12.0, y + h / 2), wrap(name, 17), HEADING, SMALL + 0.4, ink(colour), va="center", linespacing=1.2
        )
        return y

    left = [("cpu", "Available capability"), ("rocket-takeoff", "Pilots launched")]
    for i, (glyph, name) in enumerate(left):
        y = step(xl, i, glyph, name, SLATE_50, SLATE_300, NETWORK)
        arrow(ax, (xl + colw / 2, y - 0.6), (xl + colw / 2, y - gap + 0.6))
    y = step(xl, 2, "question-circle", "Business value?", WARNING_TINT, PV, PV, dash=(0, (3, 2)))
    _text(
        ax,
        (xl, y - 5.0),
        wrap("A business case is hoped for, not diagnosed", 30),
        TEXT,
        SMALL,
        ink(PV),
        va="center",
        linespacing=1.25,
    )
    right = [
        ("person-check", "Customer need identified"),
        ("signpost-split", "Guiding policy built around it"),
        ("cpu", "Technology chosen to fit"),
    ]
    for i, (glyph, name) in enumerate(right):
        y = step(xr, i, glyph, name, INFO_TINT, "none", INFO)
        arrow(ax, (xr + colw / 2, y - 0.6), (xr + colw / 2, y - gap + 0.6), INFO)
    y = step(xr, 3, "graph-up-arrow", "Business value", INFO_TINT, INFO, INFO)
    _text(
        ax,
        (xr, y - 5.0),
        wrap("The problem sets the technology, not the reverse", 30),
        TEXT,
        SMALL,
        ink(INFO),
        va="center",
        linespacing=1.25,
    )
    fig.savefig(OUT / "technology_vs_market.svg", pad_inches=0.0)


def layers():
    """The kernel, the roadmap layers and the questions in one stack."""
    height = 102.0
    fig, ax = canvas(height)
    _text(ax, (0, height - 2.0), "Rumelt's kernel", HEADING, LABEL, ink(NETWORK), va="center")
    _text(ax, (36.0, height - 2.0), "Roadmap layer and strategic focus", HEADING, LABEL, ink(NETWORK), va="center")
    rows = [
        (
            "Diagnosis",
            "Where are we now?",
            "Market layer",
            "Know-why",
            "graph-up",
            "Market trends, value gaps and the crux",
        ),
        (
            "Guiding policy",
            "Where do we want to go?",
            "Product layer",
            "Know-what",
            "box-seam",
            "Strategic intent, AI offerings and business alignment",
        ),
        (
            "Coherent actions",
            "How can we get there?",
            "Technology layer",
            "Know-how",
            "tools",
            "Skills, capabilities and execution",
        ),
    ]
    rh, rg, top = 20.0, 5.0, height - 8.0
    for i, (name, question, layer, know, glyph, focus) in enumerate(rows):
        y = top - i * (rh + rg) - rh
        _text(ax, (0, y + rh - 5.0), name, HEADING, SMALL + 0.4, NETWORK, va="center")
        _text(ax, (0, y + 6.0), wrap(question, 16), TEXT, SMALL - 0.3, REFERENCE, va="center", linespacing=1.2)
        arrow(ax, (27.5, y + rh / 2), (34.4, y + rh / 2))
        card(ax, 36.0, y, 56.0, rh, INFO_TINT)
        _glyph(ax, (42.0, y + rh - 5.5), glyph, 13, INFO)
        _text(ax, (48.0, y + rh - 5.5), f"{layer}, {know}", HEADING, SMALL + 0.4, ink(INFO), va="center")
        _text(ax, (39.5, y + 6.2), wrap(focus, 34), TEXT, SMALL - 0.3, NETWORK, va="center", linespacing=1.25)
    yb = 0.0
    card(ax, 0, yb, W, 18.0, WARNING_TINT)
    _glyph(ax, (6.0, yb + 12.0), "calendar-check", 13, PV)
    _text(ax, (12.0, yb + 12.0), "Know-when and know-how-well", HEADING, SMALL + 0.4, ink(PV), va="center")
    _text(
        ax,
        (3.5, yb + 5.2),
        wrap("Timelines, milestones, metrics and continuous review, shared by the three layers", 52),
        TEXT,
        SMALL - 0.3,
        NETWORK,
        va="center",
        linespacing=1.25,
    )
    fig.savefig(OUT / "kernel_strategy.svg", pad_inches=0.0)


if __name__ == "__main__":
    mpl.rcParams["svg.fonttype"] = "path"
    kernel()
    start_points()
    layers()
