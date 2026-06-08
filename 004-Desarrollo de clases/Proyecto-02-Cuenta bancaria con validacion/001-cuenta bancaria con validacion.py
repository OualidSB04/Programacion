class CuentaBancaria():
  def __init__(self, titular):
    self.__saldo = 0            # Propiedad privada (doble guion bajo)
    self.__titular = titular

  # Getter del saldo
  def getSaldo(self):
    return self.__saldo

  # Getter del titular
  def getTitular(self):
    return self.__titular

  # Método para ingresar dinero con validación
  def ingresa(self, cantidad):
    if cantidad <= 0:
      print("No se puede ingresar una cantidad negativa o cero")
    else:
      self.__saldo = self.__saldo + cantidad

  # Método para retirar dinero con validación
  def retira(self, cantidad):
    if cantidad <= 0:
      print("No se puede retirar una cantidad negativa o cero")
    elif cantidad > self.__saldo:
      print("No hay saldo suficiente")
    else:
      self.__saldo = self.__saldo - cantidad


# Datos de inicio
nombre = ""

# Entrada de información
nombre = input("¿Quién es el titular de la cuenta?: ")

# Instancio la cuenta
cuenta1 = CuentaBancaria(nombre)

# Realizo algunas operaciones
cuenta1.ingresa(1000)
cuenta1.retira(300)
cuenta1.retira(5000)   # Esta debería rechazarse por falta de saldo
cuenta1.ingresa(-50)   # Esta debería rechazarse por ser negativa

# Salida de resultados
print("-----------------------------")
print("Titular:", cuenta1.getTitular())
print("Saldo final:", cuenta1.getSaldo())
