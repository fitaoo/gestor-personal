import customtkinter as ctk
from registros import vista_registro  
from PIL import Image
from dashboard import vista_dashboard
from modificar import vista_modificar
from imprimir import vista_imprimir

class MainApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        ##IMPORTAR IMAGENES
        img_registrar = ctk.CTkImage(
        light_image=Image.open("imagenes/registrar.png"),
        size=(24, 24)       
        )
        img_eliminar = ctk.CTkImage(
        light_image=Image.open("imagenes/eliminar.png"),
        size=(24, 24)       
        )
        img_balance = ctk.CTkImage(
        light_image=Image.open("imagenes/balance.png"),
        size=(24, 24)       
        )


        #Modo oscuro
        self.modo_actual = "dark"  
        ctk.set_appearance_mode(self.modo_actual)

        self.title("Gestor Personal")
        self.geometry("900x600")
        self.configure(fg_color="#e9ecef")  # Fondo principal
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.menu_lateral = ctk.CTkFrame(self, width=200, corner_radius=0,fg_color="#adb5bd") #lateral frame
        self.menu_lateral.grid(row=0, column=0, sticky="ns")
        self.menu_lateral.grid_rowconfigure(4, weight=1)

        ctk.CTkLabel(self.menu_lateral, text="MENÙ", font=("Segoe UI", 20, "bold")).pack(pady=(20, 10))

        ###BOTONES LATERAL IZQUIERDO
        ctk.CTkButton(self.menu_lateral, text="DASHBOARD", command=self.mostrar_dashboard,hover_color="#adb5bd",  
        image=img_balance, compound="left",fg_color="#495057",border_color="#212529",border_width=2,text_color="black").pack(pady=10, fill="x", padx=10)   
        
        ctk.CTkButton(self.menu_lateral, text="REGISTRAR", command=self.mostrar_registrar,hover_color="#adb5bd", 
        image=img_registrar, compound="left",fg_color="#495057",border_color="#212529",border_width=2,text_color="black").pack(pady=10, fill="x", padx=10)
        
        ctk.CTkButton(self.menu_lateral, text="MODIFICAR", command=self.mostrar_modificar,hover_color="#adb5bd",  
        image=img_eliminar, compound="left",fg_color="#495057",border_color="#212529",border_width=2,text_color="black").pack(pady=10, fill="x", padx=10)
        """ctk.CTkButton(self.menu_lateral, text="Imprimir", command=self.mostrar_imprimir).pack(pady=10, fill="x", padx=10)
        ctk.CTkButton(self.menu_lateral,text="Cambiar modo",command=self.toggle_modo).pack(pady=10, fill="x", padx=10)"""

        self.frame_contenido = ctk.CTkFrame(self, fg_color="#778da9") #dentro del frame
        self.frame_contenido.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)

        ####PAGINA PRINCIPAL#############
        self.mostrar_dashboard()
    
    """def toggle_modo(self):
            if self.modo_actual == "dark":
                self.modo_actual = "light"
            else:
                self.modo_actual = "dark"

            ctk.set_appearance_mode(self.modo_actual)"""


        #METODOSS##############
    def mostrar_dashboard(self):
        vista_dashboard(self.frame_contenido)
    def mostrar_registrar(self):
        vista_registro(self.frame_contenido)
    def mostrar_modificar(self):
        vista_modificar(self.frame_contenido)
    """def mostrar_imprimir(self):
        vista_imprimir(self.frame_contenido)"""

    
    """def mostrar_modificar(self):
        self.frame_contenido.destroy()
        self.frame_contenido = ctk.CTkFrame(self, fg_color="white")
        self.frame_contenido.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
        ctk.CTkLabel(self.frame_contenido, text="Vista: Modificar").pack(pady=30)"""

    """def mostrar_imprimir(self):
        self.frame_contenido.destroy()
        self.frame_contenido = ctk.CTkFrame(self, fg_color="white")
        self.frame_contenido.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
        ctk.CTkLabel(self.frame_contenido, text="Vista: Imprimir").pack(pady=30)"""
    





