import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[3]))

from manim import *
from shared.color_palette import (
    EMPHASIS, UPREGULATED, DOWNREGULATED, NEUTRAL_DATA, ANNOTATION, EQUATION
)
from shared.utils import make_bar_chart, highlight_box

config.background_color = "#1a1a2e"


# ─────────────────────────────────────────────
# Scene 1: LibrarySizeIntuitionScene
# ─────────────────────────────────────────────
class LibrarySizeIntuitionScene(Scene):
    def construct(self):
        config.background_color = "#1a1a2e"

        title = Text("Analogía: vasos de distinto tamaño",
                     font_size=36, color=EMPHASIS).to_edge(UP, buff=0.4)
        self.play(FadeIn(title, shift=DOWN * 0.2))
        self.wait(0.4)

        # Glass 1 — small
        glass1 = Rectangle(width=1.4, height=2.2, color=NEUTRAL_DATA,
                            stroke_width=3, fill_opacity=0)
        water1 = Rectangle(width=1.2, height=1.0, fill_color=NEUTRAL_DATA,
                           fill_opacity=0.5, stroke_width=0)
        water1.align_to(glass1, DOWN).shift(UP * 0.1)
        g1 = VGroup(glass1, water1).shift(LEFT * 3.5)
        lbl1 = Text("Muestra 1\n10M reads", font_size=22, color=NEUTRAL_DATA)\
            .next_to(g1, DOWN, buff=0.25)

        # Glass 2 — large (double)
        glass2 = Rectangle(width=2.2, height=3.4, color=UPREGULATED,
                           stroke_width=3, fill_opacity=0)
        water2 = Rectangle(width=2.0, height=1.6, fill_color=UPREGULATED,
                           fill_opacity=0.5, stroke_width=0)
        water2.align_to(glass2, DOWN).shift(UP * 0.1)
        g2 = VGroup(glass2, water2).shift(RIGHT * 0.0)
        lbl2 = Text("Muestra 2\n20M reads", font_size=22, color=UPREGULATED)\
            .next_to(g2, DOWN, buff=0.25)

        self.play(Create(g1), FadeIn(lbl1), run_time=0.8)
        self.play(Create(g2), FadeIn(lbl2), run_time=0.8)
        self.wait(0.6)

        # Salt dots representing same concentration
        dots1 = VGroup(*[Dot(radius=0.07, color=EMPHASIS)
                         .move_to(g1.get_center() + RIGHT * rx + UP * ry)
                         for rx, ry in [(-0.3, -0.2), (0.1, -0.4), (0.3, -0.1),
                                        (-0.1, 0.0), (0.2, 0.2)]])
        dots2 = VGroup(*[Dot(radius=0.07, color=EMPHASIS)
                         .move_to(g2.get_center() + RIGHT * rx + UP * ry)
                         for rx, ry in [(-0.5, -0.4), (-0.2, -0.2), (0.1, -0.5),
                                        (0.4, -0.3), (-0.3, 0.1), (0.2, 0.0),
                                        (0.5, 0.2), (-0.1, 0.3), (0.3, 0.4),
                                        (-0.6, 0.2)]])

        conc_lbl = Text("misma concentración de sal", font_size=24, color=EMPHASIS)\
            .shift(RIGHT * 3.5 + UP * 1.0)
        self.play(FadeIn(dots1), FadeIn(dots2), FadeIn(conc_lbl))
        self.wait(0.8)

        # Connection to RNA-seq
        rna_lbl = Text("En RNA-seq: mismo gen,\ndistinto total de reads",
                       font_size=26, color=WHITE).shift(RIGHT * 3.5 + DOWN * 0.5)
        self.play(Write(rna_lbl))
        self.wait(1)

        conclusion = Text(
            "Hay que corregir por el tamaño del vaso\nantes de comparar el líquido.",
            font_size=28, color=EMPHASIS
        ).to_edge(DOWN, buff=0.4)
        box = highlight_box(conclusion, color=EMPHASIS)
        self.play(Write(conclusion), Create(box), run_time=1.2)
        self.wait(2)


