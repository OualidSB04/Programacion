# pip3 install requests --break-system-packages
import requests

# Clase que envuelve la consulta a una web
class ConsultorWeb():
  def __init__(self, url):
    self.url = url

  def consulta(self):
    '''
      Hace la petición a la web
      Salidas: un diccionario con el estado y el tamaño (o el error)
    '''
    try:
      respuesta = requests.get(self.url, timeout=10)
      return {
        "url": respuesta.url,
        "estado": respuesta.status_code,
        "tamano": len(respuesta.text)
      }
    except requests.exceptions.RequestException as e:
      return {"url": self.url, "error": str(e)}


# Datos de inicio
direccion = ""

# Entrada de información
direccion = input("Introduce una URL: ")

# Instancio el consultor y hago la consulta
consultor = ConsultorWeb(direccion)
resultado = consultor.consulta()

# Salida de resultados
print("-----------------------------")
if "error" in resultado:
  print("No se ha podido consultar la web:", resultado["error"])
else:
  print("URL final:", resultado["url"])
  print("Código de estado:", resultado["estado"])
  print("Tamaño de la respuesta:", resultado["tamano"], "caracteres")
