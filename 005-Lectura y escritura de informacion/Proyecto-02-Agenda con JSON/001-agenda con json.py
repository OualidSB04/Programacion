import json

# Datos de inicio
opcion = ""
NOMBRE_ARCHIVO = "agenda.json"

# Función para cargar la agenda desde el archivo JSON
def cargaAgenda():
  try:
    archivo = open(NOMBRE_ARCHIVO, "r")
    datos = json.load(archivo)
    archivo.close()
    return datos
  except:
    # Si el archivo no existe todavía, devuelvo una lista vacía
    return []

# Función para guardar la agenda en el archivo JSON
def guardaAgenda(agenda):
  archivo = open(NOMBRE_ARCHIVO, "w")
  json.dump(agenda, archivo)
  archivo.close()


# Cargo la agenda al arrancar
agenda = cargaAgenda()

# Bucle de menú
while opcion != "salir":
  print("-----------------------------")
  print("1.- añadir contacto")
  print("2.- listar contactos")
  print("3.- salir (escribe 'salir')")
  opcion = input("Elige una opción: ")

  if opcion == "1":
    nombre = input("Nombre: ")
    telefono = input("Teléfono: ")
    # Cada contacto es un diccionario
    contacto = {"nombre": nombre, "telefono": telefono}
    agenda.append(contacto)
    guardaAgenda(agenda)
    print("Contacto guardado")
  elif opcion == "2":
    print("--- Contactos ---")
    for c in agenda:
      print(c["nombre"], "->", c["telefono"])

# Salida de resultados
print("-----------------------------")
print("La agenda tiene", len(agenda), "contactos guardados en", NOMBRE_ARCHIVO)
