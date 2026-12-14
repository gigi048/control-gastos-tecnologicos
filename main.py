# Sistema de control de gastos tecnológicos
# Archivo principal: muestra el menú y usa los objetos de las clases
# Gasto y ControlGastos.

from datetime import datetime
from control_gastos import ControlGastos

ARCHIVO_DATOS = "gastos.csv"


# ---------- funciones para validar lo que escribe el usuario ----------

def pedir_texto(mensaje, permitir_vacio=False):
    while True:
        texto = input(mensaje).strip()
        if texto == "" and permitir_vacio:
            return ""
        if texto == "":
            print("Este campo no puede quedar vacío.")
        elif len(texto) > 40:
            print("Máximo 40 caracteres.")
        else:
            return texto


def pedir_entero(mensaje, permitir_vacio=False):
    while True:
        valor = input(mensaje).strip()
        if valor == "" and permitir_vacio:
            return None
        try:
            numero = int(valor)
            if numero <= 0:
                print("La cantidad debe ser mayor que 0.")
            elif numero > 1000:
                print("La cantidad no puede ser mayor que 1000.")
            else:
                return numero
        except ValueError:
            print("Debe escribir un número entero (ejemplo: 5).")


def pedir_precio(mensaje, permitir_vacio=False):
    while True:
        valor = input(mensaje).strip().replace("$", "").replace(",", "")
        if valor == "" and permitir_vacio:
            return None
        try:
            precio = float(valor)
            if precio <= 0:
                print("El precio debe ser mayor que 0.")
            elif precio > 1000000:
                print("El precio es demasiado alto, revise el valor.")
            else:
                return round(precio, 2)
        except ValueError:
            print("Debe escribir un número (ejemplo: 450.99).")


def pedir_fecha(mensaje, permitir_vacio=False):
    while True:
        valor = input(mensaje).strip()
        if valor == "" and permitir_vacio:
            return ""
        try:
            fecha = datetime.strptime(valor, "%d/%m/%Y")
            if fecha > datetime.now():
                print("La fecha no puede ser futura.")
            else:
                return fecha.strftime("%d/%m/%Y")
        except ValueError:
            print("Fecha inválida. Use el formato dd/mm/aaaa (ejemplo: 05/11/2026).")


def pedir_categoria(categorias, permitir_vacio=False):
    for i in range(len(categorias)):
        print(f"  {i + 1}. {categorias[i]}")
    while True:
        valor = input("Seleccione la categoría: ").strip()
        if valor == "" and permitir_vacio:
            return ""
        if valor.isdigit() and 1 <= int(valor) <= len(categorias):
            return categorias[int(valor) - 1]
        print(f"Opción inválida. Escriba un número del 1 al {len(categorias)}.")


def confirmar(mensaje):
    while True:
        respuesta = input(mensaje).strip().lower()
        if respuesta in ("s", "si", "sí"):
            return True
        if respuesta in ("n", "no"):
            return False
        print("Responda s (sí) o n (no).")


# ---------- opciones del menú ----------

def registrar(control):
    print("\n--- Registrar gasto ---")
    descripcion = pedir_texto("Descripción: ")
    categoria = pedir_categoria(control.categorias)
    proveedor = pedir_texto("Proveedor: ")
    fecha = pedir_fecha("Fecha de compra (dd/mm/aaaa): ")
    cantidad = pedir_entero("Cantidad: ")
    precio = pedir_precio("Precio unitario ($): ")

    gasto = control.registrar_gasto(descripcion, categoria, proveedor, fecha, cantidad, precio)
    print(f"\nGasto registrado con el código {gasto.codigo}.")
    gasto.mostrar_detalle()


def consultar(control):
    print("\n--- Consultar gastos ---")
    if not control.hay_gastos():
        print("No hay gastos registrados.")
        return

    print("1. Ver todos los gastos")
    print("2. Ver gastos de una categoría")
    opcion = input("Seleccione una opción: ").strip()

    if opcion == "1":
        control.mostrar_lista(control.gastos)
        print(f"Total gastado: ${control.calcular_total_general():,.2f}")
    elif opcion == "2":
        categoria = pedir_categoria(control.categorias)
        lista = control.buscar_por_categoria(categoria)
        if len(lista) == 0:
            print(f"No hay gastos en la categoría {categoria}.")
        else:
            control.mostrar_lista(lista)
            total = 0
            for gasto in lista:
                total += gasto.calcular_total()
            print(f"Total en {categoria}: ${total:,.2f}")
    else:
        print("Opción inválida.")


