# Como crear una escala de volumen en una interfaz

import tkinter as tk

# Creamos la ventana
ventana = tk.Tk()
ventana.title("Versión 5: Widget Scale")
ventana.geometry("300x250")

# Widget principal: Scale - Barra para seleccionar valores numéricos (0-100)
mi_escala = tk.Scale(ventana,
                     from_=0, to=100,  # Rango de valores
                     orient=tk.HORIZONTAL,  # Horizontal (o VERTICAL)
                     length=200,  # Largo de la barra
                     label="Volumen:",  # Etiqueta integrada
                     font=("Arial", 12))
mi_escala.pack(pady=50)
mi_escala.set(50)  # Valor inicial en el medio

ventana.mainloop()
