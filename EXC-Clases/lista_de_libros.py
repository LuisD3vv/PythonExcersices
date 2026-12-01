class Biblioteca:
    def __init__(self):
        self.libros = []
        
    def agregar_libro(self,libro):
        self.libros.append(libro)
        if libro in self.libros:
            print("se agrego")
    def eliminar_libro(self,libro):
        self.libros.remove(libro)
        if libro not in self.libros:
            print("se elimino")
        else:
            print("el libro aun esta aqui")
    def mostrar_libros(self):
        for libro in self.libros:
            print(libro)
            
# preguntar porque tenemos que hacer la instancia?
bib = Biblioteca()
bib.agregar_libro("python")
bib.agregar_libro("sql")
bib.agregar_libro("linux")

bib.mostrar_libros()