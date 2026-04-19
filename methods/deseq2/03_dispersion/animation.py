import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[3]))

from manim import *
from shared.color_palette import (
    EMPHASIS, UPREGULATED, DOWNREGULATED, NEUTRAL_DATA, ANNOTATION
)
from shared.utils import highlight_box

config.background_color = "#1a1a2e"


# ─────────────────────────────────────────────
# Scene 1: DispersionDefinitionScene
# ─────────────────────────────────────────────
class DispersionDefinitionScene(Scene):
    def construct(self):
        config.background_color = "#1a1a2e"

        title = Text("Varianza técnica vs varianza biológica",
                     font_size=34, color=EMPHASIS).to_edge(UP, buff=0.4)
        self.play(FadeIn(title, shift=DOWN * 0.2))
        self.wait(0.4)

        axes = Axes(
            x_range=[-4, 4, 1],
            y_range=[0, 1.0, 0.25],
            x_length=9,
            y_length=3.8,
            axis_config={"color": ANNOTATION, "include_tip": False},
        ).shift(DOWN * 0.3)

        import numpy as np
        def narrow(x):
            return float(np.exp(-0.5 * (x / 0.5) ** 2) / (0.5 * np.sqrt(2 * np.pi)))

        def wide(x):
            return float(np.exp(-0.5 * (x / 1.8) ** 2) / (1.8 * np.sqrt(2 * np.pi)))

        narrow_curve = axes.plot(narrow, x_range=[-4, 4, 0.05],
                                 color=NEUTRAL_DATA, stroke_width=3)
        wide_curve = axes.plot(wide, x_range=[-4, 4, 0.05],
                               color=DOWNREGULATED, stroke_width=3)

        narrow_lbl = Text("Ruido técnico\n(varianza pequeña)",
                          font_size=22, color=NEUTRAL_DATA)\
            .next_to(axes.c2p(1.2, 0.75), RIGHT, buff=0.1)
        wide_lbl = Text("Variabilidad biológica\n(varianza grande)",
                        font_size=22, color=DOWNREGULATED)\
            .next_to(axes.c2p(1.5, 0.22), RIGHT, buff=0.1)

        x_lbl = Text("Expresión génica", font_size=20, color=ANNOTATION)\
            .next_to(axes.x_axis, DOWN, buff=0.3)

        self.play(Create(axes), FadeIn(x_lbl))
        self.play(Create(narrow_curve), FadeIn(narrow_lbl), run_time=1.0)
        self.wait(0.4)
        self.play(Create(wide_curve), FadeIn(wide_lbl), run_time=1.0)
        self.wait(0.8)

        alpha_def = Text(
            "α_i  =  dispersión del gen i  (cuánta varianza extra hay)",
            font_size=24, color=EMPHASIS
        ).to_edge(DOWN, buff=0.4)
        box = highlight_box(alpha_def, color=EMPHASIS)
        self.play(Write(alpha_def), Create(box), run_time=1.0)
        self.wait(2)


# ─────────────────────────────────────────────
# Scene 2: PerGeneProblemScene
# ─────────────────────────────────────────────
class PerGeneProblemScene(Scene):
    def construct(self):
        config.background_color = "#1a1a2e"

        title = Text("Con 3 replicados, las estimaciones son muy ruidosas",
                     font_size=30, color=EMPHASIS).to_edge(UP, buff=0.4)
        self.play(FadeIn(title, shift=DOWN * 0.2))
        self.wait(0.4)

        axes = Axes(
            x_range=[0, 5, 1],
            y_range=[0, 5, 1],
            x_length=7,
            y_length=4.5,
            axis_config={"color": ANNOTATION, "include_tip": False},
        ).shift(DOWN * 0.3 + LEFT * 0.5)

        x_lbl = Text("log(expresión media)", font_size=20, color=ANNOTATION)\
            .next_to(axes.x_axis, DOWN, buff=0.3)
        y_lbl = Text("Dispersión estimada", font_size=20, color=ANNOTATION)\
            .next_to(axes.y_axis, LEFT, buff=0.25).rotate(PI / 2)

        self.play(Create(axes), FadeIn(x_lbl), FadeIn(y_lbl))

        import numpy as np
        rng = np.random.default_rng(42)

        # Generate scatter: genes at various expression levels
        n = 60
        expr = rng.uniform(0.3, 4.8, n)
        # True dispersion trend: decreasing with expression
        true_disp = 2.0 * np.exp(-0.6 * expr) + 0.15
        # Add a lot of noise — only 3 replicates
        obs_disp = np.clip(true_disp * rng.lognormal(0, 0.8, n), 0.05, 4.8)

        dots = VGroup()
        for x, y in zip(expr, obs_disp):
            if 0 < y < 5:
                dots.add(Dot(axes.c2p(x, y), radius=0.06, color=NEUTRAL_DATA, fill_opacity=0.7))

        self.play(LaggedStart(*[FadeIn(d) for d in dots],
                              lag_ratio=0.03, run_time=1.5))
        self.wait(0.5)

        # Error bars for low-expression genes
        low_points = [(0.5, 2.8), (0.7, 0.8), (0.4, 3.6)]
        error_bars = VGroup()
        for px, py in low_points:
            err = 1.2
            line = Line(axes.c2p(px, py - err), axes.c2p(px, py + err),
                        color=DOWNREGULATED, stroke_width=2)
            cap_top = Line(axes.c2p(px - 0.05, py + err),
                           axes.c2p(px + 0.05, py + err),
                           color=DOWNREGULATED, stroke_width=2)
            cap_bot = Line(axes.c2p(px - 0.05, py - err),
                           axes.c2p(px + 0.05, py - err),
                           color=DOWNREGULATED, stroke_width=2)
            error_bars.add(line, cap_top, cap_bot)

        note = Text("Alta incertidumbre\nen baja expresión",
                    font_size=20, color=DOWNREGULATED)\
            .shift(RIGHT * 3.8 + UP * 1.6)
        self.play(Create(error_bars), FadeIn(note), run_time=0.8)
        self.wait(0.8)

        problem = Text(
            "Con pocos replicados, la dispersión por gen es poco fiable.",
            font_size=24, color=EMPHASIS
        ).to_edge(DOWN, buff=0.4)
        self.play(Write(problem), run_time=1.0)
        self.wait(2)


