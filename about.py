import tkinter as tk
from tkinter import ttk

from PIL import Image, ImageTk

from resources import LOGO
from config import (
    PROGRAM_NAME,
    VERSION,
    AUTHOR,
    CALLSIGN,
    DESCRIPTION,
    ADIF_VERSION,
)


def center_window(window):
    """Centra una ventana en la pantalla."""

    window.update_idletasks()

    width = window.winfo_width()
    height = window.winfo_height()

    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()

    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)

    window.geometry(f"{width}x{height}+{x}+{y}")


def show_about(parent):
    """Muestra la ventana 'Acerca de'."""

    about = tk.Toplevel(parent)

    # -------------------------
    # Apariencia
    # -------------------------

    style = ttk.Style()

    available_themes = style.theme_names()

    if "vista" in available_themes:
        style.theme_use("vista")
    elif "aqua" in available_themes:
        style.theme_use("aqua")
    elif "clam" in available_themes:
        style.theme_use("clam")

    about.title(f"Acerca de {PROGRAM_NAME}")
    about.geometry("430x520")
    about.resizable(False, False)

    about.transient(parent)
    about.grab_set()

    # -------------------------
    # Logo
    # -------------------------

    logo_photo = None

    try:
        logo_image = Image.open(LOGO)
        logo_image.thumbnail((180, 180), Image.LANCZOS)
        logo_photo = ImageTk.PhotoImage(logo_image)

    except Exception as error:
        print(f"No se pudo cargar el logo: {error}")

    if logo_photo:

        logo_label = tk.Label(
            about,
            image=logo_photo,
            borderwidth=0,
            highlightthickness=0
        )

        logo_label.image = logo_photo
        logo_label.pack(pady=(20, 15))

    # -------------------------
    # Información
    # -------------------------

    title_label = ttk.Label(
        about,
        text=PROGRAM_NAME,
        font=("Helvetica", 18, "bold")
    )

    title_label.pack()

    version_label = ttk.Label(
        about,
        text=f"Versión {VERSION}",
        font=("Helvetica", 11)
    )

    version_label.pack(pady=(5, 20))

    separator = ttk.Separator(
        about,
        orient="horizontal"
    )

    separator.pack(
        fill="x",
        padx=40,
        pady=(10, 20)
    )

    description_label = ttk.Label(
        about,
        text=DESCRIPTION,
        justify="center",
        wraplength=350
    )

    description_label.pack(pady=(0, 20))

    developer_label = ttk.Label(
        about,
        text="Desarrollado por",
        font=("Helvetica", 10)
    )

    developer_label.pack(pady=(10, 5))

    author_label = ttk.Label(
        about,
        text=AUTHOR,
        font=("Helvetica", 12, "bold")
    )

    author_label.pack()

    callsign_label = ttk.Label(
        about,
        text=CALLSIGN,
        font=("Helvetica", 11)
    )

    callsign_label.pack(pady=(2, 15))

    adif_label = ttk.Label(
        about,
        text=f"Compatible con ADIF {ADIF_VERSION}",
        font=("Helvetica", 10)
    )

    adif_label.pack()

    # -------------------------
    # Botón Cerrar
    # -------------------------

    close_button = ttk.Button(
        about,
        text="Cerrar",
        command=about.destroy
    )

    close_button.pack()

    center_window(about)

    about.focus_set()