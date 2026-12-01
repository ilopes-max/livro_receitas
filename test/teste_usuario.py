from src.model.usuario_model import Usuario

resultado = Usuario().cadastrar("Ana", "ana@email.com", "1234")
print("Cadastro:", resultado)
print("Login:", Usuario().verificar("ana@email.com", "1234"))
