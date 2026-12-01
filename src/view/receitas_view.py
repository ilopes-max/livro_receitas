import flet as ft
from src.model.receita_model import Receita


class ReceitaUsuarioView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()
        self.pagina = pagina
        self.route = "/receitas"
        self.bgcolor = "#FFFBE6"
        self.horizontal_alignment = "center"

        dados_usuario = pagina.session.store.get("usuario_logado") or {}
        self.id_usuario = dados_usuario.get("id_usuario")

        titulo = ft.Text(value="Minhas Receitas", size=28, weight=ft.FontWeight.BOLD, color="#8A6212")
        self.lista_receitas = []

        tabela = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("Receita", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Categoria", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Modo de Preparo", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Excluir", weight=ft.FontWeight.BOLD)),
            ],
            rows=self.lista_receitas,
        )

        self.controls = [titulo, tabela]
        self.atualizar_receitas()

    def atualizar_receitas(self):
        self.lista_receitas.clear()
        for r in Receita().recuperar(self.id_usuario):
            self.lista_receitas.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(str(r["nome_receita"]))),
                        ft.DataCell(ft.Text(str(r.get("nome_categoria") or "Sem categoria"))),
                        ft.DataCell(ft.Text(str(r.get("instrucoes") or ""))),
                        ft.DataCell(ft.IconButton(icon=ft.Icons.DELETE, key=r["id_receita"], on_click=self.excluir_receita)),
                    ]
                )
            )
        self.pagina.update()

    def excluir_receita(self, e):
        Receita().excluir(e.control.key, self.id_usuario)
        self.atualizar_receitas()
