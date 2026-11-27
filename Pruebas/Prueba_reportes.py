from reportes import consultar_pasajes , calcular_recaudacion , generar_nomina , ordenar_nomina , asientos_disponibles , asientos_ocupados

pasajes = [
    {"id_pasaje": 1, "id_viaje": 1, "asiento": 5,
    "valor": 8000, "estado": "VIGENTE"},

    {"id_pasaje": 2, "id_viaje": 1, "asiento": 8,
    "valor": 9000, "estado": "VIGENTE"},

    {"id_pasaje": 3, "id_viaje": 1, "asiento": 5,
    "valor": 7000, "estado": "ANULADO"},

    {"id_pasaje": 4, "id_viaje": 2, "asiento": 5,
    "valor": 10000, "estado": "VIGENTE"},

    {"id_pasaje": 5, "id_viaje": 2, "asiento": 9,
    "valor": 6000, "estado": "ANULADO"}
]

print("\nPRUEBAS DE CONSULTA DE PASAJES:")

print("\nPasajes vigentes del viaje 1:")
for pasaje in consultar_pasajes(pasajes, 1, "VIGENTE"):
    print(pasaje)

print("\nPasajes anulados del viaje 1:")
for pasaje in consultar_pasajes(pasajes, 1, "ANULADO"):
    print(pasaje)

print("\nPasajes vigentes del viaje 2:")
for pasaje in consultar_pasajes(pasajes, 2, "VIGENTE"):
    print(pasaje)

print("\nViaje sin pasajes:")
print(consultar_pasajes(pasajes, 3, "VIGENTE"))

print("\nLista vacía:")
print(consultar_pasajes([], 1, "VIGENTE"))

print("\nPRUEBAS DE RECAUDACION:")

print(calcular_recaudacion(pasajes, 1))
print(calcular_recaudacion(pasajes, 2))
print(calcular_recaudacion(pasajes, 3))
print(calcular_recaudacion([], 1))

clientes = [
    {"id_cliente": 1, "nombres": "Juan",
     "apellido_paterno": "Perez", "apellido_materno": "Gonzalez"},

    {"id_cliente": 2, "nombres": "Ana",
     "apellido_paterno": "Contreras", "apellido_materno": "Silva"},

    {"id_cliente": 3, "nombres": "Pedro",
     "apellido_paterno": "Gonzalez", "apellido_materno": "Soto"}
]

ciudades = [
    {"id_ciudad": 1, "nombre": "Concepción", "posicion": 0},
    {"id_ciudad": 2, "nombre": "Chillán", "posicion": 1},
    {"id_ciudad": 3, "nombre": "Linares", "posicion": 2},
    {"id_ciudad": 4, "nombre": "Talca", "posicion": 3},
    {"id_ciudad": 5, "nombre": "Rancagua", "posicion": 4},
    {"id_ciudad": 6, "nombre": "Santiago", "posicion": 5}
]

pasajes_nomina = [
    {"id_pasaje": 1, "id_viaje": 1, "id_cliente": 1,
     "id_origen": 1, "id_destino": 4, "asiento": 5,
     "estado": "VIGENTE"},

    {"id_pasaje": 2, "id_viaje": 1, "id_cliente": 2,
     "id_origen": 2, "id_destino": 6, "asiento": 8,
     "estado": "VIGENTE"},

    {"id_pasaje": 3, "id_viaje": 1, "id_cliente": 3,
     "id_origen": 4, "id_destino": 6, "asiento": 5,
     "estado": "VIGENTE"},

    {"id_pasaje": 4, "id_viaje": 1, "id_cliente": 2,
     "id_origen": 1, "id_destino": 6, "asiento": 10,
     "estado": "ANULADO"}
]

print("\nPRUEBAS DE GENERACION DE NOMINA:")

nomina = generar_nomina(pasajes_nomina, clientes, ciudades, 1)

for pasajero in nomina:
    print(pasajero)

print("\nViaje sin pasajeros:")
print(generar_nomina(pasajes_nomina, clientes, ciudades, 3))

print("\nLista de pasajes vacia:")
print(generar_nomina([], clientes, ciudades, 1))

print("\nPRUEBAS DE ORDENAMIENTO DE NOMINA:")

print("\nOrdenamiento por apellido paterno:")
for pasajero in ordenar_nomina(nomina, "apellido_paterno"):
    print(pasajero)

print("\nOrdenamiento por nombres:")
for pasajero in ordenar_nomina(nomina, "nombres"):
    print(pasajero)

print("\nOrdenamiento por asiento:")
for pasajero in ordenar_nomina(nomina, "asiento"):
    print(pasajero)

print("\nNomina original:")
for pasajero in nomina:
    print(pasajero)

print("\nCriterio invalido:")
try:
    ordenar_nomina(nomina, "edad")
except ValueError as error:
    print(error)

    print("\nPRUEBAS DE ASIENTOS DISPONIBLES:")

print("\nConcepcion a Santiago:")
print(asientos_disponibles(pasajes_nomina, ciudades, 1, 10, 1, 6))

print("\nConcepcion a Chillan:")
print(asientos_disponibles(pasajes_nomina, ciudades, 1, 10, 1, 2))

print("\nTalca a Santiago:")
print(asientos_disponibles(pasajes_nomina, ciudades, 1, 10, 4, 6))

print("\nViaje sin pasajes:")
print(asientos_disponibles(pasajes_nomina, ciudades, 2, 10, 6, 1))

print("\nLista de pasajes vacia:")
print(asientos_disponibles([], ciudades, 1, 10, 1, 6))

print("\nPRUEBAS DE ASIENTOS OCUPADOS:")

print("\nConcepcion a Santiago:")
print(asientos_ocupados(pasajes_nomina, ciudades, 1, 10, 1, 6))

print("\nConcepcion a Chillan:")
print(asientos_ocupados(pasajes_nomina, ciudades, 1, 10, 1, 2))

print("\nTalca a Santiago:")
print(asientos_ocupados(pasajes_nomina, ciudades, 1, 10, 4, 6))

print("\nViaje sin pasajes:")
print(asientos_ocupados(pasajes_nomina, ciudades, 2, 10, 6, 1))

print("\nLista de pasajes vacia:")
print(asientos_ocupados([], ciudades, 1, 10, 1, 6))