from algoritmos import busqueda_secuencial

Datos_clientes: list[str] = [
    "id_cliente",
    "rut",
    "nombres",
    "apellido_paterno",
    "apellido_materno",
    "contacto"
]

def crear_id_cliente(clientes: list[dict])-> int:
    m_id: int = 0
    
    for cliente in clientes:
        try:
            id_actual: int = int (cliente["id_cliente"])
            if id_actual > m_id:
                m_id = id_actual
        except (KeyError,ValueError):
            continue
    return m_id +1

def existe_rut(clientes: list[dict], rut : str)->bool:
    rut_arreglo: str = rut.strip().upper()
    for cliente in clientes:
        if cliente.get("rut","").strip().upper() == rut_arreglo:
            return True
    return False

def crear_cliente(clientes: list[dict],rut:str,nombres: str,apellido_paterno:str,apellido_materno: str,contacto: str,)->dict:
    rut_limpio:str = rut.strip().upper()
    nombres_limpios: str = nombres.strip()
    ap_limpio: str = apellido_paterno.strip()
    am_limpio: str = apellido_materno.strip()
    contacto_limpio: str = contacto.strip()
    
    if(not rut_limpio or not nombres_limpios or not ap_limpio or not am_limpio or not contacto_limpio):
        raise ValueError("Todos los campos del cliente son obligatorios")
    if existe_rut(clientes, rut_limpio):
        raise ValueError(f"Ya exite un cliente registrado con un RUT {rut_limpio}")
    if not validar_rut(rut_limpio):
        raise ValueError(f"El RUT {rut_limpio} no es valido")
    nuevo_id: int = crear_id_cliente(clientes)
    nuevo_cliente: dict = {
        "id_cliente": nuevo_id,
        "rut": rut_limpio,
        "nombres": nombres_limpios,
        "apellido_paterno": ap_limpio,
        "apellido_materno": am_limpio,
        "contacto": contacto_limpio,
    }
    clientes.append(nuevo_cliente)
    return nuevo_cliente

def buscar_cliente(clientes: list[dict], criterio: str,valor:int | str)->dict:
    valor_buscado: int | str = valor.strip().upper() if isinstance(valor, str) else valor
    if criterio== "rut" and isinstance(valor_buscado,str):
        for cliente in clientes:
            if str(cliente.get("rut","")).strip().upper() == valor_buscado:
                return cliente
        raise ValueError(f"No se encontro ningun cliente con rut = {valor_buscado}")
    return busqueda_secuencial(clientes,criterio,valor_buscado)

def listar_clientes_orden(clientes: list[dict])-> list[dict]:
    return list(clientes)

def calculardv_rut(cuerpo: str)->str:
    suma:int=0
    multiplicador: int = 2
    for digito in reversed(cuerpo):
        suma += int(digito) * multiplicador
        multiplicador = 2 if multiplicador== 7 else multiplicador +1
        
    resto: int = suma % 11
    dv_num: int = 11 -resto
    
    if dv_num == 11:
        return "0"
    if dv_num ==10:
        return "K"
    return str(dv_num)

def validar_rut(rut:str)->bool:
    limpio:str = rut.strip().upper().replace(".","").replace("-","")
    if len(limpio) < 2:
        return False
    
    cuerpo: str = limpio[:-1]
    dv_ingresado: str = limpio [-1]
    if not cuerpo.isdigit():
        return False
    if dv_ingresado not in "0123456789K":
        return False
    
    return calculardv_rut(cuerpo) == dv_ingresado
    
    