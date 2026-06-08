import pickle

# Defino una clase Contacto sencilla
class Contacto():
  def __init__(self, nombre, email):
    self.nombre = nombre
    self.email = email

# Datos de inicio
NOMBRE_ARCHIVO = "contactos.bin"

# Entrada de información
print("Vamos a crear dos contactos y guardarlos en binario")

nombre1 = input("Nombre del primer contacto: ")
email1 = input("Email del primer contacto: ")
nombre2 = input("Nombre del segundo contacto: ")
email2 = input("Email del segundo contacto: ")

# Creo los objetos y los meto en una lista
contactos = []
contactos.append(Contacto(nombre1, email1))
contactos.append(Contacto(nombre2, email2))

# Guardo la lista de objetos en un archivo binario con pickle
archivo = open(NOMBRE_ARCHIVO, "wb")  # wb = write binary
pickle.dump(contactos, archivo)
archivo.close()
print("Contactos guardados en binario")

# Ahora los recupero para comprobar que se han guardado bien
archivo = open(NOMBRE_ARCHIVO, "rb")  # rb = read binary
recuperados = pickle.load(archivo)
archivo.close()

# Salida de resultados
print("-----------------------------")
print("--- Contactos recuperados del archivo ---")
for c in recuperados:
  print(c.nombre, "->", c.email)
