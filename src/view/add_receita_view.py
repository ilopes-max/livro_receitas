import flet as ft
from src.model.categoria_model import Categoria
from src.model.receita_model import Receita


class AddReceitaUsuarioView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()
        self.pagina = pagina
        self.route = "/add_receitas"
        self.bgcolor = "#f7d5ee"
        self.horizontal_alignment = "center"

        # Recupera os dados do usuário que fez o login
        dados_usuario = pagina.session.store.get("usuario_logado") or {}
        self.id_usuario = dados_usuario.get("id_usuario")

        # Cria o título da tela
        titulo = ft.Text(value="Adicionar Receita", size=28, weight=ft.FontWeight.BOLD, color="#66004d")

        # Campo para digitar o nome da receita
        self.nome = ft.TextField(label="Nome da Receita", width=400, border_radius=10, border_color ="#e16ac4" )

        # Campo para escrever o modo de preparo
        self.instrucoes = ft.TextField(label="Modo de Preparo", multiline=True, min_lines=3, max_lines=6, width=400, border_radius=10, border_color ="#e16ac4")

        # Carrega as categorias cadastradas para o usuário escolher
        opcoes = [ft.DropdownOption(key=str(c["id_categoria"]), text=c["nome_categoria"]) for c in Categoria().recuperar() ]
        self.categoria = ft.Dropdown(label="Categoria", width=400, options=opcoes, border_color = "#e16ac4")

        # Botão que salva a receita
        botao_add = ft.Button(content="Salvar Receita", width=200, on_click=self.add, color="#990073", bgcolor = "#f7d5ee")

        # Adiciona todos os componentes na tela
        self.controls = [titulo, self.nome, self.instrucoes, self.categoria, botao_add]

    def add(self, e):
        # Pega os dados informados pelo usuário
        nome = self.nome.value.strip()
        instrucoes = self.instrucoes.value.strip()
        id_categoria = self.categoria.value

        # Verifica se os campos obrigatórios foram preenchidos
        if not nome or not id_categoria:
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Informe o nome e a categoria da receita!")))
            return

        # Salva a receita no banco de dados
        if Receita().adicionar(self.id_usuario, int(id_categoria), nome, instrucoes):
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Receita cadastrada com sucesso!")))

            # Limpa os campos após o cadastro
            self.nome.value = ""
            self.instrucoes.value = ""
            self.categoria.value = None
            self.pagina.update()
        else:
            # Exibe uma mensagem caso ocorra algum erro
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Erro ao cadastrar receita.")))