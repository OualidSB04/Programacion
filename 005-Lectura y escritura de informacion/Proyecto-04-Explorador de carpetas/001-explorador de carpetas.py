import os

# Datos de inicio
carpeta = ""
tamano_total = 0

# Entrada de información
print("Programa explorador de carpetas")
print("(c) 2025 Jose Vicente Carratalá")
carpeta = input("Indica una carpeta a explorar (ej . para la actual): ")

# Realización: recorro el contenido de la carpeta
print("-----------------------------")
print("Contenido de:", carpeta)

try:
  elementos = os.listdir(carpeta)
  for elemento in elementos:
    # Construyo la ruta completa uniendo carpeta + nombre
    ruta = os.path.join(carpeta, elemento)
    if os.path.isfile(ruta):
      tamano = os.path.getsize(ruta)
      tamano_total = tamano_total + tamano
      print("ARCHIVO:", elemento, "-", tamano, "bytes")
    else:
      print("CARPETA:", elemento)

  # Salida de resultados
  print("-----------------------------")
  print("Tamaño total de los archivos:", tamano_total, "bytes")
except:
  print("No se ha podido leer esa carpeta")
