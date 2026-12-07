import flet as ft
from src.model.model_usuario import Usuario
from src.model.model_pratos import Prato
from src.cores.tema import obter_cores, alternar_tema

class AddView(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()

        self.pagina = pagina

        self.route = "/add"

        cores = obter_cores()

        self.title = "Gestor menu de restaurante"
        self.bgcolor = cores["bgcolor"]
        self.horizontal_alignment = "center"
        self.width = 800
        self.height = 800

        self.dados_usuario = pagina.session.store.get("usuario_logado")
        self.id_usuario = self.dados_usuario.get("id_usuario")

        titulo = ft.Text(value="Adicionar novo prato", color=cores["titulo"], size=30, font_family="Cascadia Code")

        botao_voltar = ft.Button(icon=ft.Icons.ARROW_BACK, on_click=self.voltar, bgcolor=cores["botao_primario_bg"], color=cores["cor_icone"])

        self.nome = ft.TextField(
            label="Nome do prato", color=cores["cor_letra"], border_color=cores["cor_letra"], focused_border_color=cores["titulo"], label_style=ft.TextStyle(color=cores["cor_letra"]),
        )
        self.descricao = ft.TextField(
            label="Descricão", color=cores["cor_letra"], border_color=cores["cor_letra"], focused_border_color=cores["titulo"], label_style=ft.TextStyle(color=cores["cor_letra"]),
        )
        self.valor = ft.TextField(
            label="Valor", color=cores["cor_letra"], border_color=cores["cor_letra"], focused_border_color=cores["titulo"], label_style=ft.TextStyle(color=cores["cor_letra"]),

        )
        self.categoria = ft.TextField(
            label="Categoria", color=cores["cor_letra"], border_color=cores["cor_letra"], focused_border_color=cores["titulo"], label_style=ft.TextStyle(color=cores["cor_letra"]),

        )

        botao_add = ft.Button(icon=ft.Icons.ADD, on_click=self.adicionar, bgcolor=cores["botao_primario_bg"], color=cores["cor_icone"])

        self.controls = [titulo, botao_voltar, self.nome, self.descricao, self.valor, self.categoria, botao_add]

    def adicionar(self):
        if Prato.inserir(self.nome.value, self.descricao.value, self.valor.value, self.categoria.value, self.id_usuario):
            self.pagina.show_dialog(ft.SnackBar(content="Prato Inserido com sucesso!!!"))

    async def voltar(self):
        self.pagina.navigate("/inicio")