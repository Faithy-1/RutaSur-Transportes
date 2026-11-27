# RutaSur-Transportes

Sistema de gestión de pasajes interurbanos entre Concepción y Santiago, desarrollado para la Evaluación Integradora de Estructuras de Datos de la UTFSM.

## Integrantes

- Eduardo [Apellido].
- Ricardo [Apellido].
- [Nombre del tercer integrante].

## Requisitos

- Python 3.10 o superior.
- Git.
- Biblioteca Colorama.

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/Faithy-1/RutaSur-Transportes.git
```

Ingresar a la carpeta del proyecto:

```bash
cd RutaSur-Transportes
```

Instalar las dependencias:

```bash
python -m pip install -r requirements.txt
```

## Ejecución

Para iniciar el programa:

```bash
python main.py
```

## Organización del proyecto

| Archivo o carpeta | Descripción |
|---|---|
| main.py | Menú principal del sistema. |
| algoritmos.py | Algoritmos de búsqueda y ordenamiento. |
| archivos.py | Lectura y escritura de archivos CSV. |
| clientes.py | Gestión de clientes. |
| buses.py | Gestión de buses. |
| ciudades.py | Consulta de ciudades. |
| viajes.py | Gestión de viajes y cálculo de tarifas. |
| pasajes.py | Registro, validación y anulación de pasajes. |
| reportes.py | Nóminas, recaudación y disponibilidad de asientos. |
| Datos/ | Almacenamiento de registros en archivos CSV. |
| Pruebas/ | Pruebas de funcionamiento. |
| requirements.txt | Dependencias del proyecto. |

## Estructuras de datos utilizadas

- **Listas:** permiten almacenar conjuntos de clientes, buses, ciudades, viajes y pasajes.
- **Diccionarios:** permiten representar cada registro mediante campos y valores.
- **Archivos CSV:** permiten almacenar los datos de forma persistente.

## Algoritmos utilizados y justificación

### Búsqueda secuencial

Recorre una lista elemento por elemento hasta encontrar el registro solicitado.

Se utiliza para buscar clientes, buses, ciudades, viajes y pasajes mediante sus identificadores.

Se eligió porque permite buscar registros sin necesidad de que estén ordenados previamente y puede reutilizarse en diferentes módulos.

### Bubble Sort

Compara elementos consecutivos e intercambia sus posiciones cuando están desordenados.

Se utiliza para ordenar la nómina de pasajeros por apellido paterno, nombres o número de asiento.

Se eligió porque permite realizar ordenamientos mediante ciclos y comparaciones, aplicar criterios secundarios gracias a su estabilidad y conservar el orden de la lista original mediante una copia.

###