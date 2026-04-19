from manim import *
from shared.color_palette import ANNOTATION


def make_bar_chart(values: list[float], names: list[str], colors: list,
                   bar_width: float = 0.5, chart_height: float = 3.5) -> VGroup:
    """Pure Rectangle+Text bar chart — no LaTeX required."""
    max_val = max(values) if max(values) > 0 else 1
    spacing = bar_width + 0.25
    total_width = len(values) * spacing
    bars = VGroup()
    labels = VGroup()
    for i, (val, name, color) in enumerate(zip(values, names, colors)):
        bar_h = (val / max_val) * chart_height
        bar = Rectangle(width=bar_width, height=bar_h, fill_color=color,
                        fill_opacity=0.85, stroke_color=color, stroke_width=1)
        bar.move_to(RIGHT * (i * spacing - total_width / 2 + spacing / 2) + UP * (bar_h / 2))
        lbl = Text(name, font_size=18, color=ANNOTATION)
        lbl.next_to(bar, DOWN, buff=0.1)
        bars.add(bar)
        labels.add(lbl)
    return VGroup(bars, labels)


def plot_distribution(axes: Axes, func, color: ManimColor, label: str) -> VGroup:
    curve = axes.plot(func, color=color, stroke_width=3)
    lbl = Text(label, font_size=24, color=color).next_to(curve, UP, buff=0.1)
    return VGroup(curve, lbl)


def highlight_box(mobject: Mobject, color: ManimColor = YELLOW) -> SurroundingRectangle:
    return SurroundingRectangle(
        mobject,
        color=color,
        buff=0.15,
        stroke_width=3,
        corner_radius=0.1,
    )
