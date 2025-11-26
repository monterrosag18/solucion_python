<!-- NOTAS (en español):
 - A continuación está el contenido original del README traducido para referencia.
 - Revisa que los nombres de archivos CSV y módulos coincidan con el código.
 - Opcional: traducir este README al inglés si prefieres mantener la versión original.
-->

Separa la función principal de la función de prueba, dejando la función principal como punto de entrada.
Importa los módulos `os` y `csv` en la función principal, y llama a las funciones en `test.py`.

He implementado operaciones CRUD en el archivo `test.py`.
He creado los archivos CSV como `products.csv` y `sales.csv`.
Comentarios simples pero claros.

Las funciones de eliminación y ventas por autor aún están pendientes.

## Cambios realizados (detallado)

- Se revisó y limpió el código de `prueba.py` y `main.py` para que las importaciones y llamadas coincidan.
- Se añadió un archivo `prueba_comentado.py` con el código completo comentado línea por línea (en español) para facilitar el aprendizaje.

### Errores detectados y corregidos

1) KeyError al cargar productos:
	- Síntoma: al arrancar el programa daba `KeyError: 'title'` cuando el CSV tenía cabeceras distintas.
	- Solución: `load_books()` ahora obtiene el `id` y los campos usando variantes (por ejemplo `id`, `ID`) y conversiones defensivas para `precio` y `stock`.

2) Inconsistencias en nombres de campos CSV y typo:
	- Síntoma: en el código original había un typo `auhtor` en los campos escritos al CSV.
	- Solución: `guardar_productos()` fue corregido para usar `"author"` como campo.

3) `cargar_ventas()` no robusta / uso confuso de `.get()`:
	- Síntoma: la función original podía fallar si las cabeceras no coincidían exactamente.
	- Solución: se reemplazó por una versión muy simple (fácil de entender) que:
	  - Lee la primera línea como cabecera (split por comas), busca índices por nombres comunes
	  - Lee las filas por posición y convierte tipos con manejo de errores
	  - Nota: esta versión no maneja comas dentro de campos entre comillas; si necesitas eso, usar `csv.reader`/`DictReader` con parsing más avanzado.

4) `reporte_por_autor` y `eliminar_libro`:
	- Síntoma: `reporte_por_autor` intentaba iterar sin llamar a la función `cargar_ventas()` y mezclaba claves `autor`/`author`.
	- Solución: `reporte_por_autor()` ahora llama a `cargar_ventas()` y mapea cada `producto` -> `author` usando el diccionario de productos.
	- `eliminar_libro()` fue corregida para cargar productos, pedir ID, confirmar y eliminar del diccionario (antes llamaba recursivamente de forma incorrecta).

5) Código duplicado/en-mal-ubicado en `main.py`:
	- Síntoma: había bloques duplicados e inserciones de código dentro del menú que rompían las importaciones.
	- Solución: `main.py` se limpió, dejando un `main()` claro que importa y llama a las funciones del módulo `prueba`.

### Archivos añadidos/actualizados

- `prueba_comentado.py`: nuevo, contiene el código comentado línea por línea.
- `prueba.py`: limpiado y corregido (comentarios mínimos añadidos junto al código original cuando fue necesario).
- `main.py`: limpiado y ajustado el menú (se añadió la opción para "Modificar libro").

### Recomendaciones

- Si tus CSV contienen comas dentro de campos (ej: títulos con comas), actualiza `cargar_ventas()` para usar `csv.reader` con manejo de comillas.
- Prueba el flujo: `python3 main.py` — registra un libro, registra una venta y prueba los reportes y la modificación.

Separa la función principal de la función de prueba, dejando la función principal como punto de entrada.
Importa los módulos `os` y `csv` en la función principal, y llama a las funciones en `test.py`.

He implementado operaciones CRUD en el archivo `test.py`.
He creado los archivos CSV como `products.csv` y `sales.csv`.
Comentarios simples pero claros.

Las funciones de eliminación y ventas por autor aún están pendientes.
