class Cliente:
    

    def __init__(self, id_cliente, nombre_cliente, cedula, direccion, telefono, maleta="no", foto=None, **kwargs):
    
        self.__id_cliente     = id_cliente
        self.__nombre_cliente = nombre_cliente
        self.__cedula         = cedula
        self.__direccion      = direccion
        self.__telefono       = telefono
        self.__maleta         = maleta
        self.__foto           = foto
        self.__extra          = kwargs  # guarda campos adicionales si los hay

    # GETS
    def get_id_cliente(self):    
        return self.__id_cliente
    def get_nombre_cliente(self): 
        return self.__nombre_cliente
    def get_cedula(self):         
        return self.__cedula
    def get_maleta(self):         
        return self.__maleta
    def get_direccion(self):     
        return self.__direccion
    def get_telefono(self):       
        return self.__telefono
    def get_foto(self):           
        return self.__foto

    # SETS
    def set_nombre_cliente(self, v): 
        self.__nombre_cliente = v
    def set_cedula(self, v):         
        self.__cedula = v
    def set_direccion(self, v):      
        self.__direccion = v
    def set_telefono(self, v):       
        self.__telefono = v
    def set_foto(self, v):           
        self.__foto = v
    def set_maleta(self, v):
       
        if v in ["si", "no"]:
            self.__maleta = v
        else:
            self.__maleta = "no" 

    # MÉTODOS
    def pedir_reserva(self, sector, horario):
        return f"{self.__nombre_cliente} pide reserva hacia {sector} a las {horario}"

    def ver_mis_reservas(self, lista_reservas):
        return [r for r in lista_reservas if r.get_cedula_reserva() == self.__cedula]

    def cancelar_reserva(self, reserva):
        reserva.set_estado("CANCELADA")

    def asignar_destino(self, sector):
        return f"Destino '{sector}' asignado a {self.__nombre_cliente}"

    def to_dict(self):
        
        return {
            "id_cliente":     self.__id_cliente,
            "nombre_cliente": self.__nombre_cliente,
            "cedula":         self.__cedula,
            "direccion":      self.__direccion,
            "telefono":       self.__telefono,
            "maleta":         self.__maleta,
            "foto":           self.__foto,
        }
