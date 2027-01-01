"""Figures of the post "From Framework to Practice: A Five-Step AI Roadmapping Process" (pages/blog/posts/2026/04).

Same standard as ``strategy_kernel_post.py``: ``umeme.style.diagrams`` (millimetres, Jost headings, Libre
Franklin labels, blue for the subject, orange for what to notice, slate for the rest, pale tints for areas), a
canvas 92 mm wide so that the type stays legible at the width of a phone, and a white card so that each figure
reads in the dark theme. The figures are illustrations, not data: they carry no invented ratings. Run with the
umeme environment::

    ../umeme/.venv/bin/python scripts/figures/strategy_roadmap_post.py
"""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib as mpl
from matplotlib.patches import Circle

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

OUT = Path(__file__).resolve().parents[2] / "pages" / "blog" / "posts" / "2026" / "04"


def process():
    """The five steps, the kernel element and planning layer of each, and the question it forces."""
    steps = [
        ("Find the crux", "Diagnosis, know-why", "What is the one obstacle that, if removed, changes everything?"),
        ("Build an honest starting point", "Diagnosis, know-why", "Where do we actually stand?"),
        (
            "Turn diagnosis into direction",
            "Guiding policy, know-what",
            "What do we say no to, and when do we revisit that decision?",
        ),
        ("Take coherent actions", "Coherent actions, know-how", "What specific question does each experiment answer?"),
        (
            "Build in how well from day one",
            "Know-when and know-how-well",
            "Are we tracking outcomes or counting activity?",
        ),
    ]
    h, gap = 24.0, 5.0
    height = len(steps) * h + (len(steps) - 1) * gap
    fig, ax = canvas(height)
    for i, (name, tag, question) in enumerate(steps):
        y = height - (i + 1) * h - i * gap
        card(ax, 0, y, W, h, INFO_TINT)
        ax.add_patch(Circle((7.0, y + h - 6.5), 3.4, facecolor=INFO, edgecolor="none", zorder=3))
        _text(ax, (7.0, y + h - 6.5), str(i + 1), HEADING, LABEL, "white", ha="center", va="center", zorder=4)
        _text(ax, (13.5, y + h - 6.5), name, HEADING, SMALL + 0.6, ink(INFO), va="center")
        _text(ax, (13.5, y + h - 11.4), tag, TEXT, SMALL - 0.6, REFERENCE, va="center")
        _text(ax, (4.0, y + 3.0), wrap(question, 56), MEDIUM, SMALL - 0.2, NETWORK, va="bottom", linespacing=1.2)
        if i < len(steps) - 1:
            arrow(ax, (W / 2, y - 0.6), (W / 2, y - gap + 0.6), INFO)
    fig.savefig(OUT / "roadmap-process.svg", pad_inches=0.0)


def crux():
    """Initiatives that scatter without a crux, and initiatives that converge on one (an illustration)."""
    height = 78.0
    fig, ax = canvas(height)
    pw = 44.0
    for x, title, sub in (
        (0.0, "Without a crux", "Pilots with no shared question"),
        (48.0, "With a crux", "Experiments aimed at one obstacle"),
    ):
        card(ax, x, 0, pw, height - 12.0, SLATE_50, SLATE_300)
        _text(ax, (x, height - 3.0), title, HEADING, LABEL, ink(NETWORK if x == 0 else PV), va="center")
        _text(ax, (x, height - 8.2), sub, TEXT, SMALL - 0.6, REFERENCE, va="center")
    # Without a crux: five pilots pointing in different directions.
    cx, cy = pw / 2, (height - 12.0) / 2
    ax.add_patch(Circle((cx, cy), 3.2, facecolor=NETWORK, edgecolor="none", zorder=3))
    for dx, dy, name, _ha in (
        (-12, 24, "HR AI", "center"),
        (15, 18, "Vision", "center"),
        (-15, -2, "Chatbot", "center"),
        (-11, -24, "Analytics", "center"),
        (15, -20, "Gen AI", "center"),
    ):
        tipx, tipy = cx + dx * 0.8, cy + dy * 0.8
        arrow(ax, (cx + dx * 0.25, cy + dy * 0.25), (tipx, tipy), NETWORK)
        _text(ax, (tipx, tipy + (3.4 if dy > 0 else -3.4)), name, TEXT, SMALL - 0.4, NETWORK, ha="center", va="center")
    # With a crux: four obstacles aimed at one.
    x0 = 48.0
    ax.add_patch(Circle((x0 + pw / 2, cy), 6.6, facecolor=WARNING_TINT, edgecolor=PV, linewidth=STROKE, zorder=2))
    ax.add_patch(Circle((x0 + pw / 2, cy), 2.4, facecolor=PV, edgecolor="none", zorder=3))
    _text(ax, (x0 + pw / 2, cy - 10.4), "Crux", HEADING, SMALL + 0.2, ink(PV), ha="center", va="center")
    for dx, dy, name in (
        (-12, 23, "Forecast accuracy"),
        (12, 21, "Data quality"),
        (-12, -24, "Pipeline gaps"),
        (12, -22, "Model drift"),
    ):
        tx, ty = x0 + pw / 2 + dx, cy + dy
        arrow(ax, (tx - dx * 0.12, ty - dy * 0.2), (x0 + pw / 2 + dx * 0.32, cy + dy * 0.34), INFO)
        _text(
            ax,
            (tx, ty + (3.6 if dy > 0 else -3.6)),
            wrap(name, 12),
            TEXT,
            SMALL - 0.4,
            ink(INFO),
            ha="center",
            va="center",
            linespacing=1.1,
        )
    fig.savefig(OUT / "crux-avoidance.svg", pad_inches=0.0)


