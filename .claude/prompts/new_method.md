## Cómo añadir un método nuevo

Cuando quieras generar material para un método distinto (PCA, GSEA, AlphaFold, etc.),
usa esta plantilla de prompt de arranque:

```
Lee el CLAUDE.md. Vamos a crear un nuevo método: [NOMBRE_MÉTODO].

Crea la carpeta methods/[nombre_metodo]/ con la misma estructura que deseq2/:
módulos numerados, cada uno con animation.py + script.md.

Antes de generar código, propónme un plan pedagógico:
- ¿Cuál es el problema que resuelve este método?
- ¿Qué conceptos matemáticos son clave?
- ¿En cuántos módulos lo dividirías y qué cubriría cada uno?
- ¿Qué analogías cotidianas usarías?

Espera mi aprobación del plan antes de escribir código.
```
