import random
from src.database.conexao import Conexao


class Receita:

    @staticmethod
    def adicionar(id_usuario, id_categoria, nome_receita, instrucoes):
        conexao, cursor = Conexao.conectar()

        if conexao is None:
            return None

        try:
            cursor.execute("""
                INSERT INTO tb_receitas
                    (id_usuario, id_categoria, nome_receita, instrucoes)
                VALUES (%s, %s, %s, %s)
            """, (id_usuario, id_categoria, nome_receita, instrucoes))

            id_receita = cursor.lastrowid
            conexao.commit()
            return id_receita

        except Exception as erro:
            conexao.rollback()
            print("Erro ao adicionar receita:", erro)
            return None

        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def recuperar(id_usuario):
        conexao, cursor = Conexao.conectar()

        if conexao is None:
            return []

        try:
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
            cursor.close()
            conexao.close()

    @staticmethod
    def gerar_aleatoria(id_usuario):
        receitas = Receita.recuperar(id_usuario)

        if not receitas:
            return None

        receita = random.choice(receitas)

        conexao, cursor = Conexao.conectar()

        if conexao is None:
            return None

        try:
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
            receita["ingredientes"] = []
            return receita

        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def excluir(id_receita, id_usuario):
        conexao, cursor = Conexao.conectar()

        if conexao is None:
            return False

        try:
            cursor.execute("""
                DELETE FROM tb_receitas_ingredientes
                WHERE id_receita = %s AND id_usuario = %s
            """, (id_receita, id_usuario))

            cursor.execute("""
                DELETE FROM tb_ingredientes
                WHERE id_receita = %s AND id_usuario = %s
            """, (id_receita, id_usuario))

            cursor.execute("""
                DELETE FROM tb_receitas
                WHERE id_receita = %s AND id_usuario = %s
            """, (id_receita, id_usuario))

            excluiu = cursor.rowcount > 0
            conexao.commit()
            return excluiu

        except Exception as erro:
            conexao.rollback()
            print("Erro ao excluir receita:", erro)
            return False

        finally:
            cursor.close()
            conexao.close()