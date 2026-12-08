from src.database.conexao import Conexao
import hashlib


class Usuario:
    def __init__(self):
        pass

    @staticmethod
    def gerar_hash(senha: str) -> str:
        # Gera uma versão criptografada da senha
        return hashlib.sha256(senha.encode("utf-8")).hexdigest()

    @staticmethod
    def cadastrar(nome: str, email: str, senha: str) -> bool:
        # Abre a conexão com o banco de dados
        conexao, cursor = Conexao().conectar()

        if conexao is None:
            print("Erro ao tentar conectar!")
            return False

        try:
            # Cadastra um novo usuário com a senha criptografada
            cursor.execute(
                "INSERT INTO tb_usuarios (nome, email, senha) VALUES (%s, %s, %s)",
                [nome, email, Usuario.gerar_hash(senha)]
            )

            # Salva as alterações no banco
            conexao.commit()
            conexao.close()
            return True

        except Exception as e:
            print(f"Erro ao inserir: {e}")
            return False

    @staticmethod
    def verificar(email: str, senha: str) -> dict:
        # Abre a conexão com o banco de dados
        conexao, cursor = Conexao().conectar()

        if conexao is None:
            print("Erro ao verificar!")
            return {}

        # Verifica se o e-mail e a senha informados existem no banco
        cursor.execute(
            "SELECT id_usuario, nome, email FROM tb_usuarios WHERE email = %s AND senha = %s",
            [email, Usuario.gerar_hash(senha)]
        )

        # Guarda os dados do usuário encontrado
        resultado = cursor.fetchone()

        conexao.close()
        return resultado