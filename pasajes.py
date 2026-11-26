from algoritmos import busqueda_secuencial

def buscar_pasaje(pasajes: list, id_pasaje: int) -> dict:
    resultado = busqueda_secuencial(pasajes,"id_pasaje", id_pasaje)
    return resultado

def validar_tramo(origen:int, destino:int,inicio_viaje:int,fin_viaje:int) -> bool:
    if inicio_viaje < fin_viaje:
        # Validar las tres condiciones de ida 
        if origen >= inicio_viaje and destino <= fin_viaje and origen < destino:
            return True

    elif inicio_viaje > fin_viaje:
        # Validar las tres condiciones de regreso
        if origen <= inicio_viaje and destino >= fin_viaje and origen > destino:
            return True

    return False

def tramos_superpuestos(origen1:int, destino1:int, origen2:int, destino2:int) -> bool:
    if origen1 < destino1:
        inicio1 = origen1
        fin1 = destino1
    else:
        inicio1 = destino1
        fin1 = origen1

    if origen2 < destino2:
        inicio2 = origen2
        fin2 = destino2
    else:  
        inicio2 = destino2
        fin2 = origen2

    if inicio1 < fin2 and inicio2 < fin1:
        return True
    return False

def asiento_disponible(pasajes: list, ciudades: list,id_viaje: int, asiento: int,id_origen: int, id_destino: int) -> bool:
    ciudad_origen = busqueda_secuencial(ciudades, "id_ciudad", id_origen)
    ciudad_destino = busqueda_secuencial(ciudades, "id_ciudad", id_destino)

    origen = ciudad_origen["posicion"]
    destino = ciudad_destino["posicion"]

    for pasaje in pasajes:
        # Comprobamos viaje, asiento y estado
        if pasaje["id_viaje"] == id_viaje and pasaje["asiento"] == asiento and pasaje["estado"] == "VIGENTE":
            # Buscamos las ciudades del pasaje registrado
            ciudad_origen_pasaje = busqueda_secuencial(ciudades, "id_ciudad", pasaje["id_origen"])
            ciudad_destino_pasaje = busqueda_secuencial(ciudades, "id_ciudad", pasaje["id_destino"])
            # Obtenemos las posiciones
            origen_pasaje = ciudad_origen_pasaje["posicion"]
            destino_pasaje = ciudad_destino_pasaje["posicion"]
            # Comprobamos si los tramos se superponen
            if tramos_superpuestos(origen, destino, origen_pasaje, destino_pasaje):
                return False
    return True

def registrar_pasaje(pasajes: list, clientes: list, viajes: list,
                     buses: list, ciudades: list, pasaje: dict) -> dict:

    # Validar que el ID sea mayor a 0
    if pasaje["id_pasaje"] <= 0:
        raise ValueError("El ID del pasaje debe ser mayor a 0")

    # Validar que el ID no esté repetido
    for registro in pasajes:
        if registro["id_pasaje"] == pasaje["id_pasaje"]:
            raise ValueError("El ID del pasaje ya existe")

    # Validar existencia del cliente
    cliente = busqueda_secuencial(clientes, "id_cliente", pasaje["id_cliente"])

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

    # Obtener las posiciones
    origen = ciudad_origen["posicion"]
    destino = ciudad_destino["posicion"]
    inicio_viaje = ciudad_inicio["posicion"]
    fin_viaje = ciudad_fin["posicion"]

    # Validar el tramo del pasajero
    if validar_tramo(origen, destino, inicio_viaje, fin_viaje) == False:
        raise ValueError("El tramo solicitado no es válido")

    # Validar disponibilidad del asiento
    if asiento_disponible(pasajes, ciudades, pasaje["id_viaje"],
                          pasaje["asiento"], pasaje["id_origen"],
                          pasaje["id_destino"]) == False:
        raise ValueError("El asiento no está disponible para este tramo")

    from viajes import calcular_tarifa
    # Calcular valor del pasaje
    valor = calcular_tarifa(viaje["tarifa_base"], origen, destino)

    # Crear el nuevo pasaje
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

    return nuevo_pasaje

def anular_pasaje(pasajes: list, id_pasaje: int) -> dict:

    # Buscar el pasaje
    pasaje = buscar_pasaje(pasajes, id_pasaje)

    # Validar que no esté anulado
    if pasaje["estado"] == "ANULADO":
        raise ValueError(f"El pasaje con ID {id_pasaje} ya está anulado")

    # Cambiar el estado
    pasaje["estado"] = "ANULADO"

    # Retornar el pasaje actualizado
    return pasaje