import flet as ft
from src.model.receita_aleatoria_model import Receita


class ReceitaAleatoriaView(ft.View):

    def __init__(self, pagina):
        super().__init__()

        self.pagina = pagina
        self.route = "/receita-aleatoria"

        # Recupera os dados do usuário que fez o login
        usuario = pagina.session.store.get("usuario_logado") or {}
        self.id_usuario = usuario.get("id_usuario")

        # Campos onde serão exibidas as informações da receita sorteada
        self.nome = ft.Text("Clique no botão para sortear uma receita.", size=20)
        self.preparo = ft.Text("O modo de preparo aparecerá aqui.")
        self.ingredientes = ft.Column()

        self.bgcolor = "#d5f7e6"
        self.controls = [
            ft.Container(
                padding=20,
                content=ft.Column(
                    controls=[
                        # Título da tela
                        ft.Text(
                            "O que vamos preparar hoje?",
                            size=26,
                            weight=ft.FontWeight.BOLD,
                            color="#006633",
                            
                        ),

                        # Botão que sorteia uma receita
                        ft.Button(
                            content="Gerar receita aleatória",
                            icon=ft.Icons.CASINO,
                            bgcolor = "#d5f7e6",
                            color = "#006633",
                            on_click=self.gerar_receita
                        ),
                        ft.Divider(),
                        ft.Text("Nome da receita", weight=ft.FontWeight.BOLD),
                        self.nome,
                        ft.Text("Modo de preparo", weight=ft.FontWeight.BOLD),
                        self.preparo,
                        ft.Text("Ingredientes", weight=ft.FontWeight.BOLD),
                        self.ingredientes,

                        # Botão para voltar à tela principal
                        ft.TextButton(
                            content="Voltar",
                            on_click=self.voltar
                        )
                    ],
                    spacing=12,
                    scroll=ft.ScrollMode.AUTO
                )
            )
        ]

    def gerar_receita(self, e):
        # Verifica se existe um usuário logado
        if not self.id_usuario:
            self.pagina.open(
                ft.SnackBar(ft.Text("Faça login novamente para continuar."))
            )
            return

        # Busca uma receita aleatória do usuário
        receita = Receita.gerar_aleatoria(self.id_usuario)

        # Limpa a lista de ingredientes antes de exibir uma nova receita
        self.ingredientes.controls.clear()

        if receita is None:
            # Mensagem exibida quando não há receitas cadastradas
            self.nome.value = "Nenhuma receita cadastrada."
            self.preparo.value = ""
            self.ingredientes.controls.append(
                ft.Text("Cadastre uma receita para usar esta função.")
            )
        else:
            # Exibe os dados da receita sorteada
            self.nome.value = receita["nome_receita"]
            self.preparo.value = receita["instrucoes"] or "Modo de preparo não informado."

            # Exibe os ingredientes da receita
            if receita["ingredientes"]:
                for item in receita["ingredientes"]:
                    quantidade = item["quantidade"] or ""
                    texto = f'{item["nome_ingredientes"]} - {quantidade}'
                    self.ingredientes.controls.append(ft.Text(texto))
            else:
                self.ingredientes.controls.append(
                    ft.Text("Essa receita ainda não tem ingredientes cadastrados.")
                )

        # Atualiza a tela com as novas informações
        self.pagina.update()

    def voltar(self, e):
        # Retorna para a tela principal
        self.pagina.navigate("/principal")