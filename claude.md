# Claude Code — Proyecto: 3b1b_CB


## CLAUDE.md (copia esto a la raíz del proyecto)

```markdown
# 3b1b_CB

Proyecto para generar material docente animado con ManimCE. Cada método de biología
computacional se descompone en módulos pedagógicos independientes. Cada módulo produce
dos archivos: animation.py (código ManimCE ejecutable) y script.md (guión de narración).

## Stack
- Python 3.11 + ManimCE 0.18.1
- Singularity para renderizado reproducible en HPC
- LaTeX requerido para MathTex (incluido en el container Singularity)

## Estructura del proyecto

3b1b_CB/
├── CLAUDE.md                  ← este archivo
├── manim.def                  ← Singularity container (único para todo el proyecto)
├── README.md
├── shared/
│   ├── color_palette.py       ← constantes de color compartidas por todos los métodos
│   ├── base_scenes.py         ← clases reutilizables (TitleScene, TransitionScene, etc.)
│   └── utils.py               ← helpers: distribution curves, bar chart wrappers, etc.
├── methods/
│   ├── deseq2/
│   │   ├── 01_motivation/
│   │   │   ├── animation.py
│   │   │   └── script.md
│   │   ├── 02_normalization/
│   │   ├── 03_dispersion/
│   │   ├── 04_wald_test/
│   │   └── 05_full_workflow/
│   └── [metodo_nuevo]/        ← misma estructura para cada método futuro
├── papers/                    ← PDFs de referencia (no se modifican)
└── media/                     ← output autogenerado por Manim (no editar, en .gitignore)

## Reglas de calidad (NO negociables)

1. Todo animation.py debe compilar limpio antes de entregarse:
   `manim -ql animation.py NombreDeScene 2>&1 | head -30`
2. Cada Scene class tiene su propio título animado al inicio
3. Nunca mostrar ecuaciones sin su explicación verbal en el script
4. Las animaciones revelan información de forma progresiva (nunca todo a la vez)
5. El script.md tiene etiquetas [Visual] y [Duration] en cada sección
6. config.background_color = "#1a1a2e" en todos los archivos
7. Paleta de colores global (importar desde shared/color_palette.py):
   - YELLOW  → énfasis y términos clave
   - GREEN   → valores positivos / upregulated
   - RED     → valores negativos / downregulated
   - BLUE    → datos neutros
   - WHITE   → ecuaciones
   - GREY    → anotaciones secundarias
8. Importar siempre las clases base de shared/base_scenes.py cuando corresponda
9. Un módulo por concepto — nunca mezclar dos conceptos distintos en el mismo animation.py
10. El numbered prefix (01_, 02_...) refleja el orden pedagógico recomendado

## Audiencia objetivo

Estudiantes de biología o biomedicina, tercer año de grado o máster.
Sin experiencia en estadística ni programación.
Conocen RNA-seq a nivel conceptual pero no el análisis estadístico.

## Comandos útiles

# Compilar una scene en baja calidad (iteración rápida)
manim -ql methods/deseq2/01_motivation/animation.py MotivationScene

# Compilar todo un módulo en alta calidad
manim -qh methods/deseq2/01_motivation/animation.py

# Con Singularity (HPC o entorno controlado)
singularity run manim.sif -qh methods/deseq2/01_motivation/animation.py

# Ver output
ls media/videos/animation/
```





---

## Notas operativas

### Antes de empezar
- [ ] `pip install manim` para testing local, o construir el container: `singularity build manim.sif manim.def`
- [ ] Verificar LaTeX: `latex --version` (requerido para MathTex)
- [ ] Añadir `media/` al `.gitignore`

### Ciclo de trabajo recomendado
1. Claude Code genera `animation.py`
2. Ejecutas: `manim -ql animation.py NombreScene`
3. Si hay errores, los pegas de vuelta: `"corrige este error: [error]"`
4. Cuando compile, ves el video en baja calidad para revisar el contenido
5. Si el contenido es correcto: `manim -qh animation.py NombreScene`
6. Revisas `script.md` y ajustas timings a mano si la animación va más rápida/lenta

### Errores frecuentes
- **LaTeX undefined**: usar siempre raw strings `r"\mu"` no `"\mu"`
- **Axes.get_graph no existe**: en ManimCE es `.plot()`, no `.get_graph()`
- **Audio**: ManimCE no genera audio. Para mezclar narración:
  `ffmpeg -i video.mp4 -i narration.wav -c:v copy -c:a aac output.mp4`
- **Imports de shared/**: añadir al inicio de cada animation.py:
  ```python
  import sys
  from pathlib import Path
  sys.path.insert(0, str(Path(__file__).parents[3]))
  from shared.color_palette import *
  from shared.base_scenes import MethodTitleScene
  ```