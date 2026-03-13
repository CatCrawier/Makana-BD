import mysql.connector
from mysql.connector import Error
from datetime import datetime

CONFIG = {
    "host":     "localhost",
    "port":     3306,
    "user":     "root",
    "password": "",
    "database": "makana_pizza"
}

def conectar():
    try:
        conn = mysql.connector.connect(**CONFIG)
        return conn
    except Error as e:
        print(f"[ERROR] No se pudo conectar: {e}")
        return None


def _seleccionar_de_lista(lista, mensaje):
    sel = input(f"\n  {mensaje}: ").strip()
    if sel.isdigit():
        idx = int(sel) - 1
        if 0 <= idx < len(lista):
            return lista[idx][0]
    print("[AVISO] Número no válido.")
    return None


def listar_categorias():
    conn = conectar()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("SELECT categoria_id, nombre FROM categorias ORDER BY categoria_id")
    categorias = cursor.fetchall()
    print("\n── CATEGORÍAS ──────────────────────────")
    for i, cat in enumerate(categorias, 1):
        print(f"  [{i}] {cat[1]}")
    conn.close()
    return categorias

def agregar_categoria(nombre, descripcion=""):
    conn = conectar()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO categorias (nombre, descripcion) VALUES (%s, %s)",
        (nombre, descripcion)
    )
    conn.commit()
    print(f"[OK] Categoría '{nombre}' agregada.")
    conn.close()

def eliminar_categoria(categoria_id):
    conn = conectar()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("DELETE FROM categorias WHERE categoria_id = %s", (categoria_id,))
    conn.commit()
    print(f"[OK] Categoría {categoria_id} eliminada.")
    conn.close()


def listar_productos(categoria_id=None):
    conn = conectar()
    if not conn: return
    cursor = conn.cursor()
    if categoria_id:
        cursor.execute("""
            SELECT p.producto_id, c.nombre, p.nombre, p.precio, p.precio_combo, p.disponible
            FROM productos p JOIN categorias c ON p.categoria_id = c.categoria_id
            WHERE p.categoria_id = %s ORDER BY p.producto_id
        """, (categoria_id,))
    else:
        cursor.execute("""
            SELECT p.producto_id, c.nombre, p.nombre, p.precio, p.precio_combo, p.disponible
            FROM productos p JOIN categorias c ON p.categoria_id = c.categoria_id
            ORDER BY c.categoria_id, p.producto_id
        """)
    productos = cursor.fetchall()
    print("\n── PRODUCTOS ───────────────────────────")
    for i, p in enumerate(productos, 1):
        combo = f" | Combo: ${p[4]:,.0f}" if p[4] else ""
        estado = "✓" if p[5] else "✗"
        print(f"  [{i}] {p[1]} > {p[2]} — ${p[3]:,.0f}{combo} [{estado}]")
    conn.close()
    return productos

def agregar_producto(categoria_id, nombre, precio, precio_combo=None, precio_grande=None, descripcion=""):
    conn = conectar()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO productos (categoria_id, nombre, descripcion, precio, precio_combo, precio_grande)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (categoria_id, nombre, descripcion, precio, precio_combo, precio_grande))
    conn.commit()
    print(f"[OK] Producto '{nombre}' agregado.")
    conn.close()

def actualizar_precio(producto_id, nuevo_precio, nuevo_precio_combo=None):
    conn = conectar()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE productos SET precio = %s, precio_combo = %s WHERE producto_id = %s",
        (nuevo_precio, nuevo_precio_combo, producto_id)
    )
    conn.commit()
    print(f"[OK] Precio del producto {producto_id} actualizado a ${nuevo_precio:,.0f}.")
    conn.close()

def cambiar_disponibilidad(producto_id, disponible: bool):
    conn = conectar()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE productos SET disponible = %s WHERE producto_id = %s",
        (int(disponible), producto_id)
    )
    conn.commit()
    estado = "disponible" if disponible else "no disponible"
    print(f"[OK] Producto {producto_id} marcado como {estado}.")
    conn.close()

