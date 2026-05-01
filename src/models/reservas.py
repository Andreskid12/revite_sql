import datetime

class Reserva:
   

    def __init__(self, id_ticket, nombre_dueno_vehiculo, horario_salida,
                 sector_destino, cedula_cliente, placa_carro, maleta,
                 estado="PENDIENTE", fecha=None, **kwargs):
        # **kwargs permite cargar campos extra desde JSON sin errores
        self.__id_ticket      = id_ticket
        self.__nombre_dueno   = nombre_dueno_vehiculo
        self.__horario_salida = horario_salida
        self.__sector_destino = sector_destino
        self.__cedula_cliente = cedula_cliente
        self.__placa_carro    = placa_carro
        self.__maleta          = maleta
        self.__estado         = estado
        self.__fecha          = fecha or datetime.date.today().strftime("%d/%m/%Y")

    # GETS
    def get_ticket(self):        
        return self.__id_ticket
    def get_dueno(self):          
        return self.__nombre_dueno
    def get_horario(self):        
        return self.__horario_salida
    def get_cedula_reserva(self): 
        return self.__cedula_cliente
    def get_sector(self):         
        return self.__sector_destino
    def get_estado(self):         
        return self.__estado
    def get_placa(self):          
        return self.__placa_carro
    def get_maleta(self):
        return self.__maleta
    def get_fecha(self):          
        return self.__fecha

    # SETS
    def set_horario(self, nuevo_horario):
        validos = ["5:00 am", "5:30 am", "6:00 am"]
        if nuevo_horario in validos:
            self.__horario_salida = nuevo_horario
            return True
        return False

    def set_estado(self, nuevo_estado):
        self.__estado = nuevo_estado

    def set_maleta(self, tiene_maleta):
        self.__maleta = tiene_maleta

    # MÉTODOS
    def generar_recibo_reserva(self):
        return (
            f"🎟 {self.__id_ticket} | "
            f"{self.__horario_salida} | "
            f"{self.__sector_destino} | "
            f"Placa: {self.__placa_carro} | "
            f"{self.__fecha} | "
            f"{self.__estado}"
        )

    def consultar_horarios(self):
        return ["5:00 am", "5:30 am", "6:00 am"]

    def ver_destino(self):
        return self.__sector_destino

    def to_dict(self):
        """Convierte la reserva a diccionario para guardar en JSON"""
        return {
            "id_ticket":              self.__id_ticket,
            "nombre_dueno_vehiculo":  self.__nombre_dueno,
            "horario_salida":         self.__horario_salida,
            "sector_destino":         self.__sector_destino,
            "cedula_cliente":         self.__cedula_cliente,
            "placa_carro":            self.__placa_carro,
            "estado":                 self.__estado,
            "fecha":                  self.__fecha,
            "maleta":                 self.__maleta,
        }
