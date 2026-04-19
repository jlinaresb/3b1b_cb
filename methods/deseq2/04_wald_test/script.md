# DESeq2 — Módulo 04: Test de Wald y p-valores
# Guión de narración

**Duración objetivo:** 4–5 minutos  
**Concepto central:** ¿Es el cambio observado suficientemente grande como para no ser ruido?

---

## Escena 1 — Log2FoldChangeScene

[Visual] Explicación del log2. Tabla animada con 3 genes: LFC grande (Gen A), LFC negativo (Gen B), LFC casi nulo (Gen C).

[Duration] ~1:10

**Narración:**

Ya tenemos los datos normalizados. Ya sabemos cuánta dispersión tiene cada gen. Ahora la pregunta es: ¿qué genes cambian de verdad entre condiciones?

El primer paso es medir el cambio. DESeq2 usa el Log2 Fold Change, o LFC.

El Fold Change es simplemente el ratio entre la expresión en tratamiento y en control. Si un gen tiene 480 counts en tratamiento y 120 en control, el fold change es 4. Subió cuatro veces.

Usamos la escala log2 porque tiene una propiedad muy útil: es simétrica. Un LFC de +1 significa que el gen se duplicó. Un LFC de -1 significa que se redujo a la mitad. En escala lineal, "subir el doble" (×2) y "bajar a la mitad" (×0.5) son números muy distintos. En log2, son +1 y -1. Mucho más fácil de interpretar.

Pero cuidado: un LFC grande no significa que el cambio sea estadísticamente significativo. Si hay mucho ruido, incluso un LFC de 3 puede ser puro azar.

---

## Escena 2 — WaldTestScene

[Visual] Un gen con su LFC y su barra de error (SE). Cálculo del z-statistic. Distribución normal con las colas sombreadas como p-valor.

[Duration] ~1:30

**Narración:**

Para saber si un cambio es real, necesitamos ponerlo en contexto del ruido.

DESeq2 calcula, para cada gen, el LFC estimado y su error estándar —cuánta incertidumbre hay en esa estimación. Con esos dos números, calcula el z-statistic: simplemente divide el LFC entre el error estándar.

Un z de 3 significa que el LFC estimado es 3 veces mayor que su propia incertidumbre. Eso es una señal fuerte. Un z de 0.5 significa que el LFC es menor que el ruido. No podemos confiar en él.

Bajo la hipótesis nula —que el gen no cambia de verdad— el z-statistic sigue una distribución normal estándar. El p-valor es el área de las colas: la probabilidad de obtener un z tan extremo o más por puro azar.

Es como tirar un dado cargado. Si sacas 6 una vez, puede ser suerte. Si sacas 6 diez veces seguidas, algo raro está pasando. El p-valor te dice exactamente qué tan raro es lo que observas.

---

## Escena 3 — MultipleTestingScene

[Visual] Grid de ~120 puntos representando genes. Los falsos positivos (p<0.05 por azar) se iluminan en rojo. Explicación de Benjamini-Hochberg en 3 pasos.

[Duration] ~1:20

**Narración:**

Aquí viene el último problema. Y es un problema serio.

En un experimento de RNA-seq típico, hacemos tests estadísticos para 15.000 o 20.000 genes a la vez. Si usamos el umbral clásico de p menor que 0.05, esperamos que el 5% de los genes salga significativo por puro azar —aunque no haya ningún cambio biológico real. Con 20.000 genes, eso son 1.000 falsos positivos.

Es como un detector de aeropuerto con una tasa de falsa alarma del 5%. Si pasan 20.000 personas, 1.000 sonarán sin llevar nada.

La solución es la corrección de Benjamini-Hochberg, que controla el FDR —la tasa de falsos descubrimientos.

El procedimiento es sencillo: primero ordenas todos los p-valores de menor a mayor. Luego trazas una línea de corte diagonal, que representa el máximo p-valor aceptable para cada posición en el ranking. Los genes que quedan por debajo de esa línea son los que reportas como significativos.

El resultado es el q-valor o p-adj. Si el p-adj de un gen es menor que 0.05, significa que esperamos que como máximo el 5% de los genes que reportamos como significativos sean falsos positivos.

---

## Resumen del módulo

| Concepto | Clave |
|---|---|
| LFC | log2(tratamiento / control) — simétrico e interpretable |
| z-statistic | LFC / SE — señal relativa al ruido |
| p-valor | Probabilidad de ver este z por azar si no hay cambio real |
| Benjamini-Hochberg | Controla la fracción de falsos positivos entre los significativos (FDR) |
