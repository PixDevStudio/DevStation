COLORS = {
    "background": "#101419",
    "primary": "#60E5C6",
    "text": "#EFF4FA",
    "surface": "#181E26",
    "border": "#2A323D",
    "disabled": "#687586",
    "color_text_muted": "#8795A8",
    "color_surface_raised": "#222B36",
    "color_accent_surface": "#173632",
    "color_accent_surface_hover": "#204740",
    "color_accent_hover": "#83EFD6",
    "color_accent_pressed": "#46C8AA",
    # Text
    "color_text_secondary": "#A2AFBF",

    # Surfaces
    "color_surface_hover": "#283340",

    # Borders
    "color_border_hover": "#3C4B5D",

    # Status
    "color_warning": "#FFBC72",
    "color_danger": "#FF897F",
    "color_info": "#88B6FF",

    # Danger
    "color_danger_surface": "#40252A",
    "color_danger_border": "#65343A",

    
}

BORDERS = {
    "border_default": f"1px solid {COLORS['border']}",
    "border_hover": f"1px solid {COLORS['color_border_hover']}",
    "border_focus": f"1px solid {COLORS['primary']}",
    "border_focus_inverse": f"1px solid {COLORS['background']}",
    "border_danger": f"1px solid {COLORS['color_danger_border']}",
    "border_transparent": "1px solid transparent",
    "border_none": "none",
}

# ==========================================================
# FONT SIZES
# ==========================================================

FONTSIZE = {
    "font_size_xxs": "10px",
    "font_size_xs": "11px",
    "font_size_sm": "12px",
    "font_size_base": "13px",
    "font_size_md": "14px",
    "font_size_lg": "16px",
    "font_size_xl": "18px",
    "font_size_2xl": "20px",
    "font_size_3xl": "24px",
    "font_size_4xl": "26px",
    "font_size_5xl": "28px",
    "font_size_6xl": "32px",
    "font_size_7xl": "36px",
    "font_size_8xl": "48px",
}
# ==========================================================
# BORDER RADIUS
# ==========================================================

RADIUS = {
    "radius_none": "0px",
    "radius_xs": "4px",
    "radius_sm": "6px",
    "radius_md": "8px",
    "radius_lg": "12px",
    "radius_xl": "16px",
    "radius_2xl": "24px",
}
# ==========================================================
# SPACING
# ==========================================================

SPACING = {
    "spacing_0": "0px",
    "spacing_2": "2px",
    "spacing_4": "4px",
    "spacing_6": "6px",
    "spacing_8": "8px",
    "spacing_9": "9px",
    "spacing_10": "10px",
    "spacing_12": "12px",
    "spacing_14": "14px",
    "spacing_16": "16px",
    "spacing_20": "20px",
    "spacing_24": "24px",
    "spacing_28": "28px",
    "spacing_32": "32px",
    "spacing_40": "40px",
    "spacing_48": "48px",
    "spacing_64": "64px",
}

FONT_FAMILY = {
    "font_family_primary": '"Inter", "Segoe UI", "Sans-Serif"',
    "font_family_mono": '"JetBrains Mono", "Consolas"',
}

FONT_WEIGHT = {
    "font_weight_normal": "normal",
    "font_weight_bold": "bold",
}

# ==========================================================
# DESIGN TOKENS
# ==========================================================

DESIGN_TOKENS = {
    **COLORS,
    **BORDERS,
    **FONTSIZE,
    **FONT_FAMILY,
    **FONT_WEIGHT,
    **RADIUS,
    **SPACING,
}