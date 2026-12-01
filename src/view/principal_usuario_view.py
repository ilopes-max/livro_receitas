import flet as ft


class PrincipalUsuarioView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()
        self.pagina = pagina
        self.route = "/principal"
        self.bgcolor = "#FFF8F0"
        self.horizontal_alignment = "center"
        self.vertical_alignment = "center"

        dados_usuario = pagina.session.store.get("usuario_logado") or {}
        nome_usuario = dados_usuario.get("nome", "Usuário")

        titulo = ft.Text(value=f"Seja Bem-vindo, {nome_usuario}!", size=28, weight=ft.FontWeight.BOLD, color="#8B4513")
        subtitulo = ft.Text(value="Use a barra inferior para navegar entre categorias, receitas e ingredientes.", size=16)

        self.controls = [titulo, subtitulo]
