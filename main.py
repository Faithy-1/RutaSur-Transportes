from os import system
from colorama import Fore, Style, init
from archivos import cargar_csv, guardar_csv
from clientes import (
    Datos_clientes,
    buscar_cliente,
    crear_cliente,
    listar_clientes_orden,
)
from buses import (
    Datos_buses,
    ESTADOS_VALIDOS,
    buscar_bus,
    crear_bus,
    listar_buses_orden,
)

RUTA_BUSES: str = "Datos/buses.csv"
buses: list[dict] = cargar_csv(RUTA_BUSES)
for b in buses:
    try:
        b["id_bus"] = int(b["id_bus"])
        b["capacidad"] = int(b["capacidad"])
    except (KeyError, ValueError):
        pass

init(autoreset=True)

system("cls")

RUTA_CLIENTES: str = "Datos/clientes.csv"
clientes: list[dict] = cargar_csv(RUTA_CLIENTES)
for c in clientes:
    try:
        c["id_cliente"] = int(c["id_cliente"])
    except (KeyError, ValueError):
        pass

while True:
    print("""
        MENU PRINCIPAL:
        
        1.- GESTIÓN DE CLIENTES.
        2.- GESTIÓN DE BUSES.
        3.- CONSULTAR INFORMACIONES DE CIUDADES.
        4.- PROGRAMAR O CONSULTAR VIAJES
        5.- VENTA DE PASAJES.
        6.- CONSULTAS Y REPORTES.
        7.- SALIR.
        """)
    op = input("Ingrese una opción: ")

    if op == "1":
        while True:
            print("""
                MENU -> GESTIÓN DE CLIENTES:
                
                1.- REGISTRAR CLIENTE.
                2.- LISTAR CLIENTES.
                3.- BUSCAR CLIENTE.
                4.- VOLVER AL MENU PRINCIPAL
                """)
            op2 = input("Ingrese una opción: ")
            if op2 == "1":
                print("INGRESAR LOS SIGUIENTES DATOS: ")
                try:
                    rut = input("Ingrese Rut: ")
                    nombres = input("Ingrese sus nombres: ")
                    apellidop = input("Ingrese apellido paterno: ")
                    apellidom = input("Ingrese apellido materno: ")
                    contacto = input("Ingrese numero telefonico: ")

                    nuevo = crear_cliente(clientes, rut, nombres, apellidop, apellidom, contacto)
                    guardar_csv(RUTA_CLIENTES, Datos_clientes, clientes)
                    print(
                        Fore.GREEN
                        + f"Cliente registrado con éxito (ID: {nuevo['id_cliente']})"
                    )
                    print(nuevo)
                except ValueError as error:
                    print(Fore.RED + f"Error: {error}")
                except OSError as error:
                    print(Fore.RED + f"Error al guardar en CSV: {error}")

            elif op2 == "2":
                lista = listar_clientes_orden(clientes)
                if not lista:
                    print(Fore.YELLOW + "No hay clientes registros")
                else:
                    print("\n   LISTADO DE CLIENTES    ")
                    for c in lista:
                        print(
                            f"|ID CLIENTE: {c['id_cliente']}|RUT: {c['rut']}|"
                            f"|NOMBRE COMPLETO: {c['nombres']} {c['apellido_paterno']} {c['apellido_materno']}|"
                            f"|CONTACTO: {c['contacto']}|"
                        )
            elif op2 == "3":
                print("1.- Buscar por RUT")
                print("2.- Buscar por ID")
                tipo_b = input("Ingrese criterio: ").strip()
                try:
                    if tipo_b == "1":
                        rut_b = input("Ingrese Rut a buscar: ")
                        encontrado = buscar_cliente(clientes, "rut", rut_b)
                        print(Fore.GREEN + "Cliente encontrado: ")
                        print(encontrado)
                    elif tipo_b == "2":
                        id_b = int(input("Ingrese ID a buscar: ").strip())
                        encontrado = buscar_cliente(clientes, "id_cliente", id_b)
                        print(Fore.GREEN + "Cliente encontrado: ")
                        print(encontrado)
                    else:
                        print(Fore.RED + "Opción de busqueda invalida")
                except ValueError as error:
                    print(Fore.YELLOW + f"Aviso: {error}")
            elif op2 == "4":
                print("Volviendo al menu principal...")
                break
            else:
                print("¡Opción invalida!, ingrese una que esté dentro del menu.")

    elif op == "2":
        while True:
            print(
                Fore.CYAN
                + Style.BRIGHT
                + """
                    MENU -> GESTIÓN DE BUSES:

                    1.- REGISTRAR BUS.
                    2.- LISTAR BUSES.
                    3.- BUSCAR BUS.
                    4.- VOLVER AL MENU PRINCIPAL.
                    """
            )
            op2: str = input("Ingrese una opción: ").strip()
            if op2 == "1":
                print("INGRESAR LOS SIGUIENTES DATOS DEL BUS:")
                try:
                    patente: str = input("Ingrese patente (ej: ABCD12 o AB1234): ")
                    capacidad: int = int(input("Ingrese capacidad de asientos: ").strip())
                    print(f"Estados disponibles: {', '.join(ESTADOS_VALIDOS)}")
                    estado: str = input("Ingrese estado (Enter para 'Disponible'): ").strip()
                    if not estado:
                        estado = "Disponible"

                    nuevo_bus: dict = crear_bus(buses, patente, capacidad, estado)
                    guardar_csv(RUTA_BUSES, Datos_buses, buses)
                    print(
                        Fore.GREEN
                        + f"Bus registrado con éxito (ID: {nuevo_bus['id_bus']})"
                    )
                    print(nuevo_bus)
                except ValueError as error:
                    print(Fore.RED + f"Error: {error}")
                except OSError as error:
                    print(Fore.RED + f"Error al guardar en CSV: {error}")

            elif op2 == "2":
                lista_buses: list[dict] = listar_buses_orden(buses)
                if not lista_buses:
                    print(Fore.YELLOW + "No hay buses registrados.")
                else:
                    print(Fore.CYAN + Style.BRIGHT + "\n   LISTADO DE BUSES   ")
                    for b in lista_buses:
                        print(
                            f"| ID BUS: {b['id_bus']} | PATENTE: {b['patente']} "
                            f"| CAPACIDAD: {b['capacidad']} | ESTADO: {b['estado']} |"
                        )

            elif op2 == "3":
                print("1.- Buscar por Patente")
                print("2.- Buscar por ID")
                tipo_b: str = input("Ingrese criterio: ").strip()
                try:
                    if tipo_b == "1":
                        pat_b: str = input("Ingrese patente a buscar: ")
                        encontrado: dict = buscar_bus(buses, "patente", pat_b)
                        print(Fore.GREEN + "Bus encontrado:")
                        print(encontrado)
                    elif tipo_b == "2":
                        id_b: int = int(input("Ingrese ID a buscar: ").strip())
                        encontrado = buscar_bus(buses, "id_bus", id_b)
                        print(Fore.GREEN + "Bus encontrado:")
                        print(encontrado)
                    else:
                        print(Fore.RED + "Opción de búsqueda inválida.")
                except ValueError as error:
                    print(Fore.YELLOW + f"Aviso: {error}")

            elif op2 == "4":
                print("Volviendo al menú principal...")
                break
            else:
                print(Fore.RED + "¡Opción inválida!, ingrese una que esté dentro del menú.")

    elif op == "3":
        print("""
            POSISICIÓN DE CIUDADES:
            
            0.- CONCEPCIÓN
            1.- CHILLÁN
            2.- LINARES
            3.- TALCA
            4.- RANCAGUA
            5.- SANTIAGO
            """)
    elif op == "4":
        while True:
            print("""
                MENU -> PROGRAMAR O CONSULTAR VIAJE:
                                    
                1.- PROGRAMAR VIAJE.
                2.- CONSULTAR VIAJE.
                3.- LISTAR VIAJES.
                4.- VOLVER A MENU PRINCIPAL.
                """)
            op2 = input("Ingrese una opción: ")
            if op2 == "1":
                pass
            elif op2 == "2":
                pass
            elif op2 == "3":
                pass
            elif op2 == "4":
                print("Volviendo al menu principal...")
                break
            else:
                print("¡Opción invalida!, ingrese una que esté dentro del menu.")
    elif op == "5":
        while True:
            print("""
                MENU -> VENTA DE PASAJES:
                1.- VENDER PASAJE.
                2.- BUSCAR PASAJE.
                3.- ANULAR PASAJE
                4.- VOLVER A MENU PRINCIPAL
                """)
            op2 = input("Ingrese una opción: ")
            if op2 == "1":
                pass
            elif op2 == "2":
                pass
            elif op2 == "3":
                pass
            elif op2 == "4":
                break
            else:
                print("¡Opción invalida!, ingrese una que esté dentro del menu.")
    elif op == "6":
        while True:
            print("""
                MENU -> CONSULTAS Y REPORTES:
                1.- Consultar pasajes vigentes.
                2.- Consultar pasajes anulados.
                3.- Calcular total de ventas.
                4.- Generar Lista de pasajeros.
                5.- Volver a menu principal.
                """)
            op2 = input("Ingrese Opción: ")
            if op2 == "1":
                pass
            elif op2 == "2":
                pass
            elif op2 == "3":
                pass
            elif op2 == "4":
                pass
            elif op2 == "5":
                break
            else:
                print("¡Opción invalida!, ingrese una que esté dentro del menu.")
    elif op == "7":
        print("Hasta luego...")
        break
    else:
        print("¡Opción invalida!, ingrese una que esté dentro del menu.")