"""
HAMLog Converter
Build Script

Creates a standalone executable using PyInstaller.
"""

from pathlib import Path
import platform
import shutil
import subprocess
import sys

from config import PROGRAM_NAME

ROOT_DIR = Path(__file__).resolve().parent


def remove_previous_builds():
    """Remove previous build folders."""

    print("Cleaning previous builds...")

    for folder in ("build", "dist"):

        path = ROOT_DIR / folder

        if path.exists():
            shutil.rmtree(path)

    for spec in ROOT_DIR.glob("*.spec"):
        spec.unlink()


def build():
    """Build the application."""

    system = platform.system()

    if system == "Windows":
        icon = ROOT_DIR / "assets" / "icons" / "icon.ico"

    elif system == "Darwin":
        icon = ROOT_DIR / "assets" / "icons" / "icon.icns"

    else:
        icon = ROOT_DIR / "assets" / "icons" / "icon.png"

    command = [
        sys.executable,
        "-m",
        "PyInstaller",
        "--clean",
        "--windowed",
        "--noconfirm",
        "--name",
        PROGRAM_NAME,
        "--icon",
        str(icon),
    ]
    # Incluir recursos
    if platform.system == "Windows":
        command.extend([
            "--add-data",
            "assets;assets"
        ])

    else:
        command.extend([
            "--add-data",
            "assets:assets"
        ])
    command.append("main.py")
    
    print("\nBuilding application...\n")

    subprocess.run(command, check=True)

    print("\nBuild completed successfully.")

    print("\nExecutable created in:")

    print(ROOT_DIR / "dist")


if __name__ == "__main__":

    remove_previous_builds()

    build()