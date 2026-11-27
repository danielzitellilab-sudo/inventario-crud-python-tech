# Inventario CRUD con Python y SQLite

Un sistema de inventario chiquito que corre en la terminal. Podés cargar productos, verlos, editarlos, borrarlos, buscarlos y sacar un reporte de lo que se está quedando sin stock. Todo se guarda en una base de datos SQLite, así que los datos siguen ahí cuando cerrás el programa.

Es la entrega final del curso de Python para Talento Tech (CRUD, funciones y bases de datos).

## Qué se puede hacer

- **Registrar** productos (nombre, descripción, categoría, cantidad y precio)
- **Ver** todos los productos cargados
- **Actualizar** un producto por su ID (con Enter se conserva el valor actual de cada campo)
- **Eliminar** un producto por su ID (pide confirmación antes de borrar)
- **Buscar** por ID, por nombre o por categoría
- **Reporte de stock bajo**: lista los productos con cantidad igual o inferior a un límite que elegís

## Cómo correrlo

Necesitás Python 3.10.

1. Cloná el repo o descargalo como ZIP, y abrí una terminal en la carpeta.
2. (Opcional) Instalá `colorama` para ver el menú y los mensajes con colores:

   ```
   pip install colorama
   ```

3. Ejecutá:

   ```
   python main.py
   ```

Sin `colorama` funciona igual, solo que sin colores.

Si no existe `inventario.db`, la primera vez que lo corrés se crea sola y se carga con 23 productos de almacén de ejemplo, para que puedas probar todo enseguida. Si querés volver a ese estado inicial, borrá `inventario.db` y ejecutá de nuevo.

## Así se ve el menú

```
SISTEMA DE GESTION DE INVENTARIO
1. Registrar producto
2. Mostrar todos los productos
3. Actualizar producto
4. Eliminar producto
5. Buscar producto
6. Reporte de stock bajo
7. Salir
```

## Cómo está organizado

| Archivo | Para qué sirve |
|---|---|
| `main.py` | Menú principal y carga inicial de productos de ejemplo |
| `conexion.py` | Conexión con SQLite y creación de la tabla |
| `funciones_sql.py` | Todas las consultas a la base de datos (el CRUD puro) |
| `funciones.py` | Validaciones, mensajes con color y las funcionalidades del menú |
| `inventario.db` | La base de datos |

## La tabla `productos`

| Columna | Tipo | Detalle |
|---|---|---|
| `id` | INTEGER | Clave primaria, autoincremental |
| `nombre` | TEXT | Obligatorio |
| `descripcion` | TEXT | Opcional |
| `cantidad` | INTEGER | Obligatorio |
| `precio` | REAL | Obligatorio |
| `categoria` | TEXT | Opcional |

## Algunos detalles

- Las operaciones que modifican datos (registrar, actualizar y eliminar) están protegidas con `try/except` y `rollback`: si algo falla, los cambios se deshacen y la base no queda a medias.
- Lo que se escribe se valida: no deja campos obligatorios vacíos, ni cantidades negativas, ni precios inválidos. El precio acepta coma o punto (`1500,50` o `1500.50`).
- Las categorías no tienen tabla propia: son un texto dentro de cada producto. Al registrar se muestran las que ya existen para elegir una o escribir una nueva.
