import flet as ft
from src.model.categoria_model import Categoria
from src.model.receita_model import Receita


class AddReceitaUsuarioView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()
        self.pagina = pagina
        self.route = "/add_receitas"
        self.bgcolor = "#EDF6F2"
        self.horizontal_alignment = "center"

        dados_usuario = pagina.session.store.get("usuario_logado") or {}
        self.id_usuario = dados_usuario.get("id_usuario")

        titulo = ft.Text(value="Adicionar Receita", size=28, weight=ft.FontWeight.BOLD, color="#2A6F4E")
        self.nome = ft.TextField(label="Nome da Receita", width=400, border_radius=10, border_color ="#A3C9B6" )
        self.instrucoes = ft.TextField(label="Modo de Preparo", multiline=True, min_lines=3, max_lines=6, width=400, border_radius=10, border_color ="#A3C9B6")

        opcoes = [ft.DropdownOption(key=str(c["id_categoria"]), text=c["nome_categoria"]) for c in Categoria().recuperar() ]
        self.categoria = ft.Dropdown(label="Categoria", width=400, options=opcoes, border_color = "#A3C9B6")

        botao_add = ft.Button(content="Salvar Receita", width=200, on_click=self.add, color="#3B8C66", bgcolor = "#EDF6F2")
        self.controls = [titulo, self.nome, self.instrucoes, self.categoria, botao_add]

    def add(self, e):
        nome = self.nome.value.strip()
        instrucoes = self.instrucoes.value.strip()
        id_categoria = self.categoria.value

        if not nome or not id_categoria:
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Informe o nome e a categoria da receita!")))
            return

        if Receita().adicionar(self.id_usuario, int(id_categoria), nome, instrucoes):
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Receita cadastrada com sucesso!")))
            self.nome.value = ""
            self.instrucoes.value = ""
            self.categoria.value = None
            self.pagina.update()
        else:
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Erro ao cadastrar receita.")))
