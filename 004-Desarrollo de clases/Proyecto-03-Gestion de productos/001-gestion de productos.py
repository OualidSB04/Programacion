class Producto():
  def __init__(self, nombre, precio, stock):  # El constructor recibe los datos
    self.nombre = nombre
    self.precio = precio
    self.stock = stock

  def calculaValorStock(self):
    # Devuelve cuánto valdría todo el stock de este producto
    resultado = self.precio * self.stock
    return resultado


# Datos de inicio
productos = []   # Lista que guardará objetos Producto
opcion = ""


# Bucle de menú
while opcion != "salir":
  print("-----------------------------")
  print("1.- insertar producto")
  print("2.- listar productos")
  print("3.- salir (escribe 'salir')")
  opcion = input("Elige una opción: ")

  if opcion == "1":
    nombre = input("Nombre del producto: ")
    precio = float(input("Precio: "))
    stock = int(input("Stock: "))
    # Creo el objeto y lo añado a la lista
    nuevo = Producto(nombre, precio, stock)
    productos.append(nuevo)
    print("Producto añadido")
  elif opcion == "2":
    print("--- Listado de productos ---")
    for p in productos:
      print(p.nombre, "| precio:", p.precio,
            "| stock:", p.stock,
            "| valor stock:", p.calculaValorStock())

# Salida de resultados
print("-----------------------------")
print("Has registrado", len(productos), "productos. Hasta pronto.")
