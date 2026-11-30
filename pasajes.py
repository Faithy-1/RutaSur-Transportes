from algoritmos import busqueda_secuencial
from viajes import calcular_tarifa

# BÚSQUEDA DE PASAJE
# Objetivo: encontrar un pasaje mediante su identificador único.
# Reutilización del algoritmo de búsqueda secuencial.
def buscar_pasaje(pasajes:list, id_pasaje:int) -> dict:
    resultado = busqueda_secuencial(pasajes,"id_pasaje", id_pasaje)
    return resultado

# VALIDACIÓN DEL TRAMO
# Objetivo: comprobar los límites y el sentido del viaje.
# Retorno booleano: True si es válido, False si es inválido.
def validar_tramo(origen:int, destino:int,inicio_viaje:int,fin_viaje:int) -> bool:
    # Sentido ascendente: Concepción hacia Santiago.
    if inicio_viaje < fin_viaje:
        # Validar las tres condiciones de ida.
        # Origen dentro del recorrido.
        # Destino dentro del recorrido.
        # Origen anterior al destino.
        if origen >= inicio_viaje and destino <= fin_viaje and origen < destino:
            return True

    # Sentido descendente: Santiago hacia Concepción.
    elif inicio_viaje > fin_viaje:
        # Validar las tres condiciones de regreso.
        # Se invierten las comparaciones debido al sentido.
        if origen <= inicio_viaje and destino >= fin_viaje and origen > destino:
            return True
    # Tramo fuera del recorrido, sentido incorrecto o ciudades iguales.
    return False

# SUPERPOSICIÓN DE TRAMOS
# Objetivo: detectar si dos pasajeros utilizan segmentos en común.
# Técnica: comparación de intervalos mediante posiciones.
def tramos_superpuestos(origen1:int, destino1:int, origen2:int, destino2:int) -> bool:
    # Normalización del primer intervalo.
    # El inicio siempre tendrá la posición menor.
    if origen1 < destino1:
        inicio1 = origen1
        fin1 = destino1
    else:
        inicio1 = destino1
        fin1 = origen1

    # Normalización del segundo intervalo.
    # Permite aplicar la misma comparación en ambos sentidos.
    if origen2 < destino2:
        inicio2 = origen2
        fin2 = destino2
    else:  
        inicio2 = destino2
        fin2 = origen2

    # Comparación de intervalos.
    # Se utiliza < y no <= para permitir tramos consecutivos.
    # Una ciudad de descenso puede ser otra de embarque.
    if inicio1 < fin2 and inicio2 < fin1:
        return True
    # Los tramos son compatibles si no se superponen.
    return False

# DISPONIBILIDAD DE ASIENTO
# Objetivo: comprobar si un asiento puede utilizarse en un tramo.
# Conceptos: búsqueda, filtrado y comparación de intervalos.
def asiento_disponible(pasajes:list, ciudades:list,id_viaje:int, asiento:int,id_origen:int, id_destino:int) -> bool:
    # Relación entre pasajes y ciudades mediante identificadores.
    ciudad_origen = busqueda_secuencial(ciudades, "id_ciudad", id_origen)
    ciudad_destino = busqueda_secuencial(ciudades, "id_ciudad", id_destino)

    # Conversión de identificadores a posiciones del recorrido.
    origen = ciudad_origen["posicion"]
    destino = ciudad_destino["posicion"]

    # Recorrido de los pasajes registrados.
    for pasaje in pasajes:
        # Filtrado: mismo viaje, mismo asiento y estado vigente.
        # Los pasajes anulados no generan ocupación.
        if pasaje["id_viaje"] == id_viaje and pasaje["asiento"] == asiento and pasaje["estado"] == "VIGENTE":
            # Buscamos las ciudades del pasaje registrado.
            ciudad_origen_pasaje = busqueda_secuencial(ciudades, "id_ciudad", pasaje["id_origen"])
            ciudad_destino_pasaje = busqueda_secuencial(ciudades, "id_ciudad", pasaje["id_destino"])
            # Obtenemos las posiciones del tramo existente.
            origen_pasaje = ciudad_origen_pasaje["posicion"]
            destino_pasaje = ciudad_destino_pasaje["posicion"]
            # Retorno inmediato: asiento ocupado para ese tramo.
            if tramos_superpuestos(origen, destino, origen_pasaje, destino_pasaje):
                return False
    # No se encontraron conflictos: asiento disponible.
    return True

