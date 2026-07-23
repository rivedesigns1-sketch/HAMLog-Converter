import tkinter as tk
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


def show_about(parent):

    about = tk.Toplevel(parent)
# Cargar logo
logo_image = Image.open(LOGO)

logo_image.thumbnail((180, 180), Image.LANCZOS)

logo_photo = ImageTk.PhotoImage(logo_image)

    about.title(f"Acerca de {PROGRAM_NAME}")

    about.geometry("430x500")

    about.resizable(False, False)

    about.transient(parent)
    about.grab_set()

logo_label = tk.Label(
    about,
    image=logo_photo
)

logo_label.image = logo_photo

logo_label.pack(pady=(15, 10))

    title = tk.Label(
        about,
        text=PROGRAM_NAME,
        font=("Arial", 16, "bold")
    )

    title.pack(pady=(20, 5))

    version = tk.Label(
        about,
        text=f"Versión {VERSION}",
        font=("Arial", 11)
    )

    version.pack()

    description = tk.Label(
        about,
        text=DESCRIPTION,
        wraplength=350,
        justify="center"
    )

    description.pack(pady=15)

    author = tk.Label(
        about,
        text=f"Autor: {AUTHOR}"
    )

    author.pack()

    callsign = tk.Label(
        about,
        text=f"Callsign: {CALLSIGN}"
    )

    callsign.pack()

    adif = tk.Label(
        about,
        text=f"Compatible con ADIF {ADIF_VERSION}"
    )

    adif.pack(pady=(10, 20))

    close_button = tk.Button(
        about,
        text="Cerrar",
        width=12,
        command=about.destroy
    )

    close_button.pack()

    about.focus()