def busqueda_secuencial(datos: list, campo: str,valor: int | str) -> dict:
    for registro in datos:
        if registro[campo] == valor:
            return registro
    raise ValueError(f"No se encontró ningún registro con {campo} = {valor}")

def bubble_sort(datos: list, campo: str) -> list:
    copia = []
    for registro in datos:
        copia.append(registro)
        
    n = len(copia)
    for i in range(n):
        hubo_intercambio = False
        
        for j in range(0, n-i-1):
            if copia[j][campo] > copia[j+1][campo]:
                copia[j], copia[j+1] = copia[j+1], copia[j]
                hubo_intercambio = True
        if hubo_intercambio == False:
            break
        
    return copia