def maturity():
    """What leaders see and what an AI project exposes, on four dimensions of data maturity (qualitative)."""
    rows = [
        ("Data quality", "Aggregated dashboards and summaries", "Raw data with inconsistent schemas"),
        ("Governance", "Assumed to be in place", "Gaps in how data is governed"),
        ("Pipelines", "Seen only through reports", "The raw pipelines that feed the model"),
        ("Integration", "Assumed to be joined up", "Fragmented systems and siloed platforms"),
    ]
    rh, gap = 15.0, 3.0
    height = 12.0 + len(rows) * rh + (len(rows) - 1) * gap + 16.0
    fig, ax = canvas(height)
    cols = [
        (24.0, "What leaders see", NETWORK, SLATE_50, SLATE_300),
        (60.0, "What AI exposes", PV, WARNING_TINT, "none"),
    ]
    for x, name, colour, _, _ in cols:
        _text(ax, (x, height - 3.0), name, HEADING, LABEL, ink(colour), va="center")
    for i, (dim, seen, exposed) in enumerate(rows):
        y = height - 10.0 - (i + 1) * rh - i * gap
        _text(ax, (0, y + rh / 2), dim, HEADING, SMALL + 0.4, NETWORK, va="center")
        for (x, _, _colour, face, edge), text in zip(cols, (seen, exposed), strict=True):
            cw = 30.0 if x == 24.0 else 32.0
            card(ax, x - 1.0, y, cw, rh, face, edge)
            _text(ax, (x + 1.6, y + rh / 2), wrap(text, 20), TEXT, SMALL - 0.3, NETWORK, va="center", linespacing=1.2)
        arrow(ax, (53.2, y + rh / 2), (58.0, y + rh / 2), PV)
    card(ax, 0, 0, W, 12.0, WARNING_TINT)
    _glyph(ax, (6.0, 6.0), "exclamation-triangle", 13, PV)
    _text(
        ax,
        (12.0, 6.0),
        wrap("The maturity gap: the distance between the dashboard and the pipelines", 58),
        HEADING,
        SMALL,
        ink(PV),
        va="center",
        linespacing=1.2,
    )
    fig.savefig(OUT / "data-maturity.svg", pad_inches=0.0)


def policy():
    """The guiding policy as a filter: many opportunities enter, only those that address the crux pass."""
    height = 90.0
    fig, ax = canvas(height)
    _text(ax, (0, height - 3.0), "All AI opportunities", HEADING, LABEL, ink(NETWORK), va="center")
    chips = ["GenAI", "Vision", "HR AI", "Analytics", "Chatbots", "Forecasting", "LLMs", "NLP"]
    cw, ch = 20.0, 8.5
    for i, name in enumerate(chips):
        r, c = divmod(i, 4)
        x, y = c * (cw + 3.3), height - 14.0 - r * (ch + 3.0)
        card(ax, x, y, cw, ch, SLATE_50, SLATE_300)
        _text(ax, (x + cw / 2, y + ch / 2), name, TEXT, SMALL, NETWORK, ha="center", va="center")
    arrow(ax, (W / 2, height - 28.5), (W / 2, height - 35.0))
    yf = height - 53.0
    card(ax, 0, yf, W, 17.0, WARNING_TINT)
    _glyph(ax, (7.0, yf + 8.5), "funnel", 15, PV)
    _text(ax, (14.0, yf + 11.6), "Guiding policy", HEADING, LABEL, ink(PV), va="center")
    _text(ax, (14.0, yf + 5.2), "Does it solve the crux?", MEDIUM, SMALL, NETWORK, va="center")
    arrow(ax, (W / 2, yf - 0.6), (W / 2, yf - 6.0))
    _text(ax, (W / 2 + 3.0, yf - 3.3), "yes", TEXT, SMALL - 0.4, ink(INFO), va="center")
    _text(ax, (0, yf - 11.0), "Crux-aligned only", HEADING, LABEL, ink(INFO), va="center")
    for k, name in enumerate(("Demand forecasting AI", "Supply chain intelligence")):
        x = k * 47.0
        card(ax, x, yf - 29.0, 45.0, 11.0, INFO_TINT)
        _text(
            ax,
            (x + 22.5, yf - 23.5),
            wrap(name, 22),
            HEADING,
            SMALL,
            ink(INFO),
            ha="center",
            va="center",
            linespacing=1.15,
        )
    _text(ax, (0, yf - 33.5), "Everything else is deferred or dropped", TEXT, SMALL - 0.3, REFERENCE, va="center")
    fig.savefig(OUT / "policy-filter.svg", pad_inches=0.0)


