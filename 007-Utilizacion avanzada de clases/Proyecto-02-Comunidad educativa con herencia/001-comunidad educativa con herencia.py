# Superclase
class Persona():
  def __init__(self, nombre, apellidos, email):
    self.nombre = nombre
    self.apellidos = apellidos
    self.email = email

  def dameDatos(self):
    return self.nombre + " " + self.apellidos + " (" + self.email + ")"

# Subclase de Persona
class Profesor(Persona):
  def __init__(self, nombre, apellidos, email):
    super().__init__(nombre, apellidos, email)

# Subclase de Persona
class Alumno(Persona):
  def __init__(self, nombre, apellidos, email):
    super().__init__(nombre, apellidos, email)

# Subclase de Alumno (segundo nivel de herencia)
class AlumnoOnline(Alumno):
  def __init__(self, nombre, apellidos, email, plataforma):
    super().__init__(nombre, apellidos, email)
    self.plataforma = plataforma

# Subclase de Alumno (segundo nivel de herencia)
class AlumnoPresencial(Alumno):
  def __init__(self, nombre, apellidos, email, aula):
    super().__init__(nombre, apellidos, email)
    self.aula = aula


# Datos de inicio: instancio objetos de los distintos niveles
profesor1 = Profesor("Juan", "García", "juan@gmail.com")
alumno_online1 = AlumnoOnline("Oualid", "Sbaai", "Ceac@alu.com", "Moodle")
alumno_presencial1 = AlumnoPresencial("Ana", "López", "Ceac@Presi.com", "Aula 2")

# Salida de resultados: todos usan dameDatos heredado de Persona
print("-----------------------------")
print("Profesor:", profesor1.dameDatos())
print("Alumno online:", alumno_online1.dameDatos(), "| Plataforma:", alumno_online1.plataforma)
print("Alumno presencial:", alumno_presencial1.dameDatos(), "| Aula:", alumno_presencial1.aula)
