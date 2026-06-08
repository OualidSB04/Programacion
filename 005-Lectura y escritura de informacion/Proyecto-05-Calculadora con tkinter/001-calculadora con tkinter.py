# sudo apt-get install python3-tk
import tkinter as tk

# Defino la acción que se ejecutará al pulsar el botón (controlador de evento)
def calcular():
  try:
    numero1 = float(operando1.get())
    numero2 = float(operando2.get())
    suma = numero1 + numero2
    resultado.config(text="Resultado: " + str(suma))
  except:
    resultado.config(text="Introduce dos números válidos")

# Creo la ventana
ventana = tk.Tk()
ventana.title("Calculadora")

# Primer campo de entrada
operando1 = tk.Entry(ventana)
operando1.pack(padx=10, pady=10)

# Segundo campo de entrada
operando2 = tk.Entry(ventana)
operando2.pack(padx=10, pady=10)

# Botón que lanza el evento calcular
boton = tk.Button(ventana, text="Calcular!", command=calcular)
boton.pack(padx=10, pady=10)

# Etiqueta donde se mostrará el resultado
resultado = tk.Label(ventana, text="Aquí va el resultado")
resultado.pack(padx=10, pady=10)

# Arranco el bucle principal de la ventana
ventana.mainloop()  # No te salgas
