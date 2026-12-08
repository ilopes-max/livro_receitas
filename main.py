import flet as ft
from src.view.login_usuario_view import LoginUsuarioView
from src.view.cadastro_usuario import CadastroUsuarioView
from src.view.principal_usuario_view import PrincipalUsuarioView
from src.view.categoria_view import CategoriaUsuarioView
from src.view.add_receita_view import AddReceitaUsuarioView
from src.view.receitas_view import ReceitaUsuarioView
from src.view.ingrediente_view import IngredienteUsuarioView
from src.view.receita_aleatoria_view import ReceitaAleatoriaView


def main(pagina: ft.Page):
    # Configura o título e o tema da aplicação
    pagina.title = "Livro de Receitas"
    pagina.theme_mode = ft.ThemeMode.LIGHT

    def navegacao(componente):
        # Identifica qual opção da barra de navegação foi selecionada
        item_clicado = componente.control.selected_index

        # Relaciona cada botão com uma tela do sistema
        rotas_nav = {
            0: "/principal",
            1: "/categoria",
            2: "/add_receitas",
            3: "/receitas",
            4: "/ingredientes",
            5: "/receita-aleatoria",
            6: "/login",
        }

        # Remove os dados do usuário ao sair da conta
        if item_clicado == 6:
            pagina.session.store.remove("usuario_logado")

        pagina.navigate(rotas_nav.get(item_clicado, "/principal"))

    # Cria a barra de navegação do sistema
    barra_navegacao = ft.NavigationBar(
        destinations=[
            ft.NavigationBarDestination(icon=ft.Icons.HOME, label="Principal"),
            ft.NavigationBarDestination(icon=ft.Icons.FORMAT_LIST_BULLETED_OUTLINED, label="Categoria"),
            ft.NavigationBarDestination(icon=ft.Icons.ADD_CIRCLE_OUTLINE, label="Adicionar Receita"),
            ft.NavigationBarDestination(icon=ft.Icons.MENU_BOOK, label="Receitas"),
            ft.NavigationBarDestination(icon=ft.Icons.KITCHEN, label="Ingredientes"),
            ft.NavigationBarDestination(icon=ft.Icons.ALL_INCLUSIVE, label="Receita Aleatoria"),
            ft.NavigationBarDestination(icon=ft.Icons.LOGOUT, label="Sair"),
        ],
        on_change=navegacao,
    )

    def roteamento(e=None, id_usuario=None):
        # Limpa a tela atual antes de abrir outra
        pagina.views.clear()

        # Abre a tela correspondente à rota atual
        if pagina.route == "/cadastro":
            pagina.views.append(CadastroUsuarioView(pagina))
        elif pagina.route == "/login":
            pagina.views.append(LoginUsuarioView(pagina))
        elif pagina.route == "/principal":
            tela = PrincipalUsuarioView(pagina)
            tela.navigation_bar = barra_navegacao
            pagina.views.append(tela)
        elif pagina.route == "/categoria":
            tela = CategoriaUsuarioView(pagina)
            tela.navigation_bar = barra_navegacao
            pagina.views.append(tela)
        elif pagina.route == "/add_receitas":
            tela = AddReceitaUsuarioView(pagina)
            tela.navigation_bar = barra_navegacao
            pagina.views.append(tela)
        elif pagina.route == "/receitas":
            tela = ReceitaUsuarioView(pagina)
            tela.navigation_bar = barra_navegacao
            pagina.views.append(tela)
        elif pagina.route == "/ingredientes":
            tela = IngredienteUsuarioView(pagina)
            tela.navigation_bar = barra_navegacao
            pagina.views.append(tela)
        elif pagina.route == "/receita-aleatoria":
            tela = ReceitaAleatoriaView(pagina)
            tela.navigation_bar = barra_navegacao
            pagina.views.append(tela)

        # Atualiza a tela
        pagina.update()

    # Define a função responsável por trocar as telas
    pagina.on_route_change = roteamento

    # Carrega a primeira tela do sistema
    roteamento()
    pagina.navigate("/login")


# Inicia a aplicação
ft.run(main)