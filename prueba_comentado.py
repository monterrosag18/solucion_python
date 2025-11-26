# Archivo: prueba_comentado.py
# Versión del código con comentarios linea-por-linea en español (compactos)

# importa el módulo para manejar CSV
import csv
# importa la clase datetime para fechas
from datetime import datetime
# importa os (no usado intensamente en este ejemplo)
import os

# Nombre del archivo CSV de productos
product_file = "productos.csv"
# Nombre del archivo CSV de ventas
sales_file = "ventas.csv"

# Define la función para cargar libros desde CSV
def load_books():
    # Inicializa el diccionario que contendrá los productos
    products = {}
    try:
        # Abre el archivo de productos en modo lectura
        with open(product_file, newline="", encoding="utf-8") as f:
            # Crea un DictReader para leer filas como diccionarios
            lector = csv.DictReader(f)
            # Itera cada fila leída
            for fila in lector:
                # Intenta obtener el identificador con distintos nombres posibles
                pid = fila.get("id") or fila.get("ID") or fila.get("Id")
                # Si no hay id, se salta la fila
                if not pid:
                    continue
                # Obtiene título (soporta variantes en español/inglés)
                title = fila.get("title") or fila.get("titulo") or fila.get("Título") or ""
                # Obtiene autor (soporta variantes)
                author = fila.get("author") or fila.get("autor") or fila.get("Autor") or ""
                # Obtiene categoría (soporta variantes)
                categoria = fila.get("categoria") or fila.get("category") or ""
                # Convierte el precio a float, con control de errores
                try:
                    precio = float(fila.get("precio", fila.get("price", 0)) or 0)
                except ValueError:
                    precio = 0.0
                # Convierte el stock a int, con control de errores
                try:
                    stock = int(fila.get("stock", 0) or 0)
                except ValueError:
                    stock = 0
                # Guarda el producto en el diccionario con su id
                products[pid] = {
                    "title": title,
                    "author": author,
                    "categoria": categoria,
                    "precio": precio,
                    "stock": stock,
                }
    except FileNotFoundError:
        # Mensaje si el archivo no existe
        print("No existe productos.csv, se creará vacío.")
    # Retorna el diccionario de productos
    return products

# Funcion para guardar productos en CSV
def guardar_productos(productos):
    # Abre el archivo en modo escritura (sobrescribe)
    with open(product_file, "w", newline="", encoding="utf-8") as f:
        # Definición de campos en el CSV
        campos = ["id", "title", "author", "categoria", "precio", "stock"]
        # Crea un escritor de diccionarios con esos campos
        escritor = csv.DictWriter(f, fieldnames=campos)
        # Escribe el encabezado
        escritor.writeheader()
        # Itera y escribe cada producto
        for producto_id, datos in productos.items():
            fila = {"id": producto_id, **datos}
            escritor.writerow(fila)

# Funcion para añadir una venta al CSV
def guardar_venta(venta):
    # Comprueba si el archivo existe escribiendo encabezado solo si hace falta
    try:
        with open(sales_file, "r", encoding="utf-8") as tmp:
            existe = tmp.readline()
    except FileNotFoundError:
        existe = ""
    # Abre en modo "append" para añadir la nueva fila
    with open(sales_file, "a", newline="", encoding="utf-8") as f:
        campos = ["id", "fecha", "cliente", "producto", "cantidad", "descuento", "bruto", "neto"]
        escritor = csv.DictWriter(f, fieldnames=campos)
        # Si no existe contenido, escribe cabecera
        if not existe:
            escritor.writeheader()
        # Escribe la venta recibida
        escritor.writerow(venta)

# Funcion para cargar ventas (versión muy simple, por posiciones)
def cargar_ventas():
    # Lista que contendrá las ventas leídas
    ventas = []
    try:
        # Abrir y leer líneas no vacías
        with open(sales_file, encoding="utf-8") as f:
            lines = [l.strip() for l in f if l.strip()]
        # Si no hay líneas, retorna lista vacía
        if not lines:
            return ventas
        # Primera línea = cabecera
        headers = [h.strip().lower() for h in lines[0].split(',')]
        # Busca índices por nombres posibles
        def idx(*names):
            for n in names:
                n = n.lower()
                if n in headers:
                    return headers.index(n)
            return None
        id_i = idx('id')
        fecha_i = idx('fecha', 'date')
        cliente_i = idx('cliente', 'customer')
        producto_i = idx('producto', 'product')
        cantidad_i = idx('cantidad', 'quantity')
        descuento_i = idx('descuento', 'discount')
        bruto_i = idx('bruto', 'gross')
        neto_i = idx('neto', 'net')
        # Procesa cada fila posterior a la cabecera
        for line in lines[1:]:
            parts = [p.strip() for p in line.split(',')]
            # función auxiliar para obtener parte por índice
            def p(i):
                return parts[i] if i is not None and i < len(parts) else ''
            # extrae valores por posición
            idv = p(id_i)
            fecha = p(fecha_i)
            cliente = p(cliente_i)
            producto = p(producto_i)
            # convierte tipos numéricos con manejo de errores
            try:
                cantidad = int(p(cantidad_i)) if p(cantidad_i) else 0
            except Exception:
                cantidad = 0
            try:
                descuento = float(p(descuento_i)) if p(descuento_i) else 0.0
            except Exception:
                descuento = 0.0
            try:
                bruto = float(p(bruto_i)) if p(bruto_i) else 0.0
            except Exception:
                bruto = 0.0
            try:
                neto = float(p(neto_i)) if p(neto_i) else 0.0
            except Exception:
                neto = 0.0
            # añade la venta a la lista
            ventas.append({
                'id': idv,
                'fecha': fecha,
                'cliente': cliente,
                'producto': producto,
                'cantidad': cantidad,
                'descuento': descuento,
                'bruto': bruto,
                'neto': neto,
            })
    except FileNotFoundError:
        # Si no existe el archivo, informar y devolver lista vacía
        print('[Info] No existe ventas.csv, se creará vacío.')
    return ventas

