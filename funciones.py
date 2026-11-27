# =============================================================
# FUNCIONES DE LA APLICACION
# =============================================================
# Aca esta la parte "visible" del programa: mensajes con color,
# validacion de lo que escribe la persona, como se muestran los
# productos y cada una de las funcionalidades del menu. Para
# hablar con la base de datos usa las funciones de funciones_sql.py.

import math  # Se usa para validar que el precio sea un numero finito

from funciones_sql import (
    insertar_producto, obtener_todos, obtener_por_id, buscar_por_nombre,
    buscar_por_categoria, obtener_categorias, obtener_bajo_limite,
    actualizar_producto_db, eliminar_producto_db
)

# --- Colorama (opcional) ---------------------------------------
# Si colorama esta instalado (pip install colorama), los mensajes se
# muestran con colores. Si no, el programa funciona igual sin colores.
try:
    from colorama import init, Fore, Style
    init(autoreset=True)  # autoreset: el color se reinicia solo despues de cada print
except ImportError:
    class SinColor:
        """Reemplazo de Fore y Style cuando colorama no esta instalado: devuelve texto vacio."""
        def __getattr__(self, nombre):
            return ""

    Fore = SinColor()
    Style = SinColor()


# =============================================================
# MENSAJES CON COLOR
# =============================================================

def titulo(texto):
    print(Fore.CYAN + Style.BRIGHT + texto.upper())


def mensaje_ok(texto):
    print(Fore.GREEN + texto)


def mensaje_error(texto):
    print(Fore.RED + texto)


def mensaje_aviso(texto):
    print(Fore.YELLOW + texto)


def mostrar_opcion(numero, texto):
    # Imprime una opcion de menu con el numero resaltado
    print(f"{Fore.YELLOW}{numero}.{Style.RESET_ALL} {texto}")


# =============================================================
# VALIDACION DE DATOS INGRESADOS
# =============================================================
# El parametro 'actual' se usa al actualizar: si la persona deja el
# campo vacio (solo Enter), se conserva el valor actual.

def pedir_texto(mensaje, obligatorio=True, actual=None):
    while True:
        texto = input(mensaje).strip()
        if texto == "" and actual is not None:
            return actual
        if texto != "" or not obligatorio:
            return texto
        mensaje_error("Este campo no puede estar vacio")


def pedir_entero(mensaje, minimo=0, actual=None):
    while True:
        entrada = input(mensaje).strip()
        if entrada == "" and actual is not None:
            return actual
        try:
            valor = int(entrada)
            if valor >= minimo:
                return valor
            mensaje_error(f"El numero debe ser mayor o igual a {minimo}")
        except ValueError:
            mensaje_error("Debe ingresar un numero entero valido")


def pedir_precio(mensaje, actual=None):
    while True:
        entrada = input(mensaje).strip().replace(",", ".")  # acepta 1500,50 y 1500.50
        if entrada == "" and actual is not None:
            return actual
        try:
            precio = float(entrada)
            if math.isfinite(precio) and precio > 0:
                return precio
            mensaje_error("El precio debe ser un numero mayor a cero")
        except ValueError:
            mensaje_error("Ingrese un precio valido (ejemplo: 1500 o 1500.50)")


def mostrar_categorias(categorias):
    # Muestra las categorias que ya existen (se sacan de los productos cargados)
    if len(categorias) == 0:
        mensaje_aviso("Todavia no hay categorias registradas.")
    else:
        print("Categorias existentes:")
        for categoria in categorias:
            print(f"   - {categoria.capitalize()}")


def pedir_categoria(actual=None):
    # Igual que en la pre-entrega: se muestran las categorias disponibles y se
    # puede elegir una existente o escribir el nombre de una nueva.
    # Ahora la categoria es un texto dentro del producto, sin tabla aparte.
    categorias = obtener_categorias()
    mostrar_categorias(categorias)

    if actual is None:
        entrada = pedir_texto("Ingrese una categoria existente o el nombre de una nueva: ").lower()
    else:
        entrada = pedir_texto(f"Nueva categoria [{actual}]: ", actual=actual).lower()
        if entrada == actual:
            return entrada  # se mantiene la categoria actual, no hace falta avisar nada

    if entrada in categorias:
        mensaje_aviso(f"Se usara la categoria existente '{entrada}'.")
    else:
        mensaje_aviso(f"'{entrada}' es una categoria nueva, se creara junto con el producto.")
    return entrada


# =============================================================
# MOSTRAR PRODUCTOS
# =============================================================

def mostrar_producto(producto):
    # Cada producto llega como tupla, en el mismo orden que las columnas de la tabla
    id_producto, nombre, descripcion, cantidad, precio, categoria = producto
    print(f"ID: {id_producto}")
    print(f"   Nombre:      {nombre.capitalize()}")
    print(f"   Descripcion: {descripcion if descripcion else '-'}")
    print(f"   Categoria:   {(categoria or '-').capitalize()}")
    print(f"   Cantidad:    {cantidad}")
    print(f"   Precio:      ${precio:.2f}")
    print("-")


def mostrar_lista(productos):
    print("-")
    for producto in productos:
        mostrar_producto(producto)


def mostrar_resumen(productos):
    # Listado corto (una linea por producto) para ayudar a elegir un ID
    print("Productos disponibles:")
    for id_producto, nombre, _, cantidad, precio, categoria in productos:
        print(f"   ID {id_producto}. {nombre.capitalize()} - {categoria or '-'} - "
              f"cantidad: {cantidad} - ${precio:.2f}")


def mostrar_resultados(resultados, texto):
    # Muestra el resultado de una busqueda por texto (nombre o categoria)
    if len(resultados) == 0:
        mensaje_aviso(f"No se encontraron resultados para '{texto}'.")
    else:
        mensaje_ok(f"Se encontraron {len(resultados)} coincidencia(s):")
        mostrar_lista(resultados)


