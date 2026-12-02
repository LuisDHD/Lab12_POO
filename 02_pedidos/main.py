"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""
from producto import Producto
from pedido import Pedido

def main():
    p1 = Producto("Laptop", 1200.00)
    p2 = Producto("Mouse", 25.50)

    pedido = Pedido("Luis")
    pedido.agregar_producto(p1)
    pedido.agregar_producto(p2)

    print(f"Total del pedido: ${pedido.calcular_total():.2f}")
    print("\n--- Resumen ---")
    print(pedido.mostrar_resumen())

if __name__ == "__main__":
    main()