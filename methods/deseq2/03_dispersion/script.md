# DESeq2 — Módulo 03: Estimación de Dispersión
# Guión de narración

**Duración objetivo:** 4 minutos  
**Concepto central:** Con pocos replicados, la varianza por gen es ruidosa. DESeq2 "toma prestada" información de todos los genes para mejorar las estimaciones.

---

## Escena 1 — DispersionDefinitionScene

[Visual] Dos distribuciones superpuestas: una estrecha (ruido técnico), una ancha (variabilidad biológica). Fórmula de alpha_i al final.

[Duration] ~1:10

**Narración:**

Hemos corregido por la profundidad de secuenciación. Pero queda otro problema: la variabilidad.

Cuando medimos la expresión de un gen en varias muestras del mismo tipo, los valores no son idénticos. Hay dos fuentes de variación.

La primera es el ruido técnico: pequeñas imprecisiones en el proceso de secuenciación, en la preparación de la librería, en el número de lecturas. Esta variación es pequeña y predecible.

La segunda es la variabilidad biológica: incluso individuos genéticamente idénticos tienen diferencias reales en sus perfiles de expresión. Esta variación es inherente a la biología y mucho más grande.

DESeq2 necesita estimar cuánta varianza extra tiene cada gen, más allá de lo que predice la media. Ese parámetro se llama alpha_i, la dispersión del gen i.

---

## Escena 2 — PerGeneProblemScene

[Visual] Scatter plot: expresión media en X, dispersión estimada en Y. Puntos muy dispersos. Barras de error grandes en genes con baja expresión.

[Duration] ~1:20

**Narración:**

Aquí está el problema central del módulo.

Si intentamos estimar la dispersión de cada gen por separado, usando solo los 3 o 4 replicados que tenemos en un experimento típico, las estimaciones son muy ruidosas.

Piénsalo así: imagina que quieres estimar la estatura media de los estudiantes de una clase, pero solo puedes medir a 3 personas. Tu estimación podría estar muy lejos de la realidad, dependiendo de quiénes escogiste.

Con 3 replicados por gen, la dispersión estimada puede variar enormemente. Los genes con baja expresión son especialmente problemáticos: un solo count fuera de lo normal infla la estimación drásticamente.

¿La solución? No estimar cada gen de forma aislada.

---

## Escena 3 — ShrinkageScene

[Visual] Mismo scatter plot. Aparece la curva de tendencia global. Flechas empujando outliers hacia la curva.

[Duration] ~1:10

**Narración:**

La solución de DESeq2 se llama shrinkage —encogimiento hacia la media.

La idea es que todos los genes comparten una tendencia común: los genes con baja expresión tienden a tener mayor dispersión, y los genes muy expresados tienden a tener menor dispersión. Esta tendencia global se puede estimar con mucha precisión usando todos los genes a la vez.

Entonces, en lugar de quedarte con la estimación ruidosa de cada gen individual, DESeq2 "encoge" esa estimación hacia la tendencia global. Cuanta menos información tenemos de un gen —pocos counts, alta varianza— más se empuja hacia la curva.

Es como promediar la experiencia de muchos estudiantes para estimar mejor lo que le pasará a uno solo. Si un estudiante sacó un 10 en un solo examen, no concluimos que es un genio; tomamos en cuenta cómo le fue al resto de la clase.

El resultado son estimaciones de dispersión más fiables, especialmente para los genes con pocos datos. Con estas estimaciones, DESeq2 puede hacer pruebas estadísticas más precisas.

---

## Resumen del módulo

| Concepto | Clave |
|---|---|
| alpha_i | Dispersión del gen i — varianza extra más allá de la media |
| Problema | 3 replicados → estimaciones individuales muy ruidosas |
| Shrinkage | Empujar las estimaciones hacia la tendencia global de todos los genes |
| Resultado | Dispersiones más fiables para el test estadístico posterior |
