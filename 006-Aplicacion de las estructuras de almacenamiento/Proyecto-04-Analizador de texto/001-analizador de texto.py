# Datos de inicio
frase = ""
contador_palabras = {}   # Diccionario palabra -> número de veces

# Entrada de información
frase = input("Escribe una frase: ")

# Realización de cálculos
# Una cadena es una colección, así que len cuenta sus caracteres
numero_caracteres = len(frase)

# Separo la frase en palabras usando split
palabras = frase.lower().split(" ")
numero_palabras = len(palabras)

# Cuento cuántas veces aparece cada palabra usando un diccionario
for palabra in palabras:
  if palabra in contador_palabras:
    contador_palabras[palabra] = contador_palabras[palabra] + 1
  else:
    contador_palabras[palabra] = 1

# Salida de resultados
print("-----------------------------")
print("Número de caracteres:", numero_caracteres)
print("Número de palabras:", numero_palabras)
print("--- Repeticiones de cada palabra ---")
for palabra in contador_palabras:
  print(palabra, "->", contador_palabras[palabra])
