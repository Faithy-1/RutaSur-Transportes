def busqueda_secuencial(datos: list, campo: str,valor: int | str) -> dict:
    for registro in datos:
        if registro[campo] == valor:
            return registro
    raise ValueError(f"No se encontró ningún registro con {campo} = {valor}")