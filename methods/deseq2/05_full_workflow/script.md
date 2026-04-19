# DESeq2 — Módulo 05: Workflow Completo
# Guión de narración

**Duración objetivo:** 4–5 minutos  
**Tono:** Cierre. El estudiante ya conoce todas las piezas; aquí las conecta.

---

## Escena 1 — PipelineSummaryScene

[Visual] Pipeline completo con 7 cajas conectadas. Cada caja se ilumina en amarillo mientras se explica. Al final, todo brilla junto.

[Duration] ~1:30

**Narración:**

Ya tienes el mapa completo. Vamos a conectar todas las piezas.

El análisis con DESeq2 empieza con los raw counts: la tabla de conteos crudos, un número por gen y por muestra, que sale directamente del alineador.

El primer paso es calcular los size factors —Módulo 02. Esto corrige las diferencias de profundidad de secuenciación entre muestras. Sin esta corrección, estaríamos comparando vasos de distintos tamaños.

El segundo paso es estimar la dispersión —Módulo 03. DESeq2 ajusta la dispersión de cada gen usando la tendencia global de todos los genes. Genes con poca información se acercan a la tendencia. Esto es el shrinkage.

Con esas dispersiones, DESeq2 ajusta un modelo estadístico —la Binomial Negativa Generalizada (NB GLM)— para estimar el LFC de cada gen.

Luego aplica el test de Wald —Módulo 04: calcula el z-statistic dividiendo el LFC entre su error estándar, y obtiene un p-valor por gen.

Finalmente, corrige los p-valores con Benjamini-Hochberg para controlar los falsos positivos. El resultado final es una tabla con LFC, p-valor y q-valor para cada gen.

---

## Escena 2 — VolcanoPlotScene

[Visual] 200 puntos aparecen animados. Eje X = LFC, eje Y = -log10(p-adj). Líneas de corte. Colores: verde (upregulated), rojo (downregulated), gris (no significativo). Leyenda.

[Duration] ~1:20

**Narración:**

La forma más habitual de visualizar estos resultados es el volcano plot.

Cada punto es un gen. El eje horizontal muestra el Log2 Fold Change —cuánto y en qué dirección cambió. El eje vertical muestra el -log10 del p-valor ajustado —cuán significativo es el cambio. Cuanto más arriba, más significativo.

Los genes que nos interesan están en las esquinas superiores. Arriba a la derecha: genes significativamente subidos —upregulated. Arriba a la izquierda: genes significativamente bajados —downregulated. Los puntos grises en el centro son cambios que no son lo suficientemente grandes o no son lo suficientemente significativos.

Las líneas de corte delimitan los umbrales: horizontal para el p-adj, verticales para el LFC mínimo.

Este gráfico resume en segundos lo que tardó horas en calcularse.

---

## Escena 3 — InterpretationScene

[Visual] Tabla de 3 genes con LFC y p-adj. Interpretación biológica de cada uno. Mensajes de cierre.

[Duration] ~1:10

**Narración:**

Veamos cómo interpretar los resultados concretos.

GENE_1 tiene un LFC de +3.2 y un p-adj menor que 0.001. Muy subido, muy significativo. Podría ser un oncogén que el tratamiento activa.

GENE_2 tiene un LFC de -1.8 y un p-adj de 0.003. Bajado de forma significativa. Un candidato a gen supresor inhibido.

GENE_3 tiene un LFC de +0.3 y un p-adj de 0.42. El cambio es pequeño y el p-adj es alto. No hay evidencia de cambio real. Es ruido de fondo.

Ahora sabes exactamente qué hizo DESeq2 con tus datos: normalizó por profundidad, estimó la variabilidad biológica de forma robusta, calculó la magnitud de cada cambio, y decidió estadísticamente cuáles son reales.

Los números tienen una historia biológica detrás. Y ahora tienes las herramientas para leerla.

---

## Resumen del módulo

| Paso | Qué hace | Módulo |
|---|---|---|
| Raw counts | Punto de partida | — |
| Size factors | Corrige profundidad de secuenciación | 02 |
| Dispersión + shrinkage | Estima variabilidad biológica de forma robusta | 03 |
| NB GLM fit | Modelo estadístico con los parámetros estimados | 03 |
| Wald test | z = LFC/SE → p-valor por gen | 04 |
| BH correction | Controla falsos positivos (FDR) | 04 |
| Results | Tabla LFC + p-adj → volcano plot | — |
