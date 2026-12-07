import flet as ft

modo_escuro = True

PALETAS = {
    True: {  # Modo escuro
        "bgcolor": "#121212",
        "cor_letra": "#F3F0E8",
        "titulo": "#FFBA08",
        "botao_primario_bg": "#D00000",
        "botao_primario_fg": "#F3F0E8",
        "botao_exportar_bg": "#FFBA08",
        "botao_exportar_fg": "#121212",
        "botao_sair_bg": "#F3F0E8",
        "botao_sair_fg": "#D00000",
        "botao_cor_bg": "#FF5400",
        "botao_cor_fg": "#F3F0E8",
        "botao_cor_icone": ft.Icons.LIGHT_MODE,
        "cor_icone": "#FFBA08",
        "tabela_header": "#FFBA08",
        "linha_tabela": "#F3F0E8",
    },
    False: {  # Modo claro (invertido)
        "bgcolor": "#F3F0E8",
        "cor_letra": "#121212",
        "titulo": "#D00000",
        "botao_primario_bg": "#D00000",
        "botao_primario_fg": "#F3F0E8",
        "botao_exportar_bg": "#FF5400",
        "botao_exportar_fg": "#121212",
        "botao_sair_bg": "#121212",
        "botao_sair_fg": "#F3F0E8",
        "botao_cor_bg": "#FF5400",
        "botao_cor_fg": "#121212",
        "botao_cor_icone": ft.Icons.DARK_MODE,
        "cor_icone": "#FFBA08",
        "tabela_header": "#FF5400",
        "linha_tabela": "#121212",
    },
}


def obter_cores() -> dict:
    return PALETAS[modo_escuro]


def alternar_tema() -> dict:
    global modo_escuro
    modo_escuro = not modo_escuro
    return obter_cores()