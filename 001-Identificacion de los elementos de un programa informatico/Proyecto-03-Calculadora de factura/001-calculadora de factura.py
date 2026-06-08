# Creo variables
base_imponible = 0.0
porcentaje_descuento = 0.0
importe_descuento = 0.0
base_con_descuento = 0.0
total_iva = 0.0
total_factura = 0.0

# Constantes
IVA = 0.21

# Aquí pondría las funciones/clases

# Ahora calculamos

# Primero pido las entradas
base_imponible = float(input("Introduce la base imponible de la factura: "))
porcentaje_descuento = float(input("Introduce el descuento en % (0 si no hay): "))

# Luego realizo cálculos
importe_descuento = base_imponible * porcentaje_descuento / 100
base_con_descuento = base_imponible - importe_descuento
total_iva = base_con_descuento * IVA
total_factura = base_con_descuento + total_iva

# Por último expreso una salida
print("-----------------------------")
print("Base imponible:", base_imponible)
print("Descuento aplicado:", importe_descuento)
print("Base con descuento:", base_con_descuento)
print("IVA (21%):", total_iva)
print("TOTAL FACTURA:", total_factura)
