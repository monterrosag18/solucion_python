import csv
import os
from prueba import (
    load_books,
    registrar_producto,
    registrar_venta,
    reporte_ingresos,
    mostrar_libro,
    reporte_por_autor,
    eliminar_libro,
    modificar_producto,
)


# Cambios realizados en este archivo:
# - Limpié código duplicado e incorrecto que se había insertado dentro del menú.
# - Dejé un `main()` simple que llama a las funciones exportadas por `prueba.py`.
# - Si deseas la interfaz en inglés, puedo revertir los textos del menú.


def main():
    productos = load_books()
    while True:
        print("\nBienvenido a la librería nacional")
        print("Sistema integral de Inventario y Ventas con Informes")
        print("\n=== Menú Principal ===")
        print("1. Registrar libro")
        print("2. Registrar venta de libro")
        print("3. Reporte de ingresos")
        print("4. Mostrar inventario")
        print("5. Reporte de ventas por autor")
        print("6. Eliminar libro")
        print("7. Modificar libro")
        print("0. Salir")
        option = input("Opción: ")
        if option == "1":
            registrar_producto(productos)
        elif option == "2":
            registrar_venta(productos)
        elif option == "3":
            reporte_ingresos()
        elif option == "4":
            mostrar_libro()
        elif option == "5":
            reporte_por_autor()
        elif option == "6":
            eliminar_libro()
        elif option == "7":
            modificar_producto(productos)
        elif option == "0":
            print("¡Adiós!")
            break
        else:
            print("Opción inválida")


if __name__ == "__main__":
    main()