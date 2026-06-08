class Vehiculo():
  def __init__(self, marca, ruedas):
    self.marca = marca
    self.ruedas = ruedas

  def describe(self):
    return "Soy un vehículo de la marca " + self.marca

class Coche(Vehiculo):
  def __init__(self, marca, maletero):
    super().__init__(marca, 4)    # Un coche siempre tiene 4 ruedas
    self.maletero = maletero      # Propiedad propia del coche

class Moto(Vehiculo):
  def __init__(self, marca, cilindrada):
    super().__init__(marca, 2)    # Una moto siempre tiene 2 ruedas
    self.cilindrada = cilindrada  # Propiedad propia de la moto


# Datos de inicio
marca_coche = ""
marca_moto = ""

# Entrada de información
marca_coche = input("Marca del coche: ")
marca_moto = input("Marca de la moto: ")

# Instancio los objetos de las clases hijas
coche1 = Coche(marca_coche, 400)
moto1 = Moto(marca_moto, 125)

# Salida de resultados
print("-----------------------------")
print("Coche ->", coche1.describe())
print("  Ruedas:", coche1.ruedas, "| Maletero:", coche1.maletero, "litros")
print("Moto ->", moto1.describe())
print("  Ruedas:", moto1.ruedas, "| Cilindrada:", moto1.cilindrada, "cc")
