import notas.nota as modelo

class Acciones:

    def crear(self,usuario):
        print(f"Okey {usuario[1]}!! Vamos a crear una nota")
        print("Introduce el titulo de tu nota: ")
        titulo = input(">> ")
        print("Mete el contenido de tu nota: ")
        descripcion = input(">> ")
        
        nota = modelo.Nota(usuario[0], titulo,descripcion)
        guardar = nota.guardar()
        
        if guardar[0] >= 1:
            print(f"Se ha creado la nota {nota.titulo}")
        else:
            print(f"No se ha guardado la nota, lo siento {usuario}")

    def mostrar(self,usuario):
        print(f"Vale {usuario[1]}, Aqui estan tus notas.")
        
        nota = modelo.Nota(usuario[0])
        notas = nota.listar()

        for nota in notas:
            print("*****************************")
            print(nota[2])
            print(nota[3])
            print("*****************************")

    def borrar(self, usuario):
        print(f"Okey, {usuario[1]} vamos a borrar notas")
        
        print("Introduce el titulo de la nota que deseas eliminar")
        titulo = input(">> ")
        
        nota = modelo.Nota(usuario[0],titulo)
        eliminar = nota.eliminar()
        
        if eliminar[0] >= 1:
            print(f"Se ha eliminado la nota con titulo {nota.titulo}")
        else:
            print("No se ha borrado la nota, intenta de nuevo")