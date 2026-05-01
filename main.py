import ssl
import os


if not os.environ.get('PYTHONHTTPSVERIFY', '') and getattr(ssl, '_create_unverified_context', None):
    ssl._create_default_https_context = ssl._create_unverified_context
import flet as ft
from src.views.home_view import vista_reserva
from src.views.registro_view import vista_registro
from src.views.mis_reservas_view import vista_mis_reservas


def main(page: ft.Page):
    page.title = "Sistema de Transporte"
    page.width = 1200
    page.height = 800
    page.scroll = ft.ScrollMode.AUTO

   

    reserva_container    = ft.Container(expand=True, padding=12)
    registro_container   = ft.Container(expand=True, padding=12)
    misreservas_container = ft.Container(expand=True, padding=12)

    t = ft.Tabs(
        length=3,
        selected_index=0,
        content=ft.Column(
            expand=True,
            controls=[
                ft.TabBar(
                    tabs=[
                        ft.Tab(label="🎟 Hacer Reserva"),
                        ft.Tab(label="👤 Registrar Cliente"),
                        ft.Tab(label="📋 Mis Reservas"),
                    ]
                ),
                ft.TabBarView(
                    expand=True,
                    controls=[
                        reserva_container,
                        registro_container,
                        misreservas_container,
                    ]
                ),
            ]
        )
    )

    vista_reserva(page, reserva_container)
    vista_registro(page, registro_container)
    vista_mis_reservas(page, misreservas_container)

    page.add(t)

ft.run(main)