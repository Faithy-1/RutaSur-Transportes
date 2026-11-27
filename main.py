
from colorama import Fore, Style, init
from archivos import cargar_csv, guardar_csv
from clientes import Datos_clientes, crear_cliente, buscar_cliente, listar_clientes_orden
from buses import Datos_buses, ESTADOS_VALIDOS, crear_bus, buscar_bus, listar_buses_orden
from ciudades import buscar_ciudad, obtener_posicion, listar_ciudades
from viajes import registrar_viaje, buscar_viaje, listar_viajes
from pasajes import registrar_pasaje, buscar_pasaje, anular_pasaje, validar_tramo
from reportes import consultar_pasajes, calcular_recaudacion, generar_nomina
from reportes import ordenar_nomina, asientos_disponibles, asientos_ocupados

init(autoreset=True)

RUTA_CLIENTES = "Datos/clientes.csv"
RUTA_BUSES = "Datos/buses.csv"
RUTA_CIUDADES = "Datos/ciudades.csv"
RUTA_VIAJES = "Datos/viajes.csv"
RUTA_PASAJES = "Datos/pasajes.csv"

Datos_ciudades = ["id_ciudad", "nombre", "posicion"]

Datos_viajes = [
    "id_viaje", "id_bus", "fecha", "hora",
    "id_origen", "id_destino", "tarifa_base"
]

Datos_pasajes = [
    "id_pasaje", "id_viaje", "id_cliente",
    "id_origen", "id_destino", "asiento",
    "valor", "estado"
]


# FUNCIONES GENERALES

def mostrar_titulo(titulo: str) -> None:
    print(Fore.CYAN + "\n" + titulo + Style.RESET_ALL)


def mostrar_registros(datos: list) -> None:
    if not datos:
        print(Fore.YELLOW + "No hay registros")
    else:
        for registro in datos:
            print(registro)


def guardar_registro(ruta: str, encabezados: list, datos: list) -> None:
    # Si no se puede guardar un registro recién agregado,
    # quitarlo de la lista.
    try:
        guardar_csv(ruta, encabezados, datos)

    except (OSError, ValueError) as error:
        datos.pop()
        raise ValueError(str(error))


def cargar_ciudades() -> list:

    ciudades = cargar_csv(RUTA_CIUDADES)

    if not ciudades:

        ciudades = [
            {"id_ciudad": 1, "nombre": "Concepción", "posicion": 0},
            {"id_ciudad": 2, "nombre": "Chillán", "posicion": 1},
            {"id_ciudad": 3, "nombre": "Linares", "posicion": 2},
            {"id_ciudad": 4, "nombre": "Talca", "posicion": 3},
            {"id_ciudad": 5, "nombre": "Rancagua", "posicion": 4},
            {"id_ciudad": 6, "nombre": "Santiago", "posicion": 5}
        ]

        guardar_csv(RUTA_CIUDADES, Datos_ciudades, ciudades)

    return ciudades


# MENU DE CLIENTES

def menu_clientes(clientes: list) -> None:

    while True:

        mostrar_titulo("MENU -> GESTIÓN DE CLIENTES:")

        print("""
            1.- REGISTRAR CLIENTE.
            2.- LISTAR CLIENTES.
            3.- BUSCAR CLIENTE.
            4.- VOLVER AL MENU PRINCIPAL.
        """)

        op = input("Ingrese una opción: ").strip()

        try:

            if op == "1":

                rut = input("Ingrese RUT: ")
                nombres = input("Ingrese nombres: ")
                apellidop = input("Ingrese apellido paterno: ")
                apellidom = input("Ingrese apellido materno: ")
                contacto = input("Ingrese contacto: ")

                # crear_cliente ya agrega el registro a clientes.
                nuevo = crear_cliente(
                    clientes, rut, nombres,
                    apellidop, apellidom, contacto
                )

                guardar_registro(
                    RUTA_CLIENTES, Datos_clientes, clientes
                )

                print(Fore.GREEN + f"Cliente registrado con éxito (ID: {nuevo['id_cliente']})")

            elif op == "2":

                mostrar_titulo("LISTADO DE CLIENTES")

                lista = listar_clientes_orden(clientes)

                if not lista:
                    print(Fore.YELLOW + "No hay clientes registrados")

                else:
                    for c in lista:

                        print(
                            f"| ID CLIENTE: {c['id_cliente']} | "
                            f"RUT: {c['rut']} | "
                            f"NOMBRE COMPLETO: {c['nombres']} "
                            f"{c['apellido_paterno']} "
                            f"{c['apellido_materno']} | "
                            f"CONTACTO: {c['contacto']} |"
                        )

            elif op == "3":

                print("1.- Buscar por RUT")
                print("2.- Buscar por ID")

                tipo = input("Ingrese criterio: ")

                if tipo == "1":

                    rut = input("RUT: ")
                    encontrado = buscar_cliente(clientes, "rut", rut)

                elif tipo == "2":

                    id_cliente = int(input("ID: "))

                    encontrado = buscar_cliente(
                        clientes, "id_cliente", id_cliente
                    )

                else:
                    raise ValueError("Criterio de búsqueda incorrecto")

                print(Fore.GREEN + "Cliente encontrado:")
                print(encontrado)

            elif op == "4":
                break

            else:
                print(Fore.YELLOW + "Opción inválida")

        except (ValueError, OSError) as error:
            print(Fore.RED + f"Error: {error}")