# Función para registrar un producto nuevo (por consola)
def registrar_producto(productos):
    # Pide ID, valida que no exista y solicita datos
    pid = input("ID: ")
    if pid in productos:
        print("Ya existe ese ID.")
        return
    title = input("Título: ")
    author = input("Autor: ")
    categoria = input("Categoría: ")
    precio = float(input("Precio: "))
    stock = int(input("Stock: "))
    productos[pid] = {"title": title, "author": author, "categoria": categoria, "precio": precio, "stock": stock}
    guardar_productos(productos)
    print("Producto guardado en CSV.")

# Función para registrar una venta (por consola)
def registrar_venta(productos):
    cliente = input("Cliente: ")
    pid = input("ID producto: ")
    if pid not in productos:
        print("No existe ese producto.")
        return
    cantidad = int(input("Cantidad: "))
    if cantidad > productos[pid]["stock"]:
        print("Stock insuficiente.")
        return
    descuento = input("Descuento (ej: 0.1 o 10): ")
    if descuento:
        descuento = float(descuento)
        if descuento > 1:
            descuento = descuento / 100
    else:
        descuento = 0
    precio_unit = productos[pid]["precio"]
    bruto = precio_unit * cantidad
    neto = bruto * (1 - descuento)
    venta = {
        "id": f"S{len(cargar_ventas())+1:03d}",
        "fecha": datetime.now().strftime("%Y-%m-%d"),
        "cliente": cliente,
        "producto": pid,
        "cantidad": cantidad,
        "descuento": descuento,
        "bruto": round(bruto, 2),
        "neto": round(neto, 2),
    }
    guardar_venta(venta)
    productos[pid]["stock"] -= cantidad
    guardar_productos(productos)
    print("Venta registrada en CSV.")

# Muestra resumen de ingresos
def reporte_ingresos():
    ventas = cargar_ventas()
    bruto = sum(v["bruto"] for v in ventas)
    neto = sum(v["neto"] for v in ventas)
    print("\nIngresos Totales:")
    print(f"Bruto: {bruto} ")
    print(f"Neto: {neto} ")
    print(f"Descuentos aplicados: {bruto - neto} ")

# Muestra el inventario leyendo el CSV
def mostrar_libro():
    with open(product_file, "r", encoding="utf-8") as f:
        lector = csv.DictReader(f)
        for fila in lector:
            print(fila)

# Reporte de ventas agrupado por autor
def reporte_por_autor():
    print("\nVentas agrupadas por autor:")
    ventas = cargar_ventas()
    if not ventas:
        print("No hay ventas registradas")
        return
    productos = load_books()
    resumen = {}
    for v in ventas:
        pid = v.get("producto")
        autor = productos.get(pid, {}).get("author", "Desconocido")
        if autor not in resumen:
            resumen[autor] = {"bruto": 0, "neto": 0, "unidades": 0}
        resumen[autor]["bruto"] += v.get("bruto", 0)
        resumen[autor]["neto"] += v.get("neto", 0)
        resumen[autor]["unidades"] += v.get("cantidad", 0)
    for autor, datos in resumen.items():
        print(f"Autor: {autor} | Unidades: {datos['unidades']} | Bruto: ${datos['bruto']} | Neto: ${datos['neto']}")

# Modificar un producto existente
def modificar_producto(productos):
    print("\nModificar producto")
    productos = load_books()
    pid = input("ID del producto a modificar: ").strip()
    if not pid:
        print("ID no válido.")
        return
    if pid not in productos:
        print("No existe ese producto. Usa 'Registrar libro' para crear uno.")
        return
    print(f"Producto actual: {productos[pid]}")
    title = input(f"Título [{productos[pid]['title']}]: ").strip() or productos[pid]['title']
    author = input(f"Autor [{productos[pid]['author']}]: ").strip() or productos[pid]['author']
    categoria = input(f"Categoría [{productos[pid].get('categoria','')}]: ").strip() or productos[pid].get('categoria','')
    try:
        precio_in = input(f"Precio [{productos[pid]['precio']}]: ").strip()
        precio = float(precio_in) if precio_in else productos[pid]['precio']
    except Exception:
        precio = productos[pid]['precio']
    try:
        stock_in = input(f"Stock [{productos[pid]['stock']}]: ").strip()
        stock = int(stock_in) if stock_in else productos[pid]['stock']
    except Exception:
        stock = productos[pid]['stock']
    productos[pid] = {"title": title, "author": author, "categoria": categoria, "precio": precio, "stock": stock}
    guardar_productos(productos)
    print("Producto modificado.")
