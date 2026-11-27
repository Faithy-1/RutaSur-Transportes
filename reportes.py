from algoritmos import busqueda_secuencial, bubble_sort 
from pasajes import asiento_disponible

def consultar_pasajes(pasajes:list,id_viaje:int,estado:str)->list:
    resultado = []

    for pasaje in pasajes:
        if pasaje["id_viaje"] == id_viaje and pasaje["estado"] == estado:
            resultado.append(pasaje)
    return resultado

def calcular_recaudacion(pasajes:list,id_viaje:int) -> int:
    total = 0

    pasajes_vigentes = consultar_pasajes(pasajes, id_viaje, "VIGENTE")

    for pasaje in pasajes_vigentes:
        total += pasaje["valor"]

    return total

def generar_nomina(pasajes:list, clientes:list,ciudades:list, id_viaje:int) -> list:
    nomina = []

    pasajes_vigentes = consultar_pasajes(pasajes, id_viaje, "VIGENTE")

    for pasaje in pasajes_vigentes:

        cliente_info = busqueda_secuencial(clientes, "id_cliente", pasaje["id_cliente"])
        ciudad_origen = busqueda_secuencial(ciudades, "id_ciudad", pasaje["id_origen"])
        ciudad_destino = busqueda_secuencial(ciudades, "id_ciudad", pasaje["id_destino"])

        nomina.append({
            "id_pasaje": pasaje["id_pasaje"],
            "asiento": pasaje["asiento"],
            "apellido_paterno": cliente_info["apellido_paterno"],
            "apellido_materno": cliente_info["apellido_materno"],
            "nombres": cliente_info["nombres"],
            "embarque": ciudad_origen["nombre"],
            "destino": ciudad_destino["nombre"],
            "posicion_embarque": ciudad_origen["posicion"]
        })

    return nomina

def ordenar_nomina(nomina:list,criterio:str) -> list:

    if criterio == "apellido_paterno":
        ordenados = bubble_sort(nomina, "asiento")
        ordenados = bubble_sort(ordenados, "nombres")
        ordenados = bubble_sort(ordenados, "apellido_materno")
        ordenados = bubble_sort(ordenados, "apellido_paterno")

        return ordenados

    elif criterio == "nombres":
        ordenados = bubble_sort(nomina, "asiento")
        ordenados = bubble_sort(ordenados, "apellido_materno")
        ordenados = bubble_sort(ordenados, "apellido_paterno")
        ordenados = bubble_sort(ordenados, "nombres")

        return ordenados

    elif criterio == "asiento":
        ordenados = bubble_sort(nomina, "id_pasaje")
        ordenados = bubble_sort(ordenados, "posicion_embarque")
        ordenados = bubble_sort(ordenados, "asiento")

        return ordenados

    raise ValueError("El criterio de ordenamiento no es válido")

def asientos_disponibles(pasajes:list,ciudades:list,id_viaje:int,capacidad:int,id_origen:int,id_destino:int)->list:
    disponibles = []

    for asiento in range(1, capacidad + 1):
        if asiento_disponible(pasajes, ciudades, id_viaje,asiento, id_origen, id_destino) == True:
            disponibles.append(asiento)
    return disponibles

def asientos_ocupados(pasajes:list, ciudades:list,id_viaje:int, capacidad:int,id_origen:int, id_destino:int) -> list:

    ocupados = []

    disponibles = asientos_disponibles(pasajes, ciudades,id_viaje, capacidad,id_origen, id_destino)

    for asiento in range(1, capacidad + 1):
        if asiento not in disponibles:
            ocupados.append(asiento)

    return ocupados