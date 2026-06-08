# Las clases abstractas se hacen con el módulo abc de la librería estándar
from abc import ABC, abstractmethod

# Clase abstracta: no se puede instanciar directamente
class Empleado(ABC):
  def __init__(self, nombre):
    self.nombre = nombre

  # Método abstracto: las hijas ESTÁN OBLIGADAS a implementarlo
  @abstractmethod
  def calculaSueldo(self):
    pass

# Empleado con sueldo fijo
class EmpleadoFijo(Empleado):
  def __init__(self, nombre, sueldo_mensual):
    super().__init__(nombre)
    self.sueldo_mensual = sueldo_mensual

  def calculaSueldo(self):
    return self.sueldo_mensual

# Empleado que cobra por horas
class EmpleadoPorHoras(Empleado):
  def __init__(self, nombre, horas, precio_hora):
    super().__init__(nombre)
    self.horas = horas
    self.precio_hora = precio_hora

  def calculaSueldo(self):
    return self.horas * self.precio_hora


# Datos de inicio: una lista de empleados de distinto tipo
empleados = []
empleados.append(EmpleadoFijo("Ana", 1800))
empleados.append(EmpleadoPorHoras("Luis", 100, 15))

# Salida de resultados: cada empleado calcula su sueldo a su manera
print("-----------------------------")
for empleado in empleados:
  print(empleado.nombre, "cobra este mes:", empleado.calculaSueldo(), "euros")
