import os
from tkinter import Tk, Label, Entry, Button, filedialog, messagebox
from PyPDF2 import PdfMerger


def seleccionar_carpeta():
    carpeta = filedialog.askdirectory()
    if carpeta:
        entry_carpeta.delete(0, "end")
        entry_carpeta.insert(0, carpeta)


def combinar_pdfs():
    carpeta = entry_carpeta.get()
    nombre_salida = entry_nombre.get()

    if not carpeta or not nombre_salida:
        messagebox.showerror("Error", "Debe completar ambos campos.")
        return

    if not nombre_salida.lower().endswith(".pdf"):
        nombre_salida += ".pdf"

    try:
        merger = PdfMerger()

        archivos_pdf = sorted([
            f for f in os.listdir(carpeta)
            if f.lower().endswith(".pdf")
        ])

        if not archivos_pdf:
            messagebox.showwarning("Aviso", "No se encontraron PDFs en la carpeta.")
            return

        for archivo in archivos_pdf:
            ruta = os.path.join(carpeta, archivo)
            merger.append(ruta)

        ruta_salida = os.path.join(carpeta, nombre_salida)
        merger.write(ruta_salida)
        merger.close()

        messagebox.showinfo("Éxito", f"PDF creado correctamente:\n{ruta_salida}")

    except Exception as e:
        messagebox.showerror("Error", f"Ocurrió un error:\n{e}")


# Crear ventana
ventana = Tk()
ventana.title("Combinador de PDFs")
ventana.geometry("500x200")
ventana.resizable(False, False)

# Carpeta
Label(ventana, text="Carpeta de PDFs:").pack(pady=5)
entry_carpeta = Entry(ventana, width=50)
entry_carpeta.pack()
Button(ventana, text="Seleccionar Carpeta", command=seleccionar_carpeta).pack(pady=5)

# Nombre archivo
Label(ventana, text="Nombre del archivo final:").pack(pady=5)
entry_nombre = Entry(ventana, width=50)
entry_nombre.pack()

# Botón combinar
Button(ventana, text="Combinar PDFs", command=combinar_pdfs).pack(pady=15)

ventana.mainloop()