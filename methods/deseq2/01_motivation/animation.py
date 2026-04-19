import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[3]))

from manim import *
from shared.color_palette import (
    EMPHASIS, UPREGULATED, DOWNREGULATED, NEUTRAL_DATA, EQUATION, ANNOTATION
)
from shared.base_scenes import MethodTitleScene
from shared.utils import make_bar_chart, highlight_box

config.background_color = "#1a1a2e"


# ─────────────────────────────────────────────
# Scene 1: MotivationScene
# ─────────────────────────────────────────────
class MotivationScene(Scene):
    def construct(self):
        config.background_color = "#1a1a2e"

        title = Text("¿Por qué no basta con comparar números?",
                     font_size=36, color=EMPHASIS).to_edge(UP, buff=0.4)
        self.play(FadeIn(title, shift=DOWN * 0.2))
        self.wait(0.4)

        ctrl_label = Text("Control", font_size=28, color=NEUTRAL_DATA)\
            .shift(LEFT * 3.5 + UP * 1.6)
        trt_label = Text("Tratamiento", font_size=28, color=UPREGULATED)\
            .shift(RIGHT * 1.2 + UP * 1.6)
        self.play(FadeIn(ctrl_label), FadeIn(trt_label))

        genes    = ["Gen A", "Gen B", "Gen C", "Gen D", "Gen E"]
        ctrl_val = [120, 45,  200, 80,  30]
        trt_val  = [480, 48,  205, 82, 120]
        bar_colors_trt = [UPREGULATED if trt_val[i] > ctrl_val[i] * 1.5
                          else ANNOTATION for i in range(5)]

        chart_ctrl = make_bar_chart(ctrl_val, genes, [NEUTRAL_DATA] * 5)
        chart_ctrl.shift(LEFT * 3.2 + DOWN * 0.8)

        chart_trt = make_bar_chart(trt_val, genes, bar_colors_trt)
        chart_trt.shift(RIGHT * 1.2 + DOWN * 0.8)

        self.play(Create(chart_ctrl), run_time=1.0)
        self.wait(0.2)
        self.play(Create(chart_trt), run_time=1.0)
        self.wait(0.6)

        arrow_big = Arrow(LEFT * 0.5 + UP * 0.7, RIGHT * 0.5 + UP * 0.7,
                          color=UPREGULATED, stroke_width=4)
        arrow_small = Arrow(LEFT * 0.5 + DOWN * 0.3, RIGHT * 0.5 + DOWN * 0.3,
                            color=ANNOTATION, stroke_width=2)
        big_lbl   = Text("Cambio grande", font_size=22, color=UPREGULATED)\
            .next_to(arrow_big, UP, buff=0.1)
        small_lbl = Text("¿Ruido?", font_size=22, color=ANNOTATION)\
            .next_to(arrow_small, DOWN, buff=0.1)

        self.play(GrowArrow(arrow_big), FadeIn(big_lbl))
        self.wait(0.3)
        self.play(GrowArrow(arrow_small), FadeIn(small_lbl))
        self.wait(0.8)

        question = Text(
            "¿Cuáles son cambios reales y cuáles son ruido?",
            font_size=32, color=EMPHASIS
        ).to_edge(DOWN, buff=0.5)
        self.play(
            FadeOut(VGroup(arrow_big, arrow_small, big_lbl, small_lbl)),
            Write(question),
            run_time=1.2
        )
        self.wait(2)


# ─────────────────────────────────────────────
# Scene 2: SequencingDepthProblemScene
# ─────────────────────────────────────────────
class SequencingDepthProblemScene(Scene):
    def construct(self):
        config.background_color = "#1a1a2e"

        title = Text("El problema de la profundidad de secuenciación",
                     font_size=30, color=EMPHASIS).to_edge(UP, buff=0.4)
        self.play(FadeIn(title, shift=DOWN * 0.2))
        self.wait(0.4)

        genes = ["Gen A", "Gen B", "Gen C", "Gen D"]
        s1_val = [100, 200, 150,  80]
        s2_val = [200, 400, 300, 160]

        s1_lbl = Text("Muestra 1\n(10M reads)", font_size=24, color=NEUTRAL_DATA)\
            .shift(LEFT * 3.2 + UP * 1.5)
        s2_lbl = Text("Muestra 2\n(20M reads)", font_size=24, color=UPREGULATED)\
            .shift(RIGHT * 1.2 + UP * 1.5)

        chart1 = make_bar_chart(s1_val, genes, [NEUTRAL_DATA] * 4)
        chart1.shift(LEFT * 3.2 + DOWN * 0.6)
        chart2 = make_bar_chart(s2_val, genes, [UPREGULATED] * 4)
        chart2.shift(RIGHT * 1.2 + DOWN * 0.6)

        self.play(FadeIn(s1_lbl), Create(chart1), run_time=1.0)
        self.wait(0.2)
        self.play(FadeIn(s2_lbl), Create(chart2), run_time=1.0)
        self.wait(0.6)

        same_bio = Text("¡La biología es idéntica!", font_size=28, color=EMPHASIS)\
            .shift(UP * 0.3)
        times2 = Text("×2 solo por mayor profundidad", font_size=24, color=ANNOTATION)\
            .next_to(same_bio, DOWN, buff=0.3)
        self.play(Write(same_bio))
        self.wait(0.3)
        self.play(FadeIn(times2))
        self.wait(0.8)

        message = Text(
            "El tamaño de la librería contamina la comparación.",
            font_size=28, color=DOWNREGULATED, weight=BOLD
        ).to_edge(DOWN, buff=0.5)
        self.play(
            FadeOut(VGroup(same_bio, times2)),
            Write(message),
            run_time=1.2
        )
        self.wait(2)


