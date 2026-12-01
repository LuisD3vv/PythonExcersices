from tkinter import *

"""
    Parametros de palabra clave
    al usarlos en una funcionc con la palabra clave, 
    el orden de los parametros puede ser
    el que se quiera
"""

ventana = Tk()
ventana.geometry("500x500")

texto = Label(ventana,text="Bienvenido a mi programa")
# configuraciones para texto
texto.config(
        fg="white",
        bg="black",
        padx=500,
        pady=10,
        font=("Open-Sans",10)
        )
texto.pack()

texto = Label(ventana,text="Soy Lissandro")
texto.config(
    # tamano proporcional al texto
    height=3,
    bg="#222",
    fg="#e6e6e6",
    padx=10,
    pady=10,
    cursor="circle"
)
texto.pack(anchor=SE) # aqui va el movimiento del texto


texto = Label(ventana,text="Master en Python")
texto.config(
    # tamano proporcional al texto
    height=3,
    bg="#222",
    fg="#e6e6e6",
    padx=10,
    pady=10,
    cursor="circle"
)
texto.pack(anchor=NW) # aqui va el movimiento del texto


ventana.mainloop()