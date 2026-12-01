
from tkinter import *

ventana = Tk()
ventana.geometry("700x400")
ventana.title("Formularios")


# texto encabezado

encabezado = Label(ventana,text="Formularios con Tkinter - Lissandro")
encabezado.config(
    fg="white",
    bg="darkgray",
    font=("Open sans",18),
    padx=10,
    pady=10
)
encabezado.grid(row=0,column=0,columnspan=12,sticky=W)

# Label para el campo (nombre)

label = Label(ventana,text="Nombre")
label.grid(row=1,column=0,padx=5,pady=5)

# campo de texto (nombre)

campo_texto = Entry(ventana)
campo_texto.grid(row=1,column=1,sticky=W,padx=5,pady=5)
campo_texto.config(justify="right",state="normal")



# Label para el campo (apellidos)
label = Label(ventana,text="Apellidos")
label.grid(row=2,column=0,padx=5,pady=5)

# campo de texto (apellidos)
campo_texto = Entry(ventana)
campo_texto.grid(row=2,column=1,sticky=W,padx=5,pady=5)

# con state podemos controlar el estado del campo de etxto como deshablitado y justify desde donde sale el texto
campo_texto.config(justify="right",state="normal")




ventana.mainloop()