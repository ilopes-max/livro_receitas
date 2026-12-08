import flet as ft
from src.model.usuario_model import Usuario


class CadastroUsuarioView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()
        self.pagina = pagina
        self.route = "/cadastro"
        self.bgcolor = "#FFFDF7"
        self.horizontal_alignment = "center"
        self.vertical_alignment = "center"

        # Cria o título da tela
        titulo = ft.Text(value="CADASTRO DE USUÁRIO", size=25, weight=ft.FontWeight.BOLD, color="#4A3525")

        # Campos para o usuário informar seus dados
        self.campo_nome = ft.TextField(label="Nome", width=320, border_radius=10, border_color = "#D6C7B2")
        self.campo_email = ft.TextField(label="E-mail", width=320, border_radius=10, border_color = "#D6C7B2")
        self.campo_senha = ft.TextField(label="Senha", width=320, border_radius=10, password=True, can_reveal_password=True, border_color = "#D6C7B2")

        # Botão que realiza o cadastro
        botao_cadastrar = ft.Button(content="Cadastrar", width=320, on_click=self.cadastrar, color="#835930", bgcolor = "#FFF8F0")

        # Botão para voltar à tela de login
        voltar_login = ft.Button(content="Voltar para Login", width=320, on_click=lambda e: self.pagina.navigate("/login"),color="#835930",bgcolor = "#FFF8F0")

        # Adiciona todos os componentes na tela
        self.controls = [titulo, self.campo_nome, self.campo_email, self.campo_senha, botao_cadastrar, voltar_login]

    def cadastrar(self, e):
        # Pega os dados digitados pelo usuário
        nome = self.campo_nome.value.strip()
        email = self.campo_email.value.strip()
        senha = self.campo_senha.value

        # Verifica se todos os campos foram preenchidos
        if not nome or not email or not senha:
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Preencha todos os campos!")))
            return

        # Cadastra o usuário no banco de dados
        if Usuario().cadastrar(nome, email, senha):
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Cadastro efetuado com sucesso!")))

            # Redireciona para a tela de login
            self.pagina.navigate("/login")
        else:
            # Exibe uma mensagem caso ocorra algum erro
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Erro ao cadastrar usuário.")))