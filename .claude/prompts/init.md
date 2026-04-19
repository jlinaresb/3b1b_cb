## Prompt de sesión inicial — Arrancar el proyecto desde cero

```
Lee el CLAUDE.md de este proyecto.

Vamos a arrancar la infraestructura base antes de generar el primer módulo.
Genera los siguientes archivos:

1. shared/color_palette.py
   Constantes de color para ManimCE consistentes con la paleta del proyecto.
   Exporta: PALETTE dict y las constantes EMPHASIS, UPREGULATED, DOWNREGULATED,
   NEUTRAL_DATA, EQUATION, ANNOTATION como colores ManimCE.

2. shared/base_scenes.py
   Clases reutilizables:
   - MethodTitleScene(Scene): muestra el nombre del método y el módulo animados,
     acepta method_name y module_title como parámetros de clase.
   - SummaryScene(Scene): lista de puntos clave con animación secuencial,
     acepta key_points: list[str].

3. shared/utils.py
   Funciones helper:
   - make_bar_chart(values, names, colors): wrapper de BarChart con defaults del proyecto
   - plot_distribution(axes, func, color, label): dibuja una curva con etiqueta
   - highlight_box(mobject, color): añade un rectángulo de énfasis alrededor de un objeto

4. manim.def
   Singularity definition file para ManimCE 0.18.1 con todas las dependencias:
   ffmpeg, Cairo, Pango, texlive completo, dvipng, cm-super.

Después de generar estos archivos, compila un test mínimo para verificar que
shared/base_scenes.py no tiene errores de importación:
  python -c "from shared.base_scenes import MethodTitleScene, SummaryScene; print('OK')"

Cuando todo compile, dime que estoy listo para generar el primer módulo.
```
