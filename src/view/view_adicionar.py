import flet as ft
from src.model.model_usuario import Usuario
from src.model.model_pratos import Prato

class AddView(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()

        self.pagina = pagina

        self.route = "/add"

        self.title = "Gestor menu de restaurante"
        self.bgcolor = "#121212"
        self.horizontal_alignment = "center"
        self.width = 800
        self.height = 800