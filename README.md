# 🚌 Sistema de Reservas de Transporte v2

## Estructura del proyecto

```
revite/
├── main.py
└── src/
    ├── models/
    │   ├── clientes.py      ← Clase Cliente
    │   └── reservas.py      ← Clase Reserva
    ├── data/
    │   └── database.py      ← Datos en memoria
    └── views/
        ├── home_view.py         ← Pestaña 1: Hacer reserva
        ├── registro_view.py     ← Pestaña 2: Registrar cliente
        └── mis_reservas_view.py ← Pestaña 3: Mis reservas + cancelar
```

## Cómo ejecutar

```
python main.py
```

## Cédulas de prueba

| Cédula | Nombre |
|--------|--------|
| 123456 | Juan Pérez |
| 654321 | María López |
| 111222 | Carlos Ruiz |
| 333444 | Ana Gómez |

## Generar ejecutable Windows

```
pip install pyinstaller
pyinstaller --onefile --windowed --name SistemaTransporte main.py
```

El ejecutable queda en la carpeta `dist/`
