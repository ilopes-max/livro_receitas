from src.database.conexao import Conexao


class Categoria:
    def __init__(self):
        pass

    @staticmethod
    def adicionar(nome_categoria: str) -> int:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("Erro ao conectar")
            return None
        try:
            cursor.execute(
                "INSERT INTO tb_categorias (nome_categoria) VALUES (%s)",
                [nome_categoria]
            )
            id_categoria = cursor.lastrowid
            conexao.commit()
            conexao.close()
            return id_categoria
        except Exception as e:
            print(f"Erro ao adicionar: {e}")
            return None

    @staticmethod
    def recuperar() -> list:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            return []
        cursor.execute("SELECT id_categoria, nome_categoria FROM tb_categorias ORDER BY nome_categoria")
        categorias = cursor.fetchall()
        conexao.close()
        return categorias

    @staticmethod
    def excluir(id_categoria: int) -> bool:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("Erro ao conectar")
            return False
        try:
            cursor.execute("DELETE FROM tb_categorias WHERE id_categoria = %s", [id_categoria])
            conexao.commit()
            conexao.close()
            return True
        except Exception as e:
            print(f"Erro ao excluir: {e}")
            conexao.rollback()
            conexao.close()
            return False
