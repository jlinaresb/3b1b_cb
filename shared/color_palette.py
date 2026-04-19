from manim import ManimColor

PALETTE = {
    "emphasis":     "#FFD700",  # YELLOW — key terms
    "upregulated":  "#00C875",  # GREEN  — positive values
    "downregulated":"#FF4444",  # RED    — negative values
    "neutral_data": "#4A9EFF",  # BLUE   — neutral data
    "equation":     "#FFFFFF",  # WHITE  — equations
    "annotation":   "#AAAAAA",  # GREY   — secondary annotations
}

EMPHASIS      = ManimColor(PALETTE["emphasis"])
UPREGULATED   = ManimColor(PALETTE["upregulated"])
DOWNREGULATED = ManimColor(PALETTE["downregulated"])
NEUTRAL_DATA  = ManimColor(PALETTE["neutral_data"])
EQUATION      = ManimColor(PALETTE["equation"])
ANNOTATION    = ManimColor(PALETTE["annotation"])
