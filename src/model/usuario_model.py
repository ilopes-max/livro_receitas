from src.database.conexao import Conexao
import hashlib


class Usuario:
    def __init__(self):
        pass

    @staticmethod
    def gerar_hash(senha: str) -> str:
        return hashlib.sha256(senha.encode("utf-8")).hexdigest()

    @staticmethod
    def cadastrar(nome: str, email: str, senha: str) -> bool:
        conexao, cursor = Conexao().conectar()
        if conexao is None:
            print("Erro ao tentar conectar!")
            return False
        try:
            cursor.execute(
                "INSERT INTO tb_usuarios (nome, email, senha) VALUES (%s, %s, %s)",
                [nome, email, Usuario.gerar_hash(senha)]
            )
            conexao.commit()
            conexao.close()
            return True
        except Exception as e:
            print(f"Erro ao inserir: {e}")
            return False

    @staticmethod
    def verificar(email: str, senha: str) -> dict:
        conexao, cursor = Conexao().conectar()
        if conexao is None:
            print("Erro ao verificar!")
            return {}
        cursor.execute(
            "SELECT id_usuario, nome, email FROM tb_usuarios WHERE email = %s AND senha = %s",
            [email, Usuario.gerar_hash(senha)]
        )
        resultado = cursor.fetchone()
        conexao.close()
        return resultado
