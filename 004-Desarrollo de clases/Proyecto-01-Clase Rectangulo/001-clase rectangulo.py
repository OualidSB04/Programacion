class Rectangulo():
  def __init__(self, base, altura):   # El constructor recibe la base y la altura
    self.base = base
    self.altura = altura

  def calculaArea(self):
    resultado = self.base * self.altura
    return resultado

  def calculaPerimetro(self):
    resultado = 2 * (self.base + self.altura)
    return resultado


# Datos de inicio
base = 0.0
altura = 0.0

# Entrada de información
base = float(input("Introduce la base del rectángulo: "))
altura = float(input("Introduce la altura del rectángulo: "))

# Instancio el objeto y uso sus métodos
rectangulo1 = Rectangulo(base, altura)

# Salida de resultados
print("-----------------------------")
print("Base:", rectangulo1.base)
print("Altura:", rectangulo1.altura)
print("Área:", rectangulo1.calculaArea())
print("Perímetro:", rectangulo1.calculaPerimetro())
