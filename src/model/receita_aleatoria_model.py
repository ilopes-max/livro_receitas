import random
from src.database.conexao import Conexao


class Receita:

    @staticmethod
    def recuperar_aleatoria(id_usuario):
        conexao = Conexao()
        cursor = conexao.cursor()

        sql = """
            SELECT
                r.id_receita,
                r.nome_receita,
                r.instrucoes,
                i.nome_ingredientes,
                ri.quantidade
            FROM tb_receitas r
            LEFT JOIN tb_receitas_ingredientes ri
                ON r.id_receita = ri.id_receita
            LEFT JOIN tb_ingredientes i
                ON ri.id_ingredientes = i.id_ingredientes
            WHERE r.id_usuario = %s
        """

        cursor.execute(sql, (id_usuario,))
        resultados = cursor.fetchall()

        cursor.close()
        conexao.close()

        receitas = {}

        for linha in resultados:
            id_receita = linha[0]

            if id_receita not in receitas:
                receitas[id_receita] = {
                    "nome_receita": linha[1],
                    "instrucoes": linha[2],
                    "ingredientes": []
                }

            if linha[3] is not None:
                ingrediente = {
                    "nome": linha[3],
                    "quantidade": linha[4]
                }

                receitas[id_receita]["ingredientes"].append(ingrediente)

        lista_receitas = list(receitas.values())

        if len(lista_receitas) == 0:
            return None

        return random.choice(lista_receitas)