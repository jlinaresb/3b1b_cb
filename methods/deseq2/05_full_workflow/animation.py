import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[3]))

from manim import *
from shared.color_palette import (
    EMPHASIS, UPREGULATED, DOWNREGULATED, NEUTRAL_DATA, ANNOTATION
)
from shared.utils import highlight_box

config.background_color = "#1a1a2e"

PIPELINE_STEPS = [
    "Raw counts",
    "Size factors",
    "Dispersion",
    "NB GLM fit",
    "Wald test",
    "BH correction",
    "Results",
]
PIPELINE_MODULES = [
    "",
    "Módulo 02",
    "Módulo 03",
    "Módulo 03",
    "Módulo 04",
    "Módulo 04",
    "",
]


# ─────────────────────────────────────────────
# Scene 1: PipelineSummaryScene
# ─────────────────────────────────────────────
class PipelineSummaryScene(Scene):
    def construct(self):
        config.background_color = "#1a1a2e"

        title = Text("Pipeline completo de DESeq2",
                     font_size=36, color=EMPHASIS).to_edge(UP, buff=0.4)
        self.play(FadeIn(title, shift=DOWN * 0.2))
        self.wait(0.4)

        n = len(PIPELINE_STEPS)
        step_objs = []
        arrows = []

        # Build boxes
        for i, (step, mod) in enumerate(zip(PIPELINE_STEPS, PIPELINE_MODULES)):
            x = -4.8 + i * 1.6
            box = RoundedRectangle(width=1.4, height=0.7, corner_radius=0.12,
                                   fill_color="#2a2a4e", fill_opacity=1,
                                   stroke_color=ANNOTATION, stroke_width=1.5)
            box.move_to(RIGHT * x + UP * 0.4)
            lbl = Text(step, font_size=14, color=ANNOTATION).move_to(box)
            mod_lbl = Text(mod, font_size=11, color=EMPHASIS)\
                .next_to(box, DOWN, buff=0.12) if mod else VMobject()
            step_objs.append(VGroup(box, lbl, mod_lbl))

            if i < n - 1:
                a = Arrow(RIGHT * (x + 0.7), RIGHT * (x + 0.9),
                          buff=0, stroke_width=2, color=ANNOTATION,
                          max_tip_length_to_length_ratio=0.25)
                arrows.append(a)

        # Show all dimmed first
        pipeline = VGroup(*step_objs, *arrows)
        self.play(FadeIn(pipeline), run_time=1.0)
        self.wait(0.4)

        # Light up each step
        for i, grp in enumerate(step_objs):
            box, lbl, _ = grp
            self.play(
                box.animate.set_stroke(color=EMPHASIS, width=2.5)
                           .set_fill(color="#3a3a6e"),
                lbl.animate.set_color(EMPHASIS),
                run_time=0.4
            )
            self.wait(0.25)
            self.play(
                box.animate.set_stroke(color=NEUTRAL_DATA, width=1.5)
                           .set_fill(color="#2a2a4e"),
                lbl.animate.set_color(ANNOTATION),
                run_time=0.3
            )

        # Final: all light up together
        self.play(*[
            AnimationGroup(
                step_objs[i][0].animate.set_stroke(color=EMPHASIS, width=2),
                step_objs[i][1].animate.set_color(WHITE),
            )
            for i in range(n)
        ], run_time=0.8)
        self.wait(2)


