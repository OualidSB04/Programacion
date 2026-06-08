def haceRetirada(saldo, cantidad):
  
  # El chivato: la cantidad nunca debería ser negativa
  assert cantidad >= 0, "La cantidad no puede ser negativa"
  if cantidad <= saldo:
    saldo = saldo - cantidad
  else:
    print("No tienes saldo suficiente")
  return saldo

# Datos de inicio
saldo = 1000.0
opcion = ""

# Estructura de repetición: el menú se repite hasta que el usuario sale
while opcion != "salir":
  print("-----------------------------")
  print("Saldo actual:", saldo)
  opcion = input("¿Qué quieres hacer? (ingresar/retirar/salir): ")

  if opcion == "ingresar":
    try:
      cantidad = float(input("¿Cuánto quieres ingresar?: "))
      saldo = saldo + cantidad
    except:
      print("Eso no es una cantidad válida")
  elif opcion == "retirar":
    try:
      cantidad = float(input("¿Cuánto quieres retirar?: "))
      saldo = haceRetirada(saldo, cantidad)
    except:
      print("Eso no es una cantidad válida")

# Salida de resultados
print("-----------------------------")
print("Gracias por usar el cajero. Saldo final:", saldo)
