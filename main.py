import flet as ft
from database.db_setup import init_db
from views.login_view import login_view
from views.registro_view import registro_view

def main(page: ft.Page):
    # 1. Configuración de la Ventana
    page.title = "Pro-Ciegos I.A.P. | Aprendizaje Accesible"
    page.theme_mode = "dark"
    page.bgcolor = "#000c1a"
    page.window.width = 450
    page.window.height = 800
    page.window.resizable = False
    
    # 2. Inicializar DB
    init_db()

    # 3. SISTEMA DE NAVEGACIÓN PERSONALIZADO (A prueba de balas)
    # Evitamos los métodos nativos de Flet que causan conflictos asíncronos
    def cambiar_pantalla(ruta):
        page.views.clear()
        
        if ruta == "/login":
            page.views.append(login_view(page))
            
        elif ruta == "/registro":
            page.views.append(registro_view(page))
            
        elif ruta == "/dashboard":
            page.views.append(ft.View(
                route="/dashboard",
                bgcolor="#0a192f",
                vertical_alignment="center",
                horizontal_alignment="center",
                controls=[
                    ft.Text("DASHBOARD (En construcción)", size=24, color="gold"),
                    ft.ElevatedButton(
                        "Cerrar Sesión", 
                        on_click=lambda _: page.cambiar_pantalla("/login")
                    )
                ]
            ))
        page.update()

    # Inyectamos nuestra función a la página para poder llamarla desde cualquier archivo
    page.cambiar_pantalla = cambiar_pantalla
    
    # Arrancamos la aplicación en el Login
    page.cambiar_pantalla("/login")

if __name__ == "__main__":
    ft.run(main, assets_dir="assets")