"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""
import unittest
from producto import Producto
from pedido import Pedido

class TestPedido(unittest.TestCase):
    def test_total_dos_productos(self):
        pedido = Pedido("Ana")
        pedido.agregar_producto(Producto("Teclado", 50.0))
        pedido.agregar_producto(Producto("Monitor", 150.0))
        self.assertEqual(pedido.calcular_total(), 200.0)

    def test_pedido_vacio(self):
        pedido = Pedido("Carlos")
        self.assertEqual(pedido.calcular_total(), 0)

    def test_rechazo_tipo_incorrecto(self):
        pedido = Pedido("Elena")
        with self.assertRaises(TypeError):
            pedido.agregar_producto("No es un producto")

    def test_precio_no_valido(self):
        with self.assertRaises(ValueError):
            Producto("Error", 0)

if __name__ == "__main__":
    unittest.main()
