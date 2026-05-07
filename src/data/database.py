
import sqlite3
import os
from src.models.clientes import Cliente
from src.models.reservas import Reserva



class DatabaseConnection:
 
    _instancia = None   # aquí guardamos la única instancia
    _conexion  = None

    def __new__(cls):
        # __new__ se ejecuta antes que __init__
        # Si ya existe una instancia, la devuelve en vez de crear otra
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
            cls._instancia._inicializar()
        return cls._instancia

    def _inicializar(self):
        """Abre la conexión y crea las tablas si no existen"""
        # Intenta usar la carpeta raíz del proyecto, si no, usa la carpeta del usuario
        if hasattr(os, 'getcwd'):
            _BASE = os.getcwd()
        else:
            _BASE = os.path.expanduser("~")
        
        # Crea la carpeta 'data' si no existe
        data_dir = os.path.join(_BASE, "data")
        os.makedirs(data_dir, exist_ok=True)
        
        _DB = os.path.join(data_dir, "transporte.db")
        self._conexion = sqlite3.connect(_DB, check_same_thread=False)
        self._conexion.row_factory = sqlite3.Row  # devuelve filas como dict
        self._crear_tablas()

    def _crear_tablas(self):
        assert self._conexion is not None, "Database connection not initialized"
        cursor = self._conexion.cursor()
        cursor.executescript("""
            CREATE TABLE IF NOT EXISTS clientes (
                id_cliente     INTEGER PRIMARY KEY,
                nombre_cliente TEXT    NOT NULL,
                cedula         TEXT    UNIQUE NOT NULL,
                direccion      TEXT    NOT NULL,
                telefono       TEXT    NOT NULL,
                maleta         TEXT    DEFAULT 'no',
                foto           TEXT
            );

            CREATE TABLE IF NOT EXISTS reservas (
                id_ticket             TEXT    PRIMARY KEY,
                nombre_dueno_vehiculo TEXT    NOT NULL,
                horario_salida        TEXT    NOT NULL,
                sector_destino        TEXT    NOT NULL,
                cedula_cliente        TEXT    NOT NULL,
                placa_carro           TEXT    NOT NULL,
                maleta                TEXT    DEFAULT 'no',
                estado                TEXT    DEFAULT 'PENDIENTE',
                fecha                 TEXT    NOT NULL
            );
        """)
        self._conexion.commit()

    def get_conexion(self) -> sqlite3.Connection:
        assert self._conexion is not None, "Database connection not initialized"
        return self._conexion


# ── Obtener la conexión (siempre la misma instancia Singleton) ─────
def _get_db() -> sqlite3.Connection:
    return DatabaseConnection().get_conexion()


# ══════════════════════════════════════════════════════════════════
#  CLIENTES
# ══════════════════════════════════════════════════════════════════
def cargar_clientes():
    cursor = _get_db().cursor()
    cursor.execute("SELECT * FROM clientes")
    filas = cursor.fetchall()
    
    clientes_lista = []
    for fila in filas:
        cliente = Cliente(**dict(fila))
        clientes_lista.append(cliente)
    return clientes_lista

def guardar_cliente(cliente: Cliente):
    
    db = _get_db()
    db.execute("""
        INSERT OR REPLACE INTO clientes
        (id_cliente, nombre_cliente, cedula, direccion, telefono, maleta, foto)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        cliente.get_id_cliente(),
        cliente.get_nombre_cliente(),
        cliente.get_cedula(),
        cliente.get_direccion(),
        cliente.get_telefono(),
        cliente.get_maleta(),
        cliente.get_foto(),
    ))
    db.commit()

def guardar_varios_clientes(*args):
   
    for cliente in args:
        guardar_cliente(cliente)

def buscar_cliente_por(**kwargs):

    if not kwargs:
        return None
    campo = list(kwargs.keys())[0]
    valor = list(kwargs.values())[0]

    columnas_validas = {"cedula", "nombre_cliente", "id_cliente", "telefono","maleta"}
    if campo not in columnas_validas:
        return None

    cursor = _get_db().cursor()
    cursor.execute(f"SELECT * FROM clientes WHERE {campo} = ?", (valor,))
    fila = cursor.fetchone()
    return Cliente(**dict(fila)) if fila else None

def actualizar_estado_cliente(cedula: str, **kwargs):
   
    campos_permitidos = {"nombre_cliente", "direccion", "telefono", "foto", "maleta"}
    campos = {k: v for k, v in kwargs.items() if k in campos_permitidos}
    if not campos:
        return

    db = _get_db()
    sets = ", ".join(f"{k} = ?" for k in campos)
    db.execute(
        f"UPDATE clientes SET {sets} WHERE cedula = ?",
        (*campos.values(), cedula)
    )
    db.commit()


# ══════════════════════════════════════════════════════════════════
#  RESERVAS
# ══════════════════════════════════════════════════════════════════

def cargar_reservas():
    """Carga todas las reservas y las convierte en objetos Reserva"""
    cursor = _get_db().cursor()
    cursor.execute("SELECT * FROM reservas")
    filas = cursor.fetchall()
    return [Reserva(**dict(fila)) for fila in filas]

def guardar_reserva(reserva: Reserva):
    """Guarda UNA reserva en la BD"""
    db = _get_db()
    db.execute("""
        INSERT OR REPLACE INTO reservas
        (id_ticket, nombre_dueno_vehiculo, horario_salida,
         sector_destino, cedula_cliente, placa_carro, maleta, estado, fecha)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        reserva.get_ticket(),
        reserva.get_dueno(),
        reserva.get_horario(),
        reserva.get_sector(),
        reserva.get_cedula_reserva(),
        reserva.get_placa(),
        reserva.get_maleta(),
        reserva.get_estado(),
        reserva.get_fecha(),
    ))
    db.commit()

