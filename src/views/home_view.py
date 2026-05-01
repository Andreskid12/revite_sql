import flet as ft
from src.models.reservas import Reserva
from src.data import database


def vista_reserva(page: ft.Page, container: ft.Container):

    # ── Estado seleccionado ────────────────────────────────────────
    horario_seleccionado: dict  = {"valor": None}
    destino_seleccionado: dict  = {"valor": None}
    carro_seleccionado: dict    = {"valor": None}
    cliente_actual: dict        = {"valor": None}

    # ══════════════════════════════════════════════════════════════
    #  SECCIÓN CLIENTE
    # ══════════════════════════════════════════════════════════════
    foto_cliente = ft.Image(
        src="https://randomuser.me/api/portraits/lego/1.jpg",
        width=110, height=110, border_radius=55,
        fit=ft.BoxFit.COVER,
    )
    nombre_field    = ft.TextField(label="Nombre",    read_only=True, width=280)
    direccion_field = ft.TextField(label="Dirección", read_only=True, width=280)
    celular_field   = ft.TextField(label="Celular",   read_only=True, width=280)
    maleta_field    = ft.TextField(label="Maleta",    read_only=True, width=280)
    mensaje_cliente = ft.Text("", color="red", size=12)

    def buscar_cliente(_):
        cedula = cedula_field.value.strip()
        for c in database.clientes:
            if c.get_cedula() == cedula:
                cliente_actual["valor"] = c
                nombre_field.value      = c.get_nombre_cliente()
                direccion_field.value   = c.get_direccion()
                celular_field.value     = c.get_telefono()
                valor_maleta = c.get_maleta() 
                if valor_maleta == "si":
                    maleta_field.value = "Sí"
                else:
                    maleta_field.value = "No"

                foto_cliente.src        = c.get_foto() or "https://randomuser.me/api/portraits/lego/1.jpg"
                mensaje_cliente.value   = f"✅ Bienvenido, {c.get_nombre_cliente()}"
                mensaje_cliente.color   = "green"
                page.update()
                return
        nombre_field.value    = ""
        direccion_field.value = ""
        celular_field.value   = ""
        maleta_field.value    = ""
        foto_cliente.src      = "https://randomuser.me/api/portraits/lego/1.jpg"
        mensaje_cliente.value = "⚠ Cédula no encontrada"
        mensaje_cliente.color = "red"
        cliente_actual["valor"] = None
        page.update()

    cedula_field = ft.TextField(
        label="Cédula", hint_text="Escribe tu cédula y presiona Enter",
        on_submit=buscar_cliente, width=280,
    )

    seccion_cliente = ft.Card(
        content=ft.Container(
            padding=16,
            content=ft.Column([
                ft.Text("👤 Cliente", size=15, weight=ft.FontWeight.BOLD),
                ft.Row([
                    ft.Column([cedula_field, nombre_field, direccion_field, celular_field, maleta_field, mensaje_cliente], spacing=6),
                    ft.Column([foto_cliente], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                ], spacing=20),
            ]),
        )
    )

    # ══════════════════════════════════════════════════════════════
    #  SECCIÓN HORARIOS
    # ══════════════════════════════════════════════════════════════
    horario_cards = []

    def seleccionar_horario(_, horario, card):
        horario_seleccionado["valor"] = horario
        for c in horario_cards:
            c.bgcolor = None
        card.bgcolor = "#D0E8FF"
        page.update()

    for h in database.horarios:
        cupos = database.cupos_disponibles(h)
        card = ft.Card()
        card.content = ft.Container(
            padding=12,
            content=ft.Column([
                ft.Text(h, size=15, weight=ft.FontWeight.BOLD),
                ft.Text(f"{cupos} cupos", size=11, color="grey"),
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            on_click=lambda e, horario=h, c=card: seleccionar_horario(e, horario, c),
            width=110,
        )
        horario_cards.append(card)

    seccion_horarios = ft.Card(
        content=ft.Container(
            padding=12,
            content=ft.Column([
                ft.Text("⏰ Horarios", size=15, weight=ft.FontWeight.BOLD),
                ft.Row(controls=horario_cards, spacing=8),
            ]),
        )
    )

    # ══════════════════════════════════════════════════════════════
    #  SECCIÓN DESTINOS
    # ══════════════════════════════════════════════════════════════
    destino_texto = ft.Text("Ninguno seleccionado", color="grey", size=12)

    def seleccionar_destino(_, destino):
        destino_seleccionado["valor"] = destino
        destino_texto.value = f"✅ {destino}"
        destino_texto.color = "green"
        page.update()

    destino_items = []
    for d in database.destinos:
        destino_items.append(
            ft.ListTile(title=ft.Text(d, size=13), on_click=lambda e, dest=d: seleccionar_destino(e, dest))
        )

    seccion_destinos = ft.Card(
        content=ft.Container(
            padding=12, width=210,
            content=ft.Column([
                ft.Text("📍 Destinos", size=15, weight=ft.FontWeight.BOLD),
                destino_texto,
                ft.Divider(),
                ft.Column(controls=destino_items, spacing=0, scroll=ft.ScrollMode.AUTO, height=180),
            ]),
        )
    )

    # ══════════════════════════════════════════════════════════════
    #  SECCIÓN CARROS
    # ══════════════════════════════════════════════════════════════
    carro_cards = []

    def seleccionar_carro(_, carro, card):
        carro_seleccionado["valor"] = carro
        for c in carro_cards:
            c.bgcolor = None
        card.bgcolor = "#D0FFD8"
        page.update()

    for carro in database.carros:
        card = ft.Card()
        card.content = ft.Container(
            padding=8,
            content=ft.Column([
                ft.Image(src=carro["foto"], width=120, height=75, fit=ft.BoxFit.COVER, border_radius=6),
                ft.Text(carro["placa"], weight=ft.FontWeight.BOLD, size=12),
                ft.Text(carro["dueno"], size=11, color="grey"),
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=4),
            on_click=lambda e, c=carro, card=card: seleccionar_carro(e, c, card),
            width=140,
        )
        carro_cards.append(card)

    seccion_carros = ft.Card(
        content=ft.Container(
            padding=12,
            content=ft.Column([
                ft.Text("🚗 Carros", size=15, weight=ft.FontWeight.BOLD),
                ft.Row(controls=carro_cards, spacing=8, scroll=ft.ScrollMode.AUTO),
            ]),
        )
    )

    # ══════════════════════════════════════════════════════════════
    #  BOTÓN RESERVAR
    # ══════════════════════════════════════════════════════════════
    mensaje_reserva = ft.Text("", size=13)

    def hacer_reserva(_):
        if not cliente_actual["valor"]:
            mensaje_reserva.value = "⚠ Ingresa tu cédula primero"
            mensaje_reserva.color = "red"
            page.update(); return
        if not horario_seleccionado["valor"]:
            mensaje_reserva.value = "⚠ Selecciona un horario"
            mensaje_reserva.color = "red"
            page.update(); return
        if not destino_seleccionado["valor"]:
            mensaje_reserva.value = "⚠ Selecciona un destino"
            mensaje_reserva.color = "red"
            page.update(); return
        if not carro_seleccionado["valor"]:
            mensaje_reserva.value = "⚠ Selecciona un carro"
            mensaje_reserva.color = "red"
            page.update(); return
    
        
        else:
            cliente_actual["valor"].set_maleta(True)

        if database.cupos_disponibles(horario_seleccionado["valor"]) <= 0:
            mensaje_reserva.value = "⚠ No hay cupos en ese horario"
            mensaje_reserva.color = "red"
            page.update(); return

        reserva = Reserva(
            id_ticket=database.gen_ticket(),
            nombre_dueno_vehiculo=carro_seleccionado["valor"]["dueno"],
            horario_salida=horario_seleccionado["valor"],
            sector_destino=destino_seleccionado["valor"],
            cedula_cliente=cliente_actual["valor"].get_cedula(),
            placa_carro=carro_seleccionado["valor"]["placa"],
            maleta=cliente_actual["valor"].get_maleta(),
        )
        database.reservas.append(reserva)
        database.guardar_reserva(reserva)  # guardar en SQLite
        cliente_actual["valor"].pedir_reserva(destino_seleccionado["valor"], horario_seleccionado["valor"])

        mensaje_reserva.value = f"✅ {reserva.generar_recibo_reserva()}"
        mensaje_reserva.color = "green"
        page.update()

    btn_reservar = ft.ElevatedButton(
        content=ft.Text("🎟 Reservar", size=14),
        bgcolor="#1565C0", color="white",
        on_click=hacer_reserva,
    )

    # ══════════════════════════════════════════════════════════════
    #  LAYOUT FINAL
    # ══════════════════════════════════════════════════════════════
    container.content = ft.Column(
        controls=[
            seccion_cliente,
            ft.Row([seccion_horarios, seccion_destinos, seccion_carros], spacing=12),
            btn_reservar,
            mensaje_reserva,
        ],
        spacing=12,
        scroll=ft.ScrollMode.AUTO,
    )
    container.padding = 16
