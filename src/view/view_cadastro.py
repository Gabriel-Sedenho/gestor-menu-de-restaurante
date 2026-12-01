import flet as ft
from src.model.model_usuario import Usuario

class CadastroUsuarioView(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()

        self.pagina = pagina

        self.route = "/cadastro"

        pagina.title = "Gestor menu de restaurante"
        self.bgcolor = "#121212"
        self.horizontal_alignment = "center"
        self.vertical_alignment = "center"
        self.width = 1600
        self.height = 900

        titulo = ft.Text(value="Bem Vindo ao Gestor de Menu!!!", color="#F3F0E8", size=30)

        subtitulo = ft.Text(value="Crie uma conta grátis para organizar seu restaurante", color="#F3F0E8")

        self.login = ft.TextField(label="Login", label_style=ft.TextStyle(color="#F3F0E8"), border_color="#F3F0E8", color="#F3F0E8",)

        self.senha = ft.TextField(label="Senha", label_style=ft.TextStyle(color="#F3F0E8"), password=True, can_reveal_password=True, border_color="#F3F0E8", color="#FFFFFF")

        botao_cadastro = ft.Button(content="Cadastrar-se", width=250, on_click=self.cadastrar, bgcolor="#FF5400", color="#F3F0E8")

        botao_voltar = ft.TextButton(content="já tem uma conta? Entrar", style=ft.ButtonStyle(color="#FFBA08"), on_click=self.ir_para_login)

        self.controls = [titulo, subtitulo, self.login, self.senha, botao_cadastro, botao_voltar]
    
    def cadastrar(self):
        usuario = self.login.value
        senha = self.senha.value
        if usuario == "" or senha == "":
            self.pagina.show_dialog(ft.SnackBar(ft.Text(value="Insira seu usuario e senha")))

        elif Usuario().cadastrar(usuario, senha):
            self.pagina.show_dialog(ft.SnackBar(ft.Text(value="Usuario Cadastrado")))
        else:
            self.pagina.show_dialog(ft.SnackBar(ft.Text(value="Falha ao Cadastrar")))

    def ir_para_login(self):
        self.pagina.navigate("/login")