# Como crear una interfaz grafica
import tkinter as tk

# Creamos la ventana
ventana = tk.Tk()
ventana.title("Versión 1: Widget Label")
ventana.geometry("500x100")


# Widget principal: Label - Muestra texto estático con estilos
texto = tk.Label(ventana,
                 text="¡Hola Tralaleros! Este es un Label.",
                 font=("Arial", 16, "bold"),  # Fuente y estilo
                 bg="yellow", fg="black",  # Colores de fondo y texto
                 padx=20, pady=10)  # Espacios internos


texto.pack(pady=20)  # Coloca en la ventana con espacio vertical

ventana.mainloop()
