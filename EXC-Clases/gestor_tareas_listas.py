class Tarea:
    def __init__(self,titulo,descripcion,completada):
        self.titulo = titulo
        self.descripcion = descripcion
        self.completada = completada

    def completar(self):
        self.completada = True

    def mostrar(self):
        print(f"{self.titulo} {self.descripcion} {self.completada}")

class GestorTareas():
    def __init__(self):
        self.tareas = [] # solo funciona en ejecucion

    def agregar_tarea(self,nueva_tarea):
        if not isinstance(nueva_tarea,Tarea):
            raise TypeError("Debe ser una instancia de clase")
        self.tareas.append(nueva_tarea)

    def eliminar_tarea(self,nueva_tarea):
        if nueva_tarea in self.tareas:
            if not nueva_tarea.completada:
                print("La tarea no esta completada, desea eliminar de todas formas?")
                print("S/N")
                si = input(">> ").upper()
                if si == "S":
                    self.tareas.remove(nueva_tarea)
                    print("Tarea eliminada")
                else:
                    return None
            else:
                print("desea eliminar la tarea?")
                print("S/N")
                si = input(">> ").upper()
                if si == "S":
                    self.tareas.remove(nueva_tarea)
                    print("Tarea eliminada")

    def listar_tarea(self):
        if len(self.tareas) == 0: # not self.tareas es igual.
            print("no hay tareas")
            return
        for i,tarea in enumerate(self.tareas):
            print("*"*15)
            print(f"Numero de la tarea: -{i+1}-")
            print(f"Tarea: {tarea.titulo}")
            print(f"Descripcion: {tarea.descripcion}")
            print("Estado de la Tarea:")
            if tarea.completada:
                print("Completada")
            else:
                print("No Completada")
            print("*"*15)

def validar_entrada():
    try:
        op = int(input(">> "))
        return op
    except ValueError:
        print("La opcion debe ser numerica")

gestor = GestorTareas() # tiene que estara afuer para que la logica funcione, como no usamos archivos, solamente el array vive mientras la funcion este activa

while True:
    print("Menu")
    print("Que quieres hacer?\n1) Agregar Tarea\n2) Eliminar Tarea\n3) Listar Tareas\n4) Completar tarea\n5) Salir")
    op = validar_entrada()
    match op:
        case 1:
            titulo = input("Titulo de la tarea: ")
            descripcion = input("Descripcion de la tarea: ")
            nueva_tarea = Tarea(titulo,descripcion,False)
            gestor.agregar_tarea(nueva_tarea)
            print("Tarea creada")
        case 2:
            gestor.eliminar_tarea(nueva_tarea)
        case 3:
            print("Listando.")
            gestor.listar_tarea()
        case 4:
            if not nueva_tarea.completada:
                nueva_tarea.completar()
                print("Tarea marcada como completada")
        case 5:
            break
        case _:
            print("Opcion invalida")
