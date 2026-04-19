# bioedu-manim

Material docente animado con ManimCE para métodos de biología computacional.
Cada método se descompone en módulos pedagógicos independientes dirigidos a estudiantes de biología sin experiencia estadística.

## Estructura

```
bioedu-manim/
├── shared/
│   ├── color_palette.py   — colores globales del proyecto
│   ├── base_scenes.py     — MethodTitleScene, SummaryScene
│   └── utils.py           — make_bar_chart, plot_distribution, highlight_box
├── methods/
│   └── deseq2/
│       ├── 01_motivation/
│       ├── 02_normalization/
│       ├── 03_dispersion/
│       ├── 04_wald_test/
│       └── 05_full_workflow/
├── manim.def              — Singularity container (HPC)
└── render_all.sh          — renderiza y concatena el video completo
```

Cada módulo contiene `animation.py` (código ManimCE) y `script.md` (guión de narración).

## Requisitos

```bash
python -m venv .venv
source .venv/bin/activate
pip install manim scipy numpy
```

Para LaTeX (necesario en HPC con alta calidad): usar el container Singularity.

## Uso rápido

```bash
# Una escena en baja calidad
.venv/bin/manim -ql methods/deseq2/01_motivation/animation.py MotivationScene

# Todo un módulo
.venv/bin/manim -ql methods/deseq2/01_motivation/animation.py

# Video completo (requiere ffmpeg)
./render_all.sh          # baja calidad
./render_all.sh -qh      # alta calidad
```

El video concatenado queda en `media/deseq2_completo.mp4`.

## Métodos disponibles

### DESeq2 — Análisis diferencial de expresión génica

| Módulo | Concepto |
|--------|---------|
| 01 — Motivación | ¿Por qué no basta comparar números directamente? |
| 02 — Normalización | Size factors y corrección por profundidad de secuenciación |
| 03 — Dispersión | Estimación robusta de varianza con shrinkage |
| 04 — Test de Wald | LFC, z-statistic, p-valores y corrección por tests múltiples |
| 05 — Workflow completo | Pipeline end-to-end, volcano plot e interpretación |

## Container Singularity (HPC)

```bash
singularity build manim.sif manim.def
singularity run manim.sif -qh methods/deseq2/01_motivation/animation.py MotivationScene
```
