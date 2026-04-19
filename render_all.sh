#!/usr/bin/env bash
set -e

QUALITY=${1:--ql}   # pasa -qh para alta calidad
PYTHON=.venv/bin/manim

MODULES=(
  methods/deseq2/01_motivation/animation.py
  methods/deseq2/02_normalization/animation.py
  methods/deseq2/03_dispersion/animation.py
  methods/deseq2/04_wald_test/animation.py
  methods/deseq2/05_full_workflow/animation.py
)

# 1. Renderizar todas las escenas de cada módulo
for mod in "${MODULES[@]}"; do
  echo "==> Renderizando $mod"
  $PYTHON "$QUALITY" "$mod"
done

# 2. Buscar todos los MP4 generados en orden y construir lista para ffmpeg
MEDIA_DIR="media/videos/animation"
# Resolución depende de la calidad elegida
if [[ "$QUALITY" == "-qh" ]]; then
  RES_DIR=$(ls -d "$MEDIA_DIR"/1080p* 2>/dev/null | head -1)
else
  RES_DIR=$(ls -d "$MEDIA_DIR"/480p* 2>/dev/null | head -1)
fi

LIST_FILE="media/concat_list.txt"
> "$LIST_FILE"

SCENES=(
  MotivationScene
  SequencingDepthProblemScene
  OverdispersionScene
  LibrarySizeIntuitionScene
  SizeFactorCalculationScene
  NormalizationResultScene
  DispersionDefinitionScene
  PerGeneProblemScene
  ShrinkageScene
  Log2FoldChangeScene
  WaldTestScene
  MultipleTestingScene
  PipelineSummaryScene
  VolcanoPlotScene
  InterpretationScene
)

for scene in "${SCENES[@]}"; do
  f="$RES_DIR/${scene}.mp4"
  if [[ -f "$f" ]]; then
    echo "file '$(realpath "$f")'" >> "$LIST_FILE"
  else
    echo "ADVERTENCIA: no encontrado $f"
  fi
done

# 3. Concatenar
OUTPUT="media/deseq2_completo.mp4"
ffmpeg -y -f concat -safe 0 -i "$LIST_FILE" -c copy "$OUTPUT"
echo ""
echo "Video completo en: $OUTPUT"