def buscar(control):
    print("\n--- Buscar gasto ---")
    codigo = pedir_texto("Código del gasto (ejemplo: G001): ")
    gasto = control.buscar_gasto(codigo)
    if gasto is None:
        print(f"No existe un gasto con el código {codigo.upper()}.")
    else:
        gasto.mostrar_detalle()


def modificar(control):
    print("\n--- Modificar gasto ---")
    codigo = pedir_texto("Código del gasto a modificar: ")
    gasto = control.buscar_gasto(codigo)
    if gasto is None:
        print(f"No existe un gasto con el código {codigo.upper()}.")
        return

    gasto.mostrar_detalle()
    print("Escriba el dato nuevo o presione Enter para dejar el actual.")

    descripcion = pedir_texto(f"Descripción [{gasto.descripcion}]: ", True)
    print(f"Categoría actual: {gasto.categoria}")
    categoria = pedir_categoria(control.categorias, True)
    proveedor = pedir_texto(f"Proveedor [{gasto.proveedor}]: ", True)
    fecha = pedir_fecha(f"Fecha [{gasto.fecha}]: ", True)
    cantidad = pedir_entero(f"Cantidad [{gasto.cantidad}]: ", True)
    precio = pedir_precio(f"Precio unitario [{gasto.precio_unitario:.2f}]: ", True)

    # si el usuario dejó un campo vacío se conserva el valor anterior
    if descripcion == "":
        descripcion = gasto.descripcion
    if categoria == "":
        categoria = gasto.categoria
    if proveedor == "":
        proveedor = gasto.proveedor
    if fecha == "":
        fecha = gasto.fecha
    if cantidad is None:
        cantidad = gasto.cantidad
    if precio is None:
        precio = gasto.precio_unitario

    control.modificar_gasto(gasto.codigo, descripcion, categoria, proveedor, fecha, cantidad, precio)
    print("Gasto modificado correctamente.")
    gasto.mostrar_detalle()


def eliminar(control):
    print("\n--- Eliminar gasto ---")
    codigo = pedir_texto("Código del gasto a eliminar: ")
    gasto = control.buscar_gasto(codigo)
    if gasto is None:
        print(f"No existe un gasto con el código {codigo.upper()}.")
        return

    gasto.mostrar_detalle()
    if confirmar("¿Seguro que desea eliminarlo? (s/n): "):
        control.eliminar_gasto(gasto.codigo)
        print("Gasto eliminado.")
    else:
        print("No se eliminó el gasto.")


def mostrar_menu():
    print("\n===== CONTROL DE GASTOS TECNOLÓGICOS =====")
    print("1. Registrar gasto")
    print("2. Consultar gastos")
    print("3. Buscar gasto por código")
    print("4. Modificar gasto")
    print("5. Eliminar gasto")
    print("6. Resumen de gastos")
    print("7. Salir")


def main():
    control = ControlGastos(ARCHIVO_DATOS)
    cantidad = control.cargar_datos()
    print(f"Se cargaron {cantidad} gasto(s) desde {ARCHIVO_DATOS}.")

    opcion = ""
    while opcion != "7":
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            registrar(control)
        elif opcion == "2":
            consultar(control)
        elif opcion == "3":
            buscar(control)
        elif opcion == "4":
            modificar(control)
        elif opcion == "5":
            eliminar(control)
        elif opcion == "6":
            control.mostrar_resumen()
        elif opcion == "7":
            control.guardar_datos()
            print("Datos guardados. Saliendo del sistema...")
        else:
            print("Opción inválida. Escriba un número del 1 al 7.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        # si se cierra con Ctrl+C no se muestra un error en pantalla
        print("\nPrograma cerrado.")
