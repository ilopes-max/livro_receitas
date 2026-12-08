from src.database.conexao import Conexao


class Receita:
    def __init__(self):
        pass

    @staticmethod
    def adicionar(id_usuario: int, id_categoria: int, nome_receita: str, instrucoes: str) -> int:
        # Abre a conexão com o banco de dados
        conexao, cursor = Conexao().conectar()

        if not conexao:
            return None

        try:
            # Cadastra uma nova receita
            cursor.execute(
                "INSERT INTO tb_receitas (id_usuario, id_categoria, nome_receita, instrucoes) VALUES (%s, %s, %s, %s)",
                [id_usuario, id_categoria, nome_receita, instrucoes]
            )

            # Guarda o ID da receita cadastrada
            id_receita = cursor.lastrowid

            # Salva as alterações no banco
            conexao.commit()
            conexao.close()
            return id_receita

        except Exception as e:
            print(f"Erro ao inserir: {e}")

            # Desfaz as alterações em caso de erro
            conexao.rollback()
            conexao.close()
            return None

    @staticmethod
    def recuperar(id_usuario: int) -> list:
        # Abre a conexão com o banco de dados
        conexao, cursor = Conexao().conectar()

        if not conexao:
            return []

        # Busca todas as receitas do usuário
        cursor.execute("""
            SELECT r.id_receita, r.id_usuario, r.id_categoria, r.nome_receita,
                   r.instrucoes, c.nome_categoria
            FROM tb_receitas r
            LEFT JOIN tb_categorias c ON c.id_categoria = r.id_categoria
            WHERE r.id_usuario = %s
            ORDER BY r.nome_receita
        """, [id_usuario])

        receitas = cursor.fetchall()

        conexao.close()
        return receitas

    @staticmethod
    def excluir(id_receita: int, id_usuario: int) -> bool:
        # Abre a conexão com o banco de dados
        conexao, cursor = Conexao().conectar()

        if not conexao:
            return False

        try:
            # Exclui os ingredientes relacionados à receita
            cursor.execute("DELETE FROM tb_receitas_ingredientes WHERE id_receita = %s AND id_usuario = %s", [id_receita, id_usuario])
            cursor.execute("DELETE FROM tb_ingredientes WHERE id_receita = %s AND id_usuario = %s", [id_receita, id_usuario])

            # Exclui a receita
            cursor.execute("DELETE FROM tb_receitas WHERE id_receita = %s AND id_usuario = %s", [id_receita, id_usuario])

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