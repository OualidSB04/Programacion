import math as matematicas

# Datos de inicio
capital = 0.0
interes = 0.0
anyos = 0
total_a_devolver = 0.0
intereses_pagados = 0.0

# Entrada de información
capital = float(input("Capital solicitado: "))
interes = float(input("Interés anual en % (ej 5): "))
anyos = int(input("Años para devolverlo: "))

# Realización de cálculos
# Fórmula del interés compuesto: capital * (1 + i) ^ años
factor = 1 + interes / 100
total_a_devolver = capital * matematicas.pow(factor, anyos)
intereses_pagados = total_a_devolver - capital

# Salida de resultados
print("-----------------------------")
print("Capital solicitado:", capital)
print("Total a devolver:", round(total_a_devolver, 2))
print("Intereses pagados:", round(intereses_pagados, 2))
print("Cuota anual aproximada:", round(total_a_devolver / anyos, 2))
