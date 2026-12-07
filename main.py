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
    pagina.title = "Livro de Receitas"
    pagina.theme_mode = ft.ThemeMode.LIGHT

    def navegacao(componente):
        item_clicado = componente.control.selected_index
        rotas_nav = {
            0: "/principal",
            1: "/categoria",
            2: "/add_receitas",
            3: "/receitas",
            4: "/ingredientes",
            5: "/receita-aleatoria",
            6: "/login",
        }
        if item_clicado == 6:
            pagina.session.store.remove("usuario_logado")
        pagina.navigate(rotas_nav.get(item_clicado, "/principal"))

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
        pagina.views.clear()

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

            

        pagina.update()

    pagina.on_route_change = roteamento
    roteamento()
    pagina.navigate("/login")


ft.run(main)
