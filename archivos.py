import csv
import os

def cargar_csv(ruta:str)-> list[dict]:
    if not os.path.exists(ruta) or os.path.getsize(ruta)==0:
        return []
    with open (ruta,mode="r",encoding="utf-8",newline="")as archivo:
        lector= csv.DictReader(archivo)
        return [dict(fila) for fila in lector]
    
def guardar_csv(ruta: str, encabezados:list[str],filas: list[dict])->None:
    carpeta: str = os.path.dirname(ruta)
    if carpeta:
        os.makedirs(carpeta,exist_ok=True)
        with open(ruta,mode="w",encoding="utf-8",newline="") as archivo:
            escritor= csv.DictWriter(archivo,fieldnames=encabezados)
            escritor.writeheader()
            for fila in filas:
                escritor.writerow(fila)
    