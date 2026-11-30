import flet as ft
from src.model.model_usuario import Usuario

class LoginUsuarioView(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()

        self.pagina = pagina

        self.route = "/login"

        pagina.title = "Gestor menu de restaurante"
        self.bgcolor = "#121212"
        self.horizontal_alignment = "center"
        self.vertical_alignment = "center"
        self.width = 1600
        self.height = 900

        titulo = ft.Text(value="Gestor de Menu", color="#F3F0E8", size=30)

        subtitulo = ft.Text(value="Entre com a sua conta", color="#F3F0E8")

        self.login = ft.TextField(label="Login", label_style=ft.TextStyle(color="#F3F0E8"), border_color="#F3F0E8", color="#F3F0E8",)

        self.senha = ft.TextField(label="Senha", label_style=ft.TextStyle(color="#F3F0E8"), password=True, can_reveal_password=True, border_color="#F3F0E8", color="#FFFFFF")

        botao_cadastro = ft.Button(content="Cadastrar-se", width=250, on_click=self.cadastrar, bgcolor="#FF5400", color="#F3F0E8")

        botao_voltar = ft.TextButton(content="Não tem uma conta? Cadastre-se", style=ft.ButtonStyle(color="#F3F0E8"), on_click=self.ir_para_cadastro)

        self.controls = [titulo, subtitulo, self.login, self.senha, botao_cadastro, botao_voltar]
    
    async def entrar(self):
        usuario = self.login.value
        senha = self.senha.value

        resultado = Usuario().verificar(usuario, senha)

        if resultado:
            self.pagina.session.store.set("usuario_logado", resultado) 
            self.pagina.navigate("/inicio")
        else:
            self.pagina.show_dialog(ft.SnackBar(ft.Text(value="Login ou senha incorretos")))
    
    async def ir_para_cadastro(self):
        self.pagina.navigate("/cadastro")