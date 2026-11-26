from algoritmos import busqueda_secuencial

buses = [
    {"id_bus": 1, "patente": "ABCD12", "capacidad": 40},
    {"id_bus": 2, "patente": "EFGH34", "capacidad": 45},
    {"id_bus": 3, "patente": "IJKL56", "capacidad": 50}
]

try:
    resultado = busqueda_secuencial(buses, "id_bus", 2)
    print(resultado)

    resultado = busqueda_secuencial(buses, "patente", "IJKL56")
    print(resultado)

    resultado = busqueda_secuencial(buses, "id_bus", 10)
    print(resultado)

except ValueError as error:
    print(error)