# ─────────────────────────────────────────────
# Scene 3: OverdispersionScene
# ─────────────────────────────────────────────
class OverdispersionScene(Scene):
    def construct(self):
        config.background_color = "#1a1a2e"

        title = Text("RNA-seq no sigue una distribución de Poisson",
                     font_size=30, color=EMPHASIS).to_edge(UP, buff=0.4)
        self.play(FadeIn(title, shift=DOWN * 0.2))
        self.wait(0.4)

        axes = Axes(
            x_range=[0, 60, 10],
            y_range=[0, 0.20, 0.05],
            x_length=9,
            y_length=4,
            axis_config={"color": ANNOTATION, "include_tip": False},
        ).shift(DOWN * 0.3)

        x_lbl = Text("Counts", font_size=22, color=ANNOTATION)\
            .next_to(axes.x_axis, DOWN, buff=0.3)
        y_lbl = Text("Densidad", font_size=22, color=ANNOTATION)\
            .next_to(axes.y_axis, LEFT, buff=0.2).rotate(PI / 2)

        self.play(Create(axes), FadeIn(x_lbl), FadeIn(y_lbl))

        import numpy as np
        mu = 20.0
        # Gaussian approximation: Poisson(20) ~ N(20, sqrt(20))
        sigma_p  = np.sqrt(mu)
        # NB with alpha=0.3: var = mu + mu^2*alpha = 20 + 120 = 140
        sigma_nb = np.sqrt(mu + mu ** 2 * 0.3)

        def poisson_pdf(x):
            return float(np.exp(-0.5 * ((x - mu) / sigma_p) ** 2)
                         / (sigma_p * np.sqrt(2 * np.pi)))

        def nb_pdf(x):
            return float(np.exp(-0.5 * ((x - mu) / sigma_nb) ** 2)
                         / (sigma_nb * np.sqrt(2 * np.pi)))

        poisson_curve = axes.plot(poisson_pdf, x_range=[5, 40, 1],
                                  color=NEUTRAL_DATA, stroke_width=3)
        p_lbl = Text("Poisson (media = varianza)", font_size=20, color=NEUTRAL_DATA)\
            .next_to(axes.c2p(28, 0.15), RIGHT, buff=0.1)

        self.play(Create(poisson_curve), FadeIn(p_lbl), run_time=1.2)
        self.wait(0.6)

        nb_curve = axes.plot(nb_pdf, x_range=[1, 55, 1],
                             color=DOWNREGULATED, stroke_width=3)
        nb_lbl = Text("RNA-seq real\n(sobredispersión)", font_size=20, color=DOWNREGULATED)\
            .next_to(axes.c2p(40, 0.07), RIGHT, buff=0.1)

        self.play(Create(nb_curve), FadeIn(nb_lbl), run_time=1.2)
        self.wait(0.6)

        # Braces showing width difference
        brace_p = BraceBetweenPoints(
            axes.c2p(15, 0.01), axes.c2p(25, 0.01), direction=DOWN, color=NEUTRAL_DATA
        )
        brace_nb = BraceBetweenPoints(
            axes.c2p(5, 0.01), axes.c2p(42, 0.01), direction=DOWN, color=DOWNREGULATED
        )
        b1 = Text("Estrecha", font_size=18, color=NEUTRAL_DATA).next_to(brace_p, DOWN, buff=0.1)
        b2 = Text("Más ancha", font_size=18, color=DOWNREGULATED).next_to(brace_nb, DOWN, buff=0.1)

        self.play(Create(brace_p), FadeIn(b1))
        self.wait(0.3)
        self.play(Create(brace_nb), FadeIn(b2))
        self.wait(0.8)

        solution = Text(
            "Solución: Binomial Negativa  (μ = media,  α = dispersión)",
            font_size=24, color=EMPHASIS
        ).to_edge(DOWN, buff=0.4)
        box = highlight_box(solution, color=EMPHASIS)
        self.play(
            FadeOut(VGroup(brace_p, brace_nb, b1, b2)),
            Write(solution), Create(box),
            run_time=1.2
        )
        self.wait(2.5)
