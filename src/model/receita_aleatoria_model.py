import random
from src.database.conexao import Conexao


class Receita:

    @staticmethod
    def adicionar(id_usuario, id_categoria, nome_receita, instrucoes):
        # Abre a conexão com o banco de dados
        conexao, cursor = Conexao.conectar()

        if conexao is None:
            return None

        try:
            # Cadastra uma nova receita
            cursor.execute("""
                INSERT INTO tb_receitas
                    (id_usuario, id_categoria, nome_receita, instrucoes)
                VALUES (%s, %s, %s, %s)
            """, (id_usuario, id_categoria, nome_receita, instrucoes))

            # Guarda o ID da receita cadastrada
            id_receita = cursor.lastrowid

            # Salva as alterações no banco
            conexao.commit()
            return id_receita

        except Exception as erro:
            # Desfaz as alterações em caso de erro
            conexao.rollback()
            print("Erro ao adicionar receita:", erro)
            return None

        finally:
            # Fecha a conexão com o banco
            cursor.close()
            conexao.close()

    @staticmethod
    def recuperar(id_usuario):
        # Abre a conexão com o banco de dados
        conexao, cursor = Conexao.conectar()

        if conexao is None:
            return []

        try:
            # Busca todas as receitas do usuário
            cursor.execute("""
                SELECT r.id_receita, r.id_usuario, r.id_categoria,
                       r.nome_receita, r.instrucoes, c.nome_categoria
                FROM tb_receitas r
                LEFT JOIN tb_categorias c
                    ON c.id_categoria = r.id_categoria
                WHERE r.id_usuario = %s
                ORDER BY r.nome_receita
            """, (id_usuario,))

            return cursor.fetchall()

        except Exception as erro:
            print("Erro ao recuperar receitas:", erro)
            return []

        finally:
            # Fecha a conexão com o banco
            cursor.close()
            conexao.close()

    @staticmethod
    def gerar_aleatoria(id_usuario):
        # Recupera todas as receitas do usuário
        receitas = Receita.recuperar(id_usuario)

        if not receitas:
            return None

        # Escolhe uma receita aleatoriamente
        receita = random.choice(receitas)

        # Abre a conexão para buscar os ingredientes
        conexao, cursor = Conexao.conectar()

        if conexao is None:
            return None

        try:
            # Busca os ingredientes da receita sorteada
            cursor.execute("""
                SELECT i.nome_ingredientes, ri.quantidade
                FROM tb_receitas_ingredientes ri
                INNER JOIN tb_ingredientes i
                    ON i.id_ingredientes = ri.id_ingredientes
                WHERE ri.id_receita = %s
                  AND ri.id_usuario = %s
                ORDER BY i.nome_ingredientes
            """, (receita["id_receita"], id_usuario))

            receita["ingredientes"] = cursor.fetchall()
            return receita

        except Exception as erro:
            print("Erro ao recuperar ingredientes:", erro)

            # Se ocorrer erro, retorna a receita sem ingredientes
            receita["ingredientes"] = []
            return receita

        finally:
            # Fecha a conexão com o banco
            cursor.close()
            conexao.close()

    @staticmethod
    def excluir(id_receita, id_usuario):
        # Abre a conexão com o banco de dados
        conexao, cursor = Conexao.conectar()

        if conexao is None:
            return False

        try:
            # Exclui os ingredientes relacionados à receita
            cursor.execute("""
                DELETE FROM tb_receitas_ingredientes
                WHERE id_receita = %s AND id_usuario = %s
            """, (id_receita, id_usuario))

            cursor.execute("""
                DELETE FROM tb_ingredientes
                WHERE id_receita = %s AND id_usuario = %s
            """, (id_receita, id_usuario))

            # Exclui a receita
            cursor.execute("""
                DELETE FROM tb_receitas
                WHERE id_receita = %s AND id_usuario = %s
            """, (id_receita, id_usuario))

            excluiu = cursor.rowcount > 0

            # Salva as alterações no banco
            conexao.commit()
            return excluiu

        except Exception as erro:
            # Desfaz as alterações em caso de erro
            conexao.rollback()
            print("Erro ao excluir receita:", erro)
            return False

        finally:
            # Fecha a conexão com o banco
            cursor.close()
            conexao.close()