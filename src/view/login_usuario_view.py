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

        # Título da tela
        titulo = ft.Text(value="LIVRO DE RECEITAS", size=28, weight=ft.FontWeight.BOLD, color="#4A3525")

        # Campos para o usuário informar o e-mail e a senha
        self.campo_email = ft.TextField(label="E-mail", width=320, border_radius=10, border_color = "#D6C7B2")
        self.campo_senha = ft.TextField(label="Senha", width=320, border_radius=10, password=True, can_reveal_password=True, border_color = "#D6C7B2")

        # Botão para fazer o login
        botao_entrar = ft.Button(content="Entrar", width=320, on_click=self.verificar, color="#835930", bgcolor="#FFF8F0")

        # Botão para abrir a tela de cadastro
        botao_cadastrar = ft.Button(content="Criar uma conta", width=320, on_click=lambda e: self.pagina.navigate("/cadastro"), color="#835930", bgcolor="#FFF8F0")

        # Adiciona os componentes na tela
        self.controls = [titulo, self.campo_email, self.campo_senha, botao_entrar, botao_cadastrar]

    def verificar(self, e):
        # Pega os dados digitados pelo usuário
        email = self.campo_email.value.strip()
        senha = self.campo_senha.value

        # Verifica se todos os campos foram preenchidos
        if not email or not senha:
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Preencha todos os campos!")))
            return

        # Verifica se o login é válido
        resultado = Usuario().verificar(email, senha)

        if resultado:
            # Salva os dados do usuário logado e abre a tela principal
            self.pagina.session.store.set("usuario_logado", resultado)
            self.pagina.navigate("/principal")
        else:
            # Exibe uma mensagem caso o login esteja incorreto
            self.pagina.show_dialog(ft.SnackBar(ft.Text("E-mail ou senha inválidos.")))