# =============================================================
# FUNCIONES SQL
# =============================================================
# Aca estan todas las consultas a la base de datos (el CRUD puro).
# Estas funciones no le piden datos a la persona ni muestran resultados:
# reciben datos, los guardan o los consultan, y devuelven el resultado.
# De eso se encarga funciones.py. La unica excepcion es el mensaje de
# error que se muestra cuando falla una escritura en la base.
#
# PROTECCION CON ROLLBACK
# Las funciones que modifican datos (insertar, actualizar, eliminar)
# siguen este esquema:
#   try:      ejecuta la consulta y confirma con commit()
#   except:   si algo falla, rollback() deshace los cambios pendientes,
#             asi la base nunca queda a medias, y se avisa del error
#   finally:  la conexion se cierra siempre, haya o no haya error
# Las funciones que solo consultan no tienen nada que deshacer, por eso
# usan unicamente try/finally para asegurarse de cerrar la conexion.

import sqlite3

from conexion import conectar

# Los '?' de cada consulta se reemplazan por los valores de la tupla
# que se pasa a execute(): evita errores y ataques de SQL injection.


# ---------- CREATE ----------

def insertar_producto(nombre, descripcion, cantidad, precio, categoria):
    # Devuelve el ID del nuevo producto, o None si hubo un error
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria) "
            "VALUES (?, ?, ?, ?, ?)",
            (nombre, descripcion, cantidad, precio, categoria)
        )
        conexion.commit()
        return cursor.lastrowid  # ID que SQLite le asigno automaticamente
    except sqlite3.Error as error:
        conexion.rollback()  # deshace lo que haya quedado pendiente
        print(f"Error en la base de datos: no se pudo registrar el producto ({error}).")
        return None
    finally:
        conexion.close()


# ---------- READ ----------

def obtener_todos():
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM productos ORDER BY id")
        return cursor.fetchall()  # lista de tuplas, una por producto
    finally:
        conexion.close()


def obtener_por_id(id_producto):
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM productos WHERE id = ?", (id_producto,))
        return cursor.fetchone()  # una tupla, o None si no existe
    finally:
        conexion.close()


def buscar_por_nombre(texto):
    # LIKE con % busca el texto en cualquier parte del nombre
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM productos WHERE nombre LIKE ? ORDER BY id", (f"%{texto}%",))
        return cursor.fetchall()
    finally:
        conexion.close()


def buscar_por_categoria(texto):
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM productos WHERE categoria LIKE ? ORDER BY id", (f"%{texto}%",))
        return cursor.fetchall()
    finally:
        conexion.close()


def obtener_categorias():
    # Lista de categorias distintas que ya se usan en algun producto
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "SELECT DISTINCT categoria FROM productos "
            "WHERE categoria IS NOT NULL AND categoria != '' ORDER BY categoria"
        )
        filas = cursor.fetchall()  # por ejemplo: [('fruta',), ('lacteo',)]
        return [fila[0] for fila in filas]
    finally:
        conexion.close()


def obtener_bajo_limite(limite):
    # Productos con cantidad IGUAL O INFERIOR al limite, los de menos stock primero
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM productos WHERE cantidad <= ? ORDER BY cantidad, id", (limite,))
        return cursor.fetchall()
    finally:
        conexion.close()


# ---------- UPDATE ----------

def actualizar_producto_db(id_producto, nombre, descripcion, cantidad, precio, categoria):
    # Devuelve True si se actualizo, o False si hubo un error
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "UPDATE productos "
            "SET nombre = ?, descripcion = ?, cantidad = ?, precio = ?, categoria = ? "
            "WHERE id = ?",
            (nombre, descripcion, cantidad, precio, categoria, id_producto)
        )
        conexion.commit()
        return True
    except sqlite3.Error as error:
        conexion.rollback()
        print(f"Error en la base de datos: no se pudo actualizar el producto ({error}).")
        return False
    finally:
        conexion.close()


# ---------- DELETE ----------

def eliminar_producto_db(id_producto):
    # Devuelve True si se elimino, o False si hubo un error
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM productos WHERE id = ?", (id_producto,))
        conexion.commit()
        return True
    except sqlite3.Error as error:
        conexion.rollback()
        print(f"Error en la base de datos: no se pudo eliminar el producto ({error}).")
        return False
    finally:
        conexion.close()
