from pasajes import (
    buscar_pasaje,
    validar_tramo,
    tramos_superpuestos,
    asiento_disponible,
    anular_pasaje,
    registrar_pasaje
)
from reportes import calcular_recaudacion


# DATOS PARA LAS PRUEBAS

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

ciudades = [
    {"id_ciudad": 1, "nombre": "Concepción", "posicion": 0},
    {"id_ciudad": 2, "nombre": "Chillán", "posicion": 1},
    {"id_ciudad": 3, "nombre": "Linares", "posicion": 2},
    {"id_ciudad": 4, "nombre": "Talca", "posicion": 3},
    {"id_ciudad": 5, "nombre": "Rancagua", "posicion": 4},
    {"id_ciudad": 6, "nombre": "Santiago", "posicion": 5}
]

clientes = [
    {"id_cliente": 1},
    {"id_cliente": 2}
]

buses = [
    {
        "id_bus": 1,
        "patente": "ABCD12",
        "capacidad": 40,
        "estado": "DISPONIBLE"
    }
]

viajes = [
    {
        "id_viaje": 1,
        "id_bus": 1,
        "fecha": "2026-12-01",
        "hora": "08:00",
        "id_origen": 1,
        "id_destino": 6,
        "tarifa_base": 10000
    },
    {
        "id_viaje": 2,
        "id_bus": 1,
        "fecha": "2026-12-02",
        "hora": "10:00",
        "id_origen": 6,
        "id_destino": 1,
        "tarifa_base": 10000
    },
    {
        "id_viaje": 3,
        "id_bus": 99,
        "fecha": "2026-12-03",
        "hora": "09:00",
        "id_origen": 1,
        "id_destino": 6,
        "tarifa_base": 10000
    }
]

pasajes_prueba = [
    {
        "id_pasaje": 1,
        "id_viaje": 1,
        "asiento": 5,
        "id_origen": 1,
        "id_destino": 4,
        "estado": "VIGENTE"
    },
    {
        "id_pasaje": 2,
        "id_viaje": 1,
        "asiento": 8,
        "id_origen": 2,
        "id_destino": 6,
        "estado": "VIGENTE"
    },
    {
        "id_pasaje": 3,
        "id_viaje": 1,
        "asiento": 5,
        "id_origen": 4,
        "id_destino": 6,
        "estado": "ANULADO"
    },
    {
        "id_pasaje": 4,
        "id_viaje": 2,
        "asiento": 5,
        "id_origen": 6,
        "id_destino": 1,
        "estado": "VIGENTE"
    }
]


# PRUEBAS DE BUSQUEDA DE PASAJES

print("\nPRUEBAS DE BUSQUEDA DE PASAJES:")

try:
    print(buscar_pasaje(pasajes, 1))
    print(buscar_pasaje(pasajes, 2))
    print(buscar_pasaje(pasajes, 10))

except ValueError as error:
    print(error)


# PRUEBAS DE VALIDACION DE TRAMOS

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


# PRUEBAS DE TRAMOS SUPERPUESTOS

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


# PRUEBAS DE DISPONIBILIDAD DE ASIENTOS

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


# PRUEBAS DE ANULACION DE PASAJES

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


# FUNCION AUXILIAR PARA PROBAR REGISTROS INCORRECTOS

def probar_registro(descripcion: str, id_pasaje: int,
                    id_cliente: int, id_viaje: int,
                    id_origen: int, id_destino: int,
                    asiento: int) -> None:

    print("\n" + descripcion)

    nuevo_pasaje = {
        "id_pasaje": id_pasaje,
        "id_cliente": id_cliente,
        "id_viaje": id_viaje,
        "id_origen": id_origen,
        "id_destino": id_destino,
        "asiento": asiento
    }

    try:
        resultado = registrar_pasaje(
            pasajes, clientes, viajes,
            buses, ciudades, nuevo_pasaje
        )

        print("ERROR: El registro debió ser rechazado")
        print(resultado)

    except ValueError as error:
        print(error)


# PRUEBAS DE REGISTRO DE PASAJES

print("\nPRUEBAS DE REGISTRO DE PASAJES:")

probar_registro("1. ID igual a cero",
                0, 1, 1, 1, 6, 10)

probar_registro("2. ID negativo",
                -1, 1, 1, 1, 6, 10)

probar_registro("3. ID repetido",
                1, 1, 1, 1, 6, 10)

probar_registro("4. Cliente inexistente",
                3, 99, 1, 1, 6, 10)

probar_registro("5. Viaje inexistente",
                3, 1, 99, 1, 6, 10)

probar_registro("6. Bus inexistente",
                3, 1, 3, 1, 6, 10)

probar_registro("7. Asiento igual a cero",
                3, 1, 1, 1, 6, 0)

probar_registro("8. Asiento superior a la capacidad",
                3, 1, 1, 1, 6, 41)

probar_registro("9. Ciudad inexistente",
                3, 1, 1, 99, 6, 10)

probar_registro("10. Origen y destino iguales",
                3, 1, 1, 4, 4, 10)

probar_registro("11. Direccion incorrecta",
                3, 1, 1, 6, 1, 10)

probar_registro("12. Asiento ocupado",
                3, 1, 1, 1, 4, 5)


# PRUEBAS DE VENTAS EXITOSAS

ventas = []


def vender_pasaje(id_pasaje: int, id_cliente: int,
                  id_viaje: int, id_origen: int,
                  id_destino: int, asiento: int) -> None:

    datos = {
        "id_pasaje": id_pasaje,
        "id_cliente": id_cliente,
        "id_viaje": id_viaje,
        "id_origen": id_origen,
        "id_destino": id_destino,
        "asiento": asiento
    }

    try:
        nuevo = registrar_pasaje(
            ventas, clientes, viajes,
            buses, ciudades, datos
        )

        ventas.append(nuevo)
        print(nuevo)

    except ValueError as error:
        print(error)


print("\nPRUEBAS DE VENTAS EXITOSAS:")

print("\n1. Concepcion a Chillan:")
vender_pasaje(1, 1, 1, 1, 2, 12)

print("\n2. Chillan a Talca:")
vender_pasaje(2, 2, 1, 2, 4, 12)

print("\n3. Talca a Santiago:")
vender_pasaje(3, 1, 1, 4, 6, 12)

print("\n4. Venta con tramo superpuesto:")
vender_pasaje(4, 2, 1, 3, 5, 12)

print("\n5. Recaudacion antes de anular:")
print(calcular_recaudacion(ventas, 1))

print("\n6. Anular segundo pasaje:")
print(anular_pasaje(ventas, 2))

print("\n7. Disponibilidad del asiento por tramo:")

print("Concepcion a Chillan:")
print(asiento_disponible(ventas, ciudades, 1, 12, 1, 2))

print("Chillan a Talca:")
print(asiento_disponible(ventas, ciudades, 1, 12, 2, 4))

print("Talca a Santiago:")
print(asiento_disponible(ventas, ciudades, 1, 12, 4, 6))

print("\n8. Recaudacion despues de anular:")
print(calcular_recaudacion(ventas, 1))

print("\n9. Venta de pasaje de regreso:")
vender_pasaje(5, 2, 2, 6, 1, 12)

print("\n10. Reutilizar tramo liberado:")
vender_pasaje(6, 1, 1, 2, 4, 12)

print("\n11. Recaudacion final del viaje 1:")
print(calcular_recaudacion(ventas, 1))