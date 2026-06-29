import flet as ft
from core.rachas import obtener_racha
from core.exp import formatear_exp
from core.coins import formatear_monedas
from core.dankielito import obtener_frase_diaria

def dashboard_view(page: ft.Page):
    # 1. Datos de Sesión
    user_data = page.session.store.get("user_data")
    if not user_data:
        user_data = {"username": "Invitado", "xp": 0, "gemas": 0, "progreso_bioma": 1}

    nivel_actual = user_data["progreso_bioma"]

    # 2. BLOQUE: Sidebar Izquierdo
    def boton_menu(icono, texto, activo=False):
        color_texto = "white" if activo else "white70"
        bg_color = "#112240" if activo else "transparent"
        linea_dorada = "#D4AF37" if activo else "transparent"
        
        return ft.Container(
            bgcolor=bg_color,
            content=ft.Row(
                spacing=0,
                controls=[
                    ft.Container(
                        expand=True, padding=15,
                        content=ft.Row([ft.Icon(icono, color="#D4AF37", size=20), ft.Text(texto, color=color_texto, weight="bold" if activo else "normal")])
                    ),
                    ft.Container(width=4, bgcolor=linea_dorada)
                ]
            )
        )

    columna_sidebar = ft.Column(
        expand=True,
        alignment="spaceBetween",
        controls=[
            ft.Column([
                ft.Container(height=20),
                ft.Row([ft.Icon("accessibility_new", color="#D4AF37", size=25), ft.Text("PRO-CIEGOS", size=18, weight="bold", color="white")], alignment="center"),
                ft.Container(height=20),
                ft.Row([
                    ft.CircleAvatar(foreground_image_src="img/logo.png", radius=20, bgcolor="white"),
                    ft.Column([ft.Text(user_data["username"], weight="bold", size=14), ft.Text("Estudiante", color="#D4AF37", size=10)], spacing=0)
                ], alignment="center"),
                ft.Container(height=30),
                boton_menu("school", "Aprender", activo=True),
                boton_menu("menu_book", "Diccionario"),
                boton_menu("emoji_events", "Ranking"),
                boton_menu("shopping_cart", "Tienda"),
                boton_menu("card_giftcard", "Canjear Tarjeta"),
                boton_menu("person", "Perfil"),
            ]),
            ft.Container(
                padding=20,
                content=ft.ElevatedButton("SALIR", icon="logout", color="#D4AF37", bgcolor="#001F3F", on_click=lambda _: page.cambiar_pantalla("/login"))
            )
        ]
    )

    # 3. BLOQUE: Header Superior
    fila_header = ft.Row(
        expand=True, alignment="spaceBetween",
        controls=[
            ft.Container(padding=8, bgcolor="white10", border_radius=20, content=ft.Row([ft.Icon("bolt", color="#D4AF37", size=18), ft.Text(f"{obtener_racha()} DÍAS", size=12, weight="bold")])),
            ft.Text("PRO-CIEGOS", size=22, weight="bold", color="#D4AF37"),
            ft.Row([
                ft.Container(padding=8, bgcolor="white10", border_radius=20, content=ft.Row([ft.Icon("diamond", color="#D4AF37", size=18), ft.Text(formatear_monedas(user_data["gemas"]), size=12, weight="bold")])),
                ft.Container(padding=8, bgcolor="white10", border_radius=20, content=ft.Row([ft.Icon("star", color="#D4AF37", size=18), ft.Text(formatear_exp(user_data["xp"]), size=12, weight="bold")]))
            ])
        ]
    )

    # 4. BLOQUE: Mapa Central (El core de los niveles)
    nodos_mapa = []
    for i in range(1, 6):
        estado = "done" if i < nivel_actual else "active" if i == nivel_actual else "locked"
        bg_nodo = "#D4AF37" if estado != "locked" else "#1a2a44"
        icono_nodo = "check" if estado == "done" else "play_arrow" if estado == "active" else "lock"
        color_icono = "white" if estado != "locked" else "white30"
        
        espacio_izquierdo = (i % 2) * 80  
        
        nodos_mapa.append(
            ft.Row(
                alignment="center",
                controls=[
                    ft.Container(width=espacio_izquierdo),
                    ft.Container(
                        width=70, height=70, border_radius=35, bgcolor=bg_nodo, alignment="center",
                        content=ft.Icon(icono_nodo, color=color_icono, size=30)
                    ),
                    ft.Container(width=80 - espacio_izquierdo)
                ]
            )
        )
        nodos_mapa.append(ft.Container(height=15))

    # SOLUCIÓN DE IMAGEN: Uso de ft.DecorationImage
    zona_mapa = ft.Container(
        expand=True, 
        image=ft.DecorationImage(src="img/lugares/fondoPlaya.png", fit="cover"),
        content=ft.Column(
            alignment="center", horizontal_alignment="center",
            controls=[
                ft.Container(height=30),
                ft.Text("Playa", size=24, weight="bold", color="#D4AF37"),
                ft.Container(height=20),
                ft.Column(nodos_mapa, alignment="center")
            ]
        )
    )

    # 5. BLOQUE: Panel de Dankielito
    porcentaje = ((nivel_actual - 1) / 5) * 100
    
    panel_derecho = ft.Container(
        width=320, bgcolor="#060d1a", padding=25,
        content=ft.Column(
            alignment="center", horizontal_alignment="center",
            controls=[
                ft.Image(src="img/dankielito/dankielito.png", width=200, fit="contain"),
                ft.Container(height=15),
                ft.Text(f'"{obtener_frase_diaria()}"', text_align="center", italic=True, color="white70"),
                ft.Container(height=40),
                ft.Container(
                    bgcolor="#112240", padding=20, border_radius=15,
                    content=ft.Column(
                        horizontal_alignment="center",
                        controls=[
                            ft.Text("PROGRESO DEL BIOMA", color="#D4AF37", size=12, weight="bold"),
                            ft.Text("Completa los desafíos para avanzar.", size=12, color="white80", text_align="center"),
                            ft.Container(height=15),
                            ft.ProgressBar(value=porcentaje / 100, color="#D4AF37", bgcolor="white24", height=8),
                            ft.Container(height=5),
                            ft.Text(f"{int(porcentaje)}% completado", size=11, color="white50")
                        ]
                    )
                )
            ]
        )
    )

    # ENSAMBLE MAESTRO
    return ft.View(
        route="/dashboard",
        bgcolor="#000c1a",
        padding=0, 
        controls=[
            ft.Row(
                expand=True, spacing=0,
                controls=[
                    # Canal 1: Sidebar
                    ft.Container(width=250, bgcolor="#001F3F", content=columna_sidebar),
                    ft.Container(width=2, bgcolor="#D4AF37"),
                    
                    # Canal 2 y 3: Centro y Derecha
                    ft.Container(
                        expand=True,
                        content=ft.Column(
                            expand=True, spacing=0,
                            controls=[
                                # Header (Padding numérico fijo para evitar errores)
                                ft.Container(height=80, bgcolor="#0a192f", padding=30, content=fila_header),
                                ft.Container(height=2, bgcolor="#D4AF37"), 
                                # Contenido Inferior (Mapa + Mascota)
                                ft.Row(
                                    expand=True, spacing=0,
                                    controls=[zona_mapa, panel_derecho]
                                )
                            ]
                        )
                    )
                ]
            )
        ]
    )