# =============================================================
# CONEXION A LA BASE DE DATOS
# =============================================================
# Este modulo solo se ocupa de dos cosas:
#   - abrir la conexion con la base de datos SQLite
#   - crear la tabla 'productos' si todavia no existe

import os
import sqlite3  # Modulo estandar de Python para trabajar con bases de datos SQLite

# El archivo inventario.db se guarda en la misma carpeta que este
# archivo, sin importar desde que carpeta se ejecute el programa.
CARPETA_ACTUAL = os.path.dirname(os.path.abspath(__file__))
NOMBRE_DB = os.path.join(CARPETA_ACTUAL, "inventario.db")


def conectar():
    # Abre (o crea, si no existe) el archivo inventario.db
    return sqlite3.connect(NOMBRE_DB)


def crear_tabla():
    # Crea la tabla 'productos' solo si todavia no existe
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre      TEXT    NOT NULL,
            descripcion TEXT,
            cantidad    INTEGER NOT NULL,
            precio      REAL    NOT NULL,
            categoria   TEXT
        )
    """)
    conexion.commit()
    conexion.close()
