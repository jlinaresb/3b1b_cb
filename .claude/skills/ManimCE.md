---
name: manimce-edu-video
description: >
  Generate educational ManimCE animation code and matching narration scripts for
  explaining mathematical and computational biology concepts to students with no
  prior experience. Use this skill whenever the user wants to: create a Manim
  animation or video, explain a bioinformatics method visually (DESeq2, PCA,
  transformers, GLMs, etc.), convert a paper or concept into a teaching video,
  produce a narration script synchronized with Manim scenes, or generate a
  Singularity definition file to run Manim in a reproducible environment.
  Trigger even if the user only mentions "video", "animation", "explain visually",
  or names a specific method they want to teach.
---

# ManimCE Educational Video Skill

Produces two deliverables from a concept or paper:
1. **`animation.py`** — runnable ManimCE Python code organized as scenes
2. **`script.md`** — narration script synchronized scene-by-scene with the animation
3. **`manim.def`** (optional) — Singularity definition file for reproducible rendering

---

## Workflow

### Step 1 — Concept Extraction

Before writing any code, identify:
- **Core concept** to explain (e.g. "Negative Binomial distribution", "size factors", "dispersion shrinkage")
- **Target audience** — assume zero prior knowledge unless told otherwise
- **Pedagogical arc**: What mental model does the student need at the end?
- **Key visuals needed**: equations, plots, flow diagrams, bar charts, transformation animations

Build a scene list (max 6–8 scenes for a ~5 min video):
```
Scene 1 — Hook / Motivation       (~30s)
Scene 2 — Intuitive Problem Setup (~60s)
Scene 3 — Core Math Concept A     (~60s)
Scene 4 — Core Math Concept B     (~60s)
Scene 5 — Putting It Together     (~60s)
Scene 6 — Summary / Recap         (~30s)
```

---

### Step 2 — ManimCE Code (`animation.py`)

#### Environment & Imports

Always start with:
```python
from manim import *
import numpy as np

config.background_color = "#1a1a2e"   # dark navy — easy on eyes for lecture halls
```

#### Class Naming Convention

One Python class per scene, named descriptively:
```python
class MotivationScene(Scene):        # Scene 1
class PoissonVsNBScene(Scene):       # Scene 2
class DispersionScene(Scene):        # Scene 3
```

#### Scene Structure Template

Every scene must follow this internal structure:
```python
class ExampleScene(Scene):
    def construct(self):
        # 1. TITLE CARD (3–4 seconds)
        title = Text("Scene Title", font_size=40, color=YELLOW)
        self.play(Write(title))
        self.wait(2)
        self.play(FadeOut(title))

        # 2. MAIN CONTENT — build up gradually
        # Rule: never show everything at once. Reveal step by step.

        # 3. CLEAN EXIT — fade or transform out
        self.play(*[FadeOut(mob) for mob in self.mobjects])
```

#### Visual Design Rules

- **Colors**: Use a consistent palette. Suggested:
  - Equations / formulas → `WHITE` or `LIGHT_GREY`
  - Emphasis / key terms → `YELLOW`
  - Positive / upregulated → `GREEN`
  - Negative / downregulated → `RED`
  - Neutral data → `BLUE`
  - Background accents → `DARK_BLUE` / `DARK_GREY`
- **Font sizes**: Title 44–48, body text 28–32, formula labels 24
- **Spacing**: Use `buff=0.4` or `VGroup(...).arrange(DOWN, buff=0.5)` liberally — never crowd elements
- **Transitions**: prefer `Write`, `FadeIn`, `GrowFromCenter`, `TransformMatchingTex` over abrupt cuts

#### Equations

Use `MathTex` for all formulas. Always label them:
```python
formula = MathTex(r"K_{ij} \sim \text{NB}(\mu_{ij},\, \alpha_i)", font_size=36)
label   = Text("Count model for gene i, sample j", font_size=22, color=GREY)
label.next_to(formula, DOWN, buff=0.3)
self.play(Write(formula), FadeIn(label, shift=UP*0.2))
self.wait(3)
```

Avoid giant LaTeX walls. Break complex equations into steps using `TransformMatchingTex`.

#### Plots and Charts

For bar charts (e.g. read counts per sample):
```python
chart = BarChart(
    values=[120, 340, 85, 290],
    bar_names=["S1", "S2", "S3", "S4"],
    y_range=[0, 400, 100],
    y_length=4, x_length=6,
    bar_colors=[BLUE, BLUE, GREEN, GREEN],
)
self.play(Create(chart))
```

For axes / distribution curves:
```python
axes = Axes(x_range=[0, 20, 2], y_range=[0, 0.15, 0.05],
            x_length=7, y_length=4,
            axis_config={"include_numbers": True})
curve = axes.plot(lambda x: some_pmf(x), color=BLUE)
self.play(Create(axes), Create(curve))
```

#### Arrows and Annotations

