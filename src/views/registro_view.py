import flet as ft
from src.models.clientes import Cliente
from src.data import database


def vista_registro(page: ft.Page, container: ft.Container):

    mensaje      = ft.Text("", size=13)
    ruta_foto    = {"valor": None}

    preview_foto = ft.Image(
        src="https://randomuser.me/api/portraits/lego/1.jpg",
        width=120, height=120, border_radius=60,
        fit=ft.BoxFit.COVER,
    )

    cedula_field    = ft.TextField(label="Cédula *",          width=300)
    nombre_field    = ft.TextField(label="Nombre completo *", width=300)
    direccion_field = ft.TextField(label="Dirección *",       width=300)
    telefono_field  = ft.TextField(label="Teléfono *",        width=300)
    maleta_field = ft.RadioGroup(
    value="no",  
    content=ft.Column(
        controls=[
            ft.Radio(value="si", label="Sí"),
            ft.Radio(value="no", label="No"),
        ]
    ))

    def actualizar_preview(e):
        ruta = foto_field.value.strip()
        if ruta:
            ruta_foto = {"valor": ""}
            ruta_foto["valor"] = ruta
            preview_foto.src   = ruta
            page.update()

    foto_field = ft.TextField(
        label="Ruta o URL de la foto (opcional)",
        hint_text="Ej: C:/Users/foto.jpg  o  https://...",
        width=300,
        on_change=actualizar_preview,
    )

    def registrar(e):
        cedula    = cedula_field.value.strip()
        nombre    = nombre_field.value.strip()
        direccion = direccion_field.value.strip()
        telefono  = telefono_field.value.strip()
        maleta    = maleta_field.value
        foto      = ruta_foto["valor"] or "https://randomuser.me/api/portraits/lego/1.jpg"

        if not cedula or not nombre or not direccion or not telefono:
            mensaje.value = "⚠ Todos los campos obligatorios deben estar llenos"
            mensaje.color = "red"
            page.update(); return

        # Buscar usando **kwargs
        if database.buscar_cliente_por(cedula=cedula):
            mensaje.value = f"⚠ Ya existe un cliente con cédula {cedula}"
            mensaje.color = "red"
            page.update(); return

        nuevo_id = len(database.clientes) + 1
        nuevo    = Cliente(nuevo_id, nombre, cedula, direccion, maleta, telefono, foto)

        # Guardar en SQLite
        database.guardar_cliente(nuevo)
        database.clientes.append(nuevo)

        mensaje.value = f"✅ Cliente '{nombre}' registrado con ID {nuevo_id}"
        mensaje.color = "green"

        cedula_field.value    = ""
        nombre_field.value    = ""
        direccion_field.value = ""
        telefono_field.value  = ""
        maleta_field.value    = "no"
        foto_field.value      = ""
        ruta_foto["valor"]    = None
        preview_foto.src      = "https://randomuser.me/api/portraits/lego/1.jpg"
        page.update()

    btn_registrar = ft.ElevatedButton(
        content=ft.Text("👤 Registrar Cliente", size=14),
        bgcolor="#2E7D32", color="white",
        on_click=registrar,
    )

    container.content = ft.Column(
        controls=[
            ft.Text("👤 Registrar Nuevo Cliente", size=18, weight=ft.FontWeight.BOLD),
            ft.Row([
                ft.Column([
                    cedula_field,
                    nombre_field,
                    direccion_field,
                    telefono_field,
                    maleta_field,
                    foto_field,
                    btn_registrar,
                    mensaje,
                ], spacing=10),
                ft.Column([
                    ft.Text("Vista previa:", size=12, color="grey"),
                    preview_foto,
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            ], spacing=30),
        ],
        spacing=16,
        scroll=ft.ScrollMode.AUTO,
    )
    container.padding = 20
