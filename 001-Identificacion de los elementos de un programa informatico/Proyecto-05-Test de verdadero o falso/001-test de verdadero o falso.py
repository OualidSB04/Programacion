# Creo variables
respuesta1 = 0
respuesta2 = ""
acierto1 = False
acierto2 = False
ha_aprobado = False

# Primero muestro las preguntas y pido las entradas
print("Pregunta 1: ¿Cuánto es 7 * 6?")
respuesta1 = int(input("Tu respuesta: "))
print("Pregunta 2: ¿Cuál es la capital de Francia? (en minúsculas)")
respuesta2 = input("Tu respuesta: ")

# Luego compruebo las respuestas con operadores de comparación
acierto1 = respuesta1 == 42
acierto2 = respuesta2 == "paris"

# Uso un operador booleano: solo aprueba si acierta las dos
ha_aprobado = acierto1 and acierto2

# Por último expreso una salida
print("-----------------------------")
print("¿Acierto en la pregunta 1?:", acierto1)
print("¿Acierto en la pregunta 2?:", acierto2)
print("¿Ha aprobado el test?:", ha_aprobado)
