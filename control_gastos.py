# Clase ControlGastos
# Administra la lista de gastos: registrar, buscar, modificar, eliminar,
# calcular totales y guardar / cargar la información en un archivo CSV.

import csv
import os
from gasto import Gasto

COLUMNAS = ["codigo", "descripcion", "categoria", "proveedor", "fecha", "cantidad", "precio_unitario"]


class ControlGastos:

    def __init__(self, archivo):
        self.archivo = archivo
        self.gastos = []
        self.categorias = ["Equipo", "Servicio", "Software", "Accesorio"]

    def cargar_datos(self):
        # si el archivo no existe se crea vacío, solo con los encabezados
        if not os.path.exists(self.archivo):
            self.guardar_datos()
            return 0

        self.gastos = []
        with open(self.archivo, "r", encoding="utf-8", newline="") as f:
            lector = csv.DictReader(f)
            for fila in lector:
                try:
                    gasto = Gasto(fila["codigo"], fila["descripcion"], fila["categoria"],
                                  fila["proveedor"], fila["fecha"], int(fila["cantidad"]),
                                  float(fila["precio_unitario"]))
                    self.gastos.append(gasto)
                except (ValueError, KeyError, TypeError):
                    # una fila dañada no detiene el programa, solo se omite
                    print("Aviso: se omitió una fila con datos incorrectos en el archivo.")
        return len(self.gastos)

    def guardar_datos(self):
        with open(self.archivo, "w", encoding="utf-8", newline="") as f:
            escritor = csv.writer(f)
            escritor.writerow(COLUMNAS)
            for gasto in self.gastos:
                escritor.writerow(gasto.convertir_a_fila())

    def generar_codigo(self):
        # toma el número más alto usado (G001, G002...) y le suma 1
        mayor = 0
        for gasto in self.gastos:
            numero = gasto.codigo[1:]
            if numero.isdigit() and int(numero) > mayor:
                mayor = int(numero)
        return "G" + str(mayor + 1).zfill(3)

    def registrar_gasto(self, descripcion, categoria, proveedor, fecha, cantidad, precio_unitario):
        codigo = self.generar_codigo()
        nuevo = Gasto(codigo, descripcion, categoria, proveedor, fecha, cantidad, precio_unitario)
        self.gastos.append(nuevo)
        self.guardar_datos()
        return nuevo

    def buscar_gasto(self, codigo):
        for gasto in self.gastos:
            if gasto.codigo.upper() == codigo.upper():
                return gasto
        return None

    def buscar_por_categoria(self, categoria):
        encontrados = []
        for gasto in self.gastos:
            if gasto.categoria == categoria:
                encontrados.append(gasto)
        return encontrados

    def modificar_gasto(self, codigo, descripcion, categoria, proveedor, fecha, cantidad, precio_unitario):
        gasto = self.buscar_gasto(codigo)
        if gasto is None:
            return False
        gasto.actualizar(descripcion, categoria, proveedor, fecha, cantidad, precio_unitario)
        self.guardar_datos()
        return True

    def eliminar_gasto(self, codigo):
        gasto = self.buscar_gasto(codigo)
        if gasto is None:
            return False
        self.gastos.remove(gasto)
        self.guardar_datos()
        return True

    def hay_gastos(self):
        return len(self.gastos) > 0

    def mostrar_lista(self, lista):
        print(f"{'Código':<6} {'Descripción':<26} {'Categoría':<10} {'Fecha':<11} {'Cant':>4} {'Total ($)':>12}")
        print("-" * 74)
        for gasto in lista:
            gasto.mostrar_fila()
        print("-" * 74)

    def calcular_total_general(self):
        total = 0
        for gasto in self.gastos:
            total += gasto.calcular_total()
        return total

    def calcular_totales_por_categoria(self):
        # diccionario: categoría -> [cantidad de registros, total en dinero]
        totales = {}
        for categoria in self.categorias:
            totales[categoria] = [0, 0.0]
        for gasto in self.gastos:
            if gasto.categoria not in totales:
                totales[gasto.categoria] = [0, 0.0]
            totales[gasto.categoria][0] += 1
            totales[gasto.categoria][1] += gasto.calcular_total()
        return totales

    def obtener_gasto_mayor(self):
        if not self.hay_gastos():
            return None
        mayor = self.gastos[0]
        for gasto in self.gastos:
            if gasto.calcular_total() > mayor.calcular_total():
                mayor = gasto
        return mayor

    def mostrar_resumen(self):
        if not self.hay_gastos():
            print("No hay gastos registrados para generar el resumen.")
            return

        total = self.calcular_total_general()
        unidades = 0
        for gasto in self.gastos:
            unidades += gasto.cantidad

        print("\n========== RESUMEN DE GASTOS ==========")
        print(f"Registros de gastos:   {len(self.gastos)}")
        print(f"Unidades compradas:    {unidades}")
        print(f"Total gastado:         ${total:,.2f}")
        print(f"Promedio por registro: ${total / len(self.gastos):,.2f}")

        print("\nPor categoría:")
        totales = self.calcular_totales_por_categoria()
        for categoria, datos in totales.items():
            if total > 0:
                porcentaje = datos[1] / total * 100
            else:
                porcentaje = 0
            print(f"  {categoria:<10} {datos[0]:>3} registro(s)  ${datos[1]:>12,.2f}  ({porcentaje:.1f}%)")

        mayor = self.obtener_gasto_mayor()
        print(f"\nGasto más alto: {mayor.codigo} - {mayor.descripcion} (${mayor.calcular_total():,.2f})")
        print("=======================================")
