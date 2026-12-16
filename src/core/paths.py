"""Gestion centralisée des chemins de DevStation."""

from pathlib import Path

# Répertoires principaux
ROOT_DIR = Path(__file__).resolve().parents[2]
SRC_DIR = ROOT_DIR / "src"
ASSETS_DIR = ROOT_DIR / "assets"

# Répertoires des ressources
ICONS_DIR = ASSETS_DIR / "icons"
LOGOS_DIR = ICONS_DIR / "logos"
IMAGES_DIR = ASSETS_DIR / "images"
UI_DIR = SRC_DIR / "ui"
STYLES_DIR = SRC_DIR / "styles"

# Composants Graphiques De Bases
GREEN_LOGO = LOGOS_DIR / "green_Logo.png"
RED_LOGO = LOGOS_DIR / "red_Logo.png"
# Fichiers principaux
MAIN_WINDOW_UI = UI_DIR / "main_window.ui"
MAIN_STYLESHEET = STYLES_DIR / "main.qss"
APP_ICON = GREEN_LOGO