Use `CurvedArrow` or `Arrow` to point at specific parts of an equation:
```python
arrow = Arrow(start=label.get_top(), end=formula[0][3].get_bottom(),
              color=YELLOW, buff=0.1)
self.play(GrowArrow(arrow))
```

#### Common Patterns for Biology Concepts

**Showing overdispersion (Poisson vs NB)**:
```python
# Draw two distribution curves on same axes, animate adding variance
# Poisson: mean = variance → tight curve
# NB: mean < variance → wider curve
# Highlight the gap with a BraceBetweenPoints
```

**Workflow / pipeline diagram**:
```python
steps = ["Raw counts", "Size factors", "Dispersion", "GLM fit", "Wald test", "p-values"]
boxes = VGroup(*[RoundedRectangle(...).add(Text(s)) for s in steps])
boxes.arrange(RIGHT, buff=0.5)
arrows = VGroup(*[Arrow(boxes[i].get_right(), boxes[i+1].get_left()) for i in range(len(boxes)-1)])
# Animate one step at a time with color highlighting
```

**Normalization intuition**:
```python
# Show two bar charts: raw counts (imbalanced) → normalized counts (balanced)
# Use Transform or ReplacementTransform between the two charts
```

#### Render Command (no Singularity)

```bash
manim -pqh animation.py SceneName        # single scene
manim -pqh animation.py                  # all scenes (creates separate videos)
# -p = preview, -q h = high quality (1080p), use -ql for low quality draft
```

---

### Step 3 — Singularity Definition File (`manim.def`)

Generate this when the user works on HPC / shared clusters or wants a reproducible environment.

```singularity
Bootstrap: docker
From: python:3.11-slim

%labels
    Author  your-name
    Version 1.0
    Description ManimCE rendering environment

%post
    apt-get update && apt-get install -y --no-install-recommends \
        ffmpeg \
        libcairo2-dev \
        libpango1.0-dev \
        texlive-latex-base \
        texlive-latex-extra \
        texlive-fonts-recommended \
        texlive-science \
        dvipng \
        cm-super \
        && rm -rf /var/lib/apt/lists/*

    pip install --no-cache-dir manim==0.18.1 numpy

%environment
    export LC_ALL=C
    export MANIMGL_DISABLE_CACHING=1

%runscript
    exec manim "$@"
```

Build and run:
```bash
singularity build manim.sif manim.def
singularity run manim.sif -pqh animation.py AllScenes
```

---

### Step 4 — Narration Script (`script.md`)

The script is the text a human narrator (or TTS) reads while the animation plays.

#### Format

```markdown
# [Video Title] — Narration Script

**Total estimated duration**: ~5 minutes  
**Target audience**: Students with no statistics/bioinformatics background

---

## Scene 1 — Hook / Motivation
**[Visual]**: Title card fades in. Background shows abstract gene expression heatmap.  
**[Duration]**: ~30 seconds

**Narrator**:
Imagine you have two samples of cells — one healthy, one diseased. You sequence
the RNA from both. Now you have thousands of numbers. The question is: which genes
are *actually* changing between conditions, and which differences are just noise?
This is the problem that DESeq2 was built to solve.

---

## Scene 2 — ...
```

#### Script Writing Rules

- **One sentence = one idea**. No paragraph should exceed 3 sentences.
- **Never read the equation out loud** as symbols. Say "the mean of gene i in sample j" not "mu sub i j".
- **Pause cues**: add `[PAUSE 2s]` after revealing a key formula or concept.
- **"You" language**: address the student directly ("notice how...", "you can see that...").
- **Analogies first**: always give a real-world analogy before introducing the math.
- **Duration annotations**: each scene block should have an estimated duration so total adds up correctly.
- **[Visual] tags**: describe what's on screen at that moment so speaker and animation stay in sync.

---

## Quality Checklist Before Delivering Code

- [ ] Every scene has a title card
- [ ] No scene longer than ~90 seconds of animation (check `self.wait()` totals)
- [ ] All `MathTex` strings tested for LaTeX validity (common error: unescaped `\`)
- [ ] No two consecutive scenes use the same opening animation type
- [ ] Script narration time matches animation time (rough check: 130 words ≈ 60s)
- [ ] Color palette is consistent across all scenes
- [ ] Singularity `.def` file matches ManimCE version used in `animation.py`
- [ ] Each script section has a `[Visual]` tag and a `[Duration]` annotation

---

## Common ManimCE Errors to Avoid

| Error | Fix |
|---|---|
| `LaTeX Error: undefined` | Escape backslashes: `r"\mu"` not `"\mu"` |
| `AttributeError: 'Axes' has no 'get_graph'` | Use `.plot()` not `.get_graph()` in ManimCE |
| Animation feels rushed | Add `self.wait(1)` between every major step |
| Text overflows screen | Use `font_size=28` max for body text; scale with `.scale()` |
| Colors look wrong | Use ManimCE named constants (`BLUE`, `YELLOW`) not hex directly in mobjects |
| `BarChart` bars invisible | Check `y_range` — values must fall within it |