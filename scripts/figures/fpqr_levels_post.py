"""Figures of the post "Learning the Quantile Levels with FPQR" (pages/blog/posts/2026/12).

Same standard as ``strategy_kernel_post.py``: ``umeme.style.diagrams`` (millimetres, Jost headings,
Libre Franklin labels, blue for the subject, orange for what to notice, slate for the rest,
pale tints for areas), a canvas 92 mm wide so that the type stays legible at the width of a phone,
and a white card so that each figure reads in the dark theme.
Run with the umeme environment::

    ../umeme/.venv/bin/python scripts/figures/fpqr_levels_post.py
"""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib as mpl

sys.path.insert(0, str(Path(__file__).resolve().parent))

from strategy_kernel_post import SMALL, W, arrow, canvas, card  # noqa: E402
from umeme.style.diagrams import HEADING, _text  # noqa: E402
from umeme.style.tokens import (  # noqa: E402
    INFO,
    INFO_TINT,
    NETWORK,
    PV,
    REFERENCE,
    SLATE_50,
    SLATE_300,
    WARNING_TINT,
    ink,
)

OUT = Path(__file__).resolve().parents[2] / "pages" / "blog" / "posts" / "2026" / "12"
COLUMN = 42.0  # width of each of the two columns
RIGHT = W - COLUMN  # left edge of the right column


def node(ax, left, bottom, width, height, text, face, edge, colour, size=SMALL + 1.8):
    """A labelled card centred on its own text."""
    card(ax, left, bottom, width, height, face, edge)
    _text(
        ax,
        (left + width / 2, bottom + height / 2),
        text,
        HEADING,
        size,
        colour,
        ha="center",
        va="center",
        linespacing=1.15,
    )


def caption_math(ax, xy, tex, colour=REFERENCE, size=SMALL + 4.0, ha="center"):
    """A mathematical label, in the type of the figure."""
    ax.text(xy[0], xy[1], tex, color=colour, fontsize=size, ha=ha, va="center", zorder=5)


def math_node(ax, left, bottom, width, height, tex, face, edge, colour, size=SMALL + 5.0):
    """A card whose label is a mathematical expression."""
    card(ax, left, bottom, width, height, face, edge)
    caption_math(ax, (left + width / 2, bottom + height / 2), tex, colour, size)


def quantile_regression():
    """Quantile regression: the levels are fixed inputs of the value network."""
    height = 50.0
    fig, ax = canvas(height)
    math_node(ax, 0, 0, COLUMN, 9.0, r"$\phi(h_g)$", SLATE_50, SLATE_300, ink(NETWORK))
    math_node(ax, 0, 19.0, COLUMN, 11.0, r"$\mathrm{QVN}$", INFO_TINT, INFO, ink(INFO))
    arrow(ax, (COLUMN / 2, 9.6), (COLUMN / 2, 18.4), NETWORK)
    arrow(ax, (COLUMN / 2, 30.6), (COLUMN / 2, 39.0), NETWORK)
    caption_math(ax, (COLUMN / 2, 44.0), r"$Q_\theta(\tau)$", ink(NETWORK), SMALL + 7.0)
    caption_math(ax, (RIGHT + COLUMN / 2, 24.5), r"$\tau$", ink(NETWORK), SMALL + 9.0)
    arrow(ax, (RIGHT - 1.0, 24.5), (COLUMN + 0.6, 24.5), NETWORK)
    fig.savefig(OUT / "fpqr-qr.svg", pad_inches=0.0)


def fpqr():
    """FPQR: a fraction proposal network reads the same hidden state and supplies the levels."""
    height = 50.0
    fig, ax = canvas(height)
    mid = W / 2
    math_node(ax, mid - 13.0, 0, 26.0, 9.0, r"$\phi(h_g)$", SLATE_50, SLATE_300, ink(NETWORK))
    math_node(ax, 0, 19.0, COLUMN, 11.0, r"$\mathrm{QVN}$", INFO_TINT, INFO, ink(INFO))
    math_node(ax, RIGHT, 19.0, COLUMN, 11.0, r"$\mathrm{FPN}$", WARNING_TINT, PV, ink(PV))
    for x in (COLUMN / 2, RIGHT + COLUMN / 2):
        ax.plot([x, x], [4.5, 13.0], color=ink(NETWORK), lw=0.9, zorder=2)
        arrow(ax, (x, 12.6), (x, 18.4), NETWORK)
    ax.plot([COLUMN / 2, mid - 13.6], [4.5, 4.5], color=ink(NETWORK), lw=0.9, zorder=2)
    ax.plot([mid + 13.6, RIGHT + COLUMN / 2], [4.5, 4.5], color=ink(NETWORK), lw=0.9, zorder=2)
    arrow(ax, (RIGHT - 0.6, 24.5), (COLUMN + 0.6, 24.5), PV)
    caption_math(ax, (mid, 30.0), r"$\hat{\tau}_\theta$", ink(PV), SMALL + 7.0)
    arrow(ax, (COLUMN / 2, 30.6), (COLUMN / 2, 39.0), NETWORK)
    caption_math(ax, (COLUMN / 2, 44.0), r"$Q_\theta(\hat{\tau}_\theta)$", ink(NETWORK), SMALL + 7.0)
    fig.savefig(OUT / "fpqr-fpqr.svg", pad_inches=0.0)


if __name__ == "__main__":
    mpl.rcParams["svg.fonttype"] = "path"
    mpl.rcParams["mathtext.fontset"] = "cm"
    quantile_regression()
    fpqr()
