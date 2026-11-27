
from algoritmos import bubble_sort

pasajeros = [
    {"asiento": 12, "apellido_paterno": "Perez",
     "apellido_materno": "Soto", "nombres": "Juan"},

    {"asiento": 5, "apellido_paterno": "Perez",
     "apellido_materno": "Gonzalez", "nombres": "Pedro"},

    {"asiento": 8, "apellido_paterno": "Perez",
     "apellido_materno": "Gonzalez", "nombres": "Ana"},

    {"asiento": 3, "apellido_paterno": "Contreras",
     "apellido_materno": "Silva", "nombres": "Luis"}
]

ordenados = bubble_sort(pasajeros, "asiento")
ordenados = bubble_sort(ordenados, "nombres")
ordenados = bubble_sort(ordenados, "apellido_materno")
ordenados = bubble_sort(ordenados, "apellido_paterno")

print("\nPRUEBA DE DESEMPATES:")

for pasajero in ordenados:
    print(pasajero)

print("\nLISTA ORIGINAL:")

for pasajero in pasajeros:
    print(pasajero)