# MENU DE BUSES

def menu_buses(buses: list) -> None:

    while True:

        mostrar_titulo("MENU -> GESTIÓN DE BUSES:")

        print("""
            1.- REGISTRAR BUS.
            2.- LISTAR BUSES.
            3.- BUSCAR BUS.
            4.- VOLVER AL MENU PRINCIPAL.
        """)

        op = input("Ingrese una opción: ").strip()

        try:

            if op == "1":

                patente = input("Ingrese patente (ej: BCDF12 o AB1234): ")

                capacidad = int(input("Ingrese capacidad de asientos: "))

                print("Estados disponibles:")

                for estado_valido in ESTADOS_VALIDOS:
                    print(estado_valido)

                estado = input("Ingrese estado (Enter para 'Disponible'): ").strip()

                if not estado:
                    estado = "Disponible"

                # crear_bus ya agrega el registro a buses.
                nuevo_bus = crear_bus(
                    buses, patente, capacidad, estado
                )

                guardar_registro(RUTA_BUSES, Datos_buses, buses)

                print(Fore.GREEN + f"Bus registrado con éxito (ID: {nuevo_bus['id_bus']})")
                print(nuevo_bus)

            elif op == "2":

                mostrar_titulo("LISTADO DE BUSES")

                lista_buses = listar_buses_orden(buses)

                if not lista_buses:

                    print(Fore.YELLOW + "No hay buses registrados.")

                else:

                    for b in lista_buses:

                        print(
                            f"| ID BUS: {b['id_bus']} | "
                            f"PATENTE: {b['patente']} | "
                            f"CAPACIDAD: {b['capacidad']} | "
                            f"ESTADO: {b['estado']} |"
                        )

            elif op == "3":

                print("1.- Buscar por Patente")
                print("2.- Buscar por ID")

                tipo = input("Ingrese criterio: ").strip()

                if tipo == "1":

                    patente = input("Ingrese patente a buscar: ")

                    encontrado = buscar_bus(
                        buses, "patente", patente
                    )

                elif tipo == "2":

                    id_bus = int(input("Ingrese ID a buscar: "))

                    encontrado = buscar_bus(
                        buses, "id_bus", id_bus
                    )

                else:
                    raise ValueError("Opción de búsqueda inválida")

                print(Fore.GREEN + "Bus encontrado:")
                print(encontrado)

            elif op == "4":
                break

            else:
                print(Fore.YELLOW + "Opción inválida")

        except (ValueError, OSError) as error:
            print(Fore.RED + f"Error: {error}")


# MENU DE CIUDADES

def menu_ciudades(ciudades: list) -> None:

    mostrar_titulo("POSICIONES DE CIUDADES:")

    for ciudad in listar_ciudades(ciudades):

        print(
            f"ID: {ciudad['id_ciudad']} | "
            f"{ciudad['nombre']} | "
            f"Posición: {ciudad['posicion']}"
        )


# MENU DE VIAJES

def menu_viajes(viajes: list, buses: list, ciudades: list) -> None:

    while True:

        mostrar_titulo("MENU -> PROGRAMAR O CONSULTAR VIAJE:")

        print("""
            1.- PROGRAMAR VIAJE.
            2.- CONSULTAR VIAJE.
            3.- LISTAR VIAJES.
            4.- VOLVER AL MENU PRINCIPAL.
        """)

        op = input("Ingrese una opción: ").strip()

        try:

            if op == "1":

                if not buses:
                    raise ValueError("Primero debe registrar un bus")

                mostrar_titulo("BUSES")
                mostrar_registros(buses)

                menu_ciudades(ciudades)

                viaje = {
                    "id_viaje": int(input("ID del viaje: ")),
                    "id_bus": int(input("ID del bus: ")),
                    "fecha": input("Fecha (AAAA-MM-DD): "),
                    "hora": input("Hora (HH:MM): "),
                    "id_origen": int(input("ID origen: ")),
                    "id_destino": int(input("ID destino: ")),
                    "tarifa_base": int(input("Tarifa base (referencia 10000): "))
                }

                buscar_ciudad(ciudades, viaje["id_origen"])
                buscar_ciudad(ciudades, viaje["id_destino"])

                nuevo = registrar_viaje(viajes, buses, viaje)

                viajes.append(nuevo)

                guardar_registro(
                    RUTA_VIAJES, Datos_viajes, viajes
                )

                print(Fore.GREEN + "Viaje programado correctamente")

            elif op == "2":

                id_viaje = int(input("ID del viaje: "))

                print(buscar_viaje(viajes, id_viaje))

            elif op == "3":

                mostrar_titulo("LISTADO DE VIAJES")

                mostrar_registros(listar_viajes(viajes))

            elif op == "4":
                break

            else:
                print(Fore.YELLOW + "Opción inválida")

        except (ValueError, OSError) as error:
            print(Fore.RED + f"Error: {error}")


