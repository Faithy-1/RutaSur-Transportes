import re
from algoritmos import busqueda_secuencial

Datos_buses: list[str] = [
    "id_bus",
    "patente",
    "capacidad",
    "estado",
]

ESTADOS_VALIDOS: list[str] = ["Disponible", "En mantención", "Fuera de servicio"]


def normalizar_patente(patente: str) -> str:
    return patente.strip().upper().replace("-", "").replace(" ", "")


def validar_patente(patente: str) -> bool:
    limpia: str = normalizar_patente(patente)
    patron_antiguo: str = r"^[A-Z]{2}\d{4}$"
    patron_actual: str = r"^[BCDFGHJKLMNPRSTVWXYZ]{4}\d{2}$"
    return bool(re.match(patron_antiguo, limpia) or re.match(patron_actual, limpia))


def crear_id_bus(buses: list[dict]) -> int:
    max_id: int = 0
    for bus in buses:
        try:
            id_actual: int = int(bus["id_bus"])
            if id_actual > max_id:
                max_id = id_actual
        except (KeyError, ValueError):
            continue
    return max_id + 1


def existe_patente(buses: list[dict], patente: str) -> bool:
    patente_norm: str = normalizar_patente(patente)
    for bus in buses:
        if normalizar_patente(str(bus.get("patente", ""))) == patente_norm:
            return True
    return False


def crear_bus(
    buses: list[dict],
    patente: str,
    capacidad: int,
    estado: str = "Disponible",
) -> dict:
    patente_limpia: str = normalizar_patente(patente)
    estado_limpio: str = estado.strip().capitalize()

    if not patente_limpia:
        raise ValueError("La patente del bus es obligatoria.")
    if not validar_patente(patente_limpia):
        raise ValueError(
            f"La patente '{patente}' no tiene un formato chileno válido (ej: ABCD12 o AB1234)."
        )
    if existe_patente(buses, patente_limpia):
        raise ValueError(f"Ya existe un bus registrado con la patente {patente_limpia}.")
    if not isinstance(capacidad, int) or isinstance(capacidad, bool) or capacidad <= 0:
        raise ValueError("La capacidad del bus debe ser un número entero positivo.")
    if estado_limpio not in ESTADOS_VALIDOS:
        raise ValueError(
            f"Estado inválido '{estado}'. Debe ser uno de: {', '.join(ESTADOS_VALIDOS)}."
        )

    nuevo_id: int = crear_id_bus(buses)
    nuevo_bus: dict = {
        "id_bus": nuevo_id,
        "patente": patente_limpia,
        "capacidad": capacidad,
        "estado": estado_limpio,
    }
    buses.append(nuevo_bus)
    return nuevo_bus


def buscar_bus(buses: list[dict], criterio: str, valor: int | str) -> dict:
    if criterio == "patente" and isinstance(valor, str):
        patente_buscada: str = normalizar_patente(valor)
        for bus in buses:
            if normalizar_patente(str(bus.get("patente", ""))) == patente_buscada:
                return bus
        raise ValueError(f"No se encontró ningún bus con patente = {patente_buscada}")
    return busqueda_secuencial(buses, criterio, valor)


def listar_buses_orden(buses: list[dict]) -> list[dict]:
    return list(buses)