# REGISTRO DE PASAJE
# Objetivo: validar una venta y construir el nuevo registro.
# Conceptos: integridad, identificadores, excepciones y diccionarios.
def registrar_pasaje(pasajes:list, clientes:list, viajes:list,buses:list, ciudades:list, pasaje:dict) -> dict:

    # Validar que el ID sea mayor a 0
    if pasaje["id_pasaje"] <= 0:
        raise ValueError("El ID del pasaje debe ser mayor a 0")

    # Validar que el ID no esté repetido
    for registro in pasajes:
        if registro["id_pasaje"] == pasaje["id_pasaje"]:
            raise ValueError("El ID del pasaje ya existe")

    # Validar existencia del cliente
    busqueda_secuencial(clientes, "id_cliente", pasaje["id_cliente"])

    # Validar existencia del viaje
    viaje = busqueda_secuencial(viajes, "id_viaje", pasaje["id_viaje"])

    # Validar existencia del bus
    bus = busqueda_secuencial(buses, "id_bus", viaje["id_bus"])

    # Validar número de asiento
    if pasaje["asiento"] < 1 or pasaje["asiento"] > bus["capacidad"]:
        raise ValueError("El número de asiento no es válido")

    # Buscar las ciudades del pasajero
    ciudad_origen = busqueda_secuencial(ciudades, "id_ciudad", pasaje["id_origen"])
    ciudad_destino = busqueda_secuencial(ciudades, "id_ciudad", pasaje["id_destino"])

    # Buscar las ciudades del viaje
    ciudad_inicio = busqueda_secuencial(ciudades, "id_ciudad", viaje["id_origen"])
    ciudad_fin = busqueda_secuencial(ciudades, "id_ciudad", viaje["id_destino"])

    # Obtener las posiciones para comparar los recorridos.
    origen = ciudad_origen["posicion"]
    destino = ciudad_destino["posicion"]
    inicio_viaje = ciudad_inicio["posicion"]
    fin_viaje = ciudad_fin["posicion"]

    # Regla de negocio: validar límites y sentido del tramo.
    if validar_tramo(origen, destino, inicio_viaje, fin_viaje) == False:
        raise ValueError("El tramo solicitado no es válido")

    # Regla de negocio: evitar superposición de asientos.
    if asiento_disponible(pasajes, ciudades, pasaje["id_viaje"],
                        pasaje["asiento"], pasaje["id_origen"],
                        pasaje["id_destino"]) == False:
        raise ValueError("El asiento no está disponible para este tramo")

    # Modularización: reutilización de la función calcular_tarifa.
    # Precio automático según tarifa base y posiciones.
    valor = calcular_tarifa(viaje["tarifa_base"], origen, destino)

    # Construcción del registro mediante un diccionario.
    # Se almacenan identificadores para relacionar las entidades.
    nuevo_pasaje = {
        "id_pasaje": pasaje["id_pasaje"],
        "id_viaje": pasaje["id_viaje"],
        "id_cliente": pasaje["id_cliente"],
        "id_origen": pasaje["id_origen"],
        "id_destino": pasaje["id_destino"],
        "asiento": pasaje["asiento"],
        "valor": valor,
        "estado": "VIGENTE"
    }
    # Retorna el pasaje validado.
    return nuevo_pasaje

# ANULACIÓN DE PASAJE
# Objetivo: cambiar el estado sin eliminar el registro.
# Conceptos: conservación de datos y liberación del tramo.
def anular_pasaje(pasajes:list, id_pasaje:int) -> dict:

    # Buscar el pasaje
    pasaje = buscar_pasaje(pasajes, id_pasaje)

    # Validar que no esté anulado
    if pasaje["estado"] == "ANULADO":
        raise ValueError(f"El pasaje con ID {id_pasaje} ya está anulado")

    # Cambiar el estado
    pasaje["estado"] = "ANULADO"

    # Retornar el pasaje actualizado
    return pasaje