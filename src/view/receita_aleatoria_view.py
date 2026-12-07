import flet as ft
from src.model.receita_aleatoria_model import Receita


class ReceitaAleatoriaView:

    def __init__(self, page, id_usuario=None):
        self.page = page
        self.id_usuario = id_usuario

        self.nome = ft.Text(
            "Clique no botão para descobrir uma receita!",
            size=20,
            weight=ft.FontWeight.BOLD
        )

        self.modo_preparo = ft.Text(
            "",
            size=16
        )

        self.ingredientes = ft.Column(
            spacing=5
        )

    def gerar_receita(self, e):
        receita = Receita.recuperar_aleatoria(self.id_usuario)

        self.ingredientes.controls.clear()

        if receita is None:
            self.nome.value = "Nenhuma receita encontrada."
            self.modo_preparo.value = ""
            self.page.update()
            return

        self.nome.value = receita["nome_receita"]

        self.modo_preparo.value = receita["instrucoes"]

        for ingrediente in receita["ingredientes"]:
            texto = (
                f"- {ingrediente['nome']}: "
                f"{ingrediente['quantidade']}"
            )

            self.ingredientes.controls.append(
                ft.Text(texto, size=16)
            )

        self.page.update()

    def construir(self):

        botao = ft.Button(
            text="Gerar receita aleatória",
            icon=ft.Icons.CASINO,
            on_click=self.gerar_receita
        )

        return ft.View(
            route="/receita-aleatoria",
            controls=[
                ft.AppBar(
                    title=ft.Text("Receita aleatória")
                ),

                ft.Container(
                    content=ft.Column(
                        controls=[
                            ft.Text(
                                "O que vamos cozinhar hoje?",
                                size=24,
                                weight=ft.FontWeight.BOLD
                            ),

                            botao,

                            ft.Divider(),

                            ft.Text(
                                "Nome da receita:",
                                weight=ft.FontWeight.BOLD
                            ),

                            self.nome,

                            ft.Text(
                                "Modo de preparo:",
                                weight=ft.FontWeight.BOLD
                            ),

                            self.modo_preparo,

                            ft.Text(
                                "Ingredientes:",
                                weight=ft.FontWeight.BOLD
                            ),

                            self.ingredientes
                        ],
                        spacing=15,
                        scroll=ft.ScrollMode.AUTO
                    ),
                    padding=20,
                    expand=True
                )
            ]
        )