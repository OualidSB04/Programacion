import sqlite3

# Datos de inicio
NOMBRE_BBDD = "empresa.db"
opcion = ""

# Función que prepara la tabla si todavía no existe
def preparaBaseDatos():
  conn = sqlite3.connect(NOMBRE_BBDD)
  cursor = conn.cursor()
  cursor.execute('''
    CREATE TABLE IF NOT EXISTS clientes (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      nombre TEXT,
      apellidos TEXT,
      email TEXT
    )
  ''')
  conn.commit()
  conn.close()


# Me aseguro de que la tabla existe
preparaBaseDatos()

# Bucle de menú
while opcion != "salir":
  print("-----------------------------")
  print("1.- crear cliente")
  print("2.- listar clientes")
  print("3.- actualizar email de un cliente")
  print("4.- borrar cliente")
  print("5.- salir (escribe 'salir')")
  opcion = input("Elige una opción: ")

  # Abro la conexión y el cursor para cada operación
  conn = sqlite3.connect(NOMBRE_BBDD)
  cursor = conn.cursor()

  if opcion == "1":
    nombre = input("Nombre: ")
    apellidos = input("Apellidos: ")
    email = input("Email: ")
    # Uso parámetros (?) para evitar problemas e inyección de SQL
    cursor.execute(
      "INSERT INTO clientes (nombre, apellidos, email) VALUES (?, ?, ?)",
      (nombre, apellidos, email)
    )
    conn.commit()
    print("Cliente creado")
  elif opcion == "2":
    cursor.execute("SELECT * FROM clientes")
    print("--- Clientes ---")
    for fila in cursor.fetchall():
      print(fila)
  elif opcion == "3":
    id_cliente = input("ID del cliente a actualizar: ")
    nuevo_email = input("Nuevo email: ")
    cursor.execute(
      "UPDATE clientes SET email = ? WHERE id = ?",
      (nuevo_email, id_cliente)
    )
    conn.commit()
    print("Cliente actualizado")
  elif opcion == "4":
    id_cliente = input("ID del cliente a borrar: ")
    cursor.execute("DELETE FROM clientes WHERE id = ?", (id_cliente,))
    conn.commit()
    print("Cliente borrado")

  # Cierro la conexión al terminar la operación
  conn.close()

# Salida de resultados
print("-----------------------------")
print("Los datos están guardados en", NOMBRE_BBDD)
