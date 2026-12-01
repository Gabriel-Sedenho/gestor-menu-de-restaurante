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

        self.dados_usuario = pagina.session.store.get("usuario_logado")
        self.id_usuario = self.dados_usuario.get("id_usuario")

        titulo = ft.Text(value="Adicionar novo prato", color="#FFBA08", size=30, font_family="Cascadia Code")

        botao_voltar = ft.Button(icon=ft.Icons.ARROW_BACK, on_click=self.voltar, bgcolor="#D00000", color="#FFBA08")

        self.nome = ft.TextField(label="Nome do prato", color="#F3F0E8")
        self.descricao = ft.TextField(label="Descricao", color="#F3F0E8")
        self.valor = ft.TextField(label="Valor", color="#F3F0E8")
        self.categoria = ft.TextField(label="Categotia", color="#F3F0E8")

        botao_add = ft.Button(icon=ft.Icons.ADD, on_click=self.adicionar, bgcolor="#D00000", color="#FFBA08")

        self.controls = [titulo, botao_voltar, self.nome, self.descricao, self.valor, self.categoria, botao_add]

    def adicionar(self):
        if Prato.inserir(self.nome.value, self.descricao.value, self.valor.value, self.categoria.value, self.id_usuario):
            self.pagina.show_dialog(ft.SnackBar(content="Prato Inserido com sucesso!!!"))

    async def voltar(self):
        self.pagina.navigate("/inicio")