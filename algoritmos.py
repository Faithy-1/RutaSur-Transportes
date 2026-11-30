# BÚSQUEDA SECUENCIAL
# Objetivo: encontrar un registro mediante un campo y un valor.
# Estructura: lista de diccionarios.
# Ventaja: no necesita que los datos estén ordenados.
def busqueda_secuencial(datos: list, campo: str,valor: int | str) -> dict:
    # Recorrido secuencial de los registros.
    for registro in datos:
        # Comparación del valor buscado con el campo del registro.
        if registro[campo] == valor:
            # Retorno inmediato al encontrar una coincidencia.
            return registro
    # Manejo de excepción si el registro no existe.
    raise ValueError(f"No se encontró ningún registro con {campo} = {valor}")

# BUBBLE SORT - ORDENAMIENTO BURBUJA
# Objetivo: ordenar registros de forma ascendente según un campo.
# Características: comparación, intercambio y ciclos anidados.
# Algoritmo estable: conserva el orden relativo de valores iguales.
def bubble_sort(datos: list, campo: str) -> list:
     # Copia de la lista para no modificar el orden original.
    copia = []
    for registro in datos:
        copia.append(registro)

    # Cantidad de registros.
    n = len(copia)
    # Ciclo externo: controla las pasadas del algoritmo.
    for i in range(n):
        # Bandera de control para detectar intercambios.
        hubo_intercambio = False

        # Ciclo interno: compara elementos consecutivos.
        # n-i-1 evita revisar elementos que ya quedaron ordenados.
        for j in range(0, n-i-1):
            # Comparación para obtener un orden ascendente.
            if copia[j][campo] > copia[j+1][campo]:
                # Intercambio de posiciones.
                copia[j], copia[j+1] = copia[j+1], copia[j]
                hubo_intercambio = True
        # Optimización: termina si no se realizaron intercambios.
        if hubo_intercambio == False:
            break
    # Retorna una nueva lista ordenada.   
    return copia