## Prompts de módulos — DESeq2

### Módulo 01 — Motivación

```
Lee el CLAUDE.md. Vamos a generar methods/deseq2/01_motivation/.

Este módulo responde la pregunta: "¿Por qué no basta con comparar los números directamente?"
Es el primer contacto del estudiante con el problema que DESeq2 resuelve.

Genera methods/deseq2/01_motivation/animation.py con estas tres scenes:

1. MotivationScene
   Muestra dos condiciones (control vs tratamiento) con barras de counts para 5 genes.
   Algunas diferencias son grandes, otras pequeñas. Pregunta visual animada:
   ¿cuáles son cambios reales y cuáles son ruido? Termina con la pregunta en pantalla.

2. SequencingDepthProblemScene
   Dos muestras: mismos 4 genes, pero una muestra tiene el doble de reads totales.
   Anima cómo los counts crudos parecen distintos aunque la biología sea idéntica.
   Mensaje final: "El tamaño de la librería contamina la comparación."

3. OverdispersionScene
   Dibuja una distribución Poisson (mean=variance, curva estrecha) y luego superpone
   datos reales de RNA-seq más dispersos. Anima la diferencia con un BraceBetweenPoints.
   Introduce la Binomial Negativa como solución con dos parámetros.

Importa desde shared/ donde corresponda. Para que shared/ sea accesible añade al inicio:
  import sys
  from pathlib import Path
  sys.path.insert(0, str(Path(__file__).parents[3]))

Genera también methods/deseq2/01_motivation/script.md sincronizado escena por escena.
Incluye analogía cotidiana para cada concepto. Duración objetivo: 3-4 minutos.

Compila MotivationScene en baja calidad y corrige errores hasta que salga limpio.
```

### Módulo 02 — Normalización y Size Factors

```
Lee el CLAUDE.md. Genera methods/deseq2/02_normalization/.

Concepto central: antes de comparar, hay que corregir por la profundidad de secuenciación.

Scenes:

1. LibrarySizeIntuitionScene
   Analogía visual: dos vasos de agua de distinto tamaño con la misma cantidad de sal.
   Misma concentración, distinto volumen → distinta cantidad absoluta. Conecta con
   reads de RNA-seq: mismo gen, distinto total de reads.

2. SizeFactorCalculationScene
   Muestra la fórmula del size factor de DESeq2 (ratio vs media geométrica).
   Anima el cálculo paso a paso con 3 genes y 2 muestras. Muestra la tabla antes y después.

3. NormalizationResultScene
   Gráfico de barras antes de normalizar (alturas distintas por profundidad) →
   Transform animado → gráfico normalizado (las barras biológicamente iguales se alinean).

Script con analogía "corregir por el tamaño del vaso antes de comparar líquido".
Duración objetivo: 3-4 minutos. Compila y corrige.
```

### Módulo 03 — Estimación de Dispersión

```
Lee el CLAUDE.md. Genera methods/deseq2/03_dispersion/.

Concepto central: con pocos replicados, la varianza por gen es ruidosa.
DESeq2 "toma prestada" información de todos los genes para mejorar las estimaciones.

Scenes:

1. DispersionDefinitionScene
   Varianza biológica (real, entre individuos) vs técnica (ruido de secuenciación).
   Dos distribuciones animadas: una estrecha (técnica) y una ancha (biológica).
   Introduce alpha_i como el parámetro de dispersión de cada gen.

2. PerGeneProblemScene
   Scatter plot: eje X = media de expresión, eje Y = dispersión estimada por gen.
   Puntos muy dispersos → estimaciones poco fiables con 3 replicados.
   Anima la incertidumbre con barras de error grandes en genes de baja expresión.

3. ShrinkageScene
   Sobre el scatter anterior, dibuja la curva de tendencia (fitted dispersion).
   Anima flechas que empujan los outliers hacia la curva (shrinkage).
   Mensaje: "Genes con poca información se acercan a la tendencia global."

Script con analogía "promediar la experiencia de muchos estudiantes para estimar mejor
lo que le pasará a uno solo". Duración objetivo: 4 minutos. Compila y corrige.
```

### Módulo 04 — Test de Wald y p-valores

```
Lee el CLAUDE.md. Genera methods/deseq2/04_wald_test/.

Concepto central: ¿es el cambio observado suficientemente grande como para no ser ruido?

Scenes:

1. Log2FoldChangeScene
   Qué es el LFC: ratio de medias en escala log2. Por qué log2 (simetría, interpretabilidad).
   Tabla animada: Gen A (LFC=2 → x4), Gen B (LFC=-1 → x0.5), Gen C (LFC=0.1 → casi nada).
   Mensaje: LFC grande no significa significativo si hay mucho ruido.

2. WaldTestScene
   Un gen con su LFC estimado y su error estándar (barra de error animada).
   Calcula el z-statistic = LFC / SE. Muestra la distribución normal estándar.
   Anima el área de la cola que corresponde al p-valor. Umbral de significancia.

3. MultipleTestingScene
   Problema: 20.000 genes, p<0.05 → ~1000 falsos positivos por azar.
   Visualización animada: muchos tests, muchos positivos por azar.
   Benjamini-Hochberg: ordenar p-valores, línea de corte diagonal, genes bajo la línea = FDR.

Script sin fórmulas intimidantes. Analogía del dado cargado para el p-valor,
analogía del detector de aeropuerto para los falsos positivos.
Duración objetivo: 4-5 minutos. Compila y corrige.
```

### Módulo 05 — Workflow completo

```
Lee el CLAUDE.md. Genera methods/deseq2/05_full_workflow/.

Este es el módulo de cierre. El estudiante ya conoce todas las piezas; aquí las conecta.

Scenes:

1. PipelineSummaryScene
   Pipeline completo animado paso a paso:
   Raw counts → Size factors → Dispersion estimation → NB GLM fit → Wald test → BH correction → Results
   Cada paso se ilumina en YELLOW cuando se explica. Los anteriores quedan en BLUE tenue.
   Conecta cada paso con el módulo donde se explicó.

2. VolcanoPlotScene
   Construcción animada de un volcano plot punto a punto (unos 200 puntos).
   Eje X = LFC, eje Y = -log10(p-adj). Líneas de corte animadas.
   Colorear en GREEN los upregulated significativos, RED los downregulated, GREY el resto.
   Cómo leer el plot: arriba-derecha = fuerte y significativo.

3. InterpretationScene
   Tabla de resultados: gen, LFC, p-adj. Tres genes ejemplo con interpretación biológica.
   Mensaje final: "Ahora sabes exactamente qué hizo DESeq2 con tus datos."
   Cierre motivacional: los números tienen una historia biológica detrás.

Script con tono de cierre: "ya tienes el mapa completo".
Duración objetivo: 4-5 minutos. Compila y corrige.
```
