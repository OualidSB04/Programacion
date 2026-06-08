# Función que pinta el tablero (la matriz) en pantalla
def pintaTablero(tablero):
  print("-----------")
  for fila in tablero:
    print("|", fila[0], "|", fila[1], "|", fila[2], "|")
  print("-----------")

# Datos de inicio: una matriz 3x3 con casillas vacías
tablero = [
  [" ", " ", " "],
  [" ", " ", " "],
  [" ", " ", " "]
]
turno = "X"
jugadas = 0

# Entrada de información
print("Las filas y columnas van del 0 al 2")

# Se juegan como mucho 9 turnos
while jugadas < 9:
  pintaTablero(tablero)
  print("Turno del jugador", turno)
  fila = int(input("Fila (0-2): "))
  columna = int(input("Columna (0-2): "))

  # Compruebo que la casilla esté libre
  if tablero[fila][columna] == " ":
    # Accedo a la matriz por sus dos dimensiones para escribir
    tablero[fila][columna] = turno
    jugadas = jugadas + 1
    # Cambio de turno
    if turno == "X":
      turno = "O"
    else:
      turno = "X"
  else:
    print("Esa casilla ya está ocupada, prueba otra")

# Salida de resultados
print("Tablero final:")
pintaTablero(tablero)
print("Se han jugado", jugadas, "fichas")