def eliminar_producto(producto_id):
    conn = conectar()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("DELETE FROM productos WHERE producto_id = %s", (producto_id,))
    conn.commit()
    print(f"[OK] Producto {producto_id} eliminado.")
    conn.close()


def listar_clientes():
    conn = conectar()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("SELECT cliente_id, nombre, telefono, direccion FROM clientes ORDER BY nombre")
    clientes = cursor.fetchall()
    print("\n── CLIENTES ────────────────────────────")
    for i, c in enumerate(clientes, 1):
        print(f"  [{i}] {c[1]} | Tel: {c[2]} | Dir: {c[3]}")
    conn.close()
    return clientes

def agregar_cliente(nombre, telefono, direccion=""):
    conn = conectar()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO clientes (nombre, telefono, direccion) VALUES (%s, %s, %s)",
        (nombre, telefono, direccion)
    )
    conn.commit()
    cliente_id = cursor.lastrowid
    print(f"[OK] Cliente '{nombre}' registrado con ID {cliente_id}.")
    conn.close()
    return cliente_id

def actualizar_cliente(cliente_id, nombre=None, telefono=None, direccion=None):
    conn = conectar()
    if not conn: return
    cursor = conn.cursor()
    campos = []
    valores = []
    if nombre:    campos.append("nombre = %s");    valores.append(nombre)
    if telefono:  campos.append("telefono = %s");  valores.append(telefono)
    if direccion: campos.append("direccion = %s"); valores.append(direccion)
    if not campos:
        print("[AVISO] No hay campos para actualizar.")
        return
    valores.append(cliente_id)
    cursor.execute(f"UPDATE clientes SET {', '.join(campos)} WHERE cliente_id = %s", valores)
    conn.commit()
    print(f"[OK] Cliente {cliente_id} actualizado.")
    conn.close()

def eliminar_cliente(cliente_id):
    conn = conectar()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("DELETE FROM clientes WHERE cliente_id = %s", (cliente_id,))
    conn.commit()
    print(f"[OK] Cliente {cliente_id} eliminado.")
    conn.close()


