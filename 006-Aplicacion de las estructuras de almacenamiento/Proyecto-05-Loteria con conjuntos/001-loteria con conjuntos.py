import random

# Datos de inicio
mis_numeros = set()       # Conjunto: no admite duplicados
numeros_loteria = set()

# Entrada de información
print("Elige 6 números del 1 al 49 (si repites alguno, no cuenta dos veces)")

# Pido números hasta tener 6 distintos
while len(mis_numeros) < 6:
  numero = int(input("Dame un número (1-49): "))
  if 1 <= numero <= 49:
    mis_numeros.add(numero)
  else:
    print("Ese número está fuera de rango")

# Genero la combinación ganadora al azar (también 6 distintos)
while len(numeros_loteria) < 6:
  numeros_loteria.add(random.randint(1, 49))

# Realización de cálculos: la intersección son los aciertos
aciertos = mis_numeros & numeros_loteria

# Salida de resultados
print("-----------------------------")
print("Tus números:", mis_numeros)
print("Números ganadores:", numeros_loteria)
print("Has acertado:", aciertos)
print("Número de aciertos:", len(aciertos))
