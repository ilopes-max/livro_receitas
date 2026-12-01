from src.database.conexao import Conexao


class Ingrediente:
    def __init__(self):
        pass

    @staticmethod
    def adicionar(id_receita: int, id_usuario: int, id_categoria: int, nome_ingredientes: str, quantidade: str) -> bool:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            return False
        try:
            cursor.execute(
                "INSERT INTO tb_ingredientes (id_receita, id_usuario, id_categoria, nome_ingredientes) VALUES (%s, %s, %s, %s)",
                [id_receita, id_usuario, id_categoria, nome_ingredientes]
            )
            id_ingredientes = cursor.lastrowid
            cursor.execute(
                "INSERT INTO tb_receitas_ingredientes (id_ingredientes, id_receita, id_usuario, id_categoria, quantidade) VALUES (%s, %s, %s, %s, %s)",
                [id_ingredientes, id_receita, id_usuario, id_categoria, quantidade]
            )
            conexao.commit()
            conexao.close()
            return True
        except Exception as e:
            print(f"Erro ao inserir: {e}")
            conexao.rollback()
            conexao.close()
            return False

    @staticmethod
    def recuperar(id_receita: int, id_usuario: int) -> list:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            return []
        cursor.execute("""
            SELECT ri.id_ingredientes, ri.id_receita, ri.quantidade, i.nome_ingredientes
            FROM tb_receitas_ingredientes ri
            INNER JOIN tb_ingredientes i ON i.id_ingredientes = ri.id_ingredientes
            WHERE ri.id_receita = %s AND ri.id_usuario = %s
            ORDER BY i.nome_ingredientes
        """, [id_receita, id_usuario])
        ingredientes = cursor.fetchall()
        conexao.close()
        return ingredientes
