import flet as ft


class PrincipalUsuarioView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()
        self.pagina = pagina
        self.route = "/principal"
        self.bgcolor = "#FFFDF7"
        self.horizontal_alignment = "center"
        self.vertical_alignment = "center"

        # Recupera os dados do usuário que fez o login
        dados_usuario = pagina.session.store.get("usuario_logado") or {}
        nome_usuario = dados_usuario.get("nome", "Usuário")

        # Título de boas-vindas com o nome do usuário
        titulo = ft.Text(value=f"Seja Bem-vindo, {nome_usuario}!", size=28, weight=ft.FontWeight.BOLD, color="#4A3525")

        # Texto com uma orientação sobre como navegar no sistema
        subtitulo = ft.Text(value="Use a barra inferior para navegar entre categorias, receitas e ingredientes.", size=16, color="#4A3525")

        # Adiciona os textos na tela principal
        self.controls = [titulo, subtitulo]