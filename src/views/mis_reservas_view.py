import flet as ft
from src.data import database


def vista_mis_reservas(page: ft.Page, container: ft.Container):

    lista_reservas = ft.Column(spacing=8, scroll=ft.ScrollMode.AUTO)
    mensaje        = ft.Text("", size=13)

    def cancelar_reserva(e, reserva, card):
        reserva.set_estado("CANCELADA")
        # Actualizar en SQLite
        database.actualizar_estado_reserva(reserva.get_ticket(), "CANCELADA")
        card.bgcolor   = "#FFCDD2"
        mensaje.value  = f"✅ Reserva {reserva.get_ticket()} cancelada"
        mensaje.color  = "green"
        page.update()

    def buscar_reservas(e):
        cedula = cedula_field.value.strip()
        lista_reservas.controls.clear()
        mensaje.value = ""

        # Consulta directa a SQLite por cédula
        mis_r = database.cargar_reservas_por_cedula(cedula)

        if not mis_r:
            lista_reservas.controls.append(
                ft.Text("No se encontraron reservas para esta cédula.", color="grey")
            )
            page.update()
            return

        for r in mis_r:
            card = ft.Card()
            estado_color = "green" if r.get_estado() == "PENDIENTE" else "red"

            def hacer_cancelar(e, reserva=r, c=card):
                if reserva.get_estado() == "CANCELADA":
                    mensaje.value = "Esta reserva ya está cancelada"
                    mensaje.color = "orange"
                    page.update()
                    return
                cancelar_reserva(e, reserva, c)

            card.content = ft.Container(
                padding=14,
                content=ft.Row([
                    ft.Column([
                        ft.Text(f"🎟 {r.get_ticket()}",  weight=ft.FontWeight.BOLD, size=14),
                        ft.Text(f"⏰ {r.get_horario()}", size=13),
                        ft.Text(f"📍 {r.get_sector()}",  size=13),
                        ft.Text(f"🚗 {r.get_placa()}",   size=13),
                        ft.Text(f"📅 {r.get_fecha()}",   size=12, color="grey"),
                        ft.Text(f"Estado: {r.get_estado()}", size=12,
                                color=estado_color, weight=ft.FontWeight.BOLD),
                    ], spacing=4),
                    ft.ElevatedButton(
                        content=ft.Text("❌ Cancelar", size=12),
                        bgcolor="#C62828", color="white",
                        on_click=hacer_cancelar,
                    ),
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            )
            lista_reservas.controls.append(card)

        page.update()

    cedula_field = ft.TextField(
        label="Cédula",
        hint_text="Escribe tu cédula y presiona Enter",
        on_submit=buscar_reservas,
        width=300,
    )

    btn_buscar = ft.ElevatedButton(
        content=ft.Text("🔍 Buscar", size=13),
        bgcolor="#1565C0", color="white",
        on_click=buscar_reservas,
    )

    container.content = ft.Column(
        controls=[
            ft.Text("📋 Mis Reservas", size=18, weight=ft.FontWeight.BOLD),
            ft.Row([cedula_field, btn_buscar], spacing=10),
            mensaje,
            ft.Divider(),
            lista_reservas,
        ],
        spacing=12,
        scroll=ft.ScrollMode.AUTO,
    )
    container.padding = 20
