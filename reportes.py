from algoritmos import busqueda_secuencial, bubble_sort 
from pasajes import asiento_disponible

# CONSULTA DE PASAJES
# Objetivo: obtener los pasajes de un viaje según su estado.
# Conceptos: filtrado, recorrido y construcción de listas.
def consultar_pasajes(pasajes:list,id_viaje:int,estado:str)->list:
    # Lista auxiliar para almacenar coincidencias.
    resultado = []

    for pasaje in pasajes:
        if pasaje["id_viaje"] == id_viaje and pasaje["estado"] == estado:
            resultado.append(pasaje)
    # Retorna todos los registros encontrados.
    return resultado

# CÁLCULO DE RECAUDACIÓN
# Objetivo: sumar el valor de los pasajes vigentes de un viaje.
# Conceptos: filtrado y acumulador.
def calcular_recaudacion(pasajes:list,id_viaje:int) -> int:
    total = 0

    pasajes_vigentes = consultar_pasajes(pasajes, id_viaje, "VIGENTE")

    for pasaje in pasajes_vigentes:
        total += pasaje["valor"]

    return total

# GENERACIÓN DE NÓMINA
# Objetivo: construir un listado con la información de los pasajeros.
# Conceptos: relación entre entidades, búsqueda y diccionarios.
def generar_nomina(pasajes:list, clientes:list,ciudades:list, id_viaje:int) -> list:
    # Lista auxiliar para construir la nómina.
    nomina = []

    pasajes_vigentes = consultar_pasajes(pasajes, id_viaje, "VIGENTE")

    for pasaje in pasajes_vigentes:
        # Relación entre pasajes, clientes y ciudades mediante IDs.
        # Se recupera información sin duplicarla en los archivos.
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

# ORDENAMIENTO DE NÓMINA
# Objetivo: ordenar pasajeros según el criterio seleccionado.
# Algoritmo utilizado: Bubble Sort estable.
# Conceptos: criterio principal, criterios secundarios y desempates.
# Se ordena desde el criterio menos importante al más importante.
def ordenar_nomina(nomina:list,criterio:str) -> list:
# Ordenamiento alfabético por apellido paterno.
    if criterio == "apellido_paterno":
        ordenados = bubble_sort(nomina, "asiento")
        ordenados = bubble_sort(ordenados, "nombres")
        ordenados = bubble_sort(ordenados, "apellido_materno")
        ordenados = bubble_sort(ordenados, "apellido_paterno")

        return ordenados
# Ordenamiento alfabético por nombres.
    elif criterio == "nombres":
        ordenados = bubble_sort(nomina, "asiento")
        ordenados = bubble_sort(ordenados, "apellido_materno")
        ordenados = bubble_sort(ordenados, "apellido_paterno")
        ordenados = bubble_sort(ordenados, "nombres")

        return ordenados
# Ordenamiento numérico por número de asiento.
    elif criterio == "asiento":
        ordenados = bubble_sort(nomina, "id_pasaje")
        ordenados = bubble_sort(ordenados, "posicion_embarque")
        ordenados = bubble_sort(ordenados, "asiento")

        return ordenados

    raise ValueError("El criterio de ordenamiento no es válido")

# ASIENTOS DISPONIBLES
# Objetivo: obtener los números de asientos libres para un tramo.
# Conceptos: recorrido, reutilización de funciones y filtrado.
def asientos_disponibles(pasajes:list,ciudades:list,id_viaje:int,capacidad:int,id_origen:int,id_destino:int)->list:
    # Lista auxiliar de asientos libres.
    disponibles = []

    # Recorrido desde el asiento 1 hasta la capacidad del bus.
    # Se utiliza capacidad + 1 porque range excluye el límite final.
    for asiento in range(1, capacidad + 1):
        if asiento_disponible(pasajes, ciudades, id_viaje,asiento, id_origen, id_destino) == True:
            disponibles.append(asiento)
    return disponibles

# ASIENTOS OCUPADOS
# Objetivo: identificar los asientos no disponibles para un tramo.
# Conceptos: pertenencia, comparación y reutilización de funciones.
def asientos_ocupados(pasajes:list, ciudades:list,id_viaje:int, capacidad:int,id_origen:int, id_destino:int) -> list:
    # Lista auxiliar de asientos ocupados.
    ocupados = []
    # Reutilización de la función asientos_disponibles.
    disponibles = asientos_disponibles(pasajes, ciudades,id_viaje, capacidad,id_origen, id_destino)
    # Recorrido de todos los asientos del bus.
    for asiento in range(1, capacidad + 1):
        # Pertenencia: si no está en disponibles, está ocupado.
        if asiento not in disponibles:
            ocupados.append(asiento)

    return ocupados