def actualizar_estado_reserva(ticket: str, nuevo_estado: str):
    """Cambia el estado de una reserva en la BD"""
    db = _get_db()
    db.execute("UPDATE reservas SET estado = ? WHERE id_ticket = ?", (nuevo_estado, ticket))
    db.commit()

def cargar_reservas_por_cedula(cedula: str):
    """Carga solo las reservas de un cliente específico"""
    cursor = _get_db().cursor()
    cursor.execute("SELECT * FROM reservas WHERE cedula_cliente = ?", (cedula,))
    filas = cursor.fetchall()
    return [Reserva(**dict(fila)) for fila in filas]


# ══════════════════════════════════════════════════════════════════
#  DATOS EN MEMORIA (cargados desde BD al iniciar)
# ══════════════════════════════════════════════════════════════════
clientes = cargar_clientes()
reservas  = cargar_reservas()

# Si no hay clientes en la BD, insertar datos de prueba
if not clientes:
    _clientes_prueba = [
        Cliente(1, "Juan Pérez",  "123456", "Mzb casa 8 Barrio Norte",    "3112055471", "https://randomuser.me/api/portraits/men/1.jpg"),
        Cliente(2, "María López", "654321", "Manzana H Casa 6 B. Blanco", "3200045678", "https://randomuser.me/api/portraits/women/2.jpg"),
        Cliente(3, "Carlos Ruiz", "111222", "Cra 5 # 12-34 Apto 201",     "3154449900", "https://randomuser.me/api/portraits/men/3.jpg"),
        Cliente(4, "Ana Gómez",   "333444", "Cll 8 # 3-21 Casa 5",        "3009871234", "https://randomuser.me/api/portraits/women/4.jpg"),
    ]
    # *args: pasamos varios clientes de una vez
    guardar_varios_clientes(*_clientes_prueba)
    clientes = cargar_clientes()

# ── Carros disponibles ─────────────────────────────────────────────
carros = [
    {"placa": "ABC 123", "dueno": "Francisco Gil",  "foto": "https://images.unsplash.com/photo-1549317661-bd32c8ce0db2?w=300"},
    {"placa": "XYZ 890", "dueno": "Marta Ospina",   "foto": "https://images.unsplash.com/photo-1552519507-da3b142c6e3d?w=300"},
    {"placa": "DEF 456", "dueno": "Pedro Vargas",   "foto": "https://images.unsplash.com/photo-1541899481282-d53bffe3c35d?w=300"},
    {"placa": "GHI 789", "dueno": "Luz Marina Gil", "foto": "https://images.unsplash.com/photo-1503376780353-7e6692767b70?w=300"},
    {"placa": "JKL 012", "dueno": "Antonio Reyes",  "foto": "https://images.unsplash.com/photo-1494976388531-d1058494cdd8?w=300"},
]

# ── Horarios fijos ─────────────────────────────────────────────────
horarios = ["5:00 am", "5:30 am", "6:00 am"]

# ── Destinos disponibles ───────────────────────────────────────────
destinos = [
    "Sector Norte", "Sector Sur", "Sector Centro",
    "Sector Oriente", "Sector Occidente", "Sector Industrial",
    "Sector Universitario", "Sector Comercial",
    "Sector Residencial", "Sector Aeropuerto",
]

# ── Contador de tickets ────────────────────────────────────────────
_ticket_counter = [len(reservas) + 1]

def gen_ticket():
    t = f"TKT-{_ticket_counter[0]:03d}"
    _ticket_counter[0] += 1
    return t

# ── Cupos por horario ──────────────────────────────────────────────
MAX_CUPO = 20

def cupos_disponibles(horario):
    usados = sum(1 for r in reservas if r.get_horario() == horario and r.get_estado() != "CANCELADA")
    return MAX_CUPO - usados
