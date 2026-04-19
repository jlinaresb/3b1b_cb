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
# Scene 1: Log2FoldChangeScene
# ─────────────────────────────────────────────
class Log2FoldChangeScene(Scene):
    def construct(self):
        config.background_color = "#1a1a2e"

        title = Text("Log2 Fold Change (LFC): medir el cambio en escala log2",
                     font_size=30, color=EMPHASIS).to_edge(UP, buff=0.4)
        self.play(FadeIn(title, shift=DOWN * 0.2))
        self.wait(0.4)

        # Why log2?
        why = Text("¿Por qué log2?  →  LFC=1 significa ×2,  LFC=-1 significa ×0.5  (simétrico)",
                   font_size=22, color=ANNOTATION).shift(UP * 2.0)
        self.play(FadeIn(why))
        self.wait(0.6)

        # Table
        headers = ["Gen", "Control", "Trat.", "LFC", "Fold change"]
        col_x   = [-4.5, -2.6, -1.0, 0.6, 2.5]
        hdr_grp = VGroup(*[
            Text(h, font_size=22, color=EMPHASIS, weight=BOLD).move_to(RIGHT * x + UP * 1.1)
            for h, x in zip(headers, col_x)
        ])
        self.play(FadeIn(hdr_grp))

        rows_data = [
            ("Gen A", "120", "480",  "+2",   "×4   (muy subido)"),
            ("Gen B", "100", "50",   "-1",   "×0.5 (bajado)"),
            ("Gen C", "200", "210",  "+0.07","×1.05 (casi nada)"),
        ]
        row_colors = [UPREGULATED, DOWNREGULATED, ANNOTATION]

        for i, (gene, ctrl, trt, lfc, fc) in enumerate(rows_data):
            y = 0.4 - i * 0.7
            row = VGroup(
                Text(gene, font_size=20, color=row_colors[i]).move_to(RIGHT * col_x[0] + UP * y),
                Text(ctrl, font_size=20, color=WHITE).move_to(RIGHT * col_x[1] + UP * y),
                Text(trt,  font_size=20, color=WHITE).move_to(RIGHT * col_x[2] + UP * y),
                Text(lfc,  font_size=22, color=row_colors[i], weight=BOLD)
                    .move_to(RIGHT * col_x[3] + UP * y),
                Text(fc,   font_size=18, color=ANNOTATION).move_to(RIGHT * col_x[4] + UP * y),
            )
            self.play(FadeIn(row), run_time=0.5)
            self.wait(0.3)

        caveat = Text(
            "LFC grande  ≠  estadísticamente significativo\nsi hay mucho ruido.",
            font_size=24, color=DOWNREGULATED
        ).to_edge(DOWN, buff=0.4)
        box = highlight_box(caveat, color=DOWNREGULATED)
        self.play(Write(caveat), Create(box), run_time=1.0)
        self.wait(2)


# ─────────────────────────────────────────────
# Scene 2: WaldTestScene
# ─────────────────────────────────────────────
class WaldTestScene(Scene):
    def construct(self):
        config.background_color = "#1a1a2e"

        title = Text("Test de Wald: ¿es el LFC mayor que el ruido?",
                     font_size=32, color=EMPHASIS).to_edge(UP, buff=0.4)
        self.play(FadeIn(title, shift=DOWN * 0.2))
        self.wait(0.4)

        # LFC point with error bar
        lfc_val = 1.8
        se_val  = 0.6

        lfc_dot = Dot(LEFT * 4.0 + UP * 0.8, radius=0.12, color=UPREGULATED)
        lfc_lbl = Text(f"LFC = {lfc_val}", font_size=22, color=UPREGULATED)\
            .next_to(lfc_dot, RIGHT, buff=0.2)
        err_line = Line(LEFT * 4.0 + UP * (0.8 - se_val),
                        LEFT * 4.0 + UP * (0.8 + se_val),
                        color=ANNOTATION, stroke_width=3)
        cap_t = Line(LEFT * 4.15 + UP * (0.8 + se_val),
                     LEFT * 3.85 + UP * (0.8 + se_val),
                     color=ANNOTATION, stroke_width=2)
        cap_b = Line(LEFT * 4.15 + UP * (0.8 - se_val),
                     LEFT * 3.85 + UP * (0.8 - se_val),
                     color=ANNOTATION, stroke_width=2)
        se_lbl = Text(f"SE = {se_val}", font_size=20, color=ANNOTATION)\
            .next_to(err_line, LEFT, buff=0.1)

        self.play(FadeIn(lfc_dot), FadeIn(lfc_lbl))
        self.play(Create(err_line), Create(cap_t), Create(cap_b), FadeIn(se_lbl))
        self.wait(0.6)

        # z-statistic
        z = round(lfc_val / se_val, 2)
        z_formula = Text(f"z = LFC / SE = {lfc_val} / {se_val} = {z}",
                         font_size=24, color=EMPHASIS).shift(LEFT * 1.5 + UP * 0.8)
        self.play(Write(z_formula))
        self.wait(0.6)

        # Normal distribution
        axes = Axes(
            x_range=[-4, 4, 1],
            y_range=[0, 0.5, 0.1],
            x_length=6,
            y_length=3,
            axis_config={"color": ANNOTATION, "include_tip": False},
        ).shift(RIGHT * 1.0 + DOWN * 1.2)
        x_lbl = Text("z", font_size=20, color=ANNOTATION)\
            .next_to(axes.x_axis, DOWN, buff=0.2)
        self.play(Create(axes), FadeIn(x_lbl))

        import numpy as np
        dist_curve = axes.plot(
            lambda x: float(np.exp(-0.5 * x ** 2) / np.sqrt(2 * np.pi)),
            x_range=[-4, 4, 0.05],
            color=NEUTRAL_DATA, stroke_width=2.5
        )
        self.play(Create(dist_curve))

        # Shade tails beyond |z|
        def shade_tail(side=1):
            start = side * z
            end   = side * 4
            if start > end:
                start, end = end, start
            return axes.get_area(dist_curve, x_range=[start, end], color=DOWNREGULATED,
                                 opacity=0.5)

        tail_r = shade_tail(1)
        tail_l = shade_tail(-1)
        def _gauss(x):
            return float(np.exp(-0.5 * x ** 2) / np.sqrt(2 * np.pi))
        z_line = axes.get_vertical_line(axes.c2p(z, _gauss(z)),
                                        color=UPREGULATED, stroke_width=2)
        z_line_l = axes.get_vertical_line(axes.c2p(-z, _gauss(-z)),
                                          color=UPREGULATED, stroke_width=2)
        pval_lbl = Text("p-valor = área de las colas", font_size=20, color=DOWNREGULATED)\
            .next_to(axes, UP, buff=0.2)

        self.play(Create(tail_r), Create(tail_l))
        self.play(Create(z_line), Create(z_line_l), FadeIn(pval_lbl))
        self.wait(1.5)

        threshold = Text(
            "Si p < 0.05 (y |z| > 1.96):  cambio estadísticamente significativo",
            font_size=22, color=EMPHASIS
        ).to_edge(DOWN, buff=0.4)
        box = highlight_box(threshold, color=EMPHASIS)
        self.play(Write(threshold), Create(box), run_time=1.0)
        self.wait(2)


