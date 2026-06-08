import datetime as fechas

# Datos de inicio
anyo_hoy = 0
mes_hoy = 0
dia_hoy = 0
anyo_evento = 0
mes_evento = 0
dia_evento = 0

# Entrada de información
print("-- Fecha de hoy --")
anyo_hoy = int(input("Año: "))
mes_hoy = int(input("Mes: "))
dia_hoy = int(input("Día: "))
print("-- Fecha del evento --")
anyo_evento = int(input("Año: "))
mes_evento = int(input("Mes: "))
dia_evento = int(input("Día: "))

# Realización de cálculos: instancio dos objetos date y los resto
hoy = fechas.date(anyo_hoy, mes_hoy, dia_hoy)
evento = fechas.date(anyo_evento, mes_evento, dia_evento)
diferencia = evento - hoy  # el resultado es un objeto timedelta

# Salida de resultados
print("-----------------------------")
print("Hoy es:", hoy)
print("El evento es:", evento)
print("Faltan", diferencia.days, "días para el evento")

# Libero de memoria los objetos cuando ya no los necesito
del hoy
del evento
