def compruebaIntento(secreto, intento):
  
  if intento > secreto:
    resultado = "alto"
  elif intento < secreto:
    resultado = "bajo"
  else:
    resultado = "acierto"
  return resultado

# Datos de inicio
secreto = 0
intento = -1
intentos = 0

# Entrada de información
secreto = int(input("Jugador 1, escribe el número secreto (1-100): "))

# Limpio un poco la pantalla para que el jugador 2 no vea el número
print("\n" * 30)
print("¡Jugador 2, adivina el número del 1 al 100!")

# Estructura de repetición: pido intentos hasta acertar
while intento != secreto:
  intento = int(input("Tu intento: "))
  intentos = intentos + 1
  pista = compruebaIntento(secreto, intento)
  if pista == "alto":
    print("Demasiado alto, prueba más bajo")
  elif pista == "bajo":
    print("Demasiado bajo, prueba más alto")

# Salida de resultados
print("-----------------------------")
print("¡Acertaste! El número era", secreto)
print("Lo conseguiste en", intentos, "intentos")
