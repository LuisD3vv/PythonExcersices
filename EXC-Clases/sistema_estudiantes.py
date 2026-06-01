class Estudiante():
    def __init__(self,nombre,edad):
        # Atributos privados
        self._nombre = nombre
        self._edad = edad
        self._calificaciones = []

    """es un metodo que permite que los atributos se comporten como una variable normal
    ,ademas los getters no deben llevar print porque deben ser transparentes"""
    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self,nuevo_nombre):
        if len( nuevo_nombre) > 0:
            self._nombre = nuevo_nombre
        else:
            print("El nombre no puede estar vacio")

    @property
    def edad(self):
        return self._edad

    @edad.setter
    def edad(self,nueva_edad):
        if nueva_edad > 0 :
            self._edad = nueva_edad
        else:
            print("El edad debe ser mayor a cero")
    
    @property
    def calificaciones(self):
        return self._calificaciones

    @calificaciones.setter
    def calificaciones(self,nuevas_calificaciones):
        if len(nuevas_calificaciones) > 0 :
            self._calificaciones = nuevas_calificaciones
        else:
            print("La lista de calificaciones no debe estar vacias.")

    @calificaciones.deleter # es un metodo especial que define que pasa cuando haces del objeto.atributo, es decir como se borra.
    def calificaciones(self):
        raise Exception("No puedes borrar las calificaciones")
    # Metodos

    def agregar_calificacion(self,nota):
        self.calificaciones.append(nota)

    def suma(self):
        return sum(self.calificaciones)

    def promedio(self):
        return round(sum(self.calificaciones) / len(self.calificaciones),2)

    def aprobado(self):
        return self.promedio() >= 6

    def __str__(self):
        return self.nombre

    def __repr__(self):
        return f"{self.nombre} {self.promedio()}"


# lista de objetos (estudiantes)
estudiantes = []

print("Ingresa la cantidad de estudiantes")
while True:
    n = input(">> ")
    try:
        n = int(n)
        break
    except ValueError:
        print("La cantidad debe ser un numero")

print("A continuacion ingresa la informacion de los estudiantes: ")
for i in range(n):
    nombre = input(f"Ingresa el nombre del estudiante no {i+1}: ")
    edad = input("Ingresa la edad: ")
    estudiantes.append(Estudiante(nombre,edad))

print("-"*20)
print("Ahora ingresa las calificaciones correspondientes")
for estudiante in estudiantes:
    for j in range(0,6):
        print(f"Ingresa las calificaciones de {estudiante.nombre}: ")
        while True:
            cal = input(">> ")
            try:
                cal = int(cal)
                if cal < 0 or cal > 10:
                    print("La calificacion no puede ser mayor a 10")
                    continue
                estudiante.agregar_calificacion(cal)
                break
            except ValueError:
                print("La calificacion debe ser un numero")

for estudiante in estudiantes:
    print("-"*10)
    print(f"{estudiante.nombre}: ")
    print(f"Suma: {estudiante.suma()}")
    print(f"Promedio: {estudiante.promedio()}")
    print(f"Estado: ")   
    if estudiante.aprobado():
        print("Aprobado")    
    else:
        print("Reprobado")
    print(f"Calificaciones: {estudiante.calificaciones}")

mejor_estudiante = max(estudiantes,key=lambda e: e.promedio())
peor_estudiante = min(estudiantes,key=lambda e: e.promedio())
ordenar_por_promedio = sorted(estudiantes,key=lambda e:e.promedio(),reverse=True)
# Logica del max (iterable,key=como comparar), e: e.promedio(); e se convierte en cada uno de los alumnos
reprobados = sum(1 for e in estudiantes if not e.aprobado())


print(f"Mejor estudiante: {mejor_estudiante}")
print(f"Peor estudiante: {peor_estudiante}")
print(f"Estudiantes reprobados: {reprobados}")
print("Ordenados por promedio: ")
for e in ordenar_por_promedio:
    print(f"{e.nombre.capitalize()} -> {e.promedio()}")