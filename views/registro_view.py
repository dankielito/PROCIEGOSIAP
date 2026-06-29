import flet as ft
from database.db_setup import registrar_usuario
import time

def registro_view(page: ft.Page):
    
    error_text = ft.Text("", color="red400", size=13)
    exito_text = ft.Text("", color="green400", size=13)
    
    txt_usuario = ft.TextField(
        label="Nombre de Usuario", 
        prefix_icon="person_add",
        border_color="white24",
        focused_border_color="#D4AF37",
        color="white"
    )
    
    txt_password = ft.TextField(
        label="Contraseña", 
        prefix_icon="key",
        password=True, 
        can_reveal_password=True,
        border_color="white24",
        focused_border_color="#D4AF37",
        color="white"
    )
    
    txt_confirm_password = ft.TextField(
        label="Confirmar Contraseña", 
        prefix_icon="check_double",
        password=True, 
        can_reveal_password=True,
        border_color="white24",
        focused_border_color="#D4AF37",
        color="white"
    )
    
    def btn_registro_click(e):
        error_text.value = ""
        exito_text.value = ""
        
        if not txt_usuario.value or not txt_password.value or not txt_confirm_password.value:
            error_text.value = "Por favor, llena todos los campos."
            page.update()
            return
            
        if txt_password.value != txt_confirm_password.value:
            error_text.value = "Las contraseñas no coinciden."
            page.update()
            return
        
        exito, mensaje = registrar_usuario(txt_usuario.value, txt_password.value)
        
        if exito:
            exito_text.value = "¡Cuenta creada! Redirigiendo..."
            page.update()
            time.sleep(1.5)
            # Usamos nuestra navegación personalizada
            page.cambiar_pantalla("/login")
        else:
            error_text.value = mensaje
            page.update()

    return ft.View(
        route="/registro",
        bgcolor="#001F3F",
        padding=40,
        horizontal_alignment="center",
        vertical_alignment="center",
        controls=[
            ft.Image(src="img/logo.png", width=100, height=100, fit="contain"),
            ft.Text("Crear Cuenta", size=32, weight="bold", color="#D4AF37"),
            ft.Text("Regístrate para comenzar tu entrenamiento", size=14, color="white70"),
            ft.Container(height=20),
            txt_usuario,
            txt_password,
            txt_confirm_password,
            error_text,
            exito_text,
            ft.Container(height=10),
            ft.ElevatedButton(
                "REGISTRARSE AHORA",
                bgcolor="#000c1a",
                color="#D4AF37",
                width=350,
                height=55,
                on_click=btn_registro_click,
                style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=12))
            ),
            ft.Container(height=20),
            ft.Row(
                alignment="center",
                controls=[
                    ft.Text("¿Ya tienes una cuenta?", color="white70"),
                    ft.TextButton(
                        "Inicia sesión aquí",
                        on_click=lambda _: page.cambiar_pantalla("/login"),
                        style=ft.ButtonStyle(color="#D4AF37")
                    )
                ]
            )
        ]
    )