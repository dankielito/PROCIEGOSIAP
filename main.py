import flet as ft
from database.db_setup import init_db
from views.login_view import login_view
from views.registro_view import registro_view
from views.dashboard_view import dashboard_view

def main(page: ft.Page):
    # Configuración de ventana (1200x750 para el split-screen)
    page.title = "Pro-Ciegos I.A.P. | Aprendizaje Accesible"
    page.theme_mode = "dark"
    page.bgcolor = "#000c1a"
    page.window.width = 1200
    page.window.height = 750
    page.window.resizable = False
    
    init_db()

    # Router manual simplificado
    def cambiar_pantalla(ruta):
        page.views.clear()
        
        if ruta == "/login":
            page.views.append(login_view(page))
        elif ruta == "/registro":
            page.views.append(registro_view(page))
        elif ruta == "/dashboard":
            page.views.append(dashboard_view(page))
            
        page.update()

    page.cambiar_pantalla = cambiar_pantalla
    page.cambiar_pantalla("/login")

if __name__ == "__main__":
    ft.run(main, assets_dir="assets")