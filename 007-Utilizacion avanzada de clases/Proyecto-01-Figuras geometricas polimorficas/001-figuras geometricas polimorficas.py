import math as matematicas

# Superclase
class Figura():
  def __init__(self, nombre):
    self.nombre = nombre

  def calculaArea(self):
    # La superclase no sabe calcular el área, lo harán las hijas
    return 0

# Subclase Círculo (sobreescribe calculaArea)
class Circulo(Figura):
  def __init__(self, radio):
    super().__init__("Círculo")
    self.radio = radio

  def calculaArea(self):
    return matematicas.pi * self.radio * self.radio

# Subclase Cuadrado (sobreescribe calculaArea)
class Cuadrado(Figura):
  def __init__(self, lado):
    super().__init__("Cuadrado")
    self.lado = lado

  def calculaArea(self):
    return self.lado * self.lado

# Subclase Triángulo (sobreescribe calculaArea)
class Triangulo(Figura):
  def __init__(self, base, altura):
    super().__init__("Triángulo")
    self.base = base
    self.altura = altura

  def calculaArea(self):
    return self.base * self.altura / 2


# Datos de inicio: una lista con figuras de distinto tipo
figuras = []
figuras.append(Circulo(5))
figuras.append(Cuadrado(4))
figuras.append(Triangulo(6, 3))


# Recorro la lista: aunque la llamada es idéntica, cada figura responde distinto
print("-----------------------------")
for figura in figuras:
  # Esto es polimorfismo: misma llamada, comportamiento distinto
  print(figura.nombre, "-> área:", round(figura.calculaArea(), 2))
