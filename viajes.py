from algoritmos import busqueda_secuencial
from datetime import datetime


def registrar_viaje(viajes:list, buses:list,viaje:dict)->dict:
    # Validar ID del viaje
    if viaje["id_viaje"] <= 0:
        raise ValueError("El ID del viaje debe ser mayor a 0")

    # Validar que el ID no esté repetido
    for registro in viajes:
        if registro["id_viaje"] == viaje["id_viaje"]:
            raise ValueError("El ID del viaje ya existe")

    # Comprobar existencia del bus
    bus = busqueda_secuencial(buses, "id_bus", viaje["id_bus"])

    # Validar disponibilidad del bus
    if bus["estado"].upper() != "DISPONIBLE":
        raise ValueError("El bus no está disponible")

    # Validar fecha
    try:
        datetime.strptime(viaje["fecha"], "%Y-%m-%d")
    except ValueError:
        raise ValueError("La fecha debe ser válida y tener formato AAAA-MM-DD")

    # Validar hora
    try:
        datetime.strptime(viaje["hora"], "%H:%M")
    except ValueError:
        raise ValueError("La hora debe ser válida y tener formato HH:MM")

    # Validar recorrido del viaje
    origen = viaje["id_origen"]
    destino = viaje["id_destino"]

    if not ((origen == 1 and destino == 6) or
            (origen == 6 and destino == 1)):
        raise ValueError("El viaje debe ser entre Concepción y Santiago")

    # Validar tarifa base
    if viaje["tarifa_base"] <= 0:
        raise ValueError("La tarifa base debe ser mayor a 0")

    # Evitar asignar el mismo bus en la misma fecha y hora
    for registro in viajes:
        if (registro["id_bus"] == viaje["id_bus"] and
            registro["fecha"] == viaje["fecha"] and
            registro["hora"] == viaje["hora"]):

            raise ValueError("El bus ya tiene un viaje programado en esa fecha y hora")

    # Crear el nuevo viaje
    nuevo_viaje = {
        "id_viaje": viaje["id_viaje"],
        "id_bus": viaje["id_bus"],
        "fecha": viaje["fecha"],
        "hora": viaje["hora"],
        "id_origen": viaje["id_origen"],
        "id_destino": viaje["id_destino"],
        "tarifa_base": viaje["tarifa_base"]
    }

    return nuevo_viaje


def buscar_viaje(viajes:list,id_viaje:int)->dict:
    resultado = busqueda_secuencial(viajes, "id_viaje", id_viaje)

    return resultado

def listar_viajes(viajes:list) -> list:
    return viajes

def calcular_tarifa(tarifa_base:int, posicion_origen:int,posicion_destino:int)->int:
    # Validar tarifa base
    if tarifa_base <= 0:
        raise ValueError("La tarifa base debe ser mayor a 0")

    # Validar posiciones de las ciudades
    if posicion_origen < 0 or posicion_origen > 5:
        raise ValueError("La posición de origen no es válida")

    if posicion_destino < 0 or posicion_destino > 5:
        raise ValueError("La posición de destino no es válida")

    # Validar que las ciudades sean diferentes
    if posicion_origen == posicion_destino:
        raise ValueError("El origen y destino deben ser diferentes")

    # Calcular segmentos utilizados
    segmentos_utilizados = abs(posicion_destino - posicion_origen)

    # Calcular segmentos no utilizados
    segmentos_no_utilizados = 5 - segmentos_utilizados

    # Calcular descuento
    descuento = tarifa_base * segmentos_no_utilizados * 10 // 100

    # Calcular valor final
    valor_final = tarifa_base - descuento

    return valor_final