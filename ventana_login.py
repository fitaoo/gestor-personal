import customtkinter as ctk
from db import validar_credenciales
from launcher import lanzar_app_principal
from PIL import Image
from db import notificar_tareas_del_dia


def mostrar_login():
    ventana = ctk.CTk()
    ventana.title("Inicio de sesión")
    ventana.geometry("400x400")

    # imagen de logo
    img_login = ctk.CTkImage(
        light_image=Image.open("imagenes/login.png"),
        size=(64, 64)  # Puedes ajustar el tamaño si prefieres otro
    )

    label_imagen = ctk.CTkLabel(ventana, image=img_login, text="")
    label_imagen.pack(pady=15)

    # Camposs
    ctk.CTkLabel(ventana, text="Usuario").pack(pady=5)
    entry_usuario = ctk.CTkEntry(ventana)
    entry_usuario.pack()

    ctk.CTkLabel(ventana, text="Contraseña").pack(pady=5)
    entry_contrasena = ctk.CTkEntry(ventana, show="*")
    entry_contrasena.pack()

    label_resultado = ctk.CTkLabel(ventana, text="", text_color="red")
    label_resultado.pack(pady=5)

    # boton de login
    def intentar_login():
        usuario = entry_usuario.get()
        contrasena = entry_contrasena.get()
        if validar_credenciales(usuario, contrasena):
            notificar_tareas_del_dia()
            ventana.destroy()
            lanzar_app_principal()
        else:
            label_resultado.configure(text="Credenciales incorrectas")

    ctk.CTkButton(ventana, text="Ingresar", command=intentar_login, border_color="#212529",
                  border_width=2, text_color="black", fg_color="#27AE60").pack(pady=15)

    ventana.mainloop()
