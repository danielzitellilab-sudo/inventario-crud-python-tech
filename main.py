# =============================================================
# SISTEMA DE GESTION DE INVENTARIO - CRUD con SQLite
# =============================================================
# Archivo principal: muestra el menu y llama a cada funcionalidad.
# Para ejecutar el programa:   python main.py
#
# Estructura del proyecto:
#   conexion.py       -> conexion con SQLite y creacion de la tabla
#   funciones_sql.py  -> consultas a la base de datos (el CRUD puro)
#   funciones.py      -> validaciones, mensajes y funcionalidades del menu
#   main.py           -> menu principal (este archivo)
#   inventario.db     -> base de datos (se crea sola si no existe)
#
# Requisitos: Python 3.10+ (usa match/case).
# colorama es opcional:  pip install colorama

import os

from conexion import crear_tabla, NOMBRE_DB
from funciones_sql import insertar_producto
from funciones import (
    titulo, mensaje_ok, mensaje_error, mostrar_opcion,
    registrar_producto, visualizar_productos, actualizar_producto,
    eliminar_producto, buscar_producto, reporte_bajo_stock
)

# =============================================================
# PRODUCTOS INICIALES
# =============================================================
# Productos de almacen de ejemplo. Se cargan UNA sola vez, cuando la base
# de datos se crea por primera vez. Cada uno es una tupla con el formato:
# (nombre, descripcion, cantidad, precio, categoria)
# Hay algunos con poca cantidad a proposito, para probar el reporte de stock bajo.

PRODUCTOS_INICIALES = [
    ("leche entera", "Sachet de 1 litro", 24, 1800, "lacteo"),
    ("manteca", "Pan de 200 g", 3, 4000, "lacteo"),
    ("queso cremoso", "Precio por kilo", 8, 9500, "lacteo"),
    ("yogur firme", "Pote de vainilla 190 g", 15, 1500, "lacteo"),
    ("pan lactal", "Paquete de 350 g", 12, 5000, "panaderia"),
    ("galletitas de agua", "Paquete de 300 g", 30, 1700, "panaderia"),
    ("manzana", "Precio por kilo", 20, 2000, "fruta"),
    ("banana", "Precio por kilo", 18, 1800, "fruta"),
    ("gaseosa cola", "Botella de 2,25 litros", 36, 3200, "bebida"),
    ("agua mineral", "Botella de 2 litros", 40, 1300, "bebida"),
    ("vino tinto", "Botella de 750 ml", 10, 6500, "bebida"),
    ("cerveza", "Lata de 473 ml", 48, 1900, "bebida"),
    ("arroz largo fino", "Paquete de 1 kg", 25, 2200, "almacen"),
    ("fideos tirabuzon", "Paquete de 500 g", 40, 1600, "almacen"),
    ("aceite de girasol", "Botella de 900 ml", 4, 3800, "almacen"),
    ("azucar", "Paquete de 1 kg", 30, 1500, "almacen"),
    ("yerba mate", "Paquete de 1 kg", 2, 6800, "almacen"),
    ("harina 000", "Paquete de 1 kg", 22, 1200, "almacen"),
    ("sal fina", "Paquete de 500 g", 0, 900, "almacen"),
    ("lavandina", "Botella de 1 litro", 3, 1400, "limpieza"),
    ("detergente", "Botella de 750 ml", 14, 2500, "limpieza"),
    ("papel higienico", "Pack de 4 rollos", 9, 4200, "limpieza"),
    ("alfajor triple", "Unidad", 50, 1100, "golosina"),
]


def cargar_productos_iniciales():
    # Usa la misma funcion que usa el menu para registrar productos
    for nombre, descripcion, cantidad, precio, categoria in PRODUCTOS_INICIALES:
        insertar_producto(nombre, descripcion, cantidad, precio, categoria)
    mensaje_ok(f"Base de datos creada con {len(PRODUCTOS_INICIALES)} productos de ejemplo.")
    print()


# =============================================================
# MENU PRINCIPAL
# =============================================================

def mostrar_menu():
    titulo("Sistema de gestion de inventario")
    mostrar_opcion(1, "Registrar producto")
    mostrar_opcion(2, "Mostrar todos los productos")
    mostrar_opcion(3, "Actualizar producto")
    mostrar_opcion(4, "Eliminar producto")
    mostrar_opcion(5, "Buscar producto")
    mostrar_opcion(6, "Reporte de stock bajo")
    mostrar_opcion(7, "Salir")


def main():
    # Si el archivo inventario.db todavia no existe, es la primera vez que se
    # ejecuta el programa: se crea la base y se carga con los productos de ejemplo.
    # (Se revisa ANTES de crear la tabla, porque crear_tabla() genera el archivo.)
    base_nueva = not os.path.exists(NOMBRE_DB)
    crear_tabla()  # Garantiza que la base de datos y la tabla existan antes de empezar
    if base_nueva:
        cargar_productos_iniciales()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opcion: ").strip()
        print()

        match opcion:
            case "1":
                registrar_producto()
            case "2":
                visualizar_productos()
            case "3":
                actualizar_producto()
            case "4":
                eliminar_producto()
            case "5":
                buscar_producto()
            case "6":
                reporte_bajo_stock()
            case "7":
                mensaje_ok("Saliendo del programa")
                break
            case _:
                mensaje_error("La opcion ingresada no es valida, intente de nuevo")

        print()  # linea en blanco para separar cada operacion del menu siguiente


# Solo ejecuta el programa si el archivo se corre directamente (no si se importa)
if __name__ == "__main__":
    main()