# MENU DE PASAJES

def menu_pasajes(pasajes: list, clientes: list, viajes: list,
                 buses: list, ciudades: list) -> None:

    while True:

        mostrar_titulo("MENU -> VENTA DE PASAJES:")

        print("""
            1.- VENDER PASAJE.
            2.- BUSCAR PASAJE.
            3.- ANULAR PASAJE.
            4.- VOLVER AL MENU PRINCIPAL.
        """)

        op = input("Ingrese una opción: ").strip()

        try:

            if op == "1":

                if not clientes or not viajes:

                    raise ValueError(
                        "Primero debe registrar clientes y viajes"
                    )

                mostrar_titulo("CLIENTES")
                mostrar_registros(clientes)

                mostrar_titulo("VIAJES")
                mostrar_registros(viajes)

                menu_ciudades(ciudades)

                pasaje = {
                    "id_pasaje": int(input("ID del pasaje: ")),
                    "id_cliente": int(input("ID del cliente: ")),
                    "id_viaje": int(input("ID del viaje: ")),
                    "id_origen": int(input("ID origen: ")),
                    "id_destino": int(input("ID destino: ")),
                    "asiento": int(input("Número de asiento: "))
                }

                nuevo = registrar_pasaje(pasajes, clientes, viajes,buses, ciudades, pasaje)

                pasajes.append(nuevo)

                guardar_registro(RUTA_PASAJES, Datos_pasajes, pasajes)
                print(Fore.GREEN + "Pasaje vendido correctamente")
                print(Fore.GREEN + f"Valor: ${nuevo['valor']}")
            elif op == "2":
                id_pasaje = int(input("ID del pasaje: "))
                print(buscar_pasaje(pasajes, id_pasaje))

            elif op == "3":
                id_pasaje = int(input("ID del pasaje: "))
                pasaje = buscar_pasaje(pasajes, id_pasaje)
                estado_anterior = pasaje["estado"]
                anular_pasaje(pasajes, id_pasaje)
                try:
                    guardar_csv(RUTA_PASAJES, Datos_pasajes, pasajes)

                except (ValueError, OSError) as error:
                    pasaje["estado"] = estado_anterior
                    raise ValueError(str(error))
                print(Fore.GREEN + "Pasaje anulado correctamente")
            elif op == "4":
                break
            else:
                print(Fore.YELLOW + "Opción inválida")

        except (ValueError, OSError) as error:
            print(Fore.RED + f"Error: {error}")