# ─────────────────────────────────────────────
# Scene 3: MultipleTestingScene
# ─────────────────────────────────────────────
class MultipleTestingScene(Scene):
    def construct(self):
        config.background_color = "#1a1a2e"

        title = Text("El problema de los tests múltiples",
                     font_size=34, color=EMPHASIS).to_edge(UP, buff=0.4)
        self.play(FadeIn(title, shift=DOWN * 0.2))
        self.wait(0.4)

        # Problem statement
        problem = Text(
            "20.000 genes  ×  p<0.05  →  ~1.000 falsos positivos por azar",
            font_size=26, color=DOWNREGULATED
        ).shift(UP * 2.0)
        self.play(FadeIn(problem))
        self.wait(0.6)

        # Grid of dots representing genes
        import numpy as np
        rng = np.random.default_rng(7)
        n_dots = 120
        xs = rng.uniform(-5.5, 5.5, n_dots)
        ys = rng.uniform(-0.5, 1.8, n_dots)
        pvals = rng.uniform(0, 1, n_dots)

        all_dots = VGroup(*[
            Dot(RIGHT * x + UP * y, radius=0.07, color=ANNOTATION, fill_opacity=0.5)
            for x, y in zip(xs, ys)
        ])
        self.play(FadeIn(all_dots), run_time=0.8)

        # Highlight false positives (p < 0.05 by chance alone)
        fp_dots = VGroup(*[
            Dot(RIGHT * xs[i] + UP * ys[i], radius=0.09, color=DOWNREGULATED)
            for i in range(n_dots) if pvals[i] < 0.05
        ])
        fp_lbl = Text("Falsos positivos por azar", font_size=20, color=DOWNREGULATED)\
            .shift(RIGHT * 4.0 + UP * 2.4)
        self.play(FadeIn(fp_dots), FadeIn(fp_lbl))
        self.wait(0.8)

        # BH explanation
        bh_title = Text("Corrección Benjamini-Hochberg (FDR):",
                        font_size=24, color=EMPHASIS).shift(DOWN * 0.8)
        bh_steps = VGroup(
            Text("1. Ordenar los p-valores de menor a mayor", font_size=20, color=WHITE),
            Text("2. Trazar una línea diagonal de corte (p_i ≤ i/m × FDR)", font_size=20, color=WHITE),
            Text("3. Genes bajo la línea = significativos (q < 0.05)", font_size=20, color=UPREGULATED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).shift(DOWN * 1.8 + LEFT * 1.0)

        self.play(FadeIn(bh_title))
        for step in bh_steps:
            self.play(FadeIn(step), run_time=0.5)
            self.wait(0.3)
        self.wait(0.8)

        conclusion = Text(
            "FDR controla la fracción esperada de falsos positivos entre los significativos.",
            font_size=21, color=EMPHASIS
        ).to_edge(DOWN, buff=0.3)
        box = highlight_box(conclusion, color=EMPHASIS)
        self.play(Write(conclusion), Create(box), run_time=1.0)
        self.wait(2)
