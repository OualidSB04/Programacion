# Creo variables
nombre = ""      # Cadena
edad = 0         # Entero
altura = 0.0     # Decimal
estudiante = True  # Booleano

# Ahora pido los datos al usuario
# Primero pido las entradas
nombre = input("¿Cómo te llamas?: ")

# La entrada siempre llega como cadena, así que la convierto
edad = int(input("¿Cuántos años tienes?: "))
altura = float(input("¿Cuánto mides en metros? (ej 1.78): "))

# Luego realizo cálculos sencillos
# Calculo en qué año naciste de forma aproximada
anyo_nacimiento = 2026 - edad

# Por último expreso una salida
print("-----------------------------")
print("FICHA PERSONAL")
print("-----------------------------")
print("Nombre:", nombre)
print("Edad:", edad)
print("Altura:", altura, "metros")
print("Año de nacimiento aproximado:", anyo_nacimiento)
print("¿Es estudiante?:", estudiante)