# ─────────────────────────────────────────────
# Scene 2: VolcanoPlotScene
# ─────────────────────────────────────────────
class VolcanoPlotScene(Scene):
    def construct(self):
        config.background_color = "#1a1a2e"

        title = Text("Volcano plot: leer los resultados de DESeq2",
                     font_size=32, color=EMPHASIS).to_edge(UP, buff=0.4)
        self.play(FadeIn(title, shift=DOWN * 0.2))
        self.wait(0.4)

        axes = Axes(
            x_range=[-5, 5, 1],
            y_range=[0, 8, 2],
            x_length=8,
            y_length=4.5,
            axis_config={"color": ANNOTATION, "include_tip": False},
        ).shift(DOWN * 0.3)

        x_lbl = Text("Log2 Fold Change", font_size=20, color=ANNOTATION)\
            .next_to(axes.x_axis, DOWN, buff=0.3)
        y_lbl = Text("-log10(p-adj)", font_size=20, color=ANNOTATION)\
            .next_to(axes.y_axis, LEFT, buff=0.25).rotate(PI / 2)
        self.play(Create(axes), FadeIn(x_lbl), FadeIn(y_lbl))

        import numpy as np
        rng = np.random.default_rng(99)
        n = 200
        lfc  = rng.normal(0, 1.5, n)
        neglogp = np.abs(rng.normal(2, 1.5, n))
        neglogp = np.clip(neglogp, 0.05, 7.8)

        def dot_color(l, p):
            if p > 1.3 and l > 1.0:
                return UPREGULATED
            elif p > 1.3 and l < -1.0:
                return DOWNREGULATED
            return ANNOTATION

        # Animate dots appearing in batches
        dots = [
            Dot(axes.c2p(float(lfc[i]), float(neglogp[i])),
                radius=0.055,
                color=dot_color(lfc[i], neglogp[i]),
                fill_opacity=0.75)
            for i in range(n)
            if -4.8 < lfc[i] < 4.8 and 0 < neglogp[i] < 7.8
        ]
        dot_group = VGroup(*dots)
        self.play(LaggedStart(*[FadeIn(d) for d in dots],
                              lag_ratio=0.02, run_time=2.0))
        self.wait(0.5)

        # Cutoff lines
        hline = axes.get_horizontal_line(axes.c2p(5, 1.3),
                                         color=EMPHASIS, stroke_width=1.5,
                                         line_func=DashedLine)
        vline_r = axes.get_vertical_line(axes.c2p(1.0, 8),
                                         color=ANNOTATION, stroke_width=1,
                                         line_func=DashedLine)
        vline_l = axes.get_vertical_line(axes.c2p(-1.0, 8),
                                         color=ANNOTATION, stroke_width=1,
                                         line_func=DashedLine)
        p_lbl  = Text("p-adj = 0.05", font_size=16, color=EMPHASIS)\
            .next_to(hline, RIGHT, buff=0.1)
        lfc_lbl = Text("|LFC| > 1", font_size=16, color=ANNOTATION)\
            .next_to(axes.c2p(3, 7.5), RIGHT, buff=0.1)

        self.play(Create(hline), Create(vline_r), Create(vline_l),
                  FadeIn(p_lbl), FadeIn(lfc_lbl))
        self.wait(0.6)

        # Legend
        up_dot   = Dot(radius=0.1, color=UPREGULATED).shift(RIGHT * 4.0 + UP * 1.2)
        down_dot = Dot(radius=0.1, color=DOWNREGULATED).shift(RIGHT * 4.0 + UP * 0.6)
        grey_dot = Dot(radius=0.1, color=ANNOTATION).shift(RIGHT * 4.0 + UP * 0.0)
        up_lbl   = Text("Upregulated", font_size=16, color=UPREGULATED)\
            .next_to(up_dot, RIGHT, buff=0.1)
        down_lbl = Text("Downregulated", font_size=16, color=DOWNREGULATED)\
            .next_to(down_dot, RIGHT, buff=0.1)
        grey_lbl = Text("No significativo", font_size=16, color=ANNOTATION)\
            .next_to(grey_dot, RIGHT, buff=0.1)
        self.play(FadeIn(VGroup(up_dot, down_dot, grey_dot,
                                up_lbl, down_lbl, grey_lbl)))
        self.wait(2)


# ─────────────────────────────────────────────
# Scene 3: InterpretationScene
# ─────────────────────────────────────────────
class InterpretationScene(Scene):
    def construct(self):
        config.background_color = "#1a1a2e"

        title = Text("Interpretación de los resultados",
                     font_size=34, color=EMPHASIS).to_edge(UP, buff=0.4)
        self.play(FadeIn(title, shift=DOWN * 0.2))
        self.wait(0.4)

        # Results table
        headers = ["Gen", "LFC", "p-adj", "Interpretación"]
        col_x   = [-5.0, -2.6, -1.0, 1.2]
        hdr_grp = VGroup(*[
            Text(h, font_size=22, color=EMPHASIS, weight=BOLD).move_to(RIGHT * x + UP * 1.6)
            for h, x in zip(headers, col_x)
        ])
        self.play(FadeIn(hdr_grp))

        rows_data = [
            ("GENE_1", "+3.2", "< 0.001", "Muy subido — probablemente oncogén activado",
             UPREGULATED),
            ("GENE_2", "-1.8", "0.003",   "Bajado — posible supresor tumoral inhibido",
             DOWNREGULATED),
            ("GENE_3", "+0.3", "0.42",    "Sin cambio significativo — ruido de fondo",
             ANNOTATION),
        ]

        for i, (gene, lfc, padj, interp, color) in enumerate(rows_data):
            y = 0.7 - i * 0.9
            row = VGroup(
                Text(gene, font_size=20, color=color).move_to(RIGHT * col_x[0] + UP * y),
                Text(lfc,  font_size=20, color=color).move_to(RIGHT * col_x[1] + UP * y),
                Text(padj, font_size=20, color=color).move_to(RIGHT * col_x[2] + UP * y),
                Text(interp, font_size=16, color=WHITE).move_to(RIGHT * 3.8 + UP * y),
            )
            self.play(FadeIn(row), run_time=0.6)
            self.wait(0.5)

        # Final motivational message
        msg1 = Text(
            "Ahora sabes exactamente qué hizo DESeq2 con tus datos.",
            font_size=26, color=EMPHASIS
        ).shift(DOWN * 1.6)
        msg2 = Text(
            "Los números tienen una historia biológica detrás.",
            font_size=22, color=UPREGULATED
        ).next_to(msg1, DOWN, buff=0.4)

        self.play(Write(msg1), run_time=1.0)
        self.wait(0.4)
        self.play(FadeIn(msg2))
        self.wait(2.5)
