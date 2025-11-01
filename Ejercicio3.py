# Como crear un boton en una interfaz grafica

import tkinter as tk

# Creamos la ventana
ventana = tk.Tk()
ventana.title("Versión 3: Widget Button")
ventana.geometry("300x150")

# Widget principal: Button - Botón visible para clics (sin acción aún)
mi_boton = tk.Button(ventana,
                     text="Hazme click bro!",
                     bg="red", fg="white",  # Colores
                     width=15, height=2,  # Tamaño
                     font=("Arial", 12, "bold"))
mi_boton.pack(pady=50)

ventana.mainloop()