def registrar_pedido(cliente_id, canal, productos_lista, notas=""):
    conn = conectar()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO pedidos (cliente_id, canal, notas)
        VALUES (%s, %s, %s)
    """, (cliente_id, canal, notas))
    pedido_id = cursor.lastrowid
    total = 0
    for item in productos_lista:
        subtotal = item["cantidad"] * item["precio"]
        total += subtotal
        cursor.execute("""
            INSERT INTO detalle_pedidos (pedido_id, producto_id, cantidad, precio_unitario)
            VALUES (%s, %s, %s, %s)
        """, (pedido_id, item["producto_id"], item["cantidad"], item["precio"]))
    cursor.execute("UPDATE pedidos SET total = %s WHERE pedido_id = %s", (total, pedido_id))
    conn.commit()
    print(f"[OK] Pedido #{pedido_id} registrado. Total: ${total:,.0f}")
    conn.close()
    return pedido_id

def listar_pedidos(estado=None, fecha=None):
    conn = conectar()
    if not conn: return
    cursor = conn.cursor()
    query = """
        SELECT p.pedido_id, c.nombre, p.canal, p.estado, p.total, p.fecha
        FROM pedidos p JOIN clientes c ON p.cliente_id = c.cliente_id
        WHERE p.eliminado = 0
    """
    valores = []
    if estado:
        query += " AND p.estado = %s"
        valores.append(estado)
    if fecha:
        query += " AND DATE(p.fecha) = %s"
        valores.append(fecha)
    query += " ORDER BY p.fecha ASC"
    cursor.execute(query, valores)
    pedidos = cursor.fetchall()
    print("\n── PEDIDOS ─────────────────────────────")
    for i, p in enumerate(pedidos, 1):
        print(f"  [{i}] {p[1]} | {p[2]} | {p[3]} | ${p[4]:,.0f} | {p[5]}")
    conn.close()
    return pedidos

def ver_detalle_pedido(pedido_id):
    conn = conectar()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("""
        SELECT pr.nombre, d.cantidad, d.precio_unitario, d.subtotal
        FROM detalle_pedidos d JOIN productos pr ON d.producto_id = pr.producto_id
        WHERE d.pedido_id = %s
    """, (pedido_id,))
    detalles = cursor.fetchall()
    print(f"\n── DETALLE PEDIDO #{pedido_id} ──────────────")
    for d in detalles:
        print(f"  {d[0]} x{d[1]} — ${d[2]:,.0f} c/u = ${d[3]:,.0f}")
    conn.close()

def actualizar_estado_pedido(pedido_id, nuevo_estado):
    estados = ['pendiente', 'en_preparacion', 'listo', 'entregado', 'cancelado']
    if nuevo_estado not in estados:
        print(f"[ERROR] Estado inválido. Opciones: {estados}")
        return
    conn = conectar()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE pedidos SET estado = %s WHERE pedido_id = %s",
        (nuevo_estado, pedido_id)
    )
    conn.commit()
    print(f"[OK] Pedido #{pedido_id} actualizado a '{nuevo_estado}'.")
    conn.close()

def cancelar_pedido(pedido_id):
    actualizar_estado_pedido(pedido_id, 'cancelado')

def eliminar_pedido(pedido_id):
    conn = conectar()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("SELECT estado FROM pedidos WHERE pedido_id = %s", (pedido_id,))
    row = cursor.fetchone()
    if not row:
        print(f"[ERROR] Pedido #{pedido_id} no encontrado.")
        conn.close()
        return
    if row[0] not in ('entregado', 'cancelado'):
        print(f"[AVISO] Solo se pueden eliminar pedidos con estado 'entregado' o 'cancelado'. Estado actual: {row[0]}")
        conn.close()
        return
    cursor.execute("UPDATE pedidos SET eliminado = 1 WHERE pedido_id = %s", (pedido_id,))
    conn.commit()
    print(f"[OK] Pedido #{pedido_id} eliminado del listado. Los datos se conservan en el historial.")
    conn.close()


def listar_promociones():
    conn = conectar()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("SELECT promo_id, titulo, descripcion, activa FROM promociones")
    promos = cursor.fetchall()
    print("\n── PROMOCIONES ─────────────────────────")
    for i, p in enumerate(promos, 1):
        estado = "Activa" if p[3] else "Inactiva"
        print(f"  [{i}] {p[1]} | {estado}")
        print(f"       {p[2]}")
    conn.close()
    return promos

def agregar_promocion(titulo, descripcion, fecha_inicio=None, fecha_fin=None):
    conn = conectar()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO promociones (titulo, descripcion, fecha_inicio, fecha_fin)
        VALUES (%s, %s, %s, %s)
    """, (titulo, descripcion, fecha_inicio, fecha_fin))
    conn.commit()
    print(f"[OK] Promoción '{titulo}' agregada.")
    conn.close()

def desactivar_promocion(promo_id):
    conn = conectar()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("UPDATE promociones SET activa = 0 WHERE promo_id = %s", (promo_id,))
    conn.commit()
    print(f"[OK] Promoción {promo_id} desactivada.")
    conn.close()


def reporte_ventas_por_dia(fecha=None):
    conn = conectar()
    if not conn: return
    cursor = conn.cursor()
    if not fecha:
        fecha = datetime.today().strftime('%Y-%m-%d')
    cursor.execute("""
        SELECT COUNT(*) AS pedidos, SUM(total) AS total_ventas
        FROM pedidos WHERE DATE(fecha) = %s AND estado != 'cancelado'
        AND estado = 'entregado'
    """, (fecha,))
    resultado = cursor.fetchone()
    print(f"\n── REPORTE DEL {fecha} ──────────────────")
    print(f"  Pedidos:      {resultado[0]}")
    print(f"  Total ventas: ${resultado[1]:,.0f}" if resultado[1] else "  Total ventas: $0")
    conn.close()

