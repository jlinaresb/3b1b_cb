# DESeq2 — Módulo 02: Normalización y Size Factors
# Guión de narración

**Duración objetivo:** 3–4 minutos  
**Concepto central:** Antes de comparar, hay que corregir por la profundidad de secuenciación.

---

## Escena 1 — LibrarySizeIntuitionScene

[Visual] Dos vasos de agua de distinto tamaño. El pequeño (Muestra 1, 10M reads), el grande (Muestra 2, 20M reads). Puntos de sal distribuidos dentro, misma concentración.

[Duration] ~1:00

**Narración:**

Antes de que podamos comparar genes entre muestras, tenemos que resolver un problema práctico.

Imagina que tienes dos vasos de agua con sal disuelta. El vaso grande tiene el doble de volumen que el pequeño. Si los miras por separado, el grande contiene más sal en términos absolutos. Pero la concentración —la cantidad de sal por unidad de agua— es exactamente la misma.

Lo mismo ocurre en RNA-seq. Si una muestra tiene 20 millones de lecturas y otra tiene 10, todos los genes van a parecer el doble de expresados en la primera. No porque la biología sea distinta, sino porque simplemente hay más datos.

Hay que corregir por el tamaño del vaso antes de comparar el líquido.

---

## Escena 2 — SizeFactorCalculationScene

[Visual] Fórmula del size factor. Tabla animada con 3 genes y 2 muestras, calculando media geométrica y ratios. Los size factors aparecen al final.

[Duration] ~1:20

**Narración:**

¿Cómo calcula DESeq2 este factor de corrección? Con lo que se llama el size factor.

La idea es brillante en su simplicidad. Para cada gen, calculamos la raíz cuadrada del producto de sus counts en ambas muestras —la media geométrica. Luego calculamos el ratio entre cada muestra y esa media geométrica. El size factor de cada muestra es la mediana de todos esos ratios.

¿Por qué la mediana y no la media? Porque queremos ignorar los genes que cambian de verdad —los que son outliers biológicos. La mediana es robusta frente a esos casos extremos.

El resultado es un número por muestra. Si el size factor de una muestra es 0.7, significa que esa muestra tenía proporcionalmente menos lecturas y hay que multiplicar sus counts por 1/0.7 para compararla justamente.

---

## Escena 3 — NormalizationResultScene

[Visual] Gráficos de barras antes de normalizar: M2 tiene el doble de altura. Flecha con "÷ size factor". Gráficos después: las barras se alinean.

[Duration] ~0:50

**Narración:**

El efecto es inmediato y claro. Antes de normalizar, la Muestra 2 parece tener el doble de expresión en todos los genes —incluyendo los que biológicamente no cambian. Es una ilusión creada por la profundidad de secuenciación.

Después de dividir por el size factor, las barras se alinean. Ahora estamos comparando concentraciones, no volúmenes totales.

A partir de este punto, DESeq2 trabaja con counts normalizados. Todos los análisis posteriores —la estimación de dispersión y el test estadístico— se construyen sobre esta base corregida.

---

## Resumen del módulo

| Concepto | Clave |
|---|---|
| Size factor | Mediana de (counts del gen / media geométrica entre muestras) |
| Por qué mediana | Robusta frente a genes que cambian de verdad |
| Resultado | Counts comparables entre muestras con distinta profundidad |
