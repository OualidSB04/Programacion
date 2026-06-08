# Creo variables
euros = 0.0
dolares = 0.0
kilometros = 0.0
millas = 0.0
celsius = 0.0
fahrenheit = 0.0

# Constantes de conversión (se escriben en mayúsculas)
CAMBIO_EURO_DOLAR = 1.08
KM_POR_MILLA = 1.60934

# Ahora pido los datos al usuario
# Primero pido las entradas y las convierto a decimal
euros = float(input("Introduce una cantidad en euros: "))
kilometros = float(input("Introduce una distancia en kilómetros: "))
celsius = float(input("Introduce una temperatura en grados Celsius: "))

# Luego realizo los cálculos
dolares = euros * CAMBIO_EURO_DOLAR
millas = kilometros / KM_POR_MILLA
fahrenheit = celsius * 9 / 5 + 32

# Por último expreso una salida
print("-----------------------------")
print(euros, "euros son", dolares, "dólares")
print(kilometros, "km son", millas, "millas")
print(celsius, "ºC son", fahrenheit, "ºF")