# ─────────────────────────────────────────────
# Scene 2: SizeFactorCalculationScene
# ─────────────────────────────────────────────
class SizeFactorCalculationScene(Scene):
    def construct(self):
        config.background_color = "#1a1a2e"

        title = Text("Cálculo del Size Factor (DESeq2)",
                     font_size=34, color=EMPHASIS).to_edge(UP, buff=0.4)
        self.play(FadeIn(title, shift=DOWN * 0.2))
        self.wait(0.4)

        # Formula explanation (Text only, no LaTeX)
        formula_title = Text("Fórmula:", font_size=26, color=ANNOTATION).shift(UP * 2.2 + LEFT * 4.5)
        formula = Text("s_j  =  median_i ( k_ij  /  media_geom_i )",
                       font_size=26, color=EQUATION).shift(UP * 1.7 + LEFT * 1.5)
        self.play(FadeIn(formula_title), Write(formula))
        self.wait(0.8)

        # Table header
        headers = ["Gen", "Muestra 1", "Muestra 2", "Media geom.", "Ratio M1", "Ratio M2"]
        col_x = [-4.5, -2.8, -1.2, 0.6, 2.4, 4.0]
        header_group = VGroup(*[
            Text(h, font_size=20, color=EMPHASIS, weight=BOLD).move_to(RIGHT * x + UP * 0.8)
            for h, x in zip(headers, col_x)
        ])
        self.play(FadeIn(header_group))

        # Data rows
        import numpy as np
        data = [
            ("Gen A", 100, 200, None, None, None),
            ("Gen B", 50,  80,  None, None, None),
            ("Gen C", 200, 360, None, None, None),
        ]
        # Compute geometric mean and ratios
        vals = [(row[1], row[2]) for row in data]
        gm = [round(np.sqrt(v[0] * v[1]), 1) for v in vals]
        r1 = [round(v[0] / g, 3) for v, g in zip(vals, gm)]
        r2 = [round(v[1] / g, 3) for v, g in zip(vals, gm)]

        row_colors = [NEUTRAL_DATA, UPREGULATED, ANNOTATION]
        rows = []
        for i, (gene, m1, m2, _, _, _) in enumerate(data):
            y = 0.2 - i * 0.55
            row = VGroup(
                Text(gene,       font_size=20, color=row_colors[i]).move_to(RIGHT * col_x[0] + UP * y),
                Text(str(m1),    font_size=20, color=WHITE).move_to(RIGHT * col_x[1] + UP * y),
                Text(str(m2),    font_size=20, color=WHITE).move_to(RIGHT * col_x[2] + UP * y),
                Text(str(gm[i]), font_size=20, color=EMPHASIS).move_to(RIGHT * col_x[3] + UP * y),
                Text(str(r1[i]), font_size=20, color=NEUTRAL_DATA).move_to(RIGHT * col_x[4] + UP * y),
                Text(str(r2[i]), font_size=20, color=UPREGULATED).move_to(RIGHT * col_x[5] + UP * y),
            )
            rows.append(row)

        for row in rows:
            self.play(FadeIn(row[:3]), run_time=0.4)
        self.wait(0.5)

        geom_note = Text("← raíz cuadrada del producto", font_size=18, color=ANNOTATION)\
            .next_to(header_group[3], DOWN, buff=1.8)
        self.play(FadeIn(geom_note))

        for i, row in enumerate(rows):
            self.play(FadeIn(row[3:]), run_time=0.4)
        self.wait(0.6)

        # Size factors = median of ratios
        sf1 = round(float(np.median(r1)), 3)
        sf2 = round(float(np.median(r2)), 3)
        sf_line = Text(
            f"Size factor  M1 = median({r1[0]}, {r1[1]}, {r1[2]}) = {sf1}   "
            f"M2 = {sf2}",
            font_size=22, color=EMPHASIS
        ).to_edge(DOWN, buff=0.5)
        box = highlight_box(sf_line, color=EMPHASIS)
        self.play(Write(sf_line), Create(box), run_time=1.2)
        self.wait(2)


