from src.database.conexao import Conexao

class Usuario:
    def __init__(self):
        pass

    @staticmethod
    def cadastrar(login:str, senha:str) -> bool:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("Erro ao tentar conectar")
            return False

        try:
            cursor.execute("""
                        INSERT INTO tb_usuarios(nome_usuario, senha, nome_prato_pedido)
                        VALUES (%s, %s, 'none')
                        """,
                        [login, senha])
            conexao.commit()
            conexao.close()

            return True

        except Exception as e:
            print(f"deu erro aqui: {e}")
            return False
    
    @staticmethod
    def verificar(login:str, senha:str) -> dict:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("erro ao verificar")
            return None

        try:
            cursor.execute('''
                        select nome_usuario, senha from tb_usuarios
                        where nome_usuario = %s
                        and senha = %s;
                        ''',
                        [login, senha])
            resultado = cursor.fetchone()
            conexao.close()

            return resultado

        except Exception as e:
            print(f"deu erro aqui: {e}")
            return {}