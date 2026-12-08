import flet as ft
from src.model.usuario_model import Usuario


class LoginUsuarioView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()
        self.pagina = pagina
        self.route = "/login"
        self.bgcolor = "#FFFDF7"
        self.horizontal_alignment = "center"
        self.vertical_alignment = "center"

        titulo = ft.Text(value="LIVRO DE RECEITAS", size=28, weight=ft.FontWeight.BOLD, color="#4A3525")
        self.campo_email = ft.TextField(label="E-mail", width=320, border_radius=10, border_color = "#D6C7B2")
        self.campo_senha = ft.TextField(label="Senha", width=320, border_radius=10, password=True, can_reveal_password=True, border_color = "#D6C7B2")

        botao_entrar = ft.Button(content="Entrar", width=320, on_click=self.verificar,color="#835930",bgcolor = "#FFF8F0")
        botao_cadastrar = ft.Button(content="Criar uma conta", width=320, on_click=lambda e: self.pagina.navigate("/cadastro"),color="#835930",bgcolor = "#FFF8F0")

        self.controls = [titulo, self.campo_email, self.campo_senha, botao_entrar, botao_cadastrar]

    def verificar(self, e):
        email = self.campo_email.value.strip()
        senha = self.campo_senha.value

        if not email or not senha:
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Preencha todos os campos!")))
            return

        resultado = Usuario().verificar(email, senha)
        if resultado:
            self.pagina.session.store.set("usuario_logado", resultado)
            self.pagina.navigate("/principal")
        else:
            self.pagina.show_dialog(ft.SnackBar(ft.Text("E-mail ou senha inválidos.")))
