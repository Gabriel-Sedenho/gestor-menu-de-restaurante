from src.database.conexao import Conexao

class Prato:
    def __init__(self):
        pass

    @staticmethod
    def inserir(nome:str, descricao:str, preco:int, categoria:str) -> bool:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("Erro ao tentar conectar")
            return False

        try:
            cursor.execute("""
                        INSERT INTO tb_pratos(nome_prato, descricao, preco, categoria)
                        VALUES (%s, %s, %s, %s)
                        """,
                        [nome, descricao, preco, categoria])
            conexao.commit()
            conexao.close()

            return True

        except Exception as e:
            print(f"deu erro aqui: {e}")
            return False

    @staticmethod
    def exibir(nome:str, descricao:str, preco:int, categoria:str):
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("Erro ao tentar conectar")
            return False

        try:
            cursor.execute("""
                    SELECT nome_prato, descricao, preco, categoria""")