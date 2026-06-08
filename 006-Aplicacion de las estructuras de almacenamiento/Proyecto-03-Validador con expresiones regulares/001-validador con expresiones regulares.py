import re

# Patrones (expresiones regulares)
patron_email = r'^[\w.\-]+@[\w\-]+\.[a-z]{2,}$'
patron_telefono = r'^\d{9}$'          # 9 dígitos
patron_postal = r'^\d{5}$'            # 5 dígitos

# Datos de inicio
email = ""
telefono = ""
postal = ""

# Entrada de información
email = input("Introduce un email: ")
telefono = input("Introduce un teléfono (9 dígitos): ")
postal = input("Introduce un código postal (5 dígitos): ")

# Realización de comprobaciones con re.match
# re.match devuelve None si NO coincide
if re.match(patron_email, email):
  print("El email es válido")
else:
  print("El email NO es válido")

if re.match(patron_telefono, telefono):
  print("El teléfono es válido")
else:
  print("El teléfono NO es válido")

if re.match(patron_postal, postal):
  print("El código postal es válido")
else:
  print("El código postal NO es válido")
