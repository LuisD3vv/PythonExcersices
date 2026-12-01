class Estudiante:
    def __init__(self,nombre,edad,carrera):
        self.nombre = nombre
        self.edad = edad
        self.carrera=carrera
        
    def presentarse(self):
        print(f"Hola soy {self.nombre}, tengo {self.edad} y estudio {self.carrera}")
        
        
estudiantes = [
    Estudiante("Lissandro",22,"Ciencia de datos"),
    Estudiante("Eduardo",24,"Biotecnologia"),
    Estudiante("William",22,"Derecho")
]


for estudiante in estudiantes:
    print(estudiante.nombre)