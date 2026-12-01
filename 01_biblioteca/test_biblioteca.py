import biblioteca as b


mi_biblioteca = b.Biblioteca()

libro1 = b.Libro("Cien años de soledad", "Gabriel García Márquez", 1967)
libro2 = b.Libro("1984", "George Orwell", 1949)
libro3 = b.Libro("El Principito", "Antoine de Saint-Exupéry", 1943)

mi_biblioteca.agregar_libro(libro1)
mi_biblioteca.agregar_libro(libro2)
mi_biblioteca.agregar_libro(libro3)

encontrado = mi_biblioteca.buscar_por_titulo("1984")
if encontrado is not None:
    print(encontrado.mostrar_info())

encontrado.prestar()
print(encontrado.mostrar_info())

encontrado.prestar()
print(encontrado.mostrar_info())

encontrado.devolver()
print(encontrado.mostrar_info())

no_existe = mi_biblioteca.buscar_por_titulo("Don Quijote")
print(no_existe)

from biblioteca import Libro, Biblioteca

def test_busqueda_inexistente():
    b = Biblioteca()
    assert b. buscar_por_titulo("X") is None