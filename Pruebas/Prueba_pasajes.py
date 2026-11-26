from pasajes import buscar_pasaje , validar_tramo , tramos_superpuestos , asiento_disponible,anular_pasaje

pasajes = [
    {
        "id_pasaje": 1,
        "id_viaje": 1,
        "id_cliente": 1,
        "id_origen": 1,
        "id_destino": 6,
        "asiento": 5,
        "valor": 10000,
        "estado": "VIGENTE"
    },
    {
        "id_pasaje": 2,
        "id_viaje": 1,
        "id_cliente": 2,
        "id_origen": 1,
        "id_destino": 4,
        "asiento": 8,
        "valor": 8000,
        "estado": "VIGENTE"
    }
]

try:
    print(buscar_pasaje(pasajes, 1))
    print(buscar_pasaje(pasajes, 2))
    print(buscar_pasaje(pasajes, 10))

except ValueError as error:
    print(error)

print("\nPRUEBAS DE VALIDACION DE TRAMOS:")

print(validar_tramo(1, 3, 0, 5))
print(validar_tramo(3, 1, 0, 5))
print(validar_tramo(4, 1, 5, 0))
print(validar_tramo(1, 4, 5, 0))
print(validar_tramo(2, 2, 0, 5))
print(validar_tramo(0, 6, 0, 5))
print(validar_tramo(-1, 3, 0, 5))
print(validar_tramo(0, 5, 0, 5))
print(validar_tramo(5, 0, 5, 0))
print(validar_tramo(2, 2, 2, 2))

print("\nPRUEBAS DE TRAMOS SUPERPUESTOS:")

print(tramos_superpuestos(0, 3, 1, 5))
print(tramos_superpuestos(0, 2, 3, 5))
print(tramos_superpuestos(0, 3, 3, 5))
print(tramos_superpuestos(0, 5, 1, 3))
print(tramos_superpuestos(1, 4, 1, 4))
print(tramos_superpuestos(5, 2, 4, 0))
print(tramos_superpuestos(5, 3, 3, 0))
print(tramos_superpuestos(5, 4, 2, 0))
print(tramos_superpuestos(2, 4, 0, 3))

ciudades = [
    {"id_ciudad": 1, "nombre": "Concepción", "posicion": 0},
    {"id_ciudad": 2, "nombre": "Chillán", "posicion": 1},
    {"id_ciudad": 3, "nombre": "Linares", "posicion": 2},
    {"id_ciudad": 4, "nombre": "Talca", "posicion": 3},
    {"id_ciudad": 5, "nombre": "Rancagua", "posicion": 4},
    {"id_ciudad": 6, "nombre": "Santiago", "posicion": 5}
]

pasajes_prueba = [
    {"id_pasaje": 1, "id_viaje": 1, "asiento": 5,
     "id_origen": 1, "id_destino": 4, "estado": "VIGENTE"},

    {"id_pasaje": 2, "id_viaje": 1, "asiento": 8,
     "id_origen": 2, "id_destino": 6, "estado": "VIGENTE"},

    {"id_pasaje": 3, "id_viaje": 1, "asiento": 5,
     "id_origen": 4, "id_destino": 6, "estado": "ANULADO"},

    {"id_pasaje": 4, "id_viaje": 2, "asiento": 5,
     "id_origen": 6, "id_destino": 1, "estado": "VIGENTE"}
]

print("\nPRUEBAS DE DISPONIBILIDAD DE ASIENTOS:")

print(asiento_disponible(pasajes_prueba, ciudades, 1, 5, 1, 3))
print(asiento_disponible(pasajes_prueba, ciudades, 1, 5, 4, 6))
print(asiento_disponible(pasajes_prueba, ciudades, 1, 5, 2, 5))
print(asiento_disponible(pasajes_prueba, ciudades, 1, 6, 1, 6))
print(asiento_disponible(pasajes_prueba, ciudades, 1, 8, 1, 2))
print(asiento_disponible(pasajes_prueba, ciudades, 1, 8, 2, 4))
print(asiento_disponible(pasajes_prueba, ciudades, 2, 5, 6, 4))
print(asiento_disponible(pasajes_prueba, ciudades, 2, 6, 6, 1))
print(asiento_disponible([], ciudades, 1, 5, 1, 6))

print("\nPRUEBAS DE ANULACION DE PASAJES:")

print("Disponibilidad antes de anular:")
print(asiento_disponible(pasajes_prueba, ciudades, 1, 5, 1, 4))

print("\nPasaje anulado:")
print(anular_pasaje(pasajes_prueba, 1))

print("\nDisponibilidad después de anular:")
print(asiento_disponible(pasajes_prueba, ciudades, 1, 5, 1, 4))

try:
    anular_pasaje(pasajes_prueba, 1)
except ValueError as error:
    print(error)

try:
    anular_pasaje(pasajes_prueba, 99)
except ValueError as error:
    print(error)