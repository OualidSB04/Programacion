# Datos de inicio
compra = []   # Lista de diccionarios
opcion = ""

# Bucle de menú
while opcion != "salir":
  print("-----------------------------")
  print("1.- añadir artículo")
  print("2.- eliminar artículo por nombre")
  print("3.- ver la lista")
  print("4.- salir (escribe 'salir')")
  opcion = input("Elige una opción: ")

  if opcion == "1":
    producto = input("Producto: ")
    cantidad = int(input("Cantidad: "))
    articulo = {"producto": producto, "cantidad": cantidad}
    compra.append(articulo)
    print("Artículo añadido")
  elif opcion == "2":
    nombre = input("¿Qué producto quieres quitar?: ")
    # Recorro la lista buscando el producto
    for articulo in compra:
      if articulo["producto"] == nombre:
        compra.remove(articulo)
        print("Artículo eliminado")
        break
  elif opcion == "3":
    print("--- Lista de la compra ---")
    for articulo in compra:
      print(articulo["cantidad"], "x", articulo["producto"])

# Salida de resultados
print("-----------------------------")
print("Tu lista tiene", len(compra), "artículos. Hasta pronto.")
