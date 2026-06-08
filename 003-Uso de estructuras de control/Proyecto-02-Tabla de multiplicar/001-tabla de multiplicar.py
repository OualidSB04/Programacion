# Datos de inicio
numero = 0
todas = ""

# Entrada de información
numero = int(input("¿De qué número quieres la tabla?: "))
todas = input("¿Quieres ver todas las tablas del 1 al 10? (si/no): ")

# Realización de cálculos: bucle for simple
print("-----------------------------")
print("Tabla del", numero)
for i in range(1, 11):
  print(numero, "x", i, "=", numero * i)

# Si lo pide, muestro todas las tablas con bucles anidados
if todas == "si":
  print("-----------------------------")
  print("Todas las tablas del 1 al 10")
  for tabla in range(1, 11):
    print("--- Tabla del", tabla, "---")
    for i in range(1, 11):
      print(tabla, "x", i, "=", tabla * i)
