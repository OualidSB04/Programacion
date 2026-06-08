import math as matematicas

# Datos de inicio
radio = 0.0
lado = 0.0
area_circulo = 0.0
perimetro_circulo = 0.0
diagonal_cuadrado = 0.0

# Entrada de información
radio = float(input("Introduce el radio del círculo: "))
lado = float(input("Introduce el lado del cuadrado: "))

# Realización de cálculos usando propiedades y métodos del objeto math
# matematicas.pi es una propiedad; matematicas.sqrt y matematicas.pow son métodos
area_circulo = matematicas.pi * matematicas.pow(radio, 2)
perimetro_circulo = 2 * matematicas.pi * radio
diagonal_cuadrado = lado * matematicas.sqrt(2)

# Salida de resultados
print("-----------------------------")
print("Valor de PI:", matematicas.pi)
print("Área del círculo:", area_circulo)
print("Perímetro del círculo:", perimetro_circulo)
print("Diagonal del cuadrado:", diagonal_cuadrado)
print("Área redondeada al alza:", matematicas.ceil(area_circulo))
