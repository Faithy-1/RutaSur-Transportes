from ciudades import buscar_ciudad, obtener_posicion, listar_ciudades

ciudades = [
    {"id_ciudad": 1, "nombre": "Concepción", "posicion": 0},
    {"id_ciudad": 2, "nombre": "Chillán", "posicion": 1},
    {"id_ciudad": 3, "nombre": "Linares", "posicion": 2},
    {"id_ciudad": 4, "nombre": "Talca", "posicion": 3},
    {"id_ciudad": 5, "nombre": "Rancagua", "posicion": 4},
    {"id_ciudad": 6, "nombre": "Santiago", "posicion": 5}
]

print("\nPRUEBAS DE BUSQUEDA DE CIUDADES:")

print(buscar_ciudad(ciudades, 1))
print(buscar_ciudad(ciudades, 4))
print(buscar_ciudad(ciudades, 6))

try:
    print(buscar_ciudad(ciudades, 99))
except ValueError as error:
    print(error)


print("\nPRUEBAS DE POSICIONES:")

print(obtener_posicion(ciudades, 1))
print(obtener_posicion(ciudades, 4))
print(obtener_posicion(ciudades, 6))

try:
    print(obtener_posicion(ciudades, 99))
except ValueError as error:
    print(error)


print("\nPRUEBAS DE LISTADO DE CIUDADES:")

for ciudad in listar_ciudades(ciudades):
    print(ciudad)

print("\nLista vacia:")
print(listar_ciudades([]))