import datetime as fechas

# Datos de inicio
anyo = 0
mes = 0
dia = 0

# Lista de días para traducir el número a texto
dias_semana = ["lunes", "martes", "miércoles", "jueves",
               "viernes", "sábado", "domingo"]

# Entrada de información
anyo = int(input("Introduce el año (ej 2026): "))
mes = int(input("Introduce el mes (1-12): "))
dia = int(input("Introduce el día (1-31): "))

# Realización de cálculos: instancio un objeto date y leo sus propiedades
fecha = fechas.date(anyo, mes, dia)
numero_dia = fecha.weekday()  # método que devuelve 0=lunes ... 6=domingo

# Salida de resultados
print("-----------------------------")
print("Fecha introducida:", fecha)
print("Año:", fecha.year)
print("Mes:", fecha.month)
print("Día:", fecha.day)
print("Día de la semana:", dias_semana[numero_dia])
print("Formato ISO:", fecha.isoformat())
