
from algoritmos import busqueda_secuencial


Datos_clientes: list[str] = [
    "id_cliente",
    "rut",
    "nombres",
    "apellido_paterno",
    "apellido_materno",
    "contacto"
]


def normalizar_rut(rut: str) -> str:

    rut_limpio = rut.strip().upper()
    rut_limpio = rut_limpio.replace(".", "")
    rut_limpio = rut_limpio.replace("-", "")

    return rut_limpio


def crear_id_cliente(clientes: list[dict]) -> int:

    m_id = 0

    for cliente in clientes:

        id_actual = cliente["id_cliente"]

        if id_actual > m_id:
            m_id = id_actual

    return m_id + 1


def existe_rut(clientes: list[dict], rut: str) -> bool:

    rut_limpio = normalizar_rut(rut)

    for cliente in clientes:

        if normalizar_rut(cliente["rut"]) == rut_limpio:
            return True

    return False


def crear_cliente(clientes: list[dict], rut: str, nombres: str,
                  apellido_paterno: str, apellido_materno: str,
                  contacto: str) -> dict:

    rut_limpio = normalizar_rut(rut)
    nombres_limpios = nombres.strip()
    ap_limpio = apellido_paterno.strip()
    am_limpio = apellido_materno.strip()
    contacto_limpio = contacto.strip()

    if not rut_limpio or not nombres_limpios or not ap_limpio or not am_limpio or not contacto_limpio:
        raise ValueError("Todos los campos del cliente son obligatorios")

    if not validar_rut(rut_limpio):
        raise ValueError("El RUT no es válido")

    if existe_rut(clientes, rut_limpio):
        raise ValueError("Ya existe un cliente registrado con ese RUT")

    nuevo_id = crear_id_cliente(clientes)

    nuevo_cliente = {
        "id_cliente": nuevo_id,
        "rut": rut_limpio[:-1] + "-" + rut_limpio[-1],
        "nombres": nombres_limpios,
        "apellido_paterno": ap_limpio,
        "apellido_materno": am_limpio,
        "contacto": contacto_limpio
    }

    clientes.append(nuevo_cliente)

    return nuevo_cliente


def buscar_cliente(clientes: list[dict], criterio: str,
                   valor: int | str) -> dict:

    if criterio == "rut":

        valor_buscado = normalizar_rut(str(valor))

        for cliente in clientes:

            if normalizar_rut(cliente["rut"]) == valor_buscado:
                return cliente

        raise ValueError("No se encontró ningún cliente con ese RUT")

    elif criterio == "id_cliente":

        return busqueda_secuencial(clientes, criterio, valor)

    else:
        raise ValueError("Criterio de búsqueda incorrecto")


def listar_clientes_orden(clientes: list[dict]) -> list[dict]:

    return list(clientes)


def calculardv_rut(cuerpo: str) -> str:

    suma = 0
    multiplicador = 2

    for digito in reversed(cuerpo):

        suma += int(digito) * multiplicador

        if multiplicador == 7:
            multiplicador = 2
        else:
            multiplicador += 1

    resto = suma % 11
    dv_num = 11 - resto

    if dv_num == 11:
        return "0"

    if dv_num == 10:
        return "K"

    return str(dv_num)


def validar_rut(rut: str) -> bool:

    limpio = normalizar_rut(rut)

    if len(limpio) < 2:
        return False

    cuerpo = limpio[:-1]
    dv_ingresado = limpio[-1]

    if not cuerpo.isdigit():
        return False

    if dv_ingresado not in "0123456789K":
        return False

    return calculardv_rut(cuerpo) == dv_ingresado
