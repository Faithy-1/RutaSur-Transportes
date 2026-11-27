from algoritmos import busqueda_secuencial


def registrar_viaje(viajes: list, buses: list,viaje: dict) -> dict:
    pass


def buscar_viaje(viajes: list, id_viaje: int) -> dict:
    pass


def listar_viajes(viajes: list) -> list:
    pass


def calcular_tarifa(tarifa_base: int,posicion_origen: int,posicion_destino: int) -> int:
   pass  
    
def busqueda_secuencial(datos: list, campo: str,valor: int | str) -> dict:
    for registro in datos:
        if registro[campo] == valor:
            return registro
    raise ValueError(f"No se encontró ningún registro con {campo} = {valor}")
