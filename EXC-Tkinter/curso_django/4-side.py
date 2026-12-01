from tkinter import *

"""
    Parametros de palabra clave
    al usarlos en una funcionc con la palabra clave, 
    el orden de los parametros puede ser
    el que se quiera
"""

ventana = Tk()
#ventana.geometry("500x500")

texto = Label(ventana,text="Bienvenido a mi programa")
# configuraciones para texto
texto.config(
        fg="white",
        bg="black",
        padx=500,
        pady=10,
        font=("Open-Sans",10)
        )
texto.pack(side=TOP)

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
texto.pack(side=TOP,expand=YES,fill=X) # aqui va el movimiento del texto


texto = Label(ventana,text="Basico1")
texto.config(
    # tamano proporcional al texto
    height=3,
    bg="#222",
    fg="#e6e6e6",
    padx=10,
    pady=10,
    cursor="spider"
)
texto.pack(side=LEFT,fill=X,expand=YES) # aqui va el movimiento del texto



texto = Label(ventana,text="Basico2")
texto.config(
    # tamano proporcional al texto
    height=3,
    bg="orange",
    fg="#e6e6e6",
    padx=10,
    pady=10,
    cursor="spider"
)
texto.pack(side=LEFT,fill=X,expand=YES) # aqui va el movimiento del texto



texto = Label(ventana,text="Basico3")
texto.config(
    # tamano proporcional al texto
    height=3,
    bg="green",
    fg="#e6e6e6",
    padx=10,
    pady=10,
    cursor="spider"
)
# Pack es para poder mostrar todo
texto.pack(side=LEFT,fill=X,expand=YES) # aqui va el movimiento del texto

ventana.mainloop()