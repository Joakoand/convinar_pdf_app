
from PyPDF2 import PdfMerger
import os

def combinar_pdfs_carpeta(carpeta, archivo_salida):
    merger = PdfMerger()

    # Obtener lista de PDFs ordenados alfabéticamente
    archivos_pdf = sorted([
        f for f in os.listdir(carpeta)
        if f.lower().endswith(".pdf")
    ])

    if not archivos_pdf:
        print("No se encontraron archivos PDF en la carpeta.")
        return

    for archivo in archivos_pdf:
        ruta_completa = os.path.join(carpeta, archivo)
        merger.append(ruta_completa)
        print(f"Agregado: {archivo}")

    ruta_salida = os.path.join(carpeta, archivo_salida)
    merger.write(ruta_salida)
    merger.close()

    print(f"\nPDF combinado creado en:\n{ruta_salida}")


if __name__ == "__main__":
    carpeta = r"C:\Users\usuario\Downloads\carpeta_ejemplo"
    archivo_salida = "PDF_Final.pdf"

    combinar_pdfs_carpeta(carpeta, archivo_salida)