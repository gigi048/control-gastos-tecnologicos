# Clase Gasto
# Representa una compra de equipo, servicio, software o accesorio.

class Gasto:

    def __init__(self, codigo, descripcion, categoria, proveedor, fecha, cantidad, precio_unitario):
        self.codigo = codigo
        self.descripcion = descripcion
        self.categoria = categoria
        self.proveedor = proveedor
        self.fecha = fecha
        self.cantidad = cantidad
        self.precio_unitario = precio_unitario

    def calcular_total(self):
        # total del gasto = cantidad por precio de cada unidad
        return self.cantidad * self.precio_unitario

    def actualizar(self, descripcion, categoria, proveedor, fecha, cantidad, precio_unitario):
        self.descripcion = descripcion
        self.categoria = categoria
        self.proveedor = proveedor
        self.fecha = fecha
        self.cantidad = cantidad
        self.precio_unitario = precio_unitario

    def convertir_a_fila(self):
        # lista con los datos en el orden de las columnas del CSV
        return [self.codigo, self.descripcion, self.categoria, self.proveedor,
                self.fecha, self.cantidad, f"{self.precio_unitario:.2f}"]

    def mostrar_detalle(self):
        print("-" * 45)
        print(f"Código:          {self.codigo}")
        print(f"Descripción:     {self.descripcion}")
        print(f"Categoría:       {self.categoria}")
        print(f"Proveedor:       {self.proveedor}")
        print(f"Fecha:           {self.fecha}")
        print(f"Cantidad:        {self.cantidad}")
        print(f"Precio unitario: ${self.precio_unitario:,.2f}")
        print(f"Total:           ${self.calcular_total():,.2f}")
        print("-" * 45)

    def mostrar_fila(self):
        print(f"{self.codigo:<6} {self.descripcion[:26]:<26} {self.categoria:<10} "
              f"{self.fecha:<11} {self.cantidad:>4} {self.calcular_total():>12,.2f}")
