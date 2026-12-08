import flet as ft
from src.model.receita_model import Receita
from src.model.indrediente_model import Ingrediente


class IngredienteUsuarioView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()
        self.pagina = pagina
        self.route = "/ingredientes"
        self.bgcolor = "#cce0ff"
        self.horizontal_alignment = "center"

        dados_usuario = pagina.session.store.get("usuario_logado") or {}
        self.id_usuario = dados_usuario.get("id_usuario")

        titulo = ft.Text(value="Ingredientes da Receita", size=28, weight=ft.FontWeight.BOLD, color="#002966")
        self.receitas_cache = Receita().recuperar(self.id_usuario)
        opcoes = [ft.DropdownOption(key=str(r["id_receita"]), text=r["nome_receita"]) for r in self.receitas_cache]

        self.receita = ft.Dropdown(label="Receita", width=350, options=opcoes, on_select=self.atualizar_lista, border_color = "#4d94ff")
        self.nome = ft.TextField(label="Ingrediente", width=350, border_color = "#4d94ff")
        self.quantidade = ft.TextField(label="Quantidade (ex: 2 xícaras)", width=350, border_color = "#4d94ff")
        botao_add = ft.Button(content="Adicionar Ingrediente", on_click=self.adicionar, color = "#003d99", bgcolor = "#cce0ff")
        self.lista = ft.Column(horizontal_alignment="center")

        self.controls = [titulo, self.receita, self.nome, self.quantidade, botao_add, self.lista]

    def adicionar(self, e):
        if not self.receita.value or not self.nome.value.strip() or not self.quantidade.value.strip():
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Preencha todos os campos!")))
            return

        id_receita = int(self.receita.value)
        receita = next((r for r in self.receitas_cache if r["id_receita"] == id_receita), None)
        if not receita:
            return

        if Ingrediente().adicionar(id_receita, self.id_usuario, receita["id_categoria"], self.nome.value.strip(), self.quantidade.value.strip()):
            self.nome.value = ""
            self.quantidade.value = ""
            self.atualizar_lista()
        else:
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Erro ao salvar ingrediente.")))

    def atualizar_lista(self, e=None):
        self.lista.controls.clear()
        if self.receita.value:
            for item in Ingrediente().recuperar(int(self.receita.value), self.id_usuario):
                self.lista.controls.append(ft.Text(f"{item['nome_ingredientes']} — {item['quantidade']}"))
        self.pagina.update()
