import customtkinter as ctk
import sqlite3
from fpdf import FPDF
import tempfile
import os

def vista_imprimir(frame_contenido):
    for widget in frame_contenido.winfo_children():
        widget.destroy()

    ctk.CTkLabel(frame_contenido, text="Listado de tareas", font=("Segoe UI", 16)).pack(pady=10)

    caja_datos = ctk.CTkTextbox(frame_contenido, width=600, height=350, corner_radius=8)
    caja_datos.pack(pady=10, padx=15)

    conn = sqlite3.connect("info.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM datos")  #########VERIFICA TABLAR CORRECTAS
    registros = cursor.fetchall()
    conn.close()

    contenido = ""
    if registros:
        for idx, fila in enumerate(registros, 1):
            # Ajusta esto según el orden de tus columnas
            contenido += (
                f"Tarea #{idx}\n"
                f"  Título: {fila[1]}\n"
                f"  Descripción: {fila[2]}\n"
                f"  Fecha: {fila[3]}\n"
                f"  Estado: {fila[4]}\n"
                f"{'-'*45}\n"
            )
    else:
        contenido = "No hay tareas registradas."

    caja_datos.insert("end", contenido)

    # Botones##########
    botones_frame = ctk.CTkFrame(frame_contenido, fg_color="transparent")
    botones_frame.pack(pady=10)

    ctk.CTkButton(botones_frame, text="Imprimir", command=lambda: imprimir_texto(contenido)).pack(side="left", padx=10)
    ctk.CTkButton(botones_frame, text="Exportar a PDF", command=lambda: exportar_a_pdf(registros)).pack(side="left", padx=10)


############ METODOS ~#######
def exportar_a_pdf(data):
    if not data:
        return

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt="Listado de Tareas", ln=True, align='C')
    pdf.ln(10)

    for idx, fila in enumerate(data, 1):
        pdf.multi_cell(0, 10, txt=(
            f"Tarea #{idx}\n"
            f"  Título: {fila[1]}\n"
            f"  Descripción: {fila[2]}\n"
            f"  Fecha: {fila[3]}\n"
            f"  Estado: {fila[4]}\n"
            f"{'-'*40}\n"
        ))

    pdf.output("tareas.pdf")

def imprimir_texto(texto):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".txt", mode='w', encoding='utf-8') as temp_file:
        temp_file.write(texto)
        archivo_temp = temp_file.name

    if os.name == 'nt':
        os.startfile(archivo_temp, "print")
    elif os.name == 'posix':
        os.system(f"lp '{archivo_temp}'")
