def calculaFahrenheit(celsius):
  
  resultado = celsius * 9 / 5 + 32
  return resultado

def calculaKelvin(celsius):

  resultado = celsius + 273.15
  return resultado

# Datos de inicio
celsius = 0.0

# Entrada de información
celsius = float(input("Introduce una temperatura en Celsius: "))

# Realización de cálculos: llamo a las funciones
grados_fahrenheit = calculaFahrenheit(celsius)
grados_kelvin = calculaKelvin(celsius)

# Salida de resultados
print("-----------------------------")
print(celsius, "ºC son", grados_fahrenheit, "ºF")
print(celsius, "ºC son", grados_kelvin, "K")
