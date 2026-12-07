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

        self.dados_usuario = pagina.session.store.get("usuario_logado")
        self.username = self.dados_usuario.get("nome_usuario")
        self.id_usuario = self.dados_usuario.get("id_usuario")

        self.lista_pratos = []

        titulo = ft.Text(value=f"Bem vindo {self.username}!!!", color="#FFBA08", size=30, font_family="Cascadia Code")

        
        botao = ft.Button(content="Visualizar cardápio", icon=ft.Icons.REMOVE_RED_EYE_ROUNDED,bgcolor="#D00000", color="#F3F0E8", on_click=self.mostrar_cardapio)
        botao_add = ft.Button(content="Adicionar novo prato", icon=ft.Icons.ADD, bgcolor="#D00000", color="#F3F0E8", on_click=self.ir_para_adicionar)
        botao_exportar = ft.Button(content="Exportar Menu", icon=ft.Icons.DOWNLOAD, bgcolor="#FFBA08", color="#121212", on_click=self.exportar_menu)
        botao_sair = ft.Button(content="Sair", icon=ft.Icons.EXIT_TO_APP, bgcolor="#F3F0E8", color="#D00000", on_click=self.sair)

        linha_cima = ft.Row(controls=[titulo, botao_sair], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

        linha = ft.Row(controls=[botao, botao_add, botao_exportar], alignment="center")

        tabela_pratos = ft.DataTable(columns=[ft.DataColumn(label="Nome"),
            ft.DataColumn(label="Descrição"),
            ft.DataColumn(label="Valor"),
            ft.DataColumn(label="Categoria"),
            ft.DataColumn(label="Excluir")],
            rows=self.lista_pratos, heading_row_color="#FFBA08")


        self.controls = [linha_cima, linha, tabela_pratos]
    
    def mostrar_cardapio(self):
        self.lista_pratos.clear()
        cardapio = Prato.exibir(self.id_usuario)

        for prato in cardapio:
            nome_prato = prato.get("nome_prato")
            descricao = prato.get("descricao")
            preco = prato.get("preco")
            categoria = prato.get("categoria")

            dados_prato = ft.DataRow(cells=[ft.DataCell(content=f"{nome_prato}"),
                ft.DataCell(content=f"{descricao}"),
                ft.DataCell(content=f"{preco}"),
                ft.DataCell(content=f"{categoria}"),
                ft.DataCell(ft.Button(icon=ft.Icons.DELETE, bgcolor="#D00000", color="#F3F0E8", key=prato.get("id_prato"), on_click=self.excluir))], color="#F3F0E8")

            self.lista_pratos.append(dados_prato)
        self.pagina.update()
        

    def excluir(self, e):
        id_prato = e.control.key
        Prato.excluir(id_prato)
        self.mostrar_cardapio()

    def exportar_menu(self, e):
        cardapio = Prato.exibir(self.id_usuario)

        if not cardapio:
            self.pagina.show_dialog(ft.SnackBar(content=ft.Text("Nenhum prato cadastrado para exportar!")))
            return

        pratos_categoria = {}
        for prato in cardapio:
            categoria = (prato.get("categoria") or "Sem Categoria").strip()
            pratos_categoria.setdefault(categoria, []).append(prato)

        nome_ficheiro = "menu_exportado.txt"

        try:
            with open(nome_ficheiro, "w", encoding="utf-8") as ficheiro:

                for categoria, pratos in pratos_categoria.items():
                    # /n pula a linha
                    ficheiro.write(f"--- {categoria.upper()} ---\n") # escreve no arquivo
                    for prato in pratos:
                        nome = prato.get("nome_prato")
                        descricao = prato.get("descricao")
                        preco = prato.get("preco")
                        ficheiro.write(f"{nome} - R$ {preco}\n")
                        if descricao:
                            ficheiro.write(f"Descrição: {descricao}\n")
                    ficheiro.write("\n")

            self.pagina.show_dialog(
                ft.SnackBar(content=ft.Text(f"Menu exportado com sucesso para '{nome_ficheiro}'!"))
            )
        except Exception as erro:
            self.pagina.show_dialog(
                ft.SnackBar(content=ft.Text(f"Erro ao exportar menu: {erro}"))
            )


    async def ir_para_adicionar(self):
        self.pagina.navigate("/add")

    async def sair(self):
        self.pagina.navigate("/login")