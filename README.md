# Sistema de control de gastos tecnológicos

Proyecto final de Programación II – Universidad del Istmo, Sede Panamá
Estudiante: Gianna Urriola
Docente: Jose Gomez

Repositorio de GitHub: https://github.com/gigi048/control-gastos-tecnologicos

## Descripción

Programa de consola en Python que permite llevar el control de las compras de equipos,
servicios, software y accesorios tecnológicos de una pequeña oficina. Permite registrar,
consultar, buscar, modificar y eliminar gastos, y genera un resumen con totales.
La información se guarda en el archivo `gastos.csv`.

## Requisitos

- Python 3.8 o superior.
- No se necesita instalar librerías adicionales (solo se usan `csv`, `os` y `datetime`, que vienen con Python).

## Archivos del proyecto

| Archivo | Contenido |
|---|---|
| `main.py` | Archivo principal. Muestra el menú, valida las entradas y usa los objetos de las clases. |
| `gasto.py` | Clase `Gasto`: guarda los datos de una compra y calcula su total. |
| `control_gastos.py` | Clase `ControlGastos`: administra la lista de gastos, calcula totales y guarda/carga el archivo CSV. |
| `gastos.csv` | Archivo de datos con los gastos registrados. |

## Cómo ejecutar el programa

1. Descomprimir el archivo ZIP. Todos los archivos deben quedar en la misma carpeta.
2. Abrir una terminal (CMD, PowerShell o la terminal de VS Code) dentro de esa carpeta.
3. Ejecutar:

```
python main.py
```

En Mac o Linux puede ser necesario usar `python3 main.py`.

Si el archivo `gastos.csv` no existe, el programa lo crea automáticamente vacío.

## Menú del sistema

```
1. Registrar gasto
2. Consultar gastos
3. Buscar gasto por código
4. Modificar gasto
5. Eliminar gasto
6. Resumen de gastos
7. Salir
```

- **Registrar gasto:** pide descripción, categoría, proveedor, fecha, cantidad y precio unitario. El código (G001, G002, ...) se asigna automáticamente.
- **Consultar gastos:** muestra todos los gastos o solo los de una categoría, con su total.
- **Buscar gasto por código:** muestra el detalle de un gasto.
- **Modificar gasto:** permite cambiar cualquier dato; si se presiona Enter se deja el valor actual.
- **Eliminar gasto:** pide confirmación antes de borrar.
- **Resumen de gastos:** cantidad de registros, unidades compradas, total gastado, promedio, total y porcentaje por categoría y el gasto más alto.
- **Salir:** guarda los datos y termina el programa.

Cada vez que se registra, modifica o elimina un gasto, los cambios se guardan en `gastos.csv`.

## Validaciones

- Los campos de texto no pueden quedar vacíos (máximo 40 caracteres).
- La cantidad debe ser un número entero entre 1 y 1000.
- El precio debe ser un número mayor que 0 (acepta `$` y comas, por ejemplo `$1,200.50`).
- La fecha debe tener el formato dd/mm/aaaa, ser una fecha real y no ser futura.
- La categoría y las opciones del menú deben estar dentro de los números permitidos.
- Si el CSV tiene una fila con datos dañados, se omite y el programa sigue funcionando.
