from about import show_about
import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter import ttk

from csv_handler import load_csv
from converter import convert_log
from adif_writer import write_adif
from config import (
    PROGRAM_NAME,
    VERSION,
    AUTHOR,
    CALLSIGN,
    DESCRIPTION,
    ADIF_VERSION,
)

selected_file = None


    about_window = tk.Toplevel(window)

    about_window.title(
        "Acerca de"
    )

    about_window.geometry(
        "350x250"
    )


    about_text = (
        f"{PROGRAM_NAME} {VERSION}\n\n"
        f"{DESCRIPTION}\n\n"
        f"Desarrollado por:\n"
        f"{CALLSIGN}\n\n"
        "Compatible con ADIF 3.1.4"
    )


    label = tk.Label(
        about_window,
        text=about_text,
        justify="center",
        font=("Arial", 11)
    )

    label.pack(
        pady=25
    )


    close_button = tk.Button(
        about_window,
        text="Cerrar",
        command=about_window.destroy
    )

    close_button.pack(
        pady=10
    )

def select_file():
    global selected_file

    file_path = filedialog.askopenfilename(
        title="Seleccionar archivo HAM Log CSV",
        filetypes=[
            ("CSV files", "*.csv"),
            ("All files", "*.*")
        ]
    )

    if file_path:
        selected_file = file_path

        file_label.config(
            text=file_path
        )

        status_label.config(
            text="Archivo seleccionado"
        )


def convert_file():

    if selected_file is None:
        messagebox.showwarning(
            "Archivo requerido",
            "Seleccione un archivo CSV primero."
        )
        return


    try:

        # Leer y validar CSV
        data = load_csv(selected_file)


        # Preparar estructura ADIF
        converted = convert_log(data)


        # Seleccionar destino ADIF
        output_file = filedialog.asksaveasfilename(
            title="Guardar archivo ADIF",
            defaultextension=".adi",
            filetypes=[
                ("ADIF files", "*.adi")
            ]
        )


        # Usuario canceló
        if not output_file:
            status_label.config(
                text="Conversión cancelada"
            )
            return


        # Crear ADIF
        write_adif(
            converted,
            output_file
        )


        status_label.config(
            text="Conversión completada"
        )


        messagebox.showinfo(
            "HAMLog Converter",
            "Archivo ADIF creado correctamente."
        )


    except Exception as error:

        messagebox.showerror(
            "Error",
            str(error)
        )



# -------------------------
# Interfaz gráfica
# -------------------------

window = tk.Tk()
main_frame = ttk.Frame(
    window,
    padding=20
)

main_frame.pack(
    fill="both",
    expand=True
)
style = ttk.Style()

try:
    style.theme_use("clam")
except tk.TclError:
    pass
# -------------------------
# Barra de menú
# -------------------------

menu_bar = tk.Menu(window)

# Archivo
file_menu = tk.Menu(
    menu_bar,
    tearoff=0
)

file_menu.add_command(
    label="Seleccionar archivo CSV...",
    command=select_file
)

file_menu.add_command(
    label="Convertir a ADIF",
    command=convert_file
)

file_menu.add_separator()

file_menu.add_command(
    label="Salir",
    command=window.destroy
)

menu_bar.add_cascade(
    label="Archivo",
    menu=file_menu
)

# Ayuda
help_menu = tk.Menu(
    menu_bar,
    tearoff=0
)

help_menu.add_command(
    label="Acerca de...",
    command=lambda: show_about(window)
)

menu_bar.add_cascade(
    label="Ayuda",
    menu=help_menu
)

window.config(menu=menu_bar)

window.title(
    f"{PROGRAM_NAME} {VERSION}"
)

window.geometry("620x420")
window.resizable(False, False)


title = ttk.Label(
    window,
    text=PROGRAM_NAME,
    font=("Arial", 20, "bold")
)
version_label = ttk.Label(
    window,
    text=f"Version {VERSION}"
)

version_label.pack(pady=(0, 20))

title.pack(
    pady=(25, 15)
)


select_button = ttk.Button(
    window,
    text="Seleccionar archivo CSV",
    command=select_file
)

select_button.pack(
    pady=5
)


file_label = ttk.Label(
    window,
    text="Ningún archivo seleccionado",
    wraplength=450
)

file_label.pack(
    pady=5
)


convert_button = ttk.Button(
    window,
    text="Convertir a ADIF",
    command=convert_file
)

convert_button.pack(
    pady=15
)


status_label = ttk.Label(
    window,
    text="Esperando archivo..."
)

status_label.pack()



window.mainloop()