# ─────────────────────────────────────────────
# Scene 3: NormalizationResultScene
# ─────────────────────────────────────────────
class NormalizationResultScene(Scene):
    def construct(self):
        config.background_color = "#1a1a2e"

        title = Text("Antes vs después de normalizar",
                     font_size=34, color=EMPHASIS).to_edge(UP, buff=0.4)
        self.play(FadeIn(title, shift=DOWN * 0.2))
        self.wait(0.4)

        genes = ["Gen A", "Gen B", "Gen C", "Gen D"]

        # Raw counts — different library sizes
        raw_m1 = [100, 50, 200, 80]
        raw_m2 = [200, 100, 400, 160]  # 2x because of library size

        # After normalization — divide by size factor (~2 for M2)
        norm_m1 = raw_m1
        norm_m2 = [round(v / 2.0) for v in raw_m2]

        before_lbl = Text("Antes de normalizar", font_size=24, color=DOWNREGULATED)\
            .shift(LEFT * 3.5 + UP * 1.6)
        after_lbl = Text("Después de normalizar", font_size=24, color=UPREGULATED)\
            .shift(RIGHT * 1.2 + UP * 1.6)

        # Before charts
        chart_m1_raw = make_bar_chart(raw_m1, genes, [NEUTRAL_DATA] * 4)\
            .shift(LEFT * 4.2 + DOWN * 0.6)
        chart_m2_raw = make_bar_chart(raw_m2, genes, [DOWNREGULATED] * 4)\
            .shift(LEFT * 1.0 + DOWN * 0.6)

        m1_raw_lbl = Text("M1", font_size=18, color=NEUTRAL_DATA)\
            .next_to(chart_m1_raw, UP, buff=0.1)
        m2_raw_lbl = Text("M2 (2× más reads)", font_size=18, color=DOWNREGULATED)\
            .next_to(chart_m2_raw, UP, buff=0.1)

        self.play(
            FadeIn(before_lbl),
            Create(chart_m1_raw), Create(chart_m2_raw),
            FadeIn(m1_raw_lbl), FadeIn(m2_raw_lbl),
            run_time=1.2
        )
        self.wait(0.8)

        # Transform to normalized
        chart_m1_norm = make_bar_chart(norm_m1, genes, [NEUTRAL_DATA] * 4)\
            .shift(RIGHT * 0.8 + DOWN * 0.6)
        chart_m2_norm = make_bar_chart(norm_m2, genes, [UPREGULATED] * 4)\
            .shift(RIGHT * 4.0 + DOWN * 0.6)

        m1_norm_lbl = Text("M1", font_size=18, color=NEUTRAL_DATA)\
            .next_to(chart_m1_norm, UP, buff=0.1)
        m2_norm_lbl = Text("M2 (normalizada)", font_size=18, color=UPREGULATED)\
            .next_to(chart_m2_norm, UP, buff=0.1)

        arrow = Arrow(LEFT * 0.4, RIGHT * 0.4, color=EMPHASIS,
                      stroke_width=4).shift(DOWN * 0.6)
        norm_word = Text("÷ size factor", font_size=18, color=EMPHASIS)\
            .next_to(arrow, UP, buff=0.1)

        self.play(
            FadeIn(after_lbl),
            GrowArrow(arrow), FadeIn(norm_word),
            run_time=0.8
        )
        self.play(
            Create(chart_m1_norm), Create(chart_m2_norm),
            FadeIn(m1_norm_lbl), FadeIn(m2_norm_lbl),
            run_time=1.2
        )
        self.wait(0.8)

        conclusion = Text(
            "Después de normalizar, muestras biológicamente iguales se alinean.",
            font_size=24, color=EMPHASIS
        ).to_edge(DOWN, buff=0.4)
        self.play(Write(conclusion), run_time=1.0)
        self.wait(2)
