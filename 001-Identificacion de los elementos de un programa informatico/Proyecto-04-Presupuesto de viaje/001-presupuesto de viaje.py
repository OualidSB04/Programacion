# Creo variables
dias = 0
precio_hotel_noche = 0.0
kilometros = 0.0
personas = 1

coste_hotel = 0.0
coste_combustible = 0.0
coste_total = 0.0
coste_por_persona = 0.0

# Constantes
PRECIO_LITRO = 1.65       # euros por litro
CONSUMO_CADA_100KM = 6.5  # litros cada 100 km

# Primero pido las entradas
dias = int(input("¿Cuántos días dura el viaje?: "))
precio_hotel_noche = float(input("Precio del hotel por noche: "))
kilometros = float(input("Kilómetros totales del viaje: "))
personas = int(input("¿Cuántas personas viajan?: "))

# Luego realizo cálculos
coste_hotel = precio_hotel_noche * dias
litros = kilometros / 100 * CONSUMO_CADA_100KM
coste_combustible = litros * PRECIO_LITRO
coste_total = coste_hotel + coste_combustible
coste_por_persona = coste_total / personas

# Por último expreso una salida
print("-----------------------------")
print("Coste del hotel:", coste_hotel)
print("Litros estimados:", litros)
print("Coste del combustible:", coste_combustible)
print("COSTE TOTAL:", coste_total)
print("Coste por persona:", coste_por_persona)
