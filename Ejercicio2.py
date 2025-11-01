# Como crear un input en tkinter

import tkinter as tk

# Creamos la ventana
ventana = tk.Tk()
ventana.title("Versión 2: Widget Entry")
ventana.geometry("300x150")

# Etiqueta para guiar (usamos un Label simple aquí)
tk.Label(ventana, text="Escribe tu nombre bro:",
         font=("Arial", 12)).pack(pady=10)

# Widget principal: Input - Campo para que el usuario escriba una línea
mi_input = tk.Entry(ventana,
                    width=20,  # Ancho en caracteres
                    font=("Arial", 12))
mi_input.pack(pady=10)


ventana.mainloop()
