# Datos de inicio
opcion = ""
NOMBRE_ARCHIVO = "notas.txt"

# Bucle de menú
while opcion != "salir":
  print("-----------------------------")
  print("1.- escribir una nota")
  print("2.- leer todas las notas")
  print("3.- salir (escribe 'salir')")
  opcion = input("Elige una opción: ")

  if opcion == "1":
    nota = input("Escribe tu nota: ")
    # Abro en modo añadir para no borrar lo anterior
    archivo = open(NOMBRE_ARCHIVO, "a")
    archivo.write(nota + "\n")
    archivo.close()
    print("Nota guardada")
  elif opcion == "2":
    print("--- Tus notas ---")
    try:
      archivo = open(NOMBRE_ARCHIVO, "r")
      lineas = archivo.readlines()
      archivo.close()
      for linea in lineas:
        # Quito el salto de línea final al mostrar
        print("-", linea.strip())
    except:
      print("Todavía no hay ninguna nota")

# Salida de resultados
print("-----------------------------")
print("Tus notas se han guardado en", NOMBRE_ARCHIVO)
