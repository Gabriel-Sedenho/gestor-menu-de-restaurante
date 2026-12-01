from src.database.conexao import Conexao

class Prato:
    def __init__(self):
        pass

    @staticmethod
    def inserir(nome:str, descricao:str, preco:int, categoria:str, id_usuario:int) -> bool:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("Erro ao tentar conectar")
            return False

        try:
            cursor.execute("""
                        INSERT INTO tb_pratos(nome_prato, descricao, preco, categoria, id_usuario)
                        VALUES (%s, %s, %s, %s, %s)
                        """,
                        [nome, descricao, preco, categoria, id_usuario])
            conexao.commit()
            conexao.close()

            return True

        except Exception as e:
            print(f"deu erro aqui: {e}")
            return False

    @staticmethod
    def exibir(id_usuario:int) -> list:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("Erro ao tentar conectar")
            return False

        try:
            cursor.execute("""
                    SELECT nome_prato, descricao, preco, categoria FROM tb_pratos WHERE id_usuario = %s;
                    """, [id_usuario])
            
            resultado = cursor.fetchall()
            conexao.commit()
            conexao.close()
            return resultado

        except Exception as e:
            print(f"deu erro aqui: {e}")
            return None

    @staticmethod
    def excluir(nome:int, id_usuario:int) -> bool:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("erro ao tentar conectar")
            return None
        
        try:
            cursor.execute("""
                            DELETE FROM tb_pratos
                            WHERE nome_prato = %s and id_usuario = %s;
                            """,
                            [nome, id_usuario])
            conexao.commit()
            conexao.close()
            return True
    
        except Exception as e:
            print(f"deu erro aqui: {e}")
            return False