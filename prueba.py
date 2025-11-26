import csv
from datetime import datetime
import os

# Archivo CSV usados
product_file = "productos.csv"  # nombre del CSV de productos
sales_file = "ventas.csv"      # nombre del CSV de ventas


def load_books():
    # Lee productos desde `productos.csv` y devuelve un diccionario
    products = {}
    try:
        with open(product_file, newline="", encoding="utf-8") as f:
            lector = csv.DictReader(f)
            for fila in lector:
                # obtener id; si no existe, saltar fila
                pid = fila.get("id") or fila.get("ID") or fila.get("Id")
                if not pid:
                    continue
                # obtener campos (soporta variantes en español/inglés)
                title = fila.get("title") or fila.get("titulo") or fila.get("Título") or ""
                author = fila.get("author") or fila.get("autor") or fila.get("Autor") or ""
                categoria = fila.get("categoria") or fila.get("category") or ""
                # conversiones a número con manejo de errores
                try:
                    precio = float(fila.get("precio", fila.get("price", 0)) or 0)
                except ValueError:
                    precio = 0.0
                try:
                    stock = int(fila.get("stock", 0) or 0)
                except ValueError:
                    stock = 0
                products[pid] = {
                    "title": title,
                    "author": author,
                    "categoria": categoria,
                    "precio": precio,
                    "stock": stock,
                }
    except FileNotFoundError:
        print("No existe productos.csv, se creará vacío.")
    return products


def guardar_productos(productos):
    # Escribe el diccionario de productos en `productos.csv`
    with open(product_file, "w", newline="", encoding="utf-8") as f:
        campos = ["id", "title", "author", "categoria", "precio", "stock"]
        escritor = csv.DictWriter(f, fieldnames=campos)
        escritor.writeheader()
        for producto_id, datos in productos.items():
            fila = {"id": producto_id, **datos}
            escritor.writerow(fila)


def guardar_venta(venta):
    # Añade una venta a `ventas.csv`, crea encabezado si hace falta
    try:
        with open(sales_file, "r", encoding="utf-8") as tmp:
            existe = tmp.readline()
    except FileNotFoundError:
        existe = ""
    with open(sales_file, "a", newline="", encoding="utf-8") as f:
        campos = ["id", "fecha", "cliente", "producto", "cantidad", "descuento", "bruto", "neto"]
        escritor = csv.DictWriter(f, fieldnames=campos)
        if not existe:
            escritor.writeheader()
        escritor.writerow(venta)


def cargar_ventas():
    # Versión muy simple: leer líneas, usar la primera como cabecera y columnas por posición
    ventas = []
    try:
        with open(sales_file, encoding="utf-8") as f:
            lines = [l.strip() for l in f if l.strip()]
        if not lines:
            return ventas
        headers = [h.strip().lower() for h in lines[0].split(',')]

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

        for line in lines[1:]:
            parts = [p.strip() for p in line.split(',')]

            def p(i):
                return parts[i] if i is not None and i < len(parts) else ''

            idv = p(id_i)
            fecha = p(fecha_i)
            cliente = p(cliente_i)
            producto = p(producto_i)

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
        print('[Info] No existe ventas.csv, se creará vacío.')
    return ventas


# Funciones principales del programa


def registrar_producto(productos):
    # Pedir datos por consola y añadir nuevo producto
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


def modificar_producto(productos):
    # Modifica un producto existente; no crea nuevos
    pid = input("ID del producto a modificar: ").strip()
    if not pid:
        print("ID no válido.")
        return
    if pid not in productos:
        print("No existe ese producto. Usa 'Registrar libro' para crear uno.")
        return
    # Mostrar valores actuales y permitir mantener con Enter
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


def registrar_venta(productos):
    # Registrar una venta por consola y actualizar stock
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


def reporte_ingresos():
    # Mostrar suma de bruto y neto de todas las ventas
    ventas = cargar_ventas()
    bruto = sum(v["bruto"] for v in ventas)
    neto = sum(v["neto"] for v in ventas)
    print("\nIngresos Totales:")
    print(f"Bruto: {bruto} ")
    print(f"Neto: {neto} ")
    print(f"Descuentos aplicados: {bruto - neto} ")


def mostrar_libro():
    # Mostrar contenido del CSV de productos
    with open(product_file, "r", encoding="utf-8") as f:
        lector = csv.DictReader(f)
        for fila in lector:
            print(fila)


def reporte_por_autor():
    # Agrupa ventas por autor (usa product_id -> autor desde load_books)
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


def eliminar_libro():
    # Pedir ID y eliminar producto del CSV
    print("\nEliminar producto")
    productos = load_books()
    pid = input("Digita el ID a eliminar: ").strip()
    if pid not in productos:
        print("No existe ese ID.")
        return
    respuesta = input(f"¿Está seguro que desea eliminar '{pid}'? (S/N): ").strip()
    if respuesta.upper() == "S":
        productos.pop(pid, None)
        guardar_productos(productos)
        print("Producto eliminado")
    else:
        print("Eliminación cancelada")
    
    
        
    
    
    
    






