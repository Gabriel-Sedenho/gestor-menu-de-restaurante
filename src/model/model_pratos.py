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
    def exibir() -> list:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("Erro ao tentar conectar")
            return False

        try:
            cursor.execute("""
                    SELECT nome_prato, descricao, preco, categoria FROM tb_pratos;
                    """)
            
            resultado = cursor.fetchall()
            conexao.commit()
            conexao.close()
            return resultado

        except Exception as e:
            print(f"deu erro aqui: {e}")
            return None

    @staticmethod
    def excluir(nome:int) -> bool:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("erro ao tentar conectar")
            return None
        
        try:
            cursor.execute("""
                            DELETE FROM tb_pratos
                            WHERE nome_prato = %s;
                            """,
                            [nome])
            conexao.commit()
            conexao.close()
            return True
    
        except Exception as e:
            print(f"deu erro aqui: {e}")
            return False
        
    @staticmethod
    def alterar(id_categoria:int, descricao:str, valor:int, data:str, id_despesa:int, login:str) -> bool:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("erro ao tentar conectar")
            return None

        try:
            cursor.execute("""
                            UPDATE tb_despesas SET
                                id_categoria = %s,
                                descricao_despesa = %s,
                                valor = %s,
                                dt_cadastro = %s
                            WHERE
                                id_despesa = %s
                                AND login = %s;
                            """,
                            [id_categoria, descricao, valor, data, id_despesa, login])
            
            conexao.commit()
            conexao.close()
            return True
    
        except Exception as e:
            print(f"deu erro aqui: {e}")
            return False