from about import show_about
import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter import ttk
from PIL import Image, ImageTk
from resources import (
    LOGO,
    ICON_PNG,
)
from csv_handler import load_csv
from converter import convert_log
from adif_writer import write_adif
from config import (
    PROGRAM_NAME,
    VERSION,
)

selected_file = None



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

def center_window(window):

    window.update_idletasks()

    width = window.winfo_width()
    height = window.winfo_height()

    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()

    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)

    window.geometry(f"{width}x{height}+{x}+{y}")



# -------------------------
# Interfaz gráfica
# -------------------------

window = tk.Tk()

# Cargar el ícono de la aplicación
try:
    app_icon = tk.PhotoImage(file=ICON_PNG)
    window.iconphoto(True, app_icon)

except Exception as error:
    print(f"No se pudo cargar el ícono: {error}")

# Cargar el logo
try:
    logo_image = Image.open(LOGO)
    logo_image.thumbnail((180, 180), Image.LANCZOS)
    logo_photo = ImageTk.PhotoImage(logo_image)

except Exception as error:
    print(f"No se pudo cargar el logo: {error}")
    logo_photo = None
    
style = ttk.Style()

available_themes = style.theme_names()

if "vista" in available_themes:
    style.theme_use("vista")      # Windows
elif "aqua" in available_themes:
    style.theme_use("aqua")       # macOS
elif "clam" in available_themes:
    style.theme_use("clam")
    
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

window.title(PROGRAM_NAME)

window.geometry("580x480")
window.resizable(False, False)

if logo_photo:
    logo_label = ttk.Label(
        window,
        image=logo_photo
    )
    logo_label.image = logo_photo
    logo_label.pack(pady=(25, 15))

title_label = ttk.Label(
    window,
    text=PROGRAM_NAME,
    font=("Helvetica", 18, "bold")
)

title_label.pack()

version_label = ttk.Label(
    window,
    text=f"Versión {VERSION}"
)

version_label.pack(pady=(5, 25))


select_button = ttk.Button(
    window,
    text="Seleccionar archivo CSV...",
    command=select_file
)

select_button.pack(
    pady=10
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

status_label.pack(side="bottom", pady=15)

center_window(window)

window.mainloop()