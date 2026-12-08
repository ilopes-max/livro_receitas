from src.database.conexao import Conexao


class Categoria:
    def __init__(self):
        pass

    @staticmethod
    def adicionar(nome_categoria: str) -> int:
        # Abre a conexão com o banco de dados
        conexao, cursor = Conexao().conectar()

        if not conexao:
            print("Erro ao conectar")
            return None

        try:
            # Insere uma nova categoria no banco
            cursor.execute(
                "INSERT INTO tb_categorias (nome_categoria) VALUES (%s)",
                [nome_categoria]
            )

            # Guarda o ID da categoria cadastrada
            id_categoria = cursor.lastrowid

            # Salva as alterações no banco
            conexao.commit()
            conexao.close()

            return id_categoria

        except Exception as e:
            print(f"Erro ao adicionar: {e}")
            return None

    @staticmethod
    def recuperar() -> list:
        # Abre a conexão com o banco de dados
        conexao, cursor = Conexao().conectar()

        if not conexao:
            return []

        # Busca todas as categorias cadastradas
        cursor.execute("SELECT id_categoria, nome_categoria FROM tb_categorias ORDER BY nome_categoria")
        categorias = cursor.fetchall()

        conexao.close()
        return categorias

    @staticmethod
    def excluir(id_categoria: int) -> bool:
        # Abre a conexão com o banco de dados
        conexao, cursor = Conexao().conectar()

        if not conexao:
            print("Erro ao conectar")
            return False

        try:
            # Exclui a categoria selecionada
            cursor.execute("DELETE FROM tb_categorias WHERE id_categoria = %s", [id_categoria])

            # Salva as alterações no banco
            conexao.commit()
            conexao.close()
            return True

        except Exception as e:
            print(f"Erro ao excluir: {e}")

            # Desfaz as alterações em caso de erro
            conexao.rollback()
            conexao.close()
            return False