# MENU DE REPORTES
def menu_reportes(pasajes: list, clientes: list, viajes: list,buses: list, ciudades: list) -> None:

    while True:

        mostrar_titulo("MENU -> CONSULTAS Y REPORTES:")

        print("""
            1.- Consultar pasajes vigentes.
            2.- Consultar pasajes anulados.
            3.- Calcular total de ventas.
            4.- Generar nómina de pasajeros.
            5.- Consultar ocupación y disponibilidad por tramo.
            6.- Volver al menu principal.
        """)

        op = input("Ingrese una opción: ").strip()

        try:

            if op == "6":
                break

            if op not in ["1", "2", "3", "4", "5"]:
                print(Fore.YELLOW + "Opción inválida")
                continue

            if not viajes:
                raise ValueError("No hay viajes registrados")
            
            mostrar_titulo("VIAJES")
            mostrar_registros(viajes)
            id_viaje = int(input("ID del viaje: "))
            viaje = buscar_viaje(viajes, id_viaje)

            # Pasajes vigentes
            if op == "1":
                mostrar_titulo("PASAJES VIGENTES")
                resultado = consultar_pasajes(pasajes, id_viaje, "VIGENTE")
                mostrar_registros(resultado)

            # Pasajes anulados
            elif op == "2":

                mostrar_titulo("PASAJES ANULADOS")

                resultado = consultar_pasajes(pasajes, id_viaje, "ANULADO")
                mostrar_registros(resultado)

            # Recaudación
            elif op == "3":
                mostrar_titulo("RECAUDACIÓN VIGENTE")
                total = calcular_recaudacion(pasajes, id_viaje)
                print(f"Total: ${total}")

            # Nómina de pasajeros
            elif op == "4":
                nomina = generar_nomina(pasajes, clientes, ciudades, id_viaje)
                print("1.- Ordenar por apellido paterno")
                print("2.- Ordenar por nombres")
                print("3.- Ordenar por asiento")
                orden = input("Seleccione criterio: ")

                if orden == "1":
                    criterio = "apellido_paterno"
                elif orden == "2":
                    criterio = "nombres"
                elif orden == "3":
                    criterio = "asiento"
                else:
                    raise ValueError("Criterio de ordenamiento incorrecto")
                nomina = ordenar_nomina(nomina, criterio)
                mostrar_titulo("NÓMINA DE PASAJEROS")
                if not nomina:
                    print(Fore.YELLOW + "No hay pasajeros")

                else:
                    print(
                        Fore.CYAN +
                        "Asiento | Apellido paterno | Apellido materno | "
                        "Nombres | Embarque | Destino"
                    )

                    for pasajero in nomina:
                        print(
                            f"{pasajero['asiento']} | "
                            f"{pasajero['apellido_paterno']} | "
                            f"{pasajero['apellido_materno']} | "
                            f"{pasajero['nombres']} | "
                            f"{pasajero['embarque']} | "
                            f"{pasajero['destino']}"
                        )
            # Disponibilidad y ocupación de asientos
            elif op == "5":
                menu_ciudades(ciudades)

                id_origen = int(input("ID origen: "))
                id_destino = int(input("ID destino: "))

                origen = obtener_posicion(ciudades, id_origen)

                destino = obtener_posicion(ciudades, id_destino)

                inicio = obtener_posicion(ciudades, viaje["id_origen"])

                fin = obtener_posicion(ciudades, viaje["id_destino"])

                if validar_tramo(origen, destino, inicio, fin) == False:
                    raise ValueError("El tramo solicitado no es válido")
                
                bus = buscar_bus(buses, "id_bus", viaje["id_bus"])
                capacidad = bus["capacidad"]
                disponibles = asientos_disponibles(pasajes, ciudades, id_viaje,capacidad, id_origen, id_destino)
                ocupados = asientos_ocupados(pasajes, ciudades, id_viaje,capacidad, id_origen, id_destino)
                mostrar_titulo("OCUPACIÓN Y DISPONIBILIDAD")
                print(Fore.GREEN + f"Asientos disponibles ({len(disponibles)}):")
                print(disponibles)
                print(Fore.RED + f"Asientos ocupados ({len(ocupados)}):")
                print(ocupados)
        except (ValueError, OSError) as error:
            print(Fore.RED + f"Error: {error}")

# MENU PRINCIPAL
def main() -> None:
    # Cargar los datos de los archivos CSV.
    try:
        clientes = cargar_csv(RUTA_CLIENTES)
        buses = cargar_csv(RUTA_BUSES)
        ciudades = cargar_ciudades()
        viajes = cargar_csv(RUTA_VIAJES)
        pasajes = cargar_csv(RUTA_PASAJES)
    except (ValueError, OSError) as error:
        print(Fore.RED + f"Error al cargar archivos: {error}")
        return
    while True:
        mostrar_titulo("RUTASUR TRANSPORTES - MENU PRINCIPAL:")
        print("""
            1.- GESTIÓN DE CLIENTES.
            2.- GESTIÓN DE BUSES.
            3.- CONSULTAR INFORMACIONES DE CIUDADES.
            4.- PROGRAMAR O CONSULTAR VIAJES.
            5.- VENTA DE PASAJES.
            6.- CONSULTAS Y REPORTES.
            7.- SALIR.
        """)

        op = input("Ingrese una opción: ").strip()
        if op == "1":
            menu_clientes(clientes)
        elif op == "2":
            menu_buses(buses)
        elif op == "3":
            menu_ciudades(ciudades)
        elif op == "4":
            menu_viajes(viajes, buses, ciudades)
        elif op == "5":
            menu_pasajes(pasajes, clientes, viajes, buses, ciudades)
        elif op == "6":
            menu_reportes(pasajes, clientes, viajes, buses, ciudades)
        elif op == "7":
            print(Fore.GREEN + "Hasta luego...")
            break
        else:
            print(Fore.YELLOW + "Opción inválida")
main()
