import sqlite3

# Datos de inicio
NOMBRE_BBDD = "inventario.db"
opcion = ""

# Función para preparar la tabla
def preparaBaseDatos():
  conn = sqlite3.connect(NOMBRE_BBDD)
  cursor = conn.cursor()
  cursor.execute('''
    CREATE TABLE IF NOT EXISTS productos (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      nombre TEXT,
      stock INTEGER
    )
  ''')
  conn.commit()
  conn.close()


# Entrada de información
preparaBaseDatos()

# Bucle de menú
while opcion != "salir":
  print("-----------------------------")
  print("1.- dar de alta producto")
  print("2.- entrada de stock")
  print("3.- salida de stock")
  print("4.- listar inventario")
  print("5.- ver productos con poco stock (menos de 5)")
  print("6.- salir (escribe 'salir')")
  opcion = input("Elige una opción: ")

  conn = sqlite3.connect(NOMBRE_BBDD)
  cursor = conn.cursor()

  if opcion == "1":
    nombre = input("Nombre del producto: ")
    stock = int(input("Stock inicial: "))
    cursor.execute("INSERT INTO productos (nombre, stock) VALUES (?, ?)", (nombre, stock))
    conn.commit()
    print("Producto dado de alta")
  elif opcion == "2":
    id_producto = input("ID del producto: ")
    cantidad = int(input("¿Cuántas unidades entran?: "))
    cursor.execute("UPDATE productos SET stock = stock + ? WHERE id = ?", (cantidad, id_producto))
    conn.commit()
    print("Stock actualizado")
  elif opcion == "3":
    id_producto = input("ID del producto: ")
    cantidad = int(input("¿Cuántas unidades salen?: "))
    cursor.execute("UPDATE productos SET stock = stock - ? WHERE id = ?", (cantidad, id_producto))
    conn.commit()
    print("Stock actualizado")
  elif opcion == "4":
    cursor.execute("SELECT * FROM productos")
    print("--- Inventario ---")
    for fila in cursor.fetchall():
      print(fila)
  elif opcion == "5":
    cursor.execute("SELECT * FROM productos WHERE stock < 5")
    print("--- Productos con poco stock ---")
    for fila in cursor.fetchall():
      print(fila)

  conn.close()

# Salida de resultados
print("-----------------------------")
print("El inventario está guardado en", NOMBRE_BBDD)
