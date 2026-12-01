import mysql.connector


class Conexao:
    def __init__(self):
        pass

    @staticmethod
    def conectar():
        try:
            conexao = mysql.connector.connect(
                host="127.0.0.1",
                port="3306",
                user="root",
                password="root",
                database="bd_livro_receitas"
            )
            cursor = conexao.cursor(dictionary=True)
            return conexao, cursor
        except Exception as e:
            print(f"ERRO: {e}")
            return None, None