def reporte_productos_mas_vendidos(limite=10):
    conn = conectar()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("""
        SELECT pr.nombre, SUM(d.cantidad) AS total_vendido, SUM(d.subtotal) AS ingresos
        FROM detalle_pedidos d JOIN productos pr ON d.producto_id = pr.producto_id
        JOIN pedidos p ON d.pedido_id = p.pedido_id
        WHERE p.estado = 'entregado'
        GROUP BY pr.producto_id ORDER BY total_vendido DESC LIMIT %s
    """, (limite,))
    productos = cursor.fetchall()
    print(f"\n── TOP {limite} PRODUCTOS MÁS VENDIDOS ────")
    for i, p in enumerate(productos, 1):
        print(f"  {i}. {p[0]} — {p[1]} unidades — ${p[2]:,.0f}")
    conn.close()

def reporte_clientes_frecuentes(limite=5):
    conn = conectar()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("""
        SELECT c.nombre, COUNT(p.pedido_id) AS total_pedidos, SUM(p.total) AS total_gastado
        FROM pedidos p JOIN clientes c ON p.cliente_id = c.cliente_id
        WHERE p.estado = 'entregado'
        GROUP BY p.cliente_id ORDER BY total_pedidos DESC LIMIT %s
    """, (limite,))
    clientes = cursor.fetchall()
    print(f"\n── TOP {limite} CLIENTES FRECUENTES ────────")
    for i, c in enumerate(clientes, 1):
        print(f"  {i}. {c[0]} — {c[1]} pedidos — ${c[2]:,.0f} gastado")
    conn.close()


