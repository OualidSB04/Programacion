# Clase de una pieza
class Procesador():
  def __init__(self, marca, ghz):
    self.marca = marca
    self.ghz = ghz

# Clase de otra pieza
class Memoria():
  def __init__(self, gigas):
    self.gigas = gigas

# Clase de otra pieza
class Disco():
  def __init__(self, gigas, tipo):
    self.gigas = gigas
    self.tipo = tipo

# La clase Ordenador se COMPONE de las piezas anteriores
class Ordenador():
  def __init__(self, procesador, memoria, disco):
    # Cada propiedad es, a su vez, un objeto de otra clase
    self.procesador = procesador
    self.memoria = memoria
    self.disco = disco

  def describe(self):
    texto = "Procesador " + self.procesador.marca
    texto = texto + " a " + str(self.procesador.ghz) + " GHz, "
    texto = texto + str(self.memoria.gigas) + " GB de RAM y "
    texto = texto + "disco " + self.disco.tipo + " de " + str(self.disco.gigas) + " GB"
    return texto


# Datos de inicio: primero creo las piezas
mi_procesador = Procesador("Intel", 3.5)
mi_memoria = Memoria(16)
mi_disco = Disco(512, "SSD")

# Después compongo el ordenador con esas piezas
mi_ordenador = Ordenador(mi_procesador, mi_memoria, mi_disco)

# Salida de resultados
print("-----------------------------")
print("Tu ordenador tiene:")
print(mi_ordenador.describe())