# =============================================================
# FUNCIONALIDADES DEL MENU
# =============================================================

def registrar_producto():
    titulo("Registrar producto")
    nombre = pedir_texto("Ingrese el nombre del producto: ").lower()
    descripcion = pedir_texto("Ingrese una breve descripcion (opcional): ", obligatorio=False)
    categoria = pedir_categoria()
    cantidad = pedir_entero("Ingrese la cantidad disponible: ")
    precio = pedir_precio("Ingrese el precio del producto: ")

    nuevo_id = insertar_producto(nombre, descripcion, cantidad, precio, categoria)
    # insertar_producto devuelve None si hubo un error (el aviso ya se mostro)
    if nuevo_id is not None:
        mensaje_ok(f"El producto {nombre} ha sido agregado correctamente con ID {nuevo_id}.")


def visualizar_productos():
    productos = obtener_todos()
    if len(productos) == 0:
        mensaje_aviso("No hay productos registrados en el sistema.")
        return

    titulo(f"Listado de productos registrados ({len(productos)})")
    mostrar_lista(productos)


def actualizar_producto():
    titulo("Actualizar producto")
    productos = obtener_todos()
    if len(productos) == 0:
        mensaje_aviso("No hay productos registrados para actualizar.")
        return

    mostrar_resumen(productos)
    id_producto = pedir_entero("Ingrese el ID del producto a actualizar: ", minimo=1)

    producto = obtener_por_id(id_producto)
    if producto is None:
        mensaje_error(f"No existe un producto con ID {id_producto}.")
        return

    print("Datos actuales:")
    mostrar_producto(producto)
    mensaje_aviso("Presione Enter en un campo para mantener su valor actual.")

    # Se separan los valores actuales para ofrecerlos como valor por defecto
    _, nombre_actual, descripcion_actual, cantidad_actual, precio_actual, categoria_actual = producto

    nombre = pedir_texto(f"Nuevo nombre [{nombre_actual}]: ", actual=nombre_actual).lower()
    descripcion = pedir_texto(f"Nueva descripcion [{descripcion_actual}]: ",
                              obligatorio=False, actual=descripcion_actual)
    categoria = pedir_categoria(actual=categoria_actual)
    cantidad = pedir_entero(f"Nueva cantidad [{cantidad_actual}]: ", actual=cantidad_actual)
    precio = pedir_precio(f"Nuevo precio [{precio_actual}]: ", actual=precio_actual)

    # actualizar_producto_db devuelve False si hubo un error (el aviso ya se mostro)
    if actualizar_producto_db(id_producto, nombre, descripcion, cantidad, precio, categoria):
        mensaje_ok(f"El producto con ID {id_producto} ha sido actualizado correctamente.")


def eliminar_producto():
    titulo("Eliminar producto")
    productos = obtener_todos()
    if len(productos) == 0:
        mensaje_aviso("No hay productos registrados para eliminar.")
        return

    mostrar_resumen(productos)
    id_producto = pedir_entero("Ingrese el ID del producto a eliminar: ", minimo=1)

    producto = obtener_por_id(id_producto)
    if producto is None:
        mensaje_error(f"No existe un producto con ID {id_producto}.")
        return

    mostrar_producto(producto)
    # Se pide confirmacion porque borrar es una accion que no se puede deshacer
    confirmacion = input("Esta seguro de que desea eliminarlo? (s/n): ").lower().strip()
    if confirmacion == "s":
        # eliminar_producto_db devuelve False si hubo un error (el aviso ya se mostro)
        if eliminar_producto_db(id_producto):
            mensaje_ok(f"El producto {producto[1]} (ID {id_producto}) ha sido eliminado.")
    else:
        mensaje_aviso("Eliminacion cancelada.")


def buscar_producto():
    titulo("Buscar producto")
    if len(obtener_todos()) == 0:
        mensaje_aviso("No hay productos registrados para buscar.")
        return

    mostrar_opcion(1, "Buscar por ID")
    mostrar_opcion(2, "Buscar por nombre")
    mostrar_opcion(3, "Buscar por categoria")
    mostrar_opcion(4, "Volver al menu principal")
    opcion = input("Seleccione una opcion: ").strip()

    match opcion:
        case "1":
            id_producto = pedir_entero("Ingrese el ID a buscar: ", minimo=1)
            producto = obtener_por_id(id_producto)
            if producto is None:
                mensaje_error(f"No existe un producto con ID {id_producto}.")
            else:
                print("-")
                mostrar_producto(producto)

        case "2":
            texto = pedir_texto("Ingrese el nombre (o parte del nombre) a buscar: ").lower()
            mostrar_resultados(buscar_por_nombre(texto), texto)

        case "3":
            # Como en la pre-entrega: primero se muestran las categorias disponibles
            mostrar_categorias(obtener_categorias())
            texto = pedir_texto("Ingrese la categoria (o parte de ella) a consultar: ").lower()
            mostrar_resultados(buscar_por_categoria(texto), texto)

        case "4":
            return

        case _:
            mensaje_error("La opcion ingresada no es valida.")


def reporte_bajo_stock():
    titulo("Reporte de productos con stock bajo")
    if len(obtener_todos()) == 0:
        mensaje_aviso("No hay productos registrados en el sistema.")
        return

    limite = pedir_entero("Ingrese el limite de cantidad: ")
    productos = obtener_bajo_limite(limite)
    if len(productos) == 0:
        mensaje_aviso(f"No hay productos con cantidad igual o inferior a {limite}.")
    else:
        mensaje_ok(f"Productos con cantidad igual o inferior a {limite}: {len(productos)}")
        mostrar_lista(productos)