def menu():
    while True:
        print("""
╔══════════════════════════════════════╗
║     MAKANÁ PIZZA — GESTOR BD         ║
╠══════════════════════════════════════╣
║  1. Categorías                       ║
║  2. Productos (menú)                 ║
║  3. Clientes                         ║
║  4. Pedidos                          ║
║  5. Promociones                      ║
║  6. Reportes                         ║
║  0. Salir                            ║
╚══════════════════════════════════════╝""")
        opcion = input("  Elige una opción: ").strip()

        if opcion == "1":
            while True:
                print("""
  ── CATEGORÍAS ─────────────────────────
    1. Ver categorías
    2. Agregar categoría
    3. Eliminar categoría
    0. Volver""")
                sub = input("  Elige una opción: ").strip()
                if sub == "1":
                    listar_categorias()
                elif sub == "2":
                    nombre = input("  Nombre de la categoría: ").strip()
                    descripcion = input("  Descripción (Enter para omitir): ").strip()
                    if nombre:
                        agregar_categoria(nombre, descripcion)
                    else:
                        print("[AVISO] El nombre no puede estar vacío.")
                elif sub == "3":
                    cats = listar_categorias()
                    real_id = _seleccionar_de_lista(cats, "Nº de la categoría a eliminar")
                    if real_id:
                        confirmar = input("  ¿Seguro? (s/n): ").strip().lower()
                        if confirmar == "s":
                            eliminar_categoria(real_id)
                        else:
                            print("[AVISO] Operación cancelada.")
                elif sub == "0":
                    break
                else:
                    print("[AVISO] Opción no válida.")

        elif opcion == "2":
            while True:
                print("""
  ── PRODUCTOS ──────────────────────────
    1. Ver todos los productos
    2. Filtrar por categoría
    3. Agregar producto
    4. Actualizar precio
    5. Marcar disponible / no disponible
    6. Eliminar producto
    0. Volver""")
                sub = input("  Elige una opción: ").strip()
                if sub == "1":
                    listar_productos()
                elif sub == "2":
                    cats = listar_categorias()
                    real_id = _seleccionar_de_lista(cats, "Nº de la categoría")
                    if real_id:
                        listar_productos(categoria_id=real_id)
                elif sub == "3":
                    cats = listar_categorias()
                    cat_real = _seleccionar_de_lista(cats, "Nº de la categoría")
                    if cat_real:
                        nombre = input("  Nombre del producto: ").strip()
                        precio = input("  Precio: ").strip()
                        precio_combo = input("  Precio combo (Enter para omitir): ").strip()
                        precio_grande = input("  Precio grande (Enter para omitir): ").strip()
                        descripcion = input("  Descripción (Enter para omitir): ").strip()
                        if nombre and precio.isdigit():
                            agregar_producto(
                                cat_real, nombre, int(precio),
                                int(precio_combo) if precio_combo.isdigit() else None,
                                int(precio_grande) if precio_grande.isdigit() else None,
                                descripcion
                            )
                        else:
                            print("[AVISO] Nombre y precio son obligatorios.")
                elif sub == "4":
                    prods = listar_productos()
                    prod_real = _seleccionar_de_lista(prods, "Nº del producto a actualizar")
                    if prod_real:
                        nuevo_precio = input("  Nuevo precio: ").strip()
                        nuevo_combo = input("  Nuevo precio combo (Enter para omitir): ").strip()
                        if nuevo_precio.isdigit():
                            actualizar_precio(
                                prod_real, int(nuevo_precio),
                                int(nuevo_combo) if nuevo_combo.isdigit() else None
                            )
                        else:
                            print("[AVISO] Precio inválido.")
                elif sub == "5":
                    prods = listar_productos()
                    prod_real = _seleccionar_de_lista(prods, "Nº del producto")
                    if prod_real:
                        estado = input("  ¿Disponible? (s/n): ").strip().lower()
                        if estado in ("s", "n"):
                            cambiar_disponibilidad(prod_real, estado == "s")
                        else:
                            print("[AVISO] Responde s o n.")
                elif sub == "6":
                    prods = listar_productos()
                    prod_real = _seleccionar_de_lista(prods, "Nº del producto a eliminar")
                    if prod_real:
                        confirmar = input("  ¿Seguro? (s/n): ").strip().lower()
                        if confirmar == "s":
                            eliminar_producto(prod_real)
                        else:
                            print("[AVISO] Operación cancelada.")
                elif sub == "0":
                    break
                else:
                    print("[AVISO] Opción no válida.")
        elif opcion == "3":
            while True:
                print("""
  ── CLIENTES ───────────────────────────
    1. Ver clientes
    2. Agregar cliente
    3. Actualizar cliente
    4. Eliminar cliente
    0. Volver""")
                sub = input("  Elige una opción: ").strip()
                if sub == "1":
                    listar_clientes()
                elif sub == "2":
                    nombre = input("  Nombre completo: ").strip()
                    telefono = input("  Teléfono: ").strip()
                    direccion = input("  Dirección (Enter para omitir): ").strip()
                    if nombre and telefono:
                        agregar_cliente(nombre, telefono, direccion)
                    else:
                        print("[AVISO] Nombre y teléfono son obligatorios.")
                elif sub == "3":
                    clis = listar_clientes()
                    cli_real = _seleccionar_de_lista(clis, "Nº del cliente a actualizar")
                    if cli_real:
                        nombre = input("  Nuevo nombre (Enter para omitir): ").strip()
                        telefono = input("  Nuevo teléfono (Enter para omitir): ").strip()
                        direccion = input("  Nueva dirección (Enter para omitir): ").strip()
                        actualizar_cliente(cli_real,
                            nombre or None, telefono or None, direccion or None)
                elif sub == "4":
                    clis = listar_clientes()
                    cli_real = _seleccionar_de_lista(clis, "Nº del cliente a eliminar")
                    if cli_real:
                        confirmar = input("  ¿Seguro? (s/n): ").strip().lower()
                        if confirmar == "s":
                            eliminar_cliente(cli_real)
                        else:
                            print("[AVISO] Operación cancelada.")
                elif sub == "0":
                    break
                else:
                    print("[AVISO] Opción no válida.")

        elif opcion == "4":
            while True:
                print("""
  ── PEDIDOS ────────────────────────────
    1. Ver todos los pedidos
    2. Filtrar por estado
    3. Filtrar por fecha
    4. Ver detalle de un pedido
    5. Registrar pedido nuevo
    6. Actualizar estado de pedido
    7. Cancelar pedido
    8. Eliminar pedido
    0. Volver""")
                sub = input("  Elige una opción: ").strip()
                if sub == "1":
                    listar_pedidos()
                elif sub == "2":
                    print("  Estados: pendiente, en_preparacion, listo, entregado, cancelado")
                    estado = input("  Estado: ").strip()
                    listar_pedidos(estado=estado)
                elif sub == "3":
                    fecha = input("  Fecha (YYYY-MM-DD): ").strip()
                    listar_pedidos(fecha=fecha)
                elif sub == "4":
                    peds = listar_pedidos()
                    ped_real = _seleccionar_de_lista(peds, "Nº del pedido")
                    if ped_real:
                        ver_detalle_pedido(ped_real)
                elif sub == "5":
                    clis = listar_clientes()
                    cli_id = str(_seleccionar_de_lista(clis, "Nº del cliente") or "")
                    print("  Canal: local / domicilio / whatsapp")
                    canal = input("  Canal: ").strip()
                    notas = input("  Notas (Enter para omitir): ").strip()
                    productos_lista = []
                    prods_mostrados = []
                    while True:
                        print("""
  ── AGREGAR PRODUCTO ───────────────────
    1. Ver todos los productos
    2. Filtrar por categoría
    0. Terminar y confirmar pedido""")
                        modo = input("  Opción: ").strip()
                        if modo == "0":
                            break
                        elif modo == "1":
                            prods_mostrados = listar_productos() or []
                        elif modo == "2":
                            cats = listar_categorias()
                            cat_real = _seleccionar_de_lista(cats, "Nº de la categoría")
                            if cat_real:
                                prods_mostrados = listar_productos(categoria_id=cat_real) or []
                            else:
                                continue
                        else:
                            print("[AVISO] Opción no válida.")
                            continue
                        sel_prod = input("\n  Nº del producto a agregar (Enter para omitir): ").strip()
                        if not sel_prod:
                            continue
                        if sel_prod.isdigit():
                            idx = int(sel_prod) - 1
                            if 0 <= idx < len(prods_mostrados):
                                prod_real_id = prods_mostrados[idx][0]
                                cantidad = input("  Cantidad: ").strip()
                                if cantidad.isdigit():
                                    conn_tmp = conectar()
                                    if conn_tmp:
                                        cur_tmp = conn_tmp.cursor()
                                        cur_tmp.execute("SELECT precio, nombre FROM productos WHERE producto_id = %s", (prod_real_id,))
                                        row = cur_tmp.fetchone()
                                        conn_tmp.close()
                                        if row:
                                            productos_lista.append({
                                                "producto_id": prod_real_id,
                                                "cantidad": int(cantidad),
                                                "precio": row[0],
                                                "nombre": row[1]
                                            })
                                            print(f"[OK] {row[1]} x{cantidad} — ${row[0]:,.0f} c/u agregado al pedido.")
                                else:
                                    print("[AVISO] Cantidad inválida.")
                            else:
                                print("[AVISO] Número fuera de rango.")
                        else:
                            print("[AVISO] Ingresa un número válido.")
                    if cli_id.isdigit() and canal in ("local", "domicilio", "whatsapp") and productos_lista:
                        print("\n  ── RESUMEN DEL PEDIDO ─────────────────")
                        total_pedido = 0
                        for item in productos_lista:
                            subtotal = item["cantidad"] * item["precio"]
                            total_pedido += subtotal
                            print(f"  {item['nombre']} x{item['cantidad']} — ${item['precio']:,.0f} c/u = ${subtotal:,.0f}")
                        print(f"  ─────────────────────────────────────")
                        print(f"  TOTAL: ${total_pedido:,.0f}")
                        confirmar = input("\n  ¿Confirmar pedido? (s/n): ").strip().lower()
                        if confirmar == "s":
                            registrar_pedido(int(cli_id), canal, productos_lista, notas)
                        else:
                            print("[AVISO] Pedido no registrado.")
                    else:
                        print("[AVISO] Pedido cancelado. Verifica los datos o agrega al menos un producto.")
                elif sub == "6":
                    peds = listar_pedidos()
                    ped_real = _seleccionar_de_lista(peds, "Nº del pedido")
                    if ped_real:
                        print("  Estados: pendiente, en_preparacion, listo, entregado, cancelado")
                        nuevo_estado = input("  Nuevo estado: ").strip()
                        actualizar_estado_pedido(ped_real, nuevo_estado)
                elif sub == "7":
                    peds = listar_pedidos()
                    ped_real = _seleccionar_de_lista(peds, "Nº del pedido a cancelar")
                    if ped_real:
                        confirmar = input("  ¿Seguro? (s/n): ").strip().lower()
                        if confirmar == "s":
                            cancelar_pedido(ped_real)
                        else:
                            print("[AVISO] Operación cancelada.")
                elif sub == "8":
                    print("  Pedidos entregados:")
                    peds_e = listar_pedidos(estado="entregado") or []
                    print("  Pedidos cancelados:")
                    peds_c = listar_pedidos(estado="cancelado") or []
                    peds_all = peds_e + peds_c
                    ped_real = _seleccionar_de_lista(peds_all, "Nº del pedido a eliminar")
                    if ped_real:
                        confirmar = input("  ¿Seguro? Esto no se puede deshacer (s/n): ").strip().lower()
                        if confirmar == "s":
                            eliminar_pedido(ped_real)
                        else:
                            print("[AVISO] Operación cancelada.")
                elif sub == "0":
                    break
                else:
                    print("[AVISO] Opción no válida.")

        elif opcion == "5":
            while True:
                print("""
  ── PROMOCIONES ────────────────────────
    1. Ver promociones
    2. Agregar promoción
    3. Desactivar promoción
    0. Volver""")
                sub = input("  Elige una opción: ").strip()
                if sub == "1":
                    listar_promociones()
                elif sub == "2":
                    titulo = input("  Título: ").strip()
                    descripcion = input("  Descripción: ").strip()
                    fecha_inicio = input("  Fecha inicio (YYYY-MM-DD, Enter para omitir): ").strip()
                    fecha_fin = input("  Fecha fin (YYYY-MM-DD, Enter para omitir): ").strip()
                    if titulo and descripcion:
                        agregar_promocion(titulo, descripcion,
                            fecha_inicio or None, fecha_fin or None)
                    else:
                        print("[AVISO] Título y descripción son obligatorios.")
                elif sub == "3":
                    promos = listar_promociones()
                    promo_real = _seleccionar_de_lista(promos, "Nº de la promoción a desactivar")
                    if promo_real:
                        confirmar = input("  ¿Seguro? (s/n): ").strip().lower()
                        if confirmar == "s":
                            desactivar_promocion(promo_real)
                        else:
                            print("[AVISO] Operación cancelada.")
                elif sub == "0":
                    break
                else:
                    print("[AVISO] Opción no válida.")

        elif opcion == "6":
            while True:
                print("""
  ── REPORTES ───────────────────────────
    1. Ventas del día
    2. Ventas de una fecha específica
    3. Productos más vendidos
    4. Clientes frecuentes
    0. Volver""")
                sub = input("  Elige una opción: ").strip()
                if sub == "1":
                    reporte_ventas_por_dia()
                elif sub == "2":
                    fecha = input("  Fecha (YYYY-MM-DD): ").strip()
                    reporte_ventas_por_dia(fecha=fecha)
                elif sub == "3":
                    limite = input("  ¿Cuántos productos? (Enter para top 10): ").strip()
                    reporte_productos_mas_vendidos(int(limite) if limite.isdigit() else 10)
                elif sub == "4":
                    limite = input("  ¿Cuántos clientes? (Enter para top 5): ").strip()
                    reporte_clientes_frecuentes(int(limite) if limite.isdigit() else 5)
                elif sub == "0":
                    break
                else:
                    print("[AVISO] Opción no válida.")

        elif opcion == "0":
            print("¡Hasta luego!")
            break
        else:
            print("[AVISO] Opción no válida.")
if __name__ == "__main__":
    menu()