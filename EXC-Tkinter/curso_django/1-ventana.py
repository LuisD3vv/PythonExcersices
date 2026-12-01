# Tkinter
# Modulo para crear interfaces graficas
from tkinter import Label
from tkinter import *
import os.path

class Programa:
    
    def __init__(self):
        self.title = "Master en python"
        self.icon = "EXC-Tkinter/curso_django/img/ventana.ico"
        self.icon_alt = "checar bien esta parte del curso"
        self.size = "770x470"
        self.resizable = False

    def cargar(self):
        # crear la ventana
        ventana = Tk()
        self.ventana = ventana
        # titulo de la venatana
        ventana.title(self.title)

        # comprbar si existe un archivo
        ruta_icono = os.path.abspath(self.icon)

        if not os.path.isfile(ruta_icono):
            # esto es para solucionar el error o incovencinete de cagar imagenes al ejecutarlos desde ciertas rutas
            ruta_icono = os.path.abspath(self.icon_alt)
        # icono de la ventana
        ventana.iconbitmap(ruta_icono)

        # mostrar texto
        texto = Label(ventana,text=ruta_icono)
        texto.pack()

        # Cambio en el tamano de la ventana
        ventana.geometry(self.size)

        if self.resizable:
            # Bloquear el tamano de la ventana
            ventana.resizable(1,1) #a valores vertical y horizontal respectivamente
        else:
            ventana.resizable(0,0)
        
    def addtexto(self,texto):
        texto = Label(self.ventana,text=texto)
        texto.pack()
    
    def mostrar(self):
        # Arrancar y mostrar la ventana hasta que se cierre
        self.ventana.mainloop()


# instanciar mi programa
programa = Programa()
programa.cargar()
programa.addtexto("Probando el metodo a la verga")
programa.addtexto("si funciono?")
programa.addtexto("parece que si weon")
programa.mostrar()

