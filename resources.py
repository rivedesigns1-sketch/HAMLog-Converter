"""
HAMLog Converter
Resource Manager

Centralizes access to application resources.
"""

from pathlib import Path

# Root folder of the project
ROOT_DIR = Path(__file__).resolve().parent

# Assets
ASSETS_DIR = ROOT_DIR / "assets"

# Images
IMAGES_DIR = ASSETS_DIR / "images"

# Icons
ICONS_DIR = ASSETS_DIR / "icons"

# Resources
LOGO = IMAGES_DIR / "logo.png"

ICON_PNG = ICONS_DIR / "icon.png"
ICON_ICO = ICONS_DIR / "icon.ico"
ICON_ICNS = ICONS_DIR / "icon.icns"