import flet as ft
from src.model.receita_model import Receita


class ReceitaUsuarioView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()
        self.pagina = pagina
        self.route = "/receitas"
        self.bgcolor = "#FFFBE6"
        self.horizontal_alignment = "center"

        # Recupera os dados do usuário que fez o login
        dados_usuario = pagina.session.store.get("usuario_logado") or {}
        self.id_usuario = dados_usuario.get("id_usuario")

        # Título da tela
        titulo = ft.Text(value="Minhas Receitas", size=28, weight=ft.FontWeight.BOLD, color="#8A6212")

        # Lista que armazenará as receitas exibidas na tabela
        self.lista_receitas = []

        # Cria a tabela para mostrar as receitas cadastradas
        tabela = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("Receita", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Categoria", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Modo de Preparo", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Excluir", weight=ft.FontWeight.BOLD)),
            ],
            rows=self.lista_receitas,
        )

        # Adiciona os componentes na tela
        self.controls = [titulo, tabela]

        # Carrega as receitas ao abrir a tela
        self.atualizar_receitas()

    def atualizar_receitas(self):
        # Limpa a lista e carrega novamente as receitas do usuário
        self.lista_receitas.clear()

        for r in Receita().recuperar(self.id_usuario):
            self.lista_receitas.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(str(r["nome_receita"]))),
                        ft.DataCell(ft.Text(str(r.get("nome_categoria") or "Sem categoria"))),
                        ft.DataCell(ft.Text(str(r.get("instrucoes") or ""))),
                        # Botão para excluir a receita
                        ft.DataCell(ft.IconButton(icon=ft.Icons.DELETE, key=r["id_receita"], on_click=self.excluir_receita)),
                    ]
                )
            )

        # Atualiza a tela
        self.pagina.update()

    def excluir_receita(self, e):
        # Exclui a receita selecionada e atualiza a tabela
        Receita().excluir(e.control.key, self.id_usuario)
        self.atualizar_receitas()