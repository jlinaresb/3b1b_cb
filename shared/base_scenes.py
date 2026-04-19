from manim import *
from shared.color_palette import EMPHASIS, ANNOTATION


class MethodTitleScene(Scene):
    method_name: str = "Method Name"
    module_title: str = "Module Title"

    def construct(self):
        config.background_color = "#1a1a2e"

        method = Text(self.method_name, font_size=56, color=EMPHASIS)
        module = Text(self.module_title, font_size=36, color=ANNOTATION)
        group = VGroup(method, module).arrange(DOWN, buff=0.5).move_to(ORIGIN)

        self.play(FadeIn(method, shift=UP * 0.3), run_time=0.8)
        self.play(FadeIn(module, shift=UP * 0.3), run_time=0.6)
        self.wait(1.5)
        self.play(FadeOut(group), run_time=0.6)


class SummaryScene(Scene):
    key_points: list[str] = ["Point 1", "Point 2", "Point 3"]

    def construct(self):
        config.background_color = "#1a1a2e"

        title = Text("Summary", font_size=48, color=EMPHASIS).to_edge(UP, buff=0.5)
        self.play(FadeIn(title), run_time=0.5)

        items = VGroup(*[
            Text(f"• {pt}", font_size=32, color=WHITE).set_opacity(0)
            for pt in self.key_points
        ]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).next_to(title, DOWN, buff=0.6)
        items.to_edge(LEFT, buff=1)

        self.add(items)
        for item in items:
            self.play(item.animate.set_opacity(1), run_time=0.5)
            self.wait(0.8)

        self.wait(1.5)
