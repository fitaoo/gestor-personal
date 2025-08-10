import customtkinter as ctk
from db import obtener_datos, actualizar_tarea, eliminar_tarea
from notificaciones import enviar_notificacion

def vista_modificar(frame_contenedor):
    # Limpiar el frame
    for widget in frame_contenedor.winfo_children():
        widget.destroy()

    ctk.CTkLabel(frame_contenedor, text="Modificar Tareas", font=("Segoe UI", 20, "bold")).pack(pady=20)

    # Contenedor de tabla
    tabla_frame = ctk.CTkFrame(frame_contenedor)
    tabla_frame.pack(padx=10, pady=10, fill="both", expand=True)

    # Encabezados
    encabezados = ["Título", "Descripción", "Fecha", "Prioridad", "Acción"]
    anchos = [150, 150, 100, 80, 150]
    

    for col, texto in enumerate(encabezados):
        ctk.CTkLabel(tabla_frame, text=texto, font=("Segoe UI", 14, "bold"), width=anchos[col], anchor="w").grid(row=0, column=col, padx=5, pady=5, sticky="w")

    # Filas de datos
    datos = obtener_datos()

    for fila, dato in enumerate(datos, start=1):
        id_tarea, titulo, descripcion, fecha, prioridad = dato

        entry_titulo = ctk.CTkEntry(tabla_frame, width=anchos[0])
        entry_titulo.insert(0, titulo)
        entry_titulo.grid(row=fila, column=0, padx=5, pady=5)

        entry_descripcion = ctk.CTkEntry(tabla_frame, width=anchos[1])
        entry_descripcion.insert(0, descripcion)
        entry_descripcion.grid(row=fila, column=1, padx=5, pady=5)

        entry_fecha = ctk.CTkEntry(tabla_frame, width=anchos[2])
        entry_fecha.insert(0, fecha)
        entry_fecha.grid(row=fila, column=2, padx=5, pady=5)

        entry_prioridad = ctk.CTkEntry(tabla_frame, width=anchos[3])
        entry_prioridad.insert(0, prioridad)
        entry_prioridad.grid(row=fila, column=3, padx=5, pady=5)

        # Botones de acción
        accion_frame = ctk.CTkFrame(tabla_frame)
        accion_frame.grid(row=fila, column=4, padx=5, pady=5)

        def guardar_cambios(i=id_tarea, t=entry_titulo, d=entry_descripcion, f=entry_fecha, p=entry_prioridad):
            actualizar_tarea(i, t.get(), d.get(), f.get(), p.get())
            enviar_notificacion(f"Se actualizó la tarea ID {i}")

        boton_guardar = ctk.CTkButton(
            accion_frame,
            text="Guardar",
            width=80,
            command=guardar_cambios,
            fg_color="#27AE60",
            border_color="#212529",
            border_width=2,
            text_color="black"
        )
        boton_guardar.pack(side="left", padx=2)

        def eliminar(i=id_tarea):
            eliminar_tarea(i)
            enviar_notificacion(f"Se eliminó la tarea ID {i}")
            vista_modificar(frame_contenedor)

        boton_eliminar = ctk.CTkButton(
            accion_frame,
            text="Eliminar",
            fg_color="#C0392B",
            hover_color="#8B0000",
            width=80,
            command=eliminar,
            border_color="#212529",
            border_width=2,
            text_color="black"
        )
        boton_eliminar.pack(side="left", padx=2)