# ─────────────────────────────────────────────
# Scene 3: ShrinkageScene
# ─────────────────────────────────────────────
class ShrinkageScene(Scene):
    def construct(self):
        config.background_color = "#1a1a2e"

        title = Text("Shrinkage: tomar prestada información de todos los genes",
                     font_size=28, color=EMPHASIS).to_edge(UP, buff=0.4)
        self.play(FadeIn(title, shift=DOWN * 0.2))
        self.wait(0.4)

        axes = Axes(
            x_range=[0, 5, 1],
            y_range=[0, 5, 1],
            x_length=7,
            y_length=4.5,
            axis_config={"color": ANNOTATION, "include_tip": False},
        ).shift(DOWN * 0.3 + LEFT * 0.5)

        x_lbl = Text("log(expresión media)", font_size=20, color=ANNOTATION)\
            .next_to(axes.x_axis, DOWN, buff=0.3)
        y_lbl = Text("Dispersión", font_size=20, color=ANNOTATION)\
            .next_to(axes.y_axis, LEFT, buff=0.25).rotate(PI / 2)

        self.play(Create(axes), FadeIn(x_lbl), FadeIn(y_lbl))

        import numpy as np
        rng = np.random.default_rng(42)

        n = 60
        expr = rng.uniform(0.3, 4.8, n)
        true_disp = 2.0 * np.exp(-0.6 * expr) + 0.15
        obs_disp = np.clip(true_disp * rng.lognormal(0, 0.8, n), 0.05, 4.8)

        dots = VGroup(*[
            Dot(axes.c2p(x, y), radius=0.06, color=NEUTRAL_DATA, fill_opacity=0.6)
            for x, y in zip(expr, obs_disp) if 0 < y < 5
        ])
        self.play(FadeIn(dots), run_time=0.8)

        # Fitted trend curve
        def trend(x):
            return 2.0 * np.exp(-0.6 * x) + 0.15

        trend_curve = axes.plot(trend, x_range=[0.2, 4.9, 0.1],
                                color=EMPHASIS, stroke_width=3)
        trend_lbl = Text("Tendencia global", font_size=20, color=EMPHASIS)\
            .next_to(axes.c2p(3.5, trend(3.5)), UR, buff=0.1)

        self.play(Create(trend_curve), FadeIn(trend_lbl), run_time=1.2)
        self.wait(0.6)

        # Arrows pulling outliers toward the curve
        outliers = [(0.8, 3.9), (1.0, 0.2), (2.0, 3.8), (3.5, 2.5)]
        arrows = VGroup()
        for ox, oy in outliers:
            ty = trend(ox)
            if abs(oy - ty) > 0.3:
                direction = np.sign(ty - oy)
                start = axes.c2p(ox, oy)
                end   = axes.c2p(ox, oy + direction * min(abs(ty - oy) * 0.7, 1.0))
                arrows.add(Arrow(start, end, color=UPREGULATED,
                                 stroke_width=3, buff=0.05,
                                 max_tip_length_to_length_ratio=0.3))

        shrink_lbl = Text("Shrinkage hacia la tendencia", font_size=20, color=UPREGULATED)\
            .shift(RIGHT * 4.2 + UP * 0.5)
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows],
                              lag_ratio=0.15, run_time=1.2),
                  FadeIn(shrink_lbl))
        self.wait(0.8)

        conclusion = Text(
            "Genes con poca información se acercan a la tendencia global.",
            font_size=24, color=EMPHASIS
        ).to_edge(DOWN, buff=0.4)
        box = highlight_box(conclusion, color=EMPHASIS)
        self.play(Write(conclusion), Create(box), run_time=1.0)
        self.wait(2)
