import customtkinter as ctk
# Asegúrate de que el nombre del archivo coincida
from db import contar_tareas_hoy, contar_todas_las_tareas


def vista_dashboard(frame_contenedor):
    # Limpiar cualquier contenido anterior
    for widget in frame_contenedor.winfo_children():
        widget.destroy()

    # Obtener datos desde funciones externas
    tareas_hoy = contar_tareas_hoy()
    total_tareas = contar_todas_las_tareas()

    # Título
    titulo = ctk.CTkLabel(
        frame_contenedor, text="Resumen General", font=("Segoe UI", 20, "bold"))
    titulo.pack(pady=20)

    #  Tareas de hoy
    tarjeta_hoy = ctk.CTkFrame(frame_contenedor, corner_radius=10)
    tarjeta_hoy.pack(pady=10, padx=20, fill="x")

    label_hoy = ctk.CTkLabel(
        tarjeta_hoy, text="Tareas pendientes para hoy", font=("Segoe UI", 16))
    label_hoy.pack(pady=(10, 0))

    valor_hoy = ctk.CTkLabel(tarjeta_hoy, text=str(tareas_hoy), font=(
        "Segoe UI", 24, "bold"), text_color="black")
    valor_hoy.pack(pady=(0, 10))

    # Tarjeta: Total de tareas
    tarjeta_total = ctk.CTkFrame(frame_contenedor, corner_radius=10)
    tarjeta_total.pack(pady=10, padx=20, fill="x")

    label_total = ctk.CTkLabel(
        tarjeta_total, text="Total de tareas guardadas", font=("Segoe UI", 16))
    label_total.pack(pady=(10, 0))

    valor_total = ctk.CTkLabel(tarjeta_total, text=str(
        total_tareas), font=("Segoe UI", 24, "bold"), text_color="black")
    valor_total.pack(pady=(0, 10))
