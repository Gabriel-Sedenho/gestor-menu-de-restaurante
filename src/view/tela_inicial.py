import flet as ft
from src.model.model_usuario import Usuario
from src.model.model_pratos import Prato

class InicioView(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()

        self.pagina = pagina

        self.route = "/inicio"

        self.title = "Gestor menu de restaurante"
        self.bgcolor = "#121212"
        self.horizontal_alignment = "center"
        self.width = 800
        self.height = 800

        titulo = ft.Text(value=f"Seu cardápio", color="#FFBA08", size=30, font_family="Cascadia Code")

            


        self.controls = [titulo]