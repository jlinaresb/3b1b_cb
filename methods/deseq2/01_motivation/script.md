# DESeq2 — Módulo 01: Motivación
# Guión de narración

**Duración objetivo:** 3–4 minutos  
**Audiencia:** Estudiantes de biología/biomedicina, sin experiencia estadística  
**Pregunta central:** ¿Por qué no basta con comparar los números directamente?

---

## Escena 1 — MotivationScene

[Visual] Aparece el título. Se muestran dos gráficos de barras lado a lado: Control vs Tratamiento, con 5 genes.

[Duration] ~1:00

**Narración:**

Imagina que tienes los resultados de un experimento de RNA-seq. Tienes las células control
y las células tratadas. Y tienes los counts —cuántas veces se leyó cada gen en cada condición.

A primera vista, parece sencillo: si el Gen A tiene 120 counts en control y 480 en tratamiento,
¡es cuatro veces más! Eso es un cambio enorme. Pero el Gen B tiene 45 en control y 48 en
tratamiento. ¿Eso es un cambio real… o es solo ruido?

[Visual] Flechas animadas apuntan a los cambios grandes (A, E) y pequeños (B, C, D). Aparece la pregunta.

Y aquí está el problema: **con los números crudos no podemos responder esa pregunta**.
Necesitamos herramientas estadísticas que separen la señal del ruido.

*Pregunta que queda en pantalla:*  
**¿Cuáles son cambios reales y cuáles son ruido?**

---

## Escena 2 — SequencingDepthProblemScene

[Visual] Dos gráficos de barras: mismos 4 genes, pero Muestra 2 tiene exactamente el doble de counts que Muestra 1.

[Duration] ~1:10

**Narración:**

Antes de hablar de ruido, hay otro problema más básico: el tamaño de la librería.

Piénsalo así: imagina que dos personas están contando coches en una autopista.
Una cuenta durante 30 minutos, la otra durante 60. La segunda va a contar el doble,
no porque pasen más coches, sino porque miró más tiempo.

Exactamente lo mismo ocurre en RNA-seq. Si una muestra tiene el doble de lecturas totales,
todos sus genes van a aparecer con el doble de counts —aunque la biología sea completamente idéntica.

[Visual] Aparece el texto "¡La biología es idéntica!" y luego "×2 por mayor profundidad".

En este ejemplo, la Muestra 2 tiene 20 millones de lecturas y la Muestra 1 tiene 10 millones.
Los counts son exactamente el doble en todos los genes. No hay ningún cambio biológico.

[Visual] Aparece el mensaje final en rojo.

**El tamaño de la librería contamina la comparación.**  
Antes de comparar, hay que corregir por esta diferencia. Eso es exactamente lo que hace
la normalización de DESeq2 —tema del próximo módulo.

---

## Escena 3 — OverdispersionScene

[Visual] Aparecen los ejes. Se dibuja la curva de Poisson, estrecha y simétrica.

[Duration] ~1:20

**Narración:**

Hay un tercer problema, más técnico pero igual de importante: la distribución estadística
de los datos.

Cuando los biólogos empezaron a analizar RNA-seq, usaron la distribución de Poisson.
Es una distribución que modela el conteo de eventos raros, y tiene una propiedad elegante:
la media y la varianza son iguales.

[Visual] Se dibuja la curva más ancha de RNA-seq real superpuesta. Aparecen las llaves de comparación.

Pero cuando tomamos datos reales de RNA-seq, vemos algo distinto. La varianza es mucho mayor
que la media. Los datos son más dispersos de lo que Poisson predice.

Este fenómeno se llama **sobredispersión**. Tiene sentido biológicamente: incluso clones
genéticamente idénticos tienen variabilidad entre ellos. La biología es ruidosa.

[Visual] Aparece el cuadro de la Binomial Negativa con la fórmula.

La solución de DESeq2 es usar la **Binomial Negativa**, que tiene dos parámetros:
- **μ** (mu): la media de expresión del gen
- **α** (alpha): la dispersión —cuánta variabilidad extra existe

Con este modelo, DESeq2 puede hacer inferencia estadística robusta incluso con pocos replicados.
En los próximos módulos veremos cómo estima estos parámetros.

---

## Resumen del módulo

| Problema | Solución en DESeq2 |
|---|---|
| ¿Cambio real o ruido? | Test estadístico (Módulo 04) |
| Distinta profundidad de secuenciación | Size factors (Módulo 02) |
| Sobredispersión biológica | Binomial Negativa + shrinkage (Módulo 03) |
