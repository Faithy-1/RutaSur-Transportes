from viajes import calcular_tarifa, registrar_viaje, buscar_viaje, listar_viajes


print("PRUEBAS DE CALCULO DE TARIFAS:")

print(calcular_tarifa(10000, 0, 5))
print(calcular_tarifa(10000, 5, 0))
print(calcular_tarifa(10000, 1, 5))
print(calcular_tarifa(10000, 5, 4))
print(calcular_tarifa(10000, 0, 3))
print(calcular_tarifa(10000, 1, 3))
print(calcular_tarifa(10000, 3, 2))


print("\nPRUEBAS DE VALIDACIONES DE TARIFAS:")

try:
    print(calcular_tarifa(10000, 2, 2))
except ValueError as error:
    print(error)

try:
    print(calcular_tarifa(10000, -1, 5))
except ValueError as error:
    print(error)

try:
    print(calcular_tarifa(10000, 0, 6))
except ValueError as error:
    print(error)

try:
    print(calcular_tarifa(0, 0, 5))
except ValueError as error:
    print(error)


# DATOS PARA LAS PRUEBAS

buses = [
    {
        "id_bus": 1,
        "patente": "ABCD12",
        "capacidad": 40,
        "estado": "DISPONIBLE"
    },
    {
        "id_bus": 2,
        "patente": "EFGH34",
        "capacidad": 45,
        "estado": "NO_DISPONIBLE"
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
    }
]


# FUNCION AUXILIAR PARA PROBAR REGISTROS

def probar_viaje(descripcion: str, id_viaje: int,
                 id_bus: int, fecha: str, hora: str,
                 id_origen: int, id_destino: int,
                 tarifa_base: int) -> None:

    print("\n" + descripcion)

    nuevo_viaje = {
        "id_viaje": id_viaje,
        "id_bus": id_bus,
        "fecha": fecha,
        "hora": hora,
        "id_origen": id_origen,
        "id_destino": id_destino,
        "tarifa_base": tarifa_base
    }

    try:
        resultado = registrar_viaje(viajes, buses, nuevo_viaje)
        viajes.append(resultado)

        print("Viaje registrado correctamente")
        print(resultado)

    except ValueError as error:
        print(error)


print("\nPRUEBAS DE REGISTRO DE VIAJES:")

probar_viaje("1. ID igual a cero",
             0, 1, "2026-12-02", "10:00", 1, 6, 10000)

probar_viaje("2. ID repetido",
             1, 1, "2026-12-02", "10:00", 1, 6, 10000)

probar_viaje("3. Bus inexistente",
             2, 99, "2026-12-02", "10:00", 1, 6, 10000)

probar_viaje("4. Bus no disponible",
             2, 2, "2026-12-02", "10:00", 1, 6, 10000)

probar_viaje("5. Fecha incorrecta",
             2, 1, "2026-02-30", "10:00", 1, 6, 10000)

probar_viaje("6. Hora incorrecta",
             2, 1, "2026-12-02", "25:00", 1, 6, 10000)

probar_viaje("7. Recorrido incompleto",
             2, 1, "2026-12-02", "10:00", 2, 6, 10000)

probar_viaje("8. Origen y destino iguales",
             2, 1, "2026-12-02", "10:00", 1, 1, 10000)

probar_viaje("9. Tarifa base incorrecta",
             2, 1, "2026-12-02", "10:00", 1, 6, 0)

probar_viaje("10. Bus asignado en la misma fecha y hora",
             2, 1, "2026-12-01", "08:00", 1, 6, 10000)

probar_viaje("11. Registro correcto de ida",
             2, 1, "2026-12-02", "10:00", 1, 6, 10000)

probar_viaje("12. Registro correcto de regreso",
             3, 1, "2026-12-03", "09:00", 6, 1, 10000)


print("\nPRUEBAS DE BUSQUEDA DE VIAJES:")

print(buscar_viaje(viajes, 1))
print(buscar_viaje(viajes, 2))
print(buscar_viaje(viajes, 3))

try:
    print(buscar_viaje(viajes, 99))
except ValueError as error:
    print(error)


print("\nPRUEBAS DE LISTADO DE VIAJES:")

for viaje in listar_viajes(viajes):
    print(viaje)

print("\nLista vacia:")
print(listar_viajes([]))