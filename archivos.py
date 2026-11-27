import csv
import os


campos_enteros: list[str] = [
    "id_cliente",
    "id_bus",
    "id_ciudad",
    "id_viaje",
    "id_pasaje",
    "id_origen",
    "id_destino",
    "capacidad",
    "posicion",
    "tarifa_base",
    "asiento",
    "valor"
]


def cargar_csv(ruta: str) -> list[dict]:

    if not os.path.exists(ruta) or os.path.getsize(ruta) == 0:
        return []

    datos = []

    with open(ruta, mode="r", encoding="utf-8", newline="") as archivo:

        lector = csv.DictReader(archivo)

        for fila in lector:

            for campo in campos_enteros:

                if campo in fila:
                    try:
                        fila[campo] = int(fila[campo])

                    except (ValueError, TypeError):
                        raise ValueError(f"Valor incorrecto en {campo}")

            datos.append(fila)

    return datos


def guardar_csv(ruta: str, encabezados: list[str], filas: list[dict]) -> None:

    carpeta = os.path.dirname(ruta)

    if carpeta:
        os.makedirs(carpeta, exist_ok=True)

    with open(ruta, mode="w", encoding="utf-8", newline="") as archivo:

        escritor = csv.DictWriter(archivo, fieldnames=encabezados)

        escritor.writeheader()

        for fila in filas:
            escritor.writerow(fila)
