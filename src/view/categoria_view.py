import flet as ft
from src.model.categoria_model import Categoria


class CategoriaUsuarioView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()
        self.pagina = pagina
        self.route = "/categoria"
        self.bgcolor = "#FFF1E6"
        self.horizontal_alignment = "center"

        titulo = ft.Text(value="Categorias", size=28, weight=ft.FontWeight.BOLD, color="#B85028")
        self.texto_cadastrar = ft.TextField(label="Nova Categoria", width=300, border_radius=10, border_color = "#E8B89A")
        botao_salvar = ft.Button(content="Salvar", on_click=self.cadastrar_categoria, color = "#D96B43", bgcolor = "#FFF1E6")

        self.coluna_categorias = ft.Column(horizontal_alignment="center")
        self.controls = [
            titulo,
            ft.Row(controls=[self.texto_cadastrar, botao_salvar], alignment=ft.MainAxisAlignment.CENTER),
            self.coluna_categorias,
        ]
        self.atualizar_lista()

    def cadastrar_categoria(self, e):
        nome = self.texto_cadastrar.value.strip()
        if not nome:
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Digite o nome da categoria!")))
            return

        if Categoria().adicionar(nome):
            self.texto_cadastrar.value = ""
            self.atualizar_lista()
        else:
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Erro ao cadastrar categoria.")))

    def atualizar_lista(self):
        self.coluna_categorias.controls.clear()
        for cat in Categoria().recuperar():
            self.coluna_categorias.controls.append(
                ft.Row(
                    controls=[
                        ft.Text(cat["nome_categoria"], width=250, size=16),
                        ft.IconButton(icon=ft.Icons.DELETE_OUTLINE, data=cat["id_categoria"], on_click=self.excluir),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                )
            )
        self.pagina.update()

    def excluir(self, e):
        Categoria().excluir(e.control.data)
        self.atualizar_lista()
