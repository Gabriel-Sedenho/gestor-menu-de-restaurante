import flet as ft
from src.view.view_cadastro import CadastroUsuarioView
from src.view.view_login import LoginUsuarioView

def main(pagina:ft.Page):
    def roteamento(e=None):
        if pagina.route == "/cadastro":
            tela_cadastro_usuario = CadastroUsuarioView(pagina)
            pagina.views.append(tela_cadastro_usuario)
        elif pagina.route == "/login":
            tela_login_usuario = LoginUsuarioView(pagina)
            pagina.views.append(tela_cadastro_usuario)

        
        pagina.update

        
    pagina.on_route_change = roteamento
    roteamento()

    pagina.navigate("/cadastro")
    


ft.run(main)