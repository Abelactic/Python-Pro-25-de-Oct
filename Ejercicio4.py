# Como crear un checkbox en una interfaz grafica


import tkinter as tk

# Creamos la ventana
ventana = tk.Tk()
ventana.title("Versión 4: Widget Checkbutton")
ventana.geometry("300x150")

# Variable para el estado (True/False)
check_var = tk.BooleanVar(value=False)  # Inicia marcado

# Widget principal: Checkbutton - Para opciones "sí/no" múltiples
mi_check = tk.Checkbutton(ventana,
                          text="Aceptas los términos bro?",
                          variable=check_var,  # Vincula al estado
                          font=("Arial", 12))
mi_check.pack(pady=50)

ventana.mainloop()
