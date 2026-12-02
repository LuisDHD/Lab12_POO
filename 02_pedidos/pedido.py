"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""
from producto import Producto

class Pedido:
    def __init__(self, cliente):
        self.cliente = cliente
        self._productos = []

    def agregar_producto(self, producto):
        if not isinstance(producto, Producto):
            raise TypeError("Solo se pueden agregar instancias de Producto.")
        self._productos.append(producto)

    def calcular_total(self):
        return sum(producto.precio for producto in self._productos)

    def mostrar_resumen(self):
        detalles = "\n".join(f"- {p.mostrar_info()}" for p in self._productos)
        return f"Cliente: {self.cliente}\nProductos:\n{detalles}\nTotal: ${self.calcular_total():.2f}"