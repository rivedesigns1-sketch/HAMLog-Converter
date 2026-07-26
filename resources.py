"""
HAMLog Converter
Resource Manager

Centralizes access to application resources.
"""

from pathlib import Path
import sys


def get_base_path():
    """
    Returns the base path of the application.

    Works both in development and
    when bundled with PyInstaller.
    """

    if getattr(sys, "frozen", False):
        return Path(sys._MEIPASS)

    return Path(__file__).resolve().parent


ROOT_DIR = get_base_path()

# -------------------------
# Assets
# -------------------------

ASSETS_DIR = ROOT_DIR / "assets"

# Images
IMAGES_DIR = ASSETS_DIR / "images"

# Icons
ICONS_DIR = ASSETS_DIR / "icons"

# -------------------------
# Resources
# -------------------------

LOGO = IMAGES_DIR / "logo.png"

ICON_PNG = ICONS_DIR / "icon.png"
ICON_ICO = ICONS_DIR / "icon.ico"
ICON_ICNS = ICONS_DIR / "icon.icns"