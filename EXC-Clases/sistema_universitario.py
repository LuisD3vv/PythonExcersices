# clases que manejan clases
class Universidad:
    '''clase que administra 
    y realiza actividades operativas'''
    def __init__(self):
        self.alumnos = []
        self.materias = []
        self.inscripciones = []
    
    def registrar_alumno(self,alumno):
        self.alumnos.append(alumno)
    
    def registrar_materia(self,materia):
        self.materias.append(materia)

    def inscribir_alumno(self,alumno,materia):
        self.inscripciones.append((alumno,materia)) # guardamos una tupla
    
    def mostrar_alumnos(self):
        print("Alumnos inscritos")
        for i in self.alumnos:
            print(i)
    
    def mostrar_materias_inscritas(self):
        print("Alumnos y sus materias inscritas")
        for i in self.inscripciones:
            print(i)
    
    def dar_de_baja(self,alumno):
        self.alumnos.remove(alumno)
        if alumno in self.alumnos:
            print("no se elimino correctamente")
        else:
            print(f"se, elimino {alumno}")


# clase con objetos independientes, mismo caso
# class Alumno:
#     def __init__(self,nombre,matricula):
#         self.nombre = nombre
#         self.matricula = matricula


# class Materia: # no se necesitaa en este caso, seria sobreingenieria
#     def __init__(self,materia,profesor):
#         self.materia = materia
#         self.profesor = profesor

uas = Universidad()
uas.registrar_alumno(("Luis",19528957))
uas.registrar_materia(("Matematicas","Ricardo"))
uas.inscribir_alumno("Luis","Matematicas")
uas.mostrar_alumnos()
uas.dar_de_baja(("Luis",19528957))
uas.mostrar_alumnos()
uas.mostrar_materias_inscritas()