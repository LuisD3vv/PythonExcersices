from tkinter import *
from PIL import Image, ImageTk # para usar imagenes en tkinter

ventana = Tk()
ventana.geometry("700x500")

Label(ventana,text="Hola, Soy Luis").pack(anchor=W)

imagen = Image.open("EXC-Tkinter/curso_django/img/spiderman.jpg")
render = ImageTk.PhotoImage(imagen)

Label(ventana,image=render).pack()

ventana.mainloop()