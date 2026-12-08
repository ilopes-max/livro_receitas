import flet as ft
from src.model.categoria_model import Categoria


class CategoriaUsuarioView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()
        self.pagina = pagina
        self.route = "/categoria"
        self.bgcolor = "#eeddee"
        self.horizontal_alignment = "center"

        # Título da tela
        titulo = ft.Text(value="Categorias", size=38, weight=ft.FontWeight.BOLD, color="#4d1a4d")

        # Campo para digitar o nome da nova categoria
        self.texto_cadastrar = ft.TextField(label="Nova Categoria", width=300, border_radius=10, border_color = "#c488c4")

        # Botão para salvar a categoria
        botao_salvar = ft.Button(content="Salvar", on_click=self.cadastrar_categoria, color = "#732673", bgcolor = "#eeddee")

        # Coluna onde serão exibidas as categorias cadastradas
        self.coluna_categorias = ft.Column(horizontal_alignment="center")

        # Adiciona os componentes na tela
        self.controls = [
            titulo,
            ft.Row(controls=[self.texto_cadastrar, botao_salvar], alignment=ft.MainAxisAlignment.CENTER),
            self.coluna_categorias,
        ]

        # Carrega a lista de categorias ao abrir a tela
        self.atualizar_lista()

    def cadastrar_categoria(self, e):
        # Pega o nome informado pelo usuário
        nome = self.texto_cadastrar.value.strip()

        # Verifica se o campo foi preenchido
        if not nome:
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Digite o nome da categoria!")))
            return

        # Cadastra a categoria e atualiza a lista
        if Categoria().adicionar(nome):
            self.texto_cadastrar.value = ""
            self.atualizar_lista()
        else:
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Erro ao cadastrar categoria.")))

    def atualizar_lista(self):
        # Limpa a lista e carrega novamente as categorias
        self.coluna_categorias.controls.clear()

        for cat in Categoria().recuperar():
            self.coluna_categorias.controls.append(
                ft.Row(
                    controls=[
                        ft.Text(cat["nome_categoria"], width=250, size=16),
                        # Botão para excluir a categoria
                        ft.IconButton(icon=ft.Icons.DELETE_OUTLINE, data=cat["id_categoria"], on_click=self.excluir),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                )
            )

        # Atualiza a tela
        self.pagina.update()

    def excluir(self, e):
        # Exclui a categoria selecionada e atualiza a lista
        Categoria().excluir(e.control.data)
        self.atualizar_lista()