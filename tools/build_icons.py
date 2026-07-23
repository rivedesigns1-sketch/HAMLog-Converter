"""
HAMLog Converter
----------------
Build application icons for Windows (.ico) and macOS (.icns)

Author: Luis Rivera (WP4TZY)
"""

from pathlib import Path
from PIL import Image
import platform
import subprocess
import sys

# ---------------------------------------------------------
# Paths
# ---------------------------------------------------------

ROOT = Path(__file__).resolve().parent.parent

ASSETS = ROOT / "assets"
ICONS = ASSETS / "icons"

SOURCE = ICONS / "icon.png"

ICONSET = ICONS / "icon.iconset"

ICO_FILE = ICONS / "icon.ico"

ICNS_FILE = ICONS / "icon.icns"

# ---------------------------------------------------------
# PNG sizes required by Apple
# ---------------------------------------------------------

PNG_FILES = {
    "icon_16x16.png": 16,
    "icon_16x16@2x.png": 32,
    "icon_32x32.png": 32,
    "icon_32x32@2x.png": 64,
    "icon_128x128.png": 128,
    "icon_128x128@2x.png": 256,
    "icon_256x256.png": 256,
    "icon_256x256@2x.png": 512,
    "icon_512x512.png": 512,
    "icon_512x512@2x.png": 1024,
}


def banner():
    print()
    print("=" * 55)
    print(" HAMLog Converter - Icon Builder")
    print("=" * 55)
    print()


def check_source():

    if not SOURCE.exists():
        print("ERROR")
        print()
        print(f"Icon not found:\n{SOURCE}")
        sys.exit(1)


def create_iconset(image):

    print("Creating macOS iconset...")

    ICONSET.mkdir(exist_ok=True)

    for filename, size in PNG_FILES.items():

        resized = image.resize((size, size), Image.LANCZOS)

        resized.save(ICONSET / filename)

    print("Done.")


def create_ico(image):

    print("Creating Windows ICO...")

    image.save(
        ICO_FILE,
        format="ICO",
        sizes=[
            (16, 16),
            (24, 24),
            (32, 32),
            (48, 48),
            (64, 64),
            (128, 128),
            (256, 256),
        ],
    )

    print("Done.")


def create_icns():

    if platform.system() != "Darwin":
        print("Skipping ICNS (not macOS).")
        return

    print("Creating macOS ICNS...")

    try:

        subprocess.run(
            [
                "iconutil",
                "-c",
                "icns",
                str(ICONSET),
            ],
            check=True,
        )

        print("Done.")

    except Exception as e:

        print(f"Unable to generate ICNS:\n{e}")


def main():

    banner()

    check_source()

    image = Image.open(SOURCE)

    create_iconset(image)

    create_ico(image)

    create_icns()

    print()
    print("Everything completed successfully.")
    print()


if __name__ == "__main__":
    main()