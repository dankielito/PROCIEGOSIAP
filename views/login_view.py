import flet as ft
from database.db_setup import verificar_login

def login_view(page: ft.Page):
    
    error_text = ft.Text("", color="red400", size=13)
    
    txt_usuario = ft.TextField(
        label="Usuario", 
        prefix_icon="person",
        border_color="white24",
        focused_border_color="#D4AF37",
        color="white"
    )
    
    txt_password = ft.TextField(
        label="Contraseña", 
        prefix_icon="lock",
        password=True, 
        can_reveal_password=True,
        border_color="white24",
        focused_border_color="#D4AF37",
        color="white"
    )
    
    def btn_login_click(e):
        error_text.value = ""
        
        if not txt_usuario.value or not txt_password.value:
            error_text.value = "Por favor, llena todos los campos."
            page.update()
            return
        
        exito, data = verificar_login(txt_usuario.value, txt_password.value)
        
        if exito:
            page.session.set("user_data", data)
            # Usamos nuestra navegación personalizada
            page.cambiar_pantalla("/dashboard")
        else:
            error_text.value = "Usuario o contraseña incorrectos."
            page.update()

    return ft.View(
        route="/login",
        bgcolor="#001F3F", 
        padding=40,
        horizontal_alignment="center",
        vertical_alignment="center",
        controls=[
            ft.Image(src="img/logo.png", width=120, height=120, fit="contain"),
            ft.Container(height=10),
            ft.Text("Bienvenido", size=32, weight="bold", color="#D4AF37"),
            ft.Text("Inicia sesión en tu panel académico", size=14, color="white70"),
            ft.Container(height=30),
            txt_usuario,
            txt_password,
            error_text,
            ft.Container(height=10),
            ft.ElevatedButton(
                "ENTRAR AL SISTEMA",
                bgcolor="#000c1a",
                color="#D4AF37",
                width=350,
                height=55,
                on_click=btn_login_click,
                style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=12))
            ),
            ft.Container(height=20),
            ft.Row(
                alignment="center",
                controls=[
                    ft.Text("¿Nuevo aquí?", color="white70"),
                    ft.TextButton(
                        "Crea una cuenta",
                        on_click=lambda _: page.cambiar_pantalla("/registro"),
                        style=ft.ButtonStyle(color="#D4AF37")
                    )
                ]
            )
        ]
    )