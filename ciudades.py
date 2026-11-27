from algoritmos import busqueda_secuencial


def buscar_ciudad(ciudades: list, id_ciudad: int) -> dict:
    resultado = busqueda_secuencial(ciudades, "id_ciudad", id_ciudad)
    return resultado


def obtener_posicion(ciudades: list, id_ciudad: int) -> int:
    ciudad = buscar_ciudad(ciudades, id_ciudad)
    return ciudad["posicion"]


def listar_ciudades(ciudades: list) -> list:
    return ciudades