from turtle import color
from tkinter import *

ventana  = Tk()
ventana.title("Frames Master en python")
ventana.geometry("700x700")

marco_padre = Frame(ventana,width=250,height=250)
# acomodarlo dentro de ventana
marco_padre.pack(side=TOP,anchor="s",fill=X,expand=YES)

marco = Frame(marco_padre,width=250,height=250)
marco.config(
    bg="red",
    bd=5,
    relief=SOLID
)
# acomodarlo dentro de ventana
marco.pack(side=LEFT,anchor=SW)
marco.pack_propagate(False) # evitar que se contraiga

texto =Label(marco, text="Primer marco")
texto.config(
    bg="red",
    fg="white",
    font=("Arial",20),
    # para posicionar elementos debe tener tamano
    bd=3,
    relief=SOLID,
    anchor=CENTER
)
texto.pack(fill=Y,expand=YES)


marco = Frame(marco_padre,width=250,height=250)
marco.config(
    bg="green",
    bd=5,
    relief=SOLID
)
# acomodarlo dentro de ventana
marco.pack(side=RIGHT,anchor=SE)

marco_padre = Frame(ventana,width=250,height=250)
marco_padre.config(
    bd=5,
)
# acomodarlo dentro de ventana
marco_padre.pack(side=TOP,anchor="n",fill=X,expand=YES)

marco = Frame(marco_padre,width=250,height=250)
marco.config(
    bg="orange",
)

# acomodarlo dentro de ventana
marco.pack(side=RIGHT)

marco = Frame(marco_padre,width=250,height=250)
marco.config(
    bg="blue",
    relief=SOLID # varios tipos
)

# acomodarlo dentro de ventana
marco.pack(side=LEFT)

ventana.mainloop()