def roadmap():
    """The output of the five steps: three planning layers across three horizons, anchored to one crux."""
    rows = [
        (
            "Know-why",
            "Market",
            [
                ("Identify market gap", "What crux blocks value?"),
                ("Map value opportunity", "Validate the crux with stakeholders"),
                ("Cornered resource position", "Durable competitive advantage"),
            ],
        ),
        (
            "Know-what",
            "Product and AI",
            [
                ("AI prototype", "Smallest testable product"),
                ("Pilots targeting the crux", "Question-driven experiments"),
                ("AI platform scaled", "Embedded in core workflows"),
            ],
        ),
        (
            "Know-how",
            "Technology",
            [
                ("Data governance audit", "Honest current-state picture"),
                ("ML team and partnerships", "Capabilities for the chosen path"),
                ("End-to-end ML pipeline", "Production-grade infrastructure"),
            ],
        ),
    ]
    heads = ("Now", "6 to 12 months", "1 to 3 years")
    lw, cw, cg, rh, rg = 19.0, 22.0, 1.6, 31.0, 3.0
    height = 10.0 + len(rows) * rh + (len(rows) - 1) * rg + 5.0 + 14.0
    fig, ax = canvas(height)
    for k, head in enumerate(heads):
        x = lw + 2.0 + k * (cw + cg)
        _text(ax, (x + cw / 2, height - 3.0), head, HEADING, SMALL + 0.2, NETWORK, ha="center", va="center")
    for i, (know, layer, cells) in enumerate(rows):
        y = height - 10.0 - (i + 1) * rh - i * rg
        card(ax, 0, y, lw, rh, INFO_TINT)
        _text(
            ax,
            (lw / 2, y + rh / 2 + 3.0),
            know.replace("-", "-\n", 1) if False else know,
            HEADING,
            SMALL - 0.3,
            ink(INFO),
            ha="center",
            va="center",
        )
        _text(
            ax,
            (lw / 2, y + rh / 2 - 3.2),
            wrap(layer, 11),
            TEXT,
            SMALL - 0.8,
            NETWORK,
            ha="center",
            va="center",
            linespacing=1.1,
        )
        for k, (title, note) in enumerate(cells):
            x = lw + 2.0 + k * (cw + cg)
            card(ax, x, y, cw, rh, SLATE_50, SLATE_300)
            _text(
                ax,
                (x + 1.6, y + rh - 5.6),
                wrap(title, 14),
                HEADING,
                SMALL - 0.5,
                ink(INFO),
                va="center",
                linespacing=1.1,
            )
            _text(ax, (x + 1.6, y + 2.2), wrap(note, 17), TEXT, SMALL - 0.9, NETWORK, va="bottom", linespacing=1.15)
    card(ax, 0, 0, W, 14.0, WARNING_TINT)
    _glyph(ax, (6.0, 7.0), "bullseye", 14, PV)
    _text(ax, (12.0, 9.4), "Crux anchor", HEADING, SMALL + 0.2, ink(PV), va="center")
    _text(
        ax,
        (12.0, 4.4),
        "Every layer and horizon points back to the one diagnosed obstacle",
        TEXT,
        SMALL - 0.7,
        NETWORK,
        va="center",
    )
    fig.savefig(OUT / "ai-roadmap.svg", pad_inches=0.0)


if __name__ == "__main__":
    mpl.rcParams["svg.fonttype"] = "path"
    process()
    crux()
    maturity()
    policy()
    roadmap()
