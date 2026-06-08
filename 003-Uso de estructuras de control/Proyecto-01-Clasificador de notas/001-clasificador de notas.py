# Datos de inicio
nota = 0.0
calificacion = ""

# Entrada de información
nota = float(input("Introduce la nota (0 a 10): "))

# Realización de cálculos con estructura de selección
if nota < 0 or nota > 10:
  calificacion = "Nota no válida"
elif nota < 5:
  calificacion = "Suspenso"
elif nota < 7:
  calificacion = "Aprobado"
elif nota < 9:
  calificacion = "Notable"
else:
  calificacion = "Sobresaliente"

# Salida de resultados
print("-----------------------------")
print("La nota introducida es:", nota)
print("La calificación es:", calificacion)
