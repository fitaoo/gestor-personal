import customtkinter as ctk
from tkinter import messagebox
from db import insertar_tarea  
from tkcalendar import DateEntry
from PIL import Image
from notificaciones import enviar_notificacion

def vista_registro(frame):
    for widget in frame.winfo_children():
        widget.destroy()

        ##IMPORTAR IMAGENES
    img_guardar = ctk.CTkImage(
    light_image=Image.open("imagenes/guardar.png"),
    size=(24, 24)       
    )

    ctk.CTkLabel(frame, text="Registrar tarea", font=("Segoe UI", 20, "bold")).pack(pady=10)

    ctk.CTkLabel(frame, text="Título:").pack(anchor="center", padx=20)
    entry_titulo = ctk.CTkEntry(frame, width=400)
    entry_titulo.pack()

    ctk.CTkLabel(frame, text="Descripción:").pack(anchor="center", padx=20, pady=(10, 0))
    entry_desc = ctk.CTkEntry(frame, width=400)
    entry_desc.pack()

    ctk.CTkLabel(frame, text="Fecha:").pack(anchor="center", padx=20, pady=(10, 0))
    frame_fecha = ctk.CTkFrame(frame, fg_color="transparent")  # Contenedor para alinear
    frame_fecha.pack(anchor="center", padx=20)

    entry_fecha = DateEntry(frame_fecha, width=18, date_pattern="yyyy-mm-dd", background="lightblue", foreground="black")
    entry_fecha.pack()

    ctk.CTkLabel(frame, text="Prioridad:").pack(anchor="center", padx=20, pady=(10, 0))
    prioridad = ctk.StringVar(value="Media")
    combo_prioridad = ctk.CTkComboBox(frame, values=["Alta", "Media", "Baja"], variable=prioridad, width=150)
    combo_prioridad.pack()

    def guardar():
        titulo = entry_titulo.get()
        descripcion = entry_desc.get()
        fecha = entry_fecha.get()
        nivel = prioridad.get()

        if not titulo.strip():
            messagebox.showwarning("Faltan datos", "El título es obligatorio.")
            return

        insertar_tarea(titulo, descripcion, fecha, nivel)
        messagebox.showinfo("Éxito", "Tarea registrada.")
        entry_titulo.delete(0, 'end')
        entry_desc.delete(0, 'end')
        entry_fecha.delete(0, 'end')
        combo_prioridad.set("Media")

        enviar_notificacion(f"Se registró una nueva tarea: {titulo}")

    ctk.CTkButton(frame, text="Guardar tarea", command=guardar,image=img_guardar, compound="left",border_color="#212529",border_width=2,text_color="black",fg_color="#27AE60").pack(